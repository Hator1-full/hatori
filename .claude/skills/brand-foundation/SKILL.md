---
name: brand-foundation
description: Проверить или обновить основу бренда Szkico: позиционирование, голос, айдентика, логотипы.
---

# /brand-foundation

1. Прочитать `studio/brand/directions.md`, `studio/brand/tokens.json`, `studio/strategy/copy-guide.md`.
2. Изменения цвета — в `tokens.json`/`tokens.css`, затем `python3 studio/tools/contrast.py` (все пары ≥ 4.5).
3. Логотипы — `python3 studio/tools/make_logo.py` (SVG в `studio/brand/logo/`).
4. Доски направлений — `node studio/tools/render.js --batch studio/brand/boards/jobs.json`.
5. Публичную идентичность (имя, логотип, слоган) не менять без разрешения владельца.

Общие правила (из CLAUDE.md): Szkico продаёт сайты, видео и 3D. Публичный текст — польский, внутренний — русский. Шрифт сайта и документов — Jost; в контенте Instagram шрифт и вид — по творческому направлению (`studio/strategy/strategia-ig-2027-01.md`), без моноширинных. Без рамки-уголков и точки REC в графике и видео. Бесплатный оффер — «Bezpłatna konsultacja» или «Crash test strony» (szkico.pl/test/), не «audyt». Портфолио — «projekt koncepcyjny». Цифры только реальные. Ничего не публиковать, не запускать рекламу, не тратить деньги, не рассылать массово без прямого разрешения владельца. В конце — проверка `/quality-check`.
