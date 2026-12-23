---
name: nerfstudio
description: Видео или 40–200 фото реального места → 3D-сцена (Nerfstudio, метод splatfacto / Gaussian Splatting) с пролётом камеры. Use when the user has footage of a real place or object (салон, машина, дом, витрина) and wants a 3D fly-through, "3D-сцена из фото", "NeRF", "gaussian splatting", "nerfstudio". Одна картинка → скилл trellis.
---

# nerfstudio — съёмка места → 3D-сцена

github.com/nerfstudio-project/nerfstudio, Apache-2.0. Нужна видеокарта NVIDIA: работать на ПК владельца, не в облаке.

**Использовать `splatfacto`.** Метод nerfacto требует tiny-cuda-nn с некоммерческой лицензией NVIDIA: его не ставить.

## Установка (один раз, Windows, RTX 50-й серии)
Последняя версия 1.1.5 вышла в ноябре 2024, до RTX 50. Команды из её документации (CUDA 11.8) на этой карте не работают, нужна CUDA 12.8. Готовой проверенной инструкции под RTX 50 нет, идти по шагам и проверять каждый:
1. Miniconda «только для меня», например в `C:\AI\miniconda3`: без прав администратора. Во всех `conda create` добавлять `--override-channels -c conda-forge`.
2. `conda create -n nerfstudio python=3.10`, затем `pip install torch==2.7.1 torchvision==0.22.1 --index-url https://download.pytorch.org/whl/cu128`. Проверить: `python -c "import torch; print(torch.cuda.get_device_name(0), torch.ones(1).cuda())"`.
3. `pip install --only-binary fpsample,open3d,av,pymeshlab,rawpy "setuptools<81" "numpy<2" torch==2.7.1+cu128 nerfstudio==1.1.5 --extra-index-url https://download.pytorch.org/whl/cu128`. Без `--only-binary` свежий fpsample требует компилятор и установка падает.
4. CUDA 12.8 без администратора, в своё окружение: `conda create -n cuda128 --override-channels -c nvidia -c conda-forge cuda-nvcc=12.8 cuda-cudart-dev=12.8`. `CUDA_HOME` = `...\envs\cuda128\Library`; `cudart.lib` лежит в `Library\lib`, а не в `lib\x64`, поэтому добавить эту папку в `LIB`.
5. COLMAP тоже отдельно: `conda create -n colmap --override-channels -c conda-forge "colmap=3.11.1=gpu*"`, добавить `...\envs\colmap\Library\bin` в `PATH`. Версию держать: nerfstudio 1.1.5 вызывает старые ключи `--SiftExtraction.use_gpu`, с COLMAP 4.x не проверено. ffmpeg: любой в `PATH`.
6. **Единственный шаг с правами администратора:** Visual Studio 2022 Build Tools с «Desktop development with C++». Предупредить владельца.
7. В окне с `vcvars64.bat`: `set TORCH_CUDA_ARCH_LIST=12.0`, `set DISTUTILS_USE_SDK=1`, `pip install ninja wheel`, `pip install --no-build-isolation --no-deps --force-reinstall --no-binary gsplat gsplat==1.4.0` (версия закреплена в nerfstudio). Проверить, что torch остался `2.7.1+cu128`.
8. Проверка: `ns-train splatfacto --help`, потом короткий прогон на своём видео.

Состояние на 23.12.2026 (RTX 5060 Ti): шаги 1–5 проверены, `ns-process-data` работает. Шаги 6–7 ещё не выполнялись, для них на ПК лежит `C:\AI\nerfstudio_finish.bat`. До них обучение splatfacto не работает.

Не собралось за разумное время: Ubuntu в WSL2 и те же шаги (авторы сами советуют Linux).

## Использование
```
ns-process-data video --data video.mp4 --output-dir data/scena
ns-train splatfacto --data data/scena
ns-render camera-path ...            # путь камеры задать в окне просмотра (адрес печатает ns-train)
ns-export gaussian-splat --load-config <config.yml> --output-dir out
```
- `Colmap matched 2 images` при хорошей съёмке: COLMAP сделал несколько реконструкций, а nerfstudio берёт `sparse/0`. Посмотреть остальные: `colmap model_analyzer --path data/scena/colmap/sparse/1`, затем повторить `ns-process-data images --data data/scena/images --output-dir data/scena2 --skip-colmap --colmap-model-path <полный путь>/data/scena/colmap/sparse/1` (именно папка `images` из первого прогона и новая папка вывода).
- Съёмка: медленно обойти место по кругу на 2–3 высотах, 1–2 минуты, без резких поворотов, одинаковый свет, выключить HDR и автоэкспозицию. Зеркала, стекло и движущиеся люди ломают сцену.
- Людей и чужие номера в кадр не брать. Место клиента снимать и публиковать только с его согласия.
- Готовый пролёт рендерить в nerfstudio и вставлять в ролик как видео. В Blender без дополнения сплаты не видны.
