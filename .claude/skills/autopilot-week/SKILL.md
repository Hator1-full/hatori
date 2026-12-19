---
name: autopilot-week
description: Автопилот Instagram Szkico — раз в неделю анализ конкурентов и контент на следующие дни по стратегии `studio/strategy/strategia-ig-2026-12.md` (Reels на HyperFrames с чередованием ОХВАТ/ПРОЦЕСС, карусели, сторис), проверка от А до Я и постановка в очередь автопубликации. Запускается по расписанию.
---

# /autopilot-week

Владелец (15–16.12.2026): «ежедневно заливай контент», «старое с автопубликации убери, делай по-новому». Публикует задача по расписанию (12:13, 17:13, 20:13 PL) через `studio/tools/ig_publish.py`; автопилот только готовит контент и очередь. Пушить в `main` разрешено. Beat-рилсы (`beat_reel.js`) и пункты `ARCHIVED_OLD` не использовать.

1. `git checkout main && git pull`. Прочитать `design/PROMPT-marketing.md` (маркетинг-промт владельца — применять к каждой теме, хуку, стилю и CTA), CLAUDE.md (раздел Szkico, все «Правки к Reels», эталоны моушна), `studio/strategy/strategia-ig-2026-12.md`, `studio/video/REFERENCES.md` (ИНСТРУМЕНТАРИЙ), `studio/video/SFX.md`, `studio/video/scenarios.md`, `studio/publish/queue.json`.
2. Окружение: `cd studio/herk-edit-kit && npm ci` (если нет node_modules); earshot: `pip install "earshot[listen,measure,mcp] @ git+https://github.com/Leonxlnx/earshot@7a7f7c5" && earshot doctor --fetch`.
3. Буфер: если в очереди READY_TO_PUBLISH есть Reels на ближайшие 4 дня — ничего не делать. Иначе готовить с первого пустого слота (за запуск до 6 Reels: 3 охвата + 3 процесса).
4. **Конкуренты**: WebSearch (standard) по польским студиям сайтов и трендам Reels; Instagram самому не выкачивать. Дописать датированный раздел в `studio/strategy/konkurencja.md` (что работает, что не повторять, 3–5 хуков).
5. **Reels**: тема — навык `/reel-scenario` (новая тема, не повторять `scenarios.md`), хук — `ig-reel/hooks.json`. Чередование: 12:13 ОХВАТ (жиза/юмор/POV, CTA «Wyślij komuś…»), 20:13 ПРОЦЕСС/ЭКСПЕРТ (CTA «Bezpłatna konsultacja, link w bio»; «Napisz STRONA» — не чаще 1 из 5). Спек `studio/video/hf/specs/<reel>.py` по образцу `reel-fanpage.py` / `reel-panel.py` (шаблон `_base.py`): суть видна с кадра 0, 3D-камера + живой интерфейс (курсор/тап), ничего «из ниоткуда», без тряски, только Jost, без уголков/REC, неразрывный пробел после однобуквенных слов, демо — только вымышленные с подписью «Projekt koncepcyjny». Новую генерируемую папку — в `.gitignore`.
6. Музыка: у каждого рилса свой трек (повтор запрещён, `_base.py` проверяет; reel-priv и reel-zamow собраны вручную — их треки dancefloor-ok-all-right и szegvari тоже заняты). Новые CC0-треки — из github.com/SoundSafari/CC0-1.0-Music (см. CLAUDE.md). На каждое событие в кадре — звук с атакой (pop/click/paper), иначе earshot «sync low».
7. Проверка каждого рилса от А до Я: `studio/video/hf/render.sh <reel> draft` → смотреть контактный лист (наложения, обрезка, хук на кадре 0) → исправить → `render.sh <reel>` → громкость ≈ −14 LUFS, пик ≤ −1.5 dB; earshot: «sync low (major)» исправлять обязательно; «density high (major)» допустим только если у музыки не ниже.
8. **Карусели** пн/ср/пт 17:13: пункты в `plan-30.json` → `nbsp.py`, `copy_lint.py`, `build_content.py --only <id>` → `ig_queue.py` (цены из `sites/szkico/data/config.js`).
9. Очередь: mp4 в `sites/media/ig/<reel>.mp4`; обложка — только оформленная (хук + лучший кадр): строка в списке `C` в `studio/tools/reel_covers.js` → `node studio/tools/reel_covers.js <reel>` (кадр 1-й секунды как обложку не ставить), подпись `studio/publish/captions/<reel>.txt` (польская, без эмодзи, 3–5 хэштегов), пункт как у `reel-fanpage` с полем `at`. Глазами проверить обложки. Сторис-анонсы к рилсам/каруселям НЕ делать (владелец 16.12.2026). Вместо них 1–2 отдельные сторис в день (10:13 и 15:13): новые темы в списке `S` в `studio/tools/ig_stories.js` (тест, миф, кулисы, «zgadnij» + ответ на следующий день, цены, совет, «co to jest?») — не пересказ рилсов и каруселей → `node studio/tools/ig_stories.js <id…>` (картинка + пункт STORY в очереди), проверить глазами.
10. Коммит, `git push origin HEAD:main`. Отчёт по-русски: темы, что в очереди до какой даты, что на проверке, главное из анализа конкурентов.


Качество моушна (владелец 16.12.2026): каждый рилс — как в референсах. Перед сценой брать приёмы из раздела ИНСТРУМЕНТАРИЙ `studio/video/REFERENCES.md`; после черновика прогнать движение через скиллы `choreograph` и `review-animations` (тайминг, easing, порядок, перекрытие), вид — через `taste-skill` (без шаблона); эталон уровня — reel-499 v2.

Карусели (владелец 16.12.2026): современный стиль как у reel-499 v2 / reel-godziny, каждая на новую тему, своя визуальная метафора; не шаблонные слайды с текстом.
