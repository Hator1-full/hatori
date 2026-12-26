# Автопубликация Instagram Szkico

## Как это работает
1. **План**: `studio/strategy/plan-ig-2027-01.md`, 4 публикации в неделю. Ночью сессия Claude запускает `/autopilot-week` и доводит до конца одну позицию.
2. **Очередь**: `studio/publish/queue.json`, медиа в `sites/media/ig/` (GitHub Pages, Instagram скачивает их по ссылке; картинки только JPEG). Статусы: `READY_TO_PUBLISH` публикуется, `REZERWA` и `ARCHIVED_OLD` нет.
3. **Публикация**: задача по расписанию в 10:13, 12:13 и 20:13 по Польше запускает `ig_publish.py`: одна позиция, срок которой подошёл. Ставит PUBLISHED и коммитит. Медиа удаляются через 7 дней после публикации.

## Что сделать владельцу (один раз, ~20 минут)
1. Instagram Szkico → Настройки → «Тип аккаунта» → **профессиональный** (Business или Creator). В профиль поставить ссылку: https://szkico.pl/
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
