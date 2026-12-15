---
name: create-post
description: Сделать одиночный пост Instagram Szkico (photo, prices или list).
---

# /create-post

1. Пункт format=post, layout photo|prices|list в `plan-30.json`; фото только из `studio/brand/photos/` (лицензия в CREDITS.md).
2. Цены — только из `sites/szkico/data/config.js`.
3. Рендер `build_content.py --only <id>`, просмотр.

Общие правила (из CLAUDE.md): Szkico продаёт только создание сайтов. Публичный текст — польский, внутренний — русский. Шрифт только Jost (без моноширинных). Без рамки-уголков и точки REC в графике и видео. Бесплатный оффер — «Bezpłatna konsultacja», не «audyt». Портфолио — «projekt koncepcyjny». Цифры только реальные. Ничего не публиковать, не запускать рекламу, не тратить деньги, не рассылать массово без прямого разрешения владельца. В конце — проверка `/quality-check`.
