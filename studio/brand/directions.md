# Позиционирование и три визуальных направления — статус: NEEDS_REVIEW

Услуга студии: **создание сайтов** (решение заказчика 14.12.2026).

## Позиционирование (PL — основная версия)

**Hasło:** Od szkicu do strony. (do 15.12.2026 przy nazwie ORTO: „Firma w dobrym kadrze.”)

**Jedno zdanie:** Szkico projektuje i buduje strony internetowe dla firm, które chcą wyglądać w sieci tak dobrze, jak naprawdę pracują.

**Rozwinięcie (strona „O studiu”, oferty):**
Dobra firma często wygląda w internecie gorzej niż w rzeczywistości: stara strona, która nie działa na telefonie, cennik „na zapytanie”, przypadkowe zdjęcia. Ustawiamy ten kadr na nowo. Jedna osoba prowadzi projekt od rozmowy po publikację, z ceną ustaloną przed startem. Strona ma prowadzić do telefonu, formularza albo rezerwacji.

**Zasady komunikacji (z czego nie rezygnujemy):** konkret zamiast przymiotników · pokazujemy pracę, a nie obiecujemy wyników · jeden zespół, jedna odpowiedzialność · jasne ceny od pierwszej rozmowy.

EN: *Your business, well framed.* Szkico designs and builds websites for companies that want to look online as good as they really are.

---

## Направление A — «KADR» (основное, выбрано для системы)
PREMIUM / CINEMATIC / MINIMAL.
- **Идея:** видоискатель. Сайт — это кадр, в котором клиент впервые видит фирму: экран компьютера и телефона. Угловые метки кадра — главный графический элемент (рамка без рамки).
- **Цвет:** графит `#111213`, бетон `#E6E6E3`, бумага `#F7F7F5`, серый `#56585B` / туман `#A4A7AA`. Единственный акцент — **красный лампы фотолаборатории** `#C2362F` (графика: точка REC, метки), для текста `#B02E28` / на тёмном `#E8675F`. Все пары ≥ 5:1 (`python3 studio/tools/contrast.py`).
- **Шрифт:** Jost (геометрический гротеск в традиции Futura — кино- и архитектурная классика) для всего, включая метки (9:16, 00:12, 1080×1350: Jost 500, цифры tabular-nums). Моноширинный шрифт не используем: заказчик счёл его «типичным клодовским». Польские знаки есть.
- **Фото:** архитектура снизу, ночные улицы, детали машин и производства; приглушённый цвет, холодные тени, зерно (`studio/tools/grade.py`). Тёмные слои 50–70 % под текстом.
- **Форма:** острые углы (0–2 px), тонкие линии 1 px с прозрачностью вместо карточек, двухтоновые заголовки (вторая строка серая), прямоугольные кнопки (светлая залитая + контурная).
- **Motion:** «фокусировка» — текст и фото проявляются из лёгкого размытия (blur 8 → 0, 600 мс), метки кадра сходятся к объекту, точка REC мигает 1 раз. Переходы — резкий монтажный срез, без «прыжков».

## Направление B — «REDAKCJA»
Журнальный, светлый, «польский модернизм».
- Бумага `#F4F4F1`, чёрный `#141414`, бутылочно-зелёный `#1F4D3A`.
- Poltawski Nowy (польский антиквенный шрифт, наследие Półtawskiego) крупно + Jost для текста — пара оправдана национальным контекстом.
- Колонки, колонтитулы, большие поля, ч/б фото с подписями.
- Плюс: интеллигентно, выделяется среди агентств. Минус: менее «технологично» для авто/производства.

## Направление C — «NOC»
Ночное кино, натриевые фонари.
- Сине-чёрный `#0C1117`, холодный серый `#8A94A0`, янтарь натриевой лампы `#E0A645`.
- Oswald (узкий гротеск капсом) + Jost.
- Ночные кадры, длинная выдержка, сильные тени.
- Плюс: эффектно для авто, детейлинга, ресторанов. Минус: тёмная тема устает на длинных текстах, янтарь близок к «оранжевому» клише.

**Почему A:** работает для всех трёх приоритетных ниш (производство/стройка, недвижимость, авто) и не привязывает к одной; самая сильная идея-метафора (кадр = то, что мы делаем); нейтральная палитра даёт место фото клиентов. Доски-превью: `studio/brand/boards/*.png`.
