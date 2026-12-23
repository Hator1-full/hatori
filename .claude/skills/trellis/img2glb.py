#!/usr/bin/env python3
"""Картинка -> 3D-модель GLB (TRELLIS.2 через API запущенного ComfyUI). Только стандартная библиотека.

  python img2glb.py foto.png model.glb [--res 512|1024|1536] [--faces 200000] [--tex 2048] [--seed 42] [--cut]
--cut: у картинки уже прозрачный фон (PNG с альфой), вырезать не нужно.
Адрес ComfyUI: переменная COMFY (по умолчанию http://127.0.0.1:8188). Граф повторяет официальный шаблон
ComfyUI 3d_pixal3d_trellis2_image_to_model (ветка TRELLIS.2), без nvdiffrast.
"""
import argparse, json, os, sys, time, urllib.error, urllib.parse, urllib.request, uuid

API = os.environ.get('COMFY', 'http://127.0.0.1:8188').rstrip('/')


def call(path, data=None, ctype='application/json'):
    try:
        with urllib.request.urlopen(urllib.request.Request(API + '/api' + path, data, {'Content-Type': ctype} if data else {})) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        sys.exit(f'ComfyUI {e.code}: {e.read().decode()[:3000]}')
    except urllib.error.URLError as e:
        sys.exit(f'ComfyUI не отвечает на {API} ({e.reason}). Сначала запусти его, см. SKILL.md')


def upload(path):
    b = uuid.uuid4().hex
    name = b[:8] + os.path.splitext(path)[1].lower()
    body = (f'--{b}\r\nContent-Disposition: form-data; name="image"; filename="{name}"\r\n'
            'Content-Type: application/octet-stream\r\n\r\n').encode() + open(path, 'rb').read() + f'\r\n--{b}--\r\n'.encode()
    return json.loads(call('/upload/image', body, 'multipart/form-data; boundary=' + b))['name']


