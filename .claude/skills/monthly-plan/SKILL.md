---
name: monthly-plan
description: Составить контент-план Instagram Szkico на месяц (посты, карусели, Reels, Stories) в plan-30.json.
---

# /monthly-plan

1. Взять за образец `studio/content/plan-30.json` (12 полей на пункт: date, format, goal, audience, idea, hook, message, cta, visual, production, caption, status).
2. Ритм: 2 Reels + 2 карусели + 1 пост в неделю, Stories 3 раза в неделю. Темы из `studio/strategy/funnels.md` и ниш (недвижимость, стройка/производство, авто).
3. Подписи пропустить через `python3 studio/tools/nbsp.py` и `python3 studio/tools/copy_lint.py`.
4. Графика: `python3 studio/tools/build_content.py` → `studio/content/out/` + `plan-30.md`.
5. Статус новых пунктов — DRAFT или NEEDS_REVIEW.

Общие правила (из CLAUDE.md): Szkico продаёт только создание сайтов. Публичный текст — польский, внутренний — русский. Шрифт только Jost (без моноширинных). Без рамки-уголков и точки REC в графике и видео. Бесплатный оффер — «Bezpłatna konsultacja», не «audyt». Портфолио — «projekt koncepcyjny». Цифры только реальные. Ничего не публиковать, не запускать рекламу, не тратить деньги, не рассылать массово без прямого разрешения владельца. В конце — проверка `/quality-check`.
