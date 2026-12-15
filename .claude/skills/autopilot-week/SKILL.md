---
name: autopilot-week
description: Автопилот Instagram Szkico — раз в неделю сделать следующую неделю контента (2 Reels, 2 карусели, 1 пост) по всем правилам, проверить и поставить в очередь автопубликации. Запускается по расписанию.
---

# /autopilot-week

Владелец разрешил автоматическую публикацию (15.12.2026): контент со статусом READY_TO_PUBLISH публикует GitHub Actions (`.github/workflows/instagram.yml`) без отдельного подтверждения. Пушить результат автопилота в `main` разрешено.

1. `git checkout main && git pull`. Прочитать CLAUDE.md (раздел Szkico и «Правки заказчика»), `studio/strategy/copy-guide.md`, `studio/content/plan-30.json`, `studio/publish/queue.json`.
2. Буфер: если последняя дата в плане позже, чем сегодня + 14 дней, — ничего не делать, закончить. Иначе следующая неделя = понедельник после последней даты.
3. Добавить в `plan-30.json` 5 пунктов (id `w<N>-...`, N = номер недели плана): пн карусель, вт Reels, чт пост, пт карусель, сб Reels. Все 12 полей как у соседей, статус READY_TO_PUBLISH.
   - Темы не повторяют прошлые hook'и; чередовать: проблема клиента, кейс из портфолио (OKTAN, Połysk, Brzozowa Auto, Złota Godzina — «projekt koncepcyjny»), цены/что входит, ниша (nieruchomości, budowlanka/produkcja, auto, gastronomia), процесс/опека.
   - Reels: поле `reel` со сценами для `studio/tools/reel.js` (title/site/phone/text/list/end, 13–17 с, первая сцена с `photo` из `studio/brand/photos/`, последняя `end`). Сайты только из `sites/` (oktan, polysk-detailing, komis-auto, zlota-godzina, orto, szkico/uslugi).
   - Факты только реальные: цены из `sites/szkico/data/config.js`, числа из портфолио. CTA — «Bezpłatna konsultacja» / «STRONA» в директ / link w bio. Никогда «audyt».
   - Подписи польские, без эмодзи, ≤ 2200 знаков, 3–6 хэштегов.
4. `python3 studio/tools/nbsp.py studio/content/plan-30.json` и `python3 studio/tools/copy_lint.py studio/content/plan-30.json` — без ошибок.
5. `python3 studio/tools/build_content.py --only w<N>- --reels`.
6. Просмотреть глазами каждую новую картинку и кадры каждого Reels (0 с, середина, конец): текст не налезает и не обрезан, нет рамки-уголков и точки REC, только Jost; звук есть (`ffmpeg -i ... -af ebur128` ≈ −14 LUFS). Проблема → исправить и пересобрать; не получилось → поставить пункту NEEDS_REVIEW (в очередь не попадёт).
7. `python3 studio/tools/ig_queue.py`.
8. Коммит и `git push origin HEAD:main` (Pages выложит медиа, публикатор возьмёт их в свой день). Обновить строку «Контент-план» в `studio/PROJECT_STATUS.md`.
9. Отчёт в конце: что добавлено (даты, темы), что пошло в очередь, что оставлено на проверку.

Общие правила (CLAUDE.md): только создание сайтов; Jost без моноширинных; без рамки и точки REC; Reels всегда с музыкой и SFX; первый кадр не пустой; правки владельца записывать в CLAUDE.md.
