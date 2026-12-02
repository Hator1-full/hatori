# Скиллы для создания сайта

Скиллы Claude Code, взятые из официального репозитория [anthropics/skills](https://github.com/anthropics/skills) (коммит `6e83444`, лицензия Apache 2.0 — см. LICENSE.txt в каждой папке).
Claude Code подхватывает их автоматически из `.claude/skills/`.

| Скилл | Для чего |
|---|---|
| `frontend-design` | Визуальный дизайн: типографика, палитра, композиция, без шаблонного вида |
| `theme-factory` | 10 готовых тем (цвета + шрифты) и генерация новых тем для лендингов и страниц |
| `web-artifacts-builder` | Каркас React + TypeScript + Vite + Tailwind + shadcn/ui и сборка в один HTML |
| `webapp-testing` | Проверка сайта через Playwright: скриншоты, логи консоли, клики по интерфейсу |

Вызов вручную: `/frontend-design`, `/theme-factory`, `/web-artifacts-builder`, `/webapp-testing`.
