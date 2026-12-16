# Сценарии Reels Szkico (журнал, навык /reel-scenario)

## Сделано (тема · формула · моушн · CTA)
- reel-beat, beat-* (8 шт.) · слово на экран в бит · flip-монтаж сайтов · «Napisz STRONA»
- reel-vo-3s «Masz 3 sekundy» · голос, до/после · лупа на телефоне · «Napisz STRONA»
- reel-vo-szkic «Od szkicu do strony» · голос · карандаш рисует макет · «Napisz STRONA»
- reel-ad-cena «Strona firmowa za 6 000 zł?» · цена-сравнение · счётчик цифр, красная линия · «Napisz STRONA»
- reel-priv «POV: chcesz poznać cenę» (HyperFrames, `studio/video/hf/reel-priv`, ждёт оценки) · POV-юмор · лента разгоняется + комментарии «Cena?», стоп «Serio?», тап в Cennik (v2: хук «POV: pytasz o cenę, a oni „na priv”», комментарии печатаются: аватар → точки → буквы; первый набирается в поле внизу) + переключатель размера · «Wyślij komuś, kto ma cennik „na priv”»
- reel-speed «Strona ładuje się 8 sekund?» (HyperFrames, `studio/video/hf/reel-speed`, ждёт оценки) · гонка A vs B · отсчёт 3-2-1, два телефона: новая собирается за 1,1 с и клиент звонит, старая грузится кусками, прыгает кнопка, cookie, клиент уходит (телефон падает) → 53% (Google, 2016) сеткой 100 квадратов → 3 приёма скорости · «Sprawdź w PageSpeed Insights. Zapisz»
- reel-zamow «Szukasz kogoś, kto zrobi Ci stronę?» (HyperFrames, `studio/video/hf/reel-zamow`, v2 21 с: окно выдачи в 3D, камера облетает, мышь листает 12 результатов колёсиком с полосой прокрутки, проскакивает Szkico и возвращается, клик; монета-галочка, слова-клапаны 3D; ждёт оценки) · путь клиента по 3 референсам 16.12 · тёмный мир: хук → красная плашка морфит в строку поиска → печать запроса → 3 результата → клик по Szkico → строка растёт в светлый мир; карты-проекты в 3D → карта складывается в кнопку «Zamów stronę» → «Termin zarezerwowany» → панель этапов (дни 1→7, дуга) → круг с галочкой «Strona gotowa.» → замена слов на месте → логотип · «Bezpłatna konsultacja, link w bio»
- reel-flow (не опубликован, владелец: «один и тот же рилс») · сквозная точка · эскиз → сайт → цена → чат · «Napisz STRONA»

- reel-godziny «Na stronie: otwarte do 18:00» (ОХВАТ, 16.12, `specs/reel-godziny.py`, владелец: «уже намного лучше» — эталон «кардинально другого» рилса: свой мир вместо телефона, обрыв музыки на ключевом моменте, морфинг объекта в решение) · «Błąd, który…» / жиза · ночной 3D-город: камера-навигатор ведёт клиента по маршруту (карта поворачивается на углах, часы 17:21→17:40) → спуск к витрине → табличка ZAMKNIĘTE, музыка обрывается → табличка летит в светлый мир и становится табло split-flap, курсор 18→17 · «Wyślij komuś, kto zmienił godziny tylko na drzwiach». Без телефона, чата и коробки

## Сценарии сделанных
### reel-priv — «POV: szukasz cennika»
- Формула: POV / жиза, юмор. Без «STRONA», без эскиза, без логотипа-финала со слоганом.
- 0–1 с: «POV: chcesz poznać cenę» поверх обобщённой ленты постов (серые карточки, без логотипов соцсетей).
- 1–6 с: лента разгоняется (motion blur), счётчик «przewinięte posty» растёт, под постами всплывают комментарии «Cena?», «Ile to kosztuje?», «Na priv» — их всё больше, они заваливают экран.
- 6–7 с: всё замирает, одно слово крупно: «Serio?»
- 7–12 с: свайп — тот же бизнес на своём сайте (Połysk, projekt koncepcyjny): один тап «Cennik» → карточки цен раскладываются колодой (Mycie 199 zł, Wnętrze 349 zł, Korekta 899 zł…).
- 12–14 с: «Klient zna cenę w 2 sekundy.» + CTA «Wyślij komuś, kto ma cennik „na priv”».
- Звук: тики при прокрутке → пауза-тишина на «Serio?» → свайп → мягкие попы на карточках.
- reel-fanpage «Klient pyta o stronę, a Ty wysyłasz link do Facebooka» (ОХВАТ, 16.12, `studio/video/hf/specs/reel-fanpage.py`) · 3D-телефон, клиент печатает вопрос, ответ-ссылка на профиль → тап → стена «Zobacz więcej po zalogowaniu», закрывает — окно возвращается (boing ×2) → «Dobra, poszukam gdzie indziej.» → «Klient nie ma konta. I nie założy go dla Ciebie.» · «Wyślij to komuś, kto ma tylko fanpage»
- reel-panel «Zmiana ceny na stronie trwa tydzień?» (ЭКСПЕРТ, 16.12, `specs/reel-panel.py`) · светлый мир, 3D-сцена панель + телефон, курсор кликает цену 60 → 75 zł, «Zapisz» → тост → камера едет к телефону, цена переворачивается; «+ Dodaj usługę» → новая строка на телефоне · «Zmieniasz sam. Ceny, godziny, zdjęcia.»
- reel-szwagier «„Szwagier zrobi taniej.” 3 miesiące później:» (ОХВАТ, юмор, 16.12, `specs/reel-szwagier.py`) · чат по неделям 1/3/7/12: «Jutro siadam», «Nowy laptop», ссылка → жёлтая страница «Witamy!!! Strona w budowie», «a za hosting płacisz Ty?» · «Strona za darmo kosztuje najwięcej.» · «Wyślij to komuś, kto czeka na szwagra»
- reel-stara «Twoja strona z 2012 na telefonie klienta» (ОХВАТ, 16.12) · pinch-zoom, PDF-cennik не открывается, промах по номеру → Galeria (2011), переход в приложение конкурента → звонок · «Klient zadzwonił. Do konkurencji.»
- reel-499 «Strona za 499 zł. Co dokładnie dostajesz?» (ПРОЦЕСС, 16.12) · 3D-коробка, курсор режет ленту, 6 настоящих пунктов из сайта вылетают и складываются в список · **v2 (16.12, владелец: «скучно, мало анимаций»)**: камера ныряет в коробку → телефон на весь кадр → каждый пункт живым интерфейсом (сайт перестраивается под телефон, поиск поднимает на 1-е место, баннер cookies, цена 199→249 в панели, форма → уведомление, домен печатается) → метка «w cenie» заливает кадр → кнопка. Музыка loyalty-high-technologic 140 BPM, события на долях
- reel-konsult «Co się dzieje na bezpłatnej konsultacji?» (ПРОЦЕСС, голос ElevenLabs v3, 16.12) · блокнот в 3D, 3 вопроса печатаются и отмечаются, ответы-чипы на словах лектора, счётчик 20:00 на «dwudziestu», карточка плана
- 16.12.2026 · reel-linia «Z jednej linii» (ЭКСПЕРТ/ПРОЦЕСС): Blender (тёмный стол, эскиз, красный карандаш рисует телефон) → внутри Oktan: флот → Huracán → календарь → «Nowa rezerwacja» → 3D-логотип; VO Adam, музыка lardon-robotic-faith. Одобрен владельцем.