def graph(img, res, faces, tex, seed, cut):
    g = {}

    def n(i, cls, **inp):
        g[i] = {'class_type': cls, 'inputs': inp}
        return [i, 0]

    def k(i, model, src, steps, cfg, sched, latent=None):
        return n(i, 'KSampler', model=model, seed=seed, steps=steps, cfg=cfg, sampler_name='euler', scheduler=sched,
                 positive=[src, 0], negative=[src, 1], latent_image=latent or [src, 2], denoise=1.0)

    load = n('img', 'LoadImage', image=img)
    if cut:  # альфа ComfyUI приходит перевёрнутой: 1 = прозрачно
        mask = n('mask', 'InvertMask', mask=['img', 1])
    else:
        mask = n('mask', 'RemoveBackground', image=load,
                 bg_removal_model=n('bg', 'LoadBackgroundRemovalModel', bg_removal_name='birefnet.safetensors'))
    crop = n('crop', 'ImageCropToMask', images=load, masks=mask, width=1024, height=1024, pad_factor=1.0, grow_mask=0, background='#000000')
    n('cond', 'Trellis2Conditioning', image=crop, clip_vision_model=n('dino', 'CLIPVisionLoader', clip_name='dino_v3_vit_l.safetensors'))
    unet = n('unet', 'UNETLoader', unet_name='trellis_2_int8_convrot.safetensors', weight_dtype='default')
    sv = n('sv', 'VAELoader', vae_name='trellis_2_shape_vae_bf16.safetensors')
    tv = n('tv', 'VAELoader', vae_name='trellis_2_texture_vae_bf16.safetensors')

    # 1. грубая форма
    m1 = n('m1', 'ModelSamplingSD3', shift=5.0, model=n('m1b', 'RescaleCFG', multiplier=.7,
           model=n('m1a', 'CFGOverride', model=unet, cfg=1.0, start_percent=.667, end_percent=1.0)))
    s1 = k('s1', m1, 'cond', 12, 7.5, 'normal', n('empty', 'EmptyTrellis2LatentStructure', batch_size=1))
    vox = n('vox', 'VaeDecodeStructureTrellis2', samples=s1, vae=sv, resolution='32')
    # 2. точная форма
    m2 = n('m2', 'RescaleCFG', multiplier=.5, model=n('m2a', 'CFGOverride', model=unet, cfg=1.0, start_percent=.769, end_percent=1.0))
    n('shape', 'Trellis2ShapeStage', positive=['cond', 0], negative=['cond', 1], voxel=vox)
    s2 = k('s2', m2, 'shape', 20, 7.5, 'normal')
    src = 'shape'
    if res > 512:
        n('up', 'Trellis2UpsampleStage', positive=['shape', 0], negative=['shape', 1], shape_latent=s2, vae=sv, target_resolution=res)
        s2, src = k('s2b', m2, 'up', 12, 7.5, 'simple'), 'up'
    n('mesh', 'VaeDecodeShapeTrellis', samples=s2, vae=sv)
    # 3. материал: цвет, металл, шероховатость
    n('texst', 'Trellis2TextureStage', positive=[src, 0], negative=[src, 1], shape_latent=s2)
    col = n('col', 'VaeDecodeTextureTrellis', samples=k('s3', unet, 'texst', 12, 1.0, 'normal'), vae=tv, shape_subdivides=['mesh', 1])
    # 4. чистая сетка, развёртка, запекание
    hi = n('remesh', 'RemeshMesh', mesh=['mesh', 0], resolution=min(res, 768), sign_mode='solid', band=1.0, project_back=0.0,
           fix_poles=False, smooth_iters=20, drop_small_components=.01, precluster_max_verts=20000000,
           **{'sign_mode.fill': 20.0, 'sign_mode.qef': False})
    low = n('nrm', 'MeshSmoothNormals', crease_angle=180.0, mesh=n('dec', 'DecimateMesh', mesh=hi, target_face_count=faces, placement_mode='midpoint'))
    uv = n('uv', 'UnwrapMesh', mesh=low, segmenter='pec', resolution=tex, padding=1, weld_distance=.0002)
    n('bake', 'BakeTextureFromVoxel', mesh=uv, voxel_colors=col, reference_mesh=['mesh', 0], texture_size=tex)
    nm = n('nm', 'BakeNormalMapFromMesh', low_poly=uv, high_poly=hi, resolution=tex, cage_distance=.05, ignore_backfaces=True)
    out = n('apply', 'ApplyTextureToMesh', mesh=uv, base_color=['bake', 0], metallic=['bake', 1], roughness=['bake', 2], normal_map=nm)
    n('save', 'SaveGLB', mesh=out, filename_prefix='3d/szkico')
    return g


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('image'); p.add_argument('out')
    p.add_argument('--res', type=int, default=1024, choices=(512, 1024, 1536)); p.add_argument('--faces', type=int, default=200000)
    p.add_argument('--tex', type=int, default=2048); p.add_argument('--seed', type=int, default=42); p.add_argument('--cut', action='store_true')
    a = p.parse_args()
    t = time.time()
    r = json.loads(call('/prompt', json.dumps({'prompt': graph(upload(a.image), a.res, a.faces, a.tex, a.seed, a.cut)}).encode()))
    while not (h := json.loads(call('/history/' + r['prompt_id'])).get(r['prompt_id'])):
        time.sleep(2)
    if h['status']['status_str'] != 'success':
        sys.exit('ошибка ComfyUI: ' + json.dumps([m for m in h['status']['messages'] if 'error' in m[0]], ensure_ascii=False)[:3000])
    f = next(v[0] for v in h['outputs']['save'].values() if v and isinstance(v[0], dict) and 'filename' in v[0])
    data = call('/view?' + urllib.parse.urlencode({'filename': f['filename'], 'subfolder': f['subfolder'], 'type': f['type']}))
    if data[:4] != b'glTF':
        sys.exit('ComfyUI вернул не GLB')
    open(a.out, 'wb').write(data)
    print(f'{a.out}: {len(data) / 1e6:.1f} МБ, {time.time() - t:.0f} с')


main()
