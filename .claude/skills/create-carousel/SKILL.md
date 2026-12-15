---
name: create-carousel
description: Сделать карусель Instagram Szkico (4:5) по шаблону.
---

# /create-carousel

1. Добавить пункт format=carousel в `studio/content/plan-30.json`: slides [{t:[строка1,строка2], b, kind: cover|cta, shot?, photo?}].
2. Обложка: фото или скриншот портфолио (`sites/portfolio/<сайт>-d.webp`), последний слайд — CTA «Link w bio».
3. `python3 studio/tools/build_content.py --only <id>` и просмотр всех слайдов.

Общие правила (из CLAUDE.md): Szkico продаёт только создание сайтов. Публичный текст — польский, внутренний — русский. Шрифт только Jost (без моноширинных). Без рамки-уголков и точки REC в графике и видео. Бесплатный оффер — «Bezpłatna konsultacja», не «audyt». Портфолио — «projekt koncepcyjny». Цифры только реальные. Ничего не публиковать, не запускать рекламу, не тратить деньги, не рассылать массово без прямого разрешения владельца. В конце — проверка `/quality-check`.
