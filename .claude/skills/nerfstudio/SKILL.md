---
name: nerfstudio
description: Видео или 40–200 фото реального места → 3D-сцена (Nerfstudio, метод splatfacto / Gaussian Splatting) с пролётом камеры. Use when the user has footage of a real place or object (салон, машина, дом, витрина) and wants a 3D fly-through, "3D-сцена из фото", "NeRF", "gaussian splatting", "nerfstudio". Одна картинка → скилл trellis.
---

# nerfstudio — съёмка места → 3D-сцена

github.com/nerfstudio-project/nerfstudio, Apache-2.0. Нужна видеокарта NVIDIA: работать на ПК владельца, не в облаке.

**Использовать `splatfacto`.** Метод nerfacto требует tiny-cuda-nn с некоммерческой лицензией NVIDIA: его не ставить.

## Установка (один раз, Windows, RTX 50-й серии)
Последняя версия 1.1.5 вышла в ноябре 2024, до RTX 50. Команды из её документации (CUDA 11.8) на этой карте не работают, нужна CUDA 12.8. Готовой проверенной инструкции под RTX 50 нет, идти по шагам и проверять каждый:
1. Miniconda; Visual Studio 2022 Build Tools с «Desktop development with C++»; CUDA Toolkit 12.8. Установщики просят права администратора: предупредить владельца.
2. `conda create -n nerfstudio python=3.10`, затем `pip install torch==2.7.1 torchvision==0.22.1 --index-url https://download.pytorch.org/whl/cu128`. Проверить: `python -c "import torch; print(torch.cuda.get_device_name(0), torch.ones(1).cuda())"`.
3. В окне с активированным `vcvars64.bat`: `set TORCH_CUDA_ARCH_LIST=12.0`, `pip install ninja setuptools wheel`, `pip install --no-build-isolation --no-binary gsplat gsplat==1.4.0` (версия закреплена в nerfstudio), затем `pip install nerfstudio==1.1.5`. После этого повторить проверку torch: pip не должен был её подменить.
4. COLMAP и ffmpeg: `conda install -c conda-forge colmap ffmpeg`.
5. Проверка: `ns-train splatfacto --help`, потом короткий прогон на своём видео.

Не собралось за разумное время: Ubuntu в WSL2 и те же шаги (авторы сами советуют Linux).

## Использование
```
ns-process-data video --data video.mp4 --output-dir data/scena
ns-train splatfacto --data data/scena
ns-render camera-path ...            # путь камеры задать в окне просмотра (адрес печатает ns-train)
ns-export gaussian-splat --load-config <config.yml> --output-dir out
```
- Съёмка: медленно обойти место по кругу на 2–3 высотах, 1–2 минуты, без резких поворотов, одинаковый свет, выключить HDR и автоэкспозицию. Зеркала, стекло и движущиеся люди ломают сцену.
- Людей и чужие номера в кадр не брать. Место клиента снимать и публиковать только с его согласия.
- Готовый пролёт рендерить в nerfstudio и вставлять в ролик как видео. В Blender без дополнения сплаты не видны.
