# Szkico — студия создания сайтов

(до 15.12.2026 — рабочее название ORTO; старый адрес сайта `/orto/` перенаправляет на `/szkico/`)

Szkico продаёт **только создание сайтов**: новые сайты, редизайн, магазины, опека. Instagram, Reels и реклама — каналы продвижения студии. Статус работ: `PROJECT_STATUS.md`. Правила и правки владельца: корневой `CLAUDE.md`.

## Структура
| Папка | Что внутри |
|---|---|
| `brand/` | нейминг (`naming.md`), направления (`directions.md`), токены (`tokens.json/css`), логотипы SVG (`logo/`), фото с лицензиями (`photos/`), брендбук (`brandbook/szkico-brandbook.pdf`) |
| `strategy/` | рынок с источниками, сегменты, оффер и цены, воронки, гайд по текстам |
| `content/` | план Instagram (`plan-30.json` → `plan-30.md`, пополняется автопилотом), шаблон графики (`templates/ig.html`), готовые PNG (`out/`) |
| `video/` | Reels (`out/`), музыка и SFX CC0 (`music/`, `sfx/`, `CREDITS.md`) |
| `ads/` | Meta Ads: кампании (`campaigns.json`), креативы (`out/`), план, UTM-таблица, README с планом теста |
| `crm/` | CRM в CSV: `crm.py score|report`, шаблоны сообщений, пример таблицы (настоящая `leads.csv` не в Git) |
| `publish/` | очередь и инструкция автопубликации Instagram |
| `qa/` | чек-лист перед показом |
| `tools/` | генераторы и проверки (ниже) |

Сайт студии: `sites/szkico/` (генератор `build.py`, данные и цены `data/config.js`), адрес https://hator1-full.github.io/hatori/szkico/

## Команды
```bash
python3 studio/tools/make_logo.py                 # логотипы SVG
node studio/tools/make_og.js                      # og.jpg, apple-touch-icon, favicon сайта
node studio/tools/make_ig_profile.js              # аватар, хайлайты, bio.txt, макет профиля Instagram
python3 studio/tools/contrast.py                  # контраст пар цветов
cd sites/szkico && python3 build.py && cd ../..     # сборка сайта
python3 design/tools/cache_bust.py sites/         # после правок CSS/JS
node studio/tools/site_check.js sites/szkico [папка-скриншотов]   # автопроверка сайта
python3 studio/tools/build_content.py [--only w1] # графика Instagram + plan-30.md
node studio/tools/reel.js plan studio/content/plan-30.json [id]   # Reels по сценам из плана
python3 studio/tools/ig_queue.py                  # очередь автопубликации + медиа в sites/media/ig
python3 studio/tools/ig_publish.py --dry-run      # что опубликуется сегодня
python3 studio/tools/build_ads.py                 # креативы и план рекламы
python3 studio/crm/crm.py report                  # отчёт CRM
python3 studio/tools/copy_lint.py <файлы>         # проверка польских текстов
```
Зависимости: Python 3 + Pillow (fontTools/brotli только для логотипов), Node + Playwright (предустановлен), ffmpeg.

## Claude Code
- Скиллы студии в `.claude/skills/`: `/autopilot-week`, `/brand-foundation`, `/monthly-plan`, `/weekly-content`, `/create-reel`, `/create-carousel`, `/create-post`, `/create-ad`, `/website-audit`, `/instagram-audit`, `/lead-research`, `/lead-report`, `/quality-check`, `/export-week`.
- Агенты: `.claude/agents/copy-pl.md`, `.claude/agents/qa.md`.
- Хук `.claude/settings.json`: после Edit/Write файла в `studio/` проверяет JSON и прогоняет `copy_lint` для текстов контента/рекламы.

## Чего система не делает сама
Посты в Instagram публикуются автоматически (разрешение владельца, см. `publish/README.md`). Не запускает рекламу, не тратит деньги, не рассылает сообщения массово, не регистрирует домены и аккаунты: это владелец делает вручную.
