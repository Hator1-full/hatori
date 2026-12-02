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

Вызов вручную: `/frontend-design`, `/theme-factory`, `/web-artifacts-builder`, `/webapp-testing`, `/ui-ux-pro-max`, `/design-system`, `/web-design-guidelines`.

**Как они работают вместе:** `ui-ux-pro-max` + `frontend-design` задают направление и дизайн-систему → `design-system` превращает её в токены → вёрстка → `web-design-guidelines` проверяет UX и доступность → `webapp-testing` смотрит результат в браузере.
