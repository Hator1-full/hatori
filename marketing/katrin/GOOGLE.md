# Beauty Studio Katrin: Google (профиль, отзывы, локальное SEO, Google Ads)

Ничего не изменено и не запущено. Профиль редактирует владелец салона (или ты с её доступом: business.google.com → «Управление профилем»).

## 1. Чек-лист профиля компании в Google
Сейчас: 5,0 ★ (7), адрес и телефон есть, часы есть (на скрине «откроется в 09:00»).

- [ ] **Название** строго «Beauty Studio Katrin» (без «laser Śrem» в названии: Google за это блокирует).
- [ ] **Основная категория:** «Salon kosmetyczny». **Дополнительные:** «Salon paznokci», «Usługi depilacji laserowej» (Laser hair removal service), «Usługi depilacji woskiem» (ближайшая к шугарингу; если найдётся «Sugaring» — её), «Salon manicure i pedicure» (если есть в списке).
- [ ] **Часы:** салон работает гибко, по записи. Варианты: а) поставить реальный обычный диапазон (например пн–пт 9–19, сб 9–15) и включить атрибут «Tylko po umówieniu»; б) «Godziny niestałe» без часов: хуже для поиска («otwarte teraz»). Рекомендую (а).
- [ ] **Сайт:** после домена: ссылка на главную; ссылка на запись: `…/kontakt/`.
- [ ] **WhatsApp / czat** в профиле: включить, если номер в WhatsApp Business.
- [ ] **Описание:** готовый текст в `TRESCI.md`, раздел 1.
- [ ] **Атрибуты:** «Obsługa w języku ukraińskim / rosyjskim» (если есть), «Tylko po umówieniu», «Płatność kartą» (если правда), «Toaleta», «Przyjazne dla LGBTQ+» и т.п. только честные.
- [ ] **Услуги с ценами** (раздел 2), **фото** (раздел 3), **посты** раз в неделю (`TRESCI.md`, раздел 2).
- [ ] **Вопросы и ответы:** самим задать и ответить на 3 вопроса: «Czy robicie depilację laserową dla mężczyzn?», «Czy można się umówić po ukraińsku?», «Ile trwa zabieg pachy laserem?».
- [ ] Отвечать на **каждый** отзыв в течение 1–2 дней, по имени и по услуге («Dziękujemy, Pani Aniu, za zaufanie przy laserze!»).
- [ ] Проверить, куда сейчас ведёт кнопка «Witryna» (на скрине её видно): если на старый/чужой адрес, заменить.

## 2. Услуги для профиля (из `sites/katrin/data/salon.js`)
**Manicure:** Manicure klasyczny 80 zł · Manicure męski 90 zł · Manicure hybrydowy 140 zł · Żel / akrylożel uzupełnienie 160–180 zł · Żel / akrylożel przedłużenie 190–210 zł · Ściągnięcie hybrydy / żelu 50 zł (z manicure 90 zł).
**Pedicure:** Opracowanie paznokci 110 zł · Pedicure kosmetyczny 150 zł · Pedicure kosmetyczny męski 160 zł · Hybryda na stopach 140 zł · Pedicure kosmetyczny + hybryda 190 zł.
**Depilacja laserowa (kobiety):** Wąsik 70 zł · Pachy 130 zł · Ręce do łokcia 170 zł · Ręce całe 270 zł · Bikini klasyczne 150 zł · Bikini głębokie 200 zł · Uda lub łydki 250 zł · Nogi całe 370 zł · Pośladki 150 zł · Pakiet pachy + bikini głębokie 300 zł.
**Depilacja laserowa (mężczyźni):** Pachy 180 zł · Klatka 270 zł · Brzuch 270 zł · Plecy całe 420 zł · Szyja 220 zł · Pakiet pachy + klatka 390 zł.
**Depilacja pastą cukrową:** цена после подтверждения.

## 3. Фото в профиль
Google показывает выше профили с частыми свежими фото. 3–5 фото в неделю: работы (ногти), аппарат лазера, кабинет, вход с улицы (чтобы нашли дверь), стерилизация. Логотип и обложка: обложка = `sites/katrin/img/og.jpg` без текста или лучшее фото маникюра. Фото с лицами клиентов только с согласия.

## 4. Сбор отзывов (главный рычаг: 7 отзывов против 400+ у конкурентов)
Цель: 30 отзывов за 2 месяца. Механика: **просить сразу после процедуры**, лично + ссылкой.
1. Получить короткую ссылку: профиль → «Poproś o opinie» → копировать (вида `g.page/r/…/review`).
2. Вписать её в `sites/katrin/data/salon.js` → `"google_review"` (на сайте появится кнопка «Zostaw opinię»), пересобрать сайт.
3. Напечатать карту с QR: `python marketing/katrin/qr_opinie.py "<ссылка>"` → `marketing/katrin/qr-opinie.png` (A6, 300 dpi), поставить на стойку и у лампы маникюра.
4. Шаблоны сообщений (отправлять в тот же день, вечером):

