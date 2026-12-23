---
name: trellis
description: Картинка → 3D-модель GLB с PBR-материалами для Blender (Microsoft TRELLIS.2 через ComfyUI на видеокарте ПК). Use when a Blender scene, 3D reel or render needs an object that has no free model, or the user says "сделай 3D из картинки", "image to 3D", "TRELLIS", "3D-модель по фото". Не для логотипов, текста и простых форм: их строить в Blender кодом.
---

# trellis — картинка → 3D-модель

TRELLIS.2 (github.com/microsoft/TRELLIS.2, MIT). Нужна видеокарта NVIDIA: работать на ПК владельца (RTX 5060 Ti), не в облаке.

**Ставить только через ComfyUI с его встроенными узлами.** Оригинальный репозиторий и обёртка ComfyUI-Trellis2 тянут nvdiffrast и nvdiffrec, их лицензия NVIDIA запрещает коммерческое использование. Встроенным узлам они не нужны, фон вырезает BiRefNet (MIT). Не добавлять RMBG-2.0 (некоммерческая).

## Установка (один раз, Windows)
1. `nvidia-smi`: записать объём памяти карты и версию драйвера. Свободно на диске нужно около 25 ГБ.
2. ComfyUI portable для NVIDIA с официальной страницы github.com/Comfy-Org/ComfyUI/releases, распаковать 7-Zip вне репозитория, например в `C:\AI\ComfyUI_windows_portable`. Уже есть ComfyUI: обновить, нужна версия с узлом `Trellis2Conditioning`.
3. Веса (около 9 ГБ) в `ComfyUI\models\`, с https://huggingface.co/Comfy-Org:
   - `TRELLIS.2`: `diffusion_models/trellis_2_int8_convrot.safetensors`, `vae/trellis_2_shape_vae_bf16.safetensors`, `vae/trellis_2_texture_vae_bf16.safetensors`, `clip_vision/dino_v3_vit_l.safetensors`
   - `BiRefNet`: `background_removal/birefnet.safetensors`

   Прямая ссылка: `https://huggingface.co/Comfy-Org/<репозиторий>/resolve/main/<путь>`, качать `curl.exe -L -C - -o`.
4. Запустить `run_nvidia_gpu.bat`, дождаться http://127.0.0.1:8188. Без окна браузера: `python_embeded\python.exe -s ComfyUI\main.py --windows-standalone-build --disable-auto-launch`. Не хватает памяти: добавить `--lowvram`.

Проверено 23.12.2026: ComfyUI 0.49.0, RTX 5060 Ti 16 ГБ, драйвер 621.47, права администратора не нужны. На ПК стоит в `C:\AI\ComfyUI_windows_portable`.
Время одной модели: `--res 512` 60–90 с, `--res 1024` 92–94 с. Пик видеопамяти при 1024: 13,6 ГБ вместе с рабочим столом (сам стол около 2,5 ГБ).

**Перед запуском проверить `tasklist | findstr blender`:** рендер и TRELLIS вместе могут не поместиться в 16 ГБ. После работы закрыть ComfyUI: без дела он держит несколько ГБ видеопамяти.

## Использование
```
python .claude/skills/trellis/img2glb.py foto.png model.glb                          # 1024, 200 тыс. граней
python .claude/skills/trellis/img2glb.py foto.png model.glb --res 1536 --tex 4096    # крупный план
python .claude/skills/trellis/img2glb.py foto.png model.glb --res 512 --faces 50000  # проба или фон
```
- Картинка: один предмет целиком, ракурс 3/4, ровный свет, без бликов и обрезанных краёв. Фон уберётся сам; если он уже прозрачный, добавить `--cut`.
- Не понравилось: сначала другая картинка или `--seed`, потом разрешение.
- Источник картинки: свой рендер, фото владельца или свободная лицензия. Чужой товар, персонажа или логотип не копировать.

## В Blender
`bpy.ops.import_scene.gltf(filepath=...)`. Модель нормализована до ~1 м: задать реальный размер, поставить на пол, посмотреть со всех сторон. Невидимую на фото сторону модель придумывает. На светлой ткани бывают мелкие чёрные точки, «ёлочка» в рельефе и щели на стыках (проба с креслом): для крупного плана чистить или заменять материал. Стекло и буквы заменять своими материалами и геометрией. Для главного героя крупным планом планка — `design/realizm-3d.md`; не дотягивает, ставить на второй план или брать готовую CC0-модель.
