---
name: create-ad
description: Подготовить рекламную кампанию или креатив Meta Ads для Szkico (без запуска).
---

# /create-ad

1. Добавить кампанию/креатив в `studio/ads/campaigns.json` (primary, title ≤ 40, desc ≤ 30, cta, layout photo|shot|prices|list).
2. `python3 studio/tools/build_ads.py` → `studio/ads/out/`, `plan.md`, `tracking.csv` с UTM.
3. Ничего не запускать и не менять бюджеты: это делает владелец вручную после одобрения (`studio/ads/README.md`).

Общие правила (из CLAUDE.md): Szkico продаёт сайты, видео и 3D. Публичный текст — польский, внутренний — русский. Шрифт сайта и документов — Jost; в контенте Instagram шрифт и вид — по творческому направлению (`studio/strategy/strategia-ig-2027-01.md`), без моноширинных. Без рамки-уголков и точки REC в графике и видео. Бесплатный оффер — «Bezpłatna konsultacja» или «Crash test strony» (szkico.pl/test/), не «audyt». Портфолио — «projekt koncepcyjny». Цифры только реальные. Ничего не публиковать, не запускать рекламу, не тратить деньги, не рассылать массово без прямого разрешения владельца. В конце — проверка `/quality-check`.
