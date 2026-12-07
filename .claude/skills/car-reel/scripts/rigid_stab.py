"""Rigid stabilization (translation + rotation + one static zoom, NO local warping) of each planned shot with
ffmpeg vidstab - the equivalent of Warp's "Position, Scale, Rotation" that Premiere ignores when set from a script.

python -I -X utf8 rigid_stab.py <beat_plan.json> <source_dir_with_mov> <out_dir> [smoothing_frames=12]
Writes <out_dir>/stab_<NN>_<clip>.mov, exact shot length (all-intra H.264 crf 12), plus a frame-alignment check
against the source (first frame must match better than its neighbours).
"""
import sys, os, json, glob, subprocess
import numpy as np, cv2

FPS = 24000 / 1001; HANDLE = 16
plan = json.load(open(sys.argv[1], encoding='utf-8'))
src_dir, out_dir = sys.argv[2], sys.argv[3]
SM = int(sys.argv[4]) if len(sys.argv) > 4 else 12
os.makedirs(out_dir, exist_ok=True); os.chdir(out_dir)


def grab(path, n, exact_frame=None):
    vf = (f"select='eq(n\\,{exact_frame})'," if exact_frame is not None else '') + 'scale=270:480,format=gray'
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-vf', vf, '-frames:v', '1', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'])
    return np.frombuffer(raw, np.uint8).reshape(480, 270).astype(np.float32)


for i, p in enumerate(plan):
    src = sorted(glob.glob(f"{src_dir}/6N8A{p['clip']}_*.mov"))[0]
    n = p['f_out'] - p['f_in']; f0 = max(0, p['f_in'] - HANDLE); pre = p['f_in'] - f0; tot = n + pre + HANDLE
    name = f"stab_{i + 1:02d}_{p['clip']}"
    sel = f"select='between(n\\,{f0}\\,{f0 + tot - 1})',setpts=N/FRAME_RATE/TB"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map', '0:v:0', '-vf', f'{sel},vidstabdetect=shakiness=6:accuracy=15:stepsize=4:result={name}.trf',
                    '-f', 'null', '-'], check=True)
    vf = (f'{sel},vidstabtransform=input={name}.trf:smoothing={SM}:optzoom=1:interpol=bicubic:crop=keep,'
          f'trim=start_frame={pre}:end_frame={pre + n},setpts=PTS-STARTPTS')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map', '0:v:0', '-vf', vf, '-c:v', 'libx264', '-preset', 'slow', '-crf', '12',
                    '-g', '1', '-pix_fmt', 'yuv420p', '-r', '24000/1001', '-an', f'{name}.mov'], check=True)
    cnt = subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames',
                                   '-of', 'csv=p=0', f'{name}.mov']).decode().strip()
    # alignment: output frame 0 should correlate best with source frame f_in
    o0 = grab(f'{name}.mov', 1, 0)
    sc = {d: float(np.corrcoef(o0.ravel(), grab(src, 1, p['f_in'] + d).ravel())[0, 1]) for d in (-1, 0, 1)}
    print(f"{name}: frames {cnt}/{n}  align corr -1:{sc[-1]:.4f} 0:{sc[0]:.4f} +1:{sc[1]:.4f}  {'OK' if sc[0] >= max(sc.values()) else 'MISALIGNED'}")
