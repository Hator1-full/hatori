---
name: mg-styles
description: Library of 15 proven motion-design styles (prompt, signature features, full source) plus a jury rubric for two review rounds. Use for ANY video, reel, short, motion graphics, animated ad, logo ident, 3D/Blender render, showreel or animated explainer — pick a style, adapt its Creative seed, check every signature feature, then review with rubric.md. Triggers: "видео", "рилс", "ролик", "моушн", "анимация", "reel", "motion", "MG", "Blender", "3D render", "ident", "explainer".
---

# mg-styles — 15 стилей моушн-дизайна (Vincentwei1021/mg-styles-15, MIT, коммит d3b1e16)

Владелец (16.12.2026): «используй это абсолютно везде». Любой ролик/рилс/моушн/3D-рендер начинается отсюда.

## Где лежит
- Полная библиотека (на этом ПК): `C:/Users/Admin/.claude/references/mg-styles-15/`
  - `prompts/<стиль>.md` — полный промпт стиля (роль, Output, техмаршрут, Creative seed, **Signature features**, How to work, Rules, Craft checklist, самооценка);
  - `rubric.md` — промпт жюри (оценка 1–10 по 7 осям + список правок) и промпт доработки;
  - `template.md` — как написать промпт для нового стиля;
  - `demos/<стиль>/` — исходники фильмов (`index.html` с `window.renderAt(t)`, `cues.json`, `audio.py`), `demos/04-3d-render/blender/` — Blender-пайплайн;
  - `harness/render.mjs` — покадровый рендер страницы в headless Chrome + ffmpeg; `lib/audio/` — синтез музыки/SFX (103 CC0-сэмпла).
- Посмотреть фильмы со звуком: https://vincentwei1021.github.io/mg-styles-15/
- Нет локальной копии (облако) → копия промптов в `.claude/skills/mg-styles/` проекта или `git clone https://github.com/Vincentwei1021/mg-styles-15`.

## Какой стиль под какую задачу
| Стиль (файл) | Когда брать |
|---|---|
| 04-3d-render | 3D/Blender, продукт, «телефон на столе», ident: PBR, мягкий свет, ГРИП, длинный хвост ease (80 % пути за 20 % времени), motion blur, 24 fps |
| 08-morph | одна форма перетекает в следующую сцену (сквозной объект, без склеек) |
| 01-flat-vector | объяснялка с плоской графикой, одна точка ведёт историю |
| 02-line-art | одна линия рисует всё (эскиз → предмет) |
| 03-isometric | изометрический мир, «город/процесс растёт» |
| 05-cel-boil | ручная покадровая анимация, «живая» дрожащая линия |
| 06-collage | вырезки, бумага, газетный коллаж |
| 07-liquid | жидкость, капля, перетекание |
| 09-bauhaus | геометрия, сетка, монтаж в бит |
| 10-synthwave | 80-е, VHS, неон |
| 12-aurora-glass | аврора и стекло (на сайтах Szkico glassmorphism запрещён — только если владелец просит) |
| 18-hanazi | вертикаль 9:16, «варьете»-титры поверх видео |
| 19-paperclip | стикеры-объяснялка «сколько всего внутри…» |
| 20-pixel | пиксель-арт, игра |
| 22-hud | HUD/FUI, тех-интерфейс, «прицел» |

## Как работать (каждый ролик)
1. Выбрать 1 стиль (или явно смешать 2) и прочитать его `prompts/<стиль>.md` целиком.
2. Переписать только `Creative seed` под задачу (тема, текст, цвета бренда, 1080×1920 для Reels, длина). **Signature features не трогать** — по ним стиль узнаётся.
3. Делать по разделу «How to work» промпта: тритмент с хуком ≤ 0,5 с и героическим моментом на 60–75 %, cue sheet (одна таблица таймингов для картинки и звука) → **ключевые кадры 6–10 шт. до анимации** (смотреть глазами) → движение в низком разрешении → звук на те же cue → финальный рендер и проверки (длительность, fps, громкость −14 LUFS, TP ≤ −1 dBTP, нет пустых/чёрных кадров, обрезанных элементов, бандинга, «тофу»-шрифтов).
4. Детерминизм: кадр — чистая функция времени t (seed-рандом, физика заранее). Маршрут — страница с `renderAt(t)` + `harness/render.mjs`, HyperFrames, или Blender-скрипт → PNG → ffmpeg.
5. Самооценка по 7 осям (style fidelity, concept wow, motion craft, design & typography, finish & texture, sound & sync, technical); цель 9, сначала чинить самую низкую.
6. **Два раунда жюри** по `rubric.md`: независимый ревью (субагент/вторая сессия, контактный лист каждые 0,5 с + кадры в полном разрешении) → правки → снова ревью. В отчёте — оценки и что исправлено.

## Приоритеты
Правила проекта и владельца важнее правил стиля (в hatori/Szkico: Jost, польский текст, без тряски, без уголков/REC, только CC0-звук, своя музыка в каждом рилсе, earshot перед отправкой). Ассеты только CC0/OFL/коммерчески свободные, источники в CREDITS.md. Чужие бренды не использовать.
