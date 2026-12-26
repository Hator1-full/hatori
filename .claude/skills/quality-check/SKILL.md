---
name: quality-check
description: Проверка Szkico перед показом: сайт, тексты, графика, видео.
---

# /quality-check

Пройти `studio/qa/checklist.md`. Минимум:
- сайт: `cd sites/szkico && python3 build.py`, `python3 design/tools/cache_bust.py sites/`, `node studio/tools/site_check.js sites/szkico` → «OK: brak problemów»;
- тексты: `python3 studio/tools/copy_lint.py <файлы>`;
- графика/видео: посмотреть глазами, нет рамки-уголков, нет точки REC, нет моноширинного шрифта;
- JSON валиден, секретов в Git нет (`git grep -n -i "key\|token"` по изменённым файлам).

Общие правила (из CLAUDE.md): Szkico продаёт сайты, видео и 3D. Публичный текст — польский, внутренний — русский. Шрифт сайта и документов — Jost; в контенте Instagram шрифт и вид — по творческому направлению (`studio/strategy/strategia-ig-2027-01.md`), без моноширинных. Без рамки-уголков и точки REC в графике и видео. Бесплатный оффер — «Bezpłatna konsultacja» или «Crash test strony» (szkico.pl/test/), не «audyt». Портфолио — «projekt koncepcyjny». Цифры только реальные. Ничего не публиковать, не запускать рекламу, не тратить деньги, не рассылать массово без прямого разрешения владельца. В конце — проверка `/quality-check`.
