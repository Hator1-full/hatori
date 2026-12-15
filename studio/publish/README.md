# Автопубликация Instagram Szkico

## Как это работает
1. **Контент** (`studio/content/plan-30.json`): каждую среду запланированная сессия Claude запускает `/autopilot-week`. Если запас меньше двух недель, она делает следующую неделю (2 Reels, 2 карусели, 1 пост) по правилам из CLAUDE.md, проверяет, рендерит и ставит в очередь.
2. **Очередь** (`studio/publish/queue.json`): `python3 studio/tools/ig_queue.py` переносит пункты READY_TO_PUBLISH и кладёт файлы в `sites/media/ig/`. Оттуда GitHub Pages отдаёт их по ссылке `https://hator1-full.github.io/hatori/media/ig/...`: Instagram API скачивает медиа только по публичной ссылке, картинки — только JPEG.
3. **Публикация** (`.github/workflows/instagram.yml`): каждый день в 18:13 по Польше (летом в 19:13) `ig_publish.py` публикует один пункт с датой на сегодня или раньше, ставит статус PUBLISHED и коммитит. Файлы старше 7 дней после публикации удаляются с сайта.
4. **Reels**: `studio/tools/reel.js` собирает их по сценам. В нём уже зашиты правила: первый кадр — обложка, без рамки и точки REC, шрифт Jost, музыка и SFX, громкость −14 LUFS.

## Что сделать владельцу (один раз, ~20 минут)
1. Instagram Szkico → Настройки → «Тип аккаунта» → **профессиональный** (Business или Creator). В профиль поставить ссылку: https://hator1-full.github.io/hatori/szkico/
2. https://developers.facebook.com → My Apps → Create app → тип **Business** → добавить продукт **Instagram** → «API setup with Instagram login».
3. Там же: «Add account» → войти в Instagram Szkico → **Generate token**. Разрешения: `instagram_business_basic`, `instagram_business_content_publish`. Скопировать токен (живёт 60 дней) и **Instagram user ID** (показан рядом с аккаунтом). Пока приложение в режиме Development, публиковать в свой аккаунт можно без проверки Meta.
4. GitHub → репозиторий `hatori` → Settings → Secrets and variables → Actions → **New repository secret**:
   - `IG_USER_ID` = ID из шага 3
   - `IG_ACCESS_TOKEN` = токен из шага 3
   - (по желанию) `GH_PAT_SECRETS` = fine-grained token GitHub с доступом «Secrets: Read and write» к этому репозиторию. Тогда токен Instagram будет продлеваться сам 1-го и 15-го числа. Без него — раз в ~50 дней сгенерировать новый токен (шаг 3) и заменить секрет.
5. Проверка: GitHub → Actions → «Publikacja Instagram Szkico» → Run workflow → `dry_run` включён → в логе видно, что пойдёт. Потом то же с выключенным `dry_run`, если нужно опубликовать сразу.

Секреты не пишем ни в чат, ни в файлы репозитория.

## Управление
- **Остановить всё**: Actions → «Publikacja Instagram Szkico» → ⋯ → Disable workflow. Автопилот контента: в Claude, в списке «scheduled tasks» отключить «Szkico autopilot Instagram».
- **Снять пост**: в `queue.json` поменять `status` на `NEEDS_REVIEW`.
- **Перенести**: поменять `date` в `queue.json` (и в `plan-30.json`).
- **Ошибка публикации**: GitHub пришлёт письмо о падении workflow; текст ошибки — в `last_error` у пункта.

## Ограничения
- В Stories через API не публикуем. Музыку из библиотеки Instagram через API не добавить, поэтому в Reels свой CC0-трек.
- Instagram API: до 100 публикаций в сутки. У нас 1 в день.
- Если GitHub Pages ещё не выложил файлы, пункт пропускается до следующего дня (`last_error` объясняет причину).
