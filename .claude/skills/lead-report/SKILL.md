---
name: lead-report
description: Отчёт по лидам Szkico: воронка, источники, просроченные шаги, RODO.
---

# /lead-report

1. `python3 studio/crm/crm.py score` (оценка A/B/C), затем `python3 studio/crm/crm.py report`.
2. Связать источники с рекламой: UTM в колонке `zrodlo` ↔ `studio/ads/tracking.csv`.
3. Лиды, закрытые больше 12 месяцев назад, — удалить (скрипт их перечисляет).

Общие правила (из CLAUDE.md): Szkico продаёт сайты, видео и 3D. Публичный текст — польский, внутренний — русский. Шрифт сайта и документов — Jost; в контенте Instagram шрифт и вид — по творческому направлению (`studio/strategy/strategia-ig-2027-01.md`), без моноширинных. Без рамки-уголков и точки REC в графике и видео. Бесплатный оффер — «Bezpłatna konsultacja» или «Crash test strony» (szkico.pl/test/), не «audyt». Портфолио — «projekt koncepcyjny». Цифры только реальные. Ничего не публиковать, не запускать рекламу, не тратить деньги, не рассылать массово без прямого разрешения владельца. В конце — проверка `/quality-check`.
