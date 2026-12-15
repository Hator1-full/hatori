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
| `web-design-guidelines` | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) (`5a37a63`, MIT) | Аудит готовой вёрстки по Web Interface Guidelines: доступность, фокус, формы, анимации, адаптив — с отчётом `файл:строка` |

## Визитки, полиграфия, фирменный стиль

| Скилл | Источник | Для чего |
|---|---|---|
| `business-card` | собственный | Визитки, бейджи, открытки, флаеры: форматы (90×50, 85×55 и др.), вылеты, безопасная зона, печатный PDF с метками реза и PNG-превью 300 dpi (`scripts/render.mjs`), проверка мелкого текста и шрифтов |
| `canvas-design` | [anthropics/skills](https://github.com/anthropics/skills) (Apache 2.0) | Постеры, обложки, арт в PNG/PDF; в комплекте ~50 TTF-шрифтов (OFL) |
| `banner-design` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (`5b829a2`, MIT) | Баннеры для соцсетей, рекламы, hero-блоков и печати: размеры площадок, безопасные зоны, арт-направления |
| `ponytail` (+ `-review`, `-audit`, `-debt`, `-gain`, `-help`, `-task-to-pr`) | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) (v5.4.0, MIT) | «Ленивый сеньор»: минимальное изменение, которое полностью решает задачу, без лишних абстракций и зависимостей; ревью и аудит кода с объяснением по-простому. Только навыки, без хуков. `/ponytail-task-to-pr` в облачной сессии не работает (нужны gh GraphQL / gh pr) |
| `brand` | там же (MIT) | Фирменный стиль: голос бренда, логотип, палитра, типографика, гайдлайн `docs/brand-guidelines.md`, синхронизация с токенами |

Шрифты, иконки и CSS лежат в [`design/`](../../design/README.md).

Вызов вручную: `/frontend-design`, `/theme-factory`, `/web-artifacts-builder`, `/webapp-testing`, `/ui-ux-pro-max`, `/design-system`, `/web-design-guidelines`, `/business-card`, `/canvas-design`, `/banner-design`, `/brand`, `/ponytail`, `/ponytail-review`, `/ponytail-audit`.

**Как они работают вместе:** `ui-ux-pro-max` + `frontend-design` задают направление и дизайн-систему → `design-system` превращает её в токены → вёрстка → `web-design-guidelines` проверяет UX и доступность → `webapp-testing` смотрит результат в браузере.

## Студия Szkico (свои скиллы, 15.12.2026)

| Скилл | Для чего |
|---|---|
| `brand-foundation` | основа бренда: позиционирование, токены, логотипы |
| `monthly-plan` · `weekly-content` | контент-план месяца и подготовка недели |
| `create-reel` · `create-carousel` · `create-post` | Reels со звуком, карусели, посты |
| `create-ad` | кампании и креативы Meta Ads (без запуска) |
| `website-audit` · `instagram-audit` | разбор сайта/профиля клиента для бесплатной консультации |
| `lead-research` · `lead-report` | поиск лидов по публичным данным и отчёт CRM |
| `quality-check` · `export-week` | проверка перед показом и пакет недели к публикации |

Агенты: `.claude/agents/copy-pl.md` (польские тексты), `.claude/agents/qa.md` (проверка).
