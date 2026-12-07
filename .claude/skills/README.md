# Скиллы для создания сайта

Скиллы Claude Code, взятые из официального репозитория [anthropics/skills](https://github.com/anthropics/skills) (коммит `6e83444`, лицензия Apache 2.0 — см. LICENSE.txt в каждой папке).
Claude Code подхватывает их автоматически из `.claude/skills/`.

| Скилл | Для чего |
|---|---|
| `frontend-design` | Визуальный дизайн: типографика, палитра, композиция, без шаблонного вида |
| `theme-factory` | 10 готовых тем (цвета + шрифты) и генерация новых тем для лендингов и страниц |
| `web-artifacts-builder` | Каркас React + TypeScript + Vite + Tailwind + shadcn/ui и сборка в один HTML |
| `webapp-testing` | Проверка сайта через Playwright: скриншоты, логи консоли, клики по интерфейсу |

## UX/UI-дизайн

| Скилл | Источник | Для чего |
|---|---|---|
| `ui-ux-pro-max` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (`5b829a2`, MIT) | База дизайн-знаний с поиском: стили, палитры под тип продукта, пары шрифтов, 141 UX-правило, анимации, иконки; генерирует дизайн-систему под проект (`scripts/search.py --design-system`) |
| `design-system` | там же (`5b829a2`, MIT) | Дизайн-токены в три слоя (primitive → semantic → component), CSS-переменные, шкалы отступов и типографики, спецификации компонентов и состояний |
| `design-taste-frontend` | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) (`952435f`, MIT, v2.5.1) | «Anti-slop» дизайн сайтов: правила текстов (`scripts/copy-lint.mjs`), раскладка, фото, иконки, проверка в браузере (`scripts/gate.mjs`). Правила из CLAUDE.md важнее его правил |
| `web-design-guidelines` | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) (`5a37a63`, MIT) | Аудит готовой вёрстки по Web Interface Guidelines: доступность, фокус, формы, анимации, адаптив — с отчётом `файл:строка` |

## Визитки, полиграфия, фирменный стиль

| Скилл | Источник | Для чего |
|---|---|---|
| `business-card` | собственный | Визитки, бейджи, открытки, флаеры: форматы (90×50, 85×55 и др.), вылеты, безопасная зона, печатный PDF с метками реза и PNG-превью 300 dpi (`scripts/render.mjs`), проверка мелкого текста и шрифтов |
| `canvas-design` | [anthropics/skills](https://github.com/anthropics/skills) (Apache 2.0) | Постеры, обложки, арт в PNG/PDF; в комплекте ~50 TTF-шрифтов (OFL) |
| `banner-design` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (`5b829a2`, MIT) | Баннеры для соцсетей, рекламы, hero-блоков и печати: размеры площадок, безопасные зоны, арт-направления |
| `brand` | там же (MIT) | Фирменный стиль: голос бренда, логотип, палитра, типографика, гайдлайн `docs/brand-guidelines.md`, синхронизация с токенами |

## Скиллы с ПК (перенесены 07.12.2026)

Скопированы из `~/.claude/skills` на ПК. Скиллы, которые уже были в репозитории (`canvas-design`, `design-taste-frontend`, `theme-factory`, `ui-ux-pro-max`, `web-design-guidelines`, `webapp-testing`), оставлены в версии репозитория: она такая же или новее.

| Скилл | Для чего |
|---|---|
| `anydesign` | Разбор дизайна со скриншота, сайта или Figma в design.md (токены, компоненты, раскладка) или копия одного элемента |
| `image-to-code` | Вёрстка сайта по сгенерированным макетам-картинкам |
| `playwright-cli` | Управление браузером и тесты Playwright |
| `brand-guidelines` | Фирменные цвета и шрифты Anthropic |
| `slack-gif-creator` | Анимированные GIF для Slack |
| `image-enhancer` | Улучшение качества скриншотов и картинок |
| `car-reel` | Вертикальный ролик про авто 15–20 с: грейд в DaVinci (личный PowerGrade, в репозитории его нет: см. `car-reel/assets/README.md`), монтаж в Premiere, стабилизация, музыка |
| `talking-head-edit-style` | Монтаж говорящих роликов: нарезка по Whisper, субтитры, графика, саунд-дизайн |
| `claude-youtube` | YouTube: аудит канала, SEO, сценарии, хуки, превью, стратегия, Shorts |
| `video-downloader` | Скачивание видео с YouTube |
| `twitter-algorithm-optimizer` | Оптимизация твитов под алгоритм X/Twitter |
| `competitive-ads-extractor` | Разбор рекламы конкурентов из библиотек объявлений |
| `lead-research-assistant` | Поиск потенциальных клиентов |
| `content-research-writer` | Тексты с ресёрчем и источниками |
| `domain-name-brainstormer` | Идеи доменов и проверка доступности |
| `meeting-insights-analyzer` | Анализ расшифровок встреч |
| `internal-comms` | Внутренние рассылки и отчёты |

## Видео из HTML: HyperFrames

[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) (`95a0f17`, Apache 2.0). Видео пишется как HTML-страница и рендерится в MP4 программой `npx hyperframes` (нужны Node, Chromium и ffmpeg).

| Скилл | Для чего |
|---|---|
| `hyperframes` | Точка входа: ролики, эксплейнеры, титры, субтитры, вертикальные клипы |
| `hyperframes-cli` | Команды: создать проект, превью, рендер |
| `hyperframes-registry` | ~450 готовых блоков: переходы, титры, кинетическая типографика, графики, 3D |
| `media-use` | Музыка, звуки, картинки, озвучка, субтитры, цветокоррекция |
| `slideshow` | Презентация со слайдами и режимом докладчика |
| `style-sampling` | Новый ролик в проверенном стиле (explainer и др.) |
| `reverse-any-video` | Повторить готовое видео как редактируемый проект |
| `remotion-to-hyperframes` | Перенос из Remotion, Lottie, After Effects и т.п. |
| `figma` | Макеты и бренд из Figma в видео |

## Распознавание речи: Whisper

[openai/whisper](https://github.com/openai/whisper) — программа, не скилл: ставится на компьютер (`pip install git+https://github.com/openai/whisper.git`, нужен ffmpeg), её используют `talking-head-edit-style` и `media-use` для расшифровки и субтитров.

Шрифты, иконки и CSS лежат в [`design/`](../../design/README.md).

Вызов вручную: `/frontend-design`, `/theme-factory`, `/web-artifacts-builder`, `/webapp-testing`, `/ui-ux-pro-max`, `/design-system`, `/web-design-guidelines`, `/design-taste-frontend`, `/business-card`, `/canvas-design`, `/banner-design`, `/brand`.

**Как они работают вместе:** `ui-ux-pro-max` + `frontend-design` задают направление и дизайн-систему → `design-system` превращает её в токены → вёрстка → `web-design-guidelines` проверяет UX и доступность → `webapp-testing` смотрит результат в браузере.
