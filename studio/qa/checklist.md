# Чек-лист Szkico перед показом владельцу

Статусы материалов: DRAFT → IN_PROGRESS → NEEDS_REVIEW → APPROVED → READY_TO_PUBLISH → PUBLISHED → ARCHIVED. Публикует только владелец.

## Сайт `sites/szkico`
- [ ] `cd sites/szkico && python3 build.py`, затем `python3 design/tools/cache_bust.py sites/`
- [ ] `node studio/tools/site_check.js sites/szkico studio/qa/szkico-screens` → «OK: brak problemów» (6 страниц × 320/360/375/390/430/1280: консоль, горизонтальная прокрутка, касания ≥ 44px, контраст, alt, SEO, ссылки)
- [ ] Скриншоты 1280 и 390 просмотрены глазами по всей длине
- [ ] Cookie-баннер: «Odrzucam» → нет `gtag` и `fbq`; «Akceptuję» → есть; «Ustawienia cookies» в подвале открывает выбор
- [ ] Калькулятор считает, `?zestaw=` заполняет форму; форма: ошибки, отправка (Web3Forms или mailto), строка «Źródło» с UTM
- [ ] Цены совпадают с `data/config.js` и CLAUDE.md
- [ ] Перед сдачей: реальный e-mail/ключ формы, снять noindex (`demo: true` в data/config.js), sitemap/robots

## Тексты
- [ ] `python3 studio/tools/copy_lint.py <файлы>` без ошибок; `nbsp.py` для польских текстов
- [ ] «Bezpłatna konsultacja», не «audyt»; демо подписаны «projekt koncepcyjny»; цифры реальные; без эмодзи

## Графика и видео
- [ ] Только Jost, без моноширинных шрифтов
- [ ] Без рамки-уголков и красной точки REC
- [ ] Текст не налезает на скриншоты, первый кадр Reels не пустой
- [ ] Reels: 1080×1920, h264 + aac, ≈ −14 LUFS, музыка и SFX из `studio/video/` (CC0)
- [ ] Фото только из `studio/brand/photos/` (лицензия в CREDITS.md)

## Реклама
- [ ] `python3 studio/tools/build_ads.py` без ошибок длины; ссылки с UTM
- [ ] Ничего не запущено, бюджет не тронут без разрешения

## Данные и безопасность
- [ ] `studio/crm/leads.csv` и `.env` не в Git (`git status` / `.gitignore`)
- [ ] Ключи только в переменных окружения или `data/config.js` (публичные ID: GA4, Pixel, ключ Web3Forms — публичный по задумке сервиса)