**PL:** «Dzień dobry, tu Beauty Studio Katrin. Dziękujemy za dzisiejszą wizytę! Jeśli jest Pani zadowolona, będzie nam bardzo miło, jeśli zostawi Pani krótką opinię w Google: <link>. To dla nas ogromna pomoc. Pozdrawiamy!»
**PL (мужчине):** «Dzień dobry, tu Beauty Studio Katrin. Dziękujemy za wizytę! Jeśli wszystko było w porządku, prosimy o krótką opinię w Google: <link>. Bardzo nam to pomaga.»
**UA:** «Добрий день, це Beauty Studio Katrin. Дякуємо за сьогоднішній візит! Якщо вам сподобалося, будемо дуже вдячні за короткий відгук у Google: <link>. Це нам дуже допомагає.»
**RU:** «Добрый день, это Beauty Studio Katrin. Спасибо за сегодняшний визит! Если вам понравилось, будем очень благодарны за короткий отзыв в Google: <link>. Это нам очень помогает.»

Не делать: скидки за отзыв, просить «только 5 звёзд», писать отзывы самим/родственникам: Google удаляет такие и может заблокировать профиль.

## 5. Локальное SEO (кроме профиля)
- **Сайт** уже сделан под это: JSON-LD BeautySalon (адрес, телефон, цены, языки, рейтинг не размечен специально), hreflang PL/UA/RU, sitemap, отдельные страницы «manicure-pedicure» и «depilacja» с словами «Śrem». После домена: снять `demo`, отправить sitemap в Google Search Console (владелец подтверждает домен).
- **Каталоги с одинаковым NAP** (Beauty Studio Katrin · ul. Dezyderego Chłapowskiego 33, 63-100 Śrem · 796 764 501), по убыванию пользы: **Booksy** (в Śrem там 28 ногтевых и 7 лазерных салонов, а Katrin нет: клиенты ищут там. Бесплатный пробный период, дальше ~от 150 zł/мес., решить), Facebook-страница, Apple Maps (Business Connect), Bing Places, panoramafirm.pl, pkt.pl, Yelp не нужен.
- Instagram: в шапке ссылка на сайт, адрес и «Śrem» в тексте.
- Ссылки на сайт с местных ресурсов: группы Śrem на Facebook (пост раз в месяц с акцией, по правилам группы), украинские группы Познани/Śrem.

## 6. Google Ads: предложение (не запускать)
Имеет смысл **только на лазер** (на ногтях цена выше рынка, клик дорогой, рекламу Meta + отзывы хватит).
- Тип: Поиск, **локация: Śrem + 20 км, «Obecność: osoby w lokalizacji»** (не «zainteresowane»).
- Бюджет: 15 zł/день (~450 zł/мес.), ставка «Maksymalizacja kliknięć» с лимитом CPC 3 zł первые 2 недели, потом «Maksymalizacja konwersji», когда настроены конверсии (клик по телефону/WhatsApp на сайте).
- Группы и ключи (фразовое соответствие):
  - Laser kobiety: "depilacja laserowa śrem", "laser śrem", "depilacja laserowa pachy", "depilacja laserowa bikini", "depilacja laserowa nóg", "depilacja laserowa cena"
  - Laser mężczyźni: "depilacja laserowa dla mężczyzn", "depilacja laserowa pleców", "depilacja laserowa klatki piersiowej"
  - Pasta cukrowa (после цен): "depilacja pastą cukrową śrem", "sugaring śrem"
- **Минус-слова:** kurs, szkolenie, praca, domowa, depilator, IPL do domu, philips, braun, allegro, ceneo, opinie forum, skutki uboczne, rak, poznań, leszno, kościan, gostyń (если Śrem + 20 км не охватывает — убрать), za darmo, darmowa.
- Объявление (RSA), заголовки ≤ 30 зн.: «Depilacja laserowa w Śremie» · «Pachy laserem od 130 zł» · «Pakiet pachy + bikini 300 zł» · «Laser dla mężczyzn» · «Jawny cennik i kalkulator» · «Mówimy po ukraińsku» · «ul. Chłapowskiego 33». Описания ≤ 90: «Laser dla kobiet i mężczyzn. Pakiety kilku stref taniej, cennik na stronie.» · «Zapisz się telefonicznie, SMS-em lub przez WhatsApp. Godziny dopasujemy do Ciebie.»
- Расширения: звонок (796 764 501), адрес (из профиля Google), уточнения «Pakiety», «Dla mężczyzn», «Po ukraińsku».
- Конечная страница: `/depilacja/` (калькулятор). Конверсии: клики по `tel:` и `wa.me` (нужен Google Tag; на сайте он должен грузиться только после согласия на cookies).
