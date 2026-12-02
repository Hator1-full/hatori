# Дизайн-ресурсы

Всё скачано локально и лежит в репозитории: сайт и печатные макеты не зависят от Google Fonts и CDN. Всё под свободными лицензиями, коммерческое использование разрешено (лицензия лежит в каждой папке).

```
design/
├── fonts/          40 семейств для сайта (woff2, латиница + кириллица)
│   ├── fonts.css   подключает все сразу (удобно для подбора; на проде — только нужные)
│   ├── fonts.json  список: семейство, папка, вариативный ли, есть ли кириллица
│   └── print/      статичные версии 12 популярных шрифтов — для визиток и PDF
├── icons/
│   ├── lucide/     ~2 500 иконок (с алиасами), линейные, 24×24 (ISC)
│   ├── tabler/     ~6 900 иконок: outline/ (5 500) и filled/ (1 400) (MIT)
│   └── brands/     ~3 500 логотипов брендов и соцсетей (Simple Icons, CC0)
├── css/
│   ├── modern-normalize.css   сброс стилей браузера (MIT)
│   └── open-props/            готовые CSS-переменные: цвета, отступы, тени, анимации (MIT)
└── tools/build_fonts.py       как собраны шрифты (из npm-пакетов Fontsource)
```

## Шрифты

Подключение одного шрифта (путь относительно HTML-файла):

```html
<link rel="stylesheet" href="design/fonts/manrope/manrope.css">
<style>body { font-family: 'Manrope Variable', system-ui, sans-serif; }</style>
```

Вариативные шрифты (`… Variable`) содержат все начертания в одном файле: `font-weight` от 100 до 900 (диапазон зависит от шрифта). Браузер скачивает только нужные алфавиты (`unicode-range`): русскому тексту не нужно грузить, например, вьетнамский.

**Проверенные пары** (заголовок + текст): Unbounded + Manrope · Playfair Display + Inter · Cormorant + Golos Text · Russo One + PT Sans · Dela Gothic One + Onest · Lora + Source Serif 4 (для длинного чтения) · Montserrat + Literata. Ещё пары подбирает скилл `ui-ux-pro-max` (`--domain typography`).

### Гротески (текст и интерфейс)

| Шрифт | `font-family` | Папка | Вариативный | Кириллица |
|---|---|---|---|---|
| Inter | `'Inter Variable'` | `fonts/inter/` | да | да |
| Manrope | `'Manrope Variable'` | `fonts/manrope/` | да | да |
| Onest | `'Onest Variable'` | `fonts/onest/` | да | да |
| Golos Text | `'Golos Text Variable'` | `fonts/golos-text/` | да | да |
| Montserrat | `'Montserrat Variable'` | `fonts/montserrat/` | да | да |
| Rubik | `'Rubik Variable'` | `fonts/rubik/` | да | да |
| Raleway | `'Raleway Variable'` | `fonts/raleway/` | да | да |
| Nunito | `'Nunito Variable'` | `fonts/nunito/` | да | да |
| Roboto | `'Roboto Variable'` | `fonts/roboto/` | да | да |
| Open Sans | `'Open Sans Variable'` | `fonts/open-sans/` | да | да |
| Jost | `'Jost Variable'` | `fonts/jost/` | да | да |
| PT Sans | `'PT Sans'` | `fonts/pt-sans/` | нет | да |
| IBM Plex Sans | `'IBM Plex Sans'` | `fonts/ibm-plex-sans/` | нет | да |
| Fira Sans | `'Fira Sans'` | `fonts/fira-sans/` | нет | да |
| Exo 2 | `'Exo 2 Variable'` | `fonts/exo-2/` | да | да |

### Антиква (серьёзно, элегантно, редакционно)

| Шрифт | `font-family` | Папка | Вариативный | Кириллица |
|---|---|---|---|---|
| Playfair Display | `'Playfair Display Variable'` | `fonts/playfair-display/` | да | да |
| Lora | `'Lora Variable'` | `fonts/lora/` | да | да |
| Cormorant | `'Cormorant Variable'` | `fonts/cormorant/` | да | да |
| EB Garamond | `'EB Garamond Variable'` | `fonts/eb-garamond/` | да | да |
| Alegreya | `'Alegreya Variable'` | `fonts/alegreya/` | да | да |
| Literata | `'Literata Variable'` | `fonts/literata/` | да | да |
| Source Serif 4 | `'Source Serif 4 Variable'` | `fonts/source-serif-4/` | да | да |
| Noto Serif | `'Noto Serif Variable'` | `fonts/noto-serif/` | да | да |
| PT Serif | `'PT Serif'` | `fonts/pt-serif/` | нет | да |
| IBM Plex Serif | `'IBM Plex Serif'` | `fonts/ibm-plex-serif/` | нет | да |

### Акцидентные (крупные заголовки, логотипы)

| Шрифт | `font-family` | Папка | Вариативный | Кириллица |
|---|---|---|---|---|
| Unbounded | `'Unbounded Variable'` | `fonts/unbounded/` | да | да |
| Russo One | `'Russo One'` | `fonts/russo-one/` | нет | да |
| Dela Gothic One | `'Dela Gothic One'` | `fonts/dela-gothic-one/` | нет | да |
| Oswald | `'Oswald Variable'` | `fonts/oswald/` | да | да |
| Tenor Sans | `'Tenor Sans'` | `fonts/tenor-sans/` | нет | да |
| Yeseva One | `'Yeseva One'` | `fonts/yeseva-one/` | нет | да |
| Comfortaa | `'Comfortaa Variable'` | `fonts/comfortaa/` | да | да |
| Bebas Neue | `'Bebas Neue'` | `fonts/bebas-neue/` | нет | **нет** |

### Рукописные

| Шрифт | `font-family` | Папка | Вариативный | Кириллица |
|---|---|---|---|---|
| Caveat | `'Caveat'` | `fonts/caveat/` | нет | да |
| Marck Script | `'Marck Script'` | `fonts/marck-script/` | нет | да |
| Great Vibes | `'Great Vibes'` | `fonts/great-vibes/` | нет | да |

### Моноширинные (код, цифры, техно-стиль)

| Шрифт | `font-family` | Папка | Вариативный | Кириллица |
|---|---|---|---|---|
| JetBrains Mono | `'JetBrains Mono Variable'` | `fonts/jetbrains-mono/` | да | да |
| Fira Code | `'Fira Code Variable'` | `fonts/fira-code/` | да | да |
| Roboto Mono | `'Roboto Mono Variable'` | `fonts/roboto-mono/` | да | да |
| IBM Plex Mono | `'IBM Plex Mono'` | `fonts/ibm-plex-mono/` | нет | да |

### Для печати

Вариативные шрифты Chrome встраивает в PDF как Type 3, а многие типографии такие файлы не принимают. Для визиток и полиграфии используйте статичные шрифты: семейства с «нет» в колонке «Вариативный» выше или версии из `fonts/print/`, в каждой из них есть 400, 500, 600, 700 и курсив 400:

Cormorant Garamond (`fonts/print/cormorant-garamond-static/`), Golos Text (`fonts/print/golos-text-static/`), Inter (`fonts/print/inter-static/`), Lora (`fonts/print/lora-static/`), Manrope (`fonts/print/manrope-static/`), Montserrat (`fonts/print/montserrat-static/`), Nunito (`fonts/print/nunito-static/`), Onest (`fonts/print/onest-static/`), Playfair Display (`fonts/print/playfair-display-static/`), Raleway (`fonts/print/raleway-static/`), Rubik (`fonts/print/rubik-static/`), Unbounded (`fonts/print/unbounded-static/`).

`font-family` у статичных версий без слова Variable: `'Manrope'`, `'Inter'` и т. д.

## Иконки

SVG вставляются прямо в HTML (inline) и красятся через `currentColor`:

```html
<!-- содержимое design/icons/lucide/svg/phone.svg -->
<svg class="icon" ...stroke="currentColor"...>...</svg>
<style>.icon { width: 1.25em; height: 1.25em; color: var(--accent); }</style>
```

- **Lucide**: `icons/lucide/svg/<имя>.svg`. Поиск по смыслу: `icons/lucide/tags.json` (например, `"phone": ["call", "contact", …]`). Каталог: lucide.dev/icons.
- **Tabler**: `icons/tabler/outline/<имя>.svg` и `icons/tabler/filled/<имя>.svg`. Каталог: tabler.io/icons.
- **Логотипы брендов** (Telegram, WhatsApp, VK, Instagram и т. д.): `icons/brands/svg/<slug>.svg`. Фирменные цвета лежат в `icons/brands/simple-icons.json` (поле `hex`). Сами логотипы — товарные знаки, используйте их только для ссылок на соответствующие сервисы (см. `DISCLAIMER.md`).

В одном проекте лучше держаться одного набора (Lucide или Tabler), чтобы иконки были одной толщины и стиля.

## CSS

- `css/modern-normalize.css` подключается первым и выравнивает поведение браузеров.
- `css/open-props/open-props.min.css` содержит набор переменных: `--size-3`, `--radius-2`, `--shadow-3`, `--ease-out-3`, `--gray-9` и др. Это удобная основа для дизайн-токенов (скилл `design-system`). Документация: open-props.style.

## Скиллы, которые этим пользуются

`frontend-design`, `ui-ux-pro-max`, `design-system`, `theme-factory` (сайт) · `business-card`, `canvas-design`, `banner-design`, `brand` (визитки, баннеры, фирменный стиль). Подробности в `.claude/skills/README.md`.
