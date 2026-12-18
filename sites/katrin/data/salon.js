/* Beauty Studio Katrin: WSZYSTKIE dane salonu w jednym miejscu (ceny, godziny, kontakt).
   Jak zmienić cenę: popraw liczbę poniżej, zapisz plik, potem uruchom
       python sites/katrin/build.py
   (przebuduje wszystkie strony PL/RU/UA i cenniki; kalkulator laserowy czyta ten plik od razu).
   Zasady: liczby bez "zł"; zakres cen jako [od, do]; nie usuwaj cudzysłowów ani przecinków.
   Kod "id" strefy lasera nie zmieniaj (od niego zależą pakiety); nazwy w "pl/ru/ua" można. */
/* hours_flexible: true = zamiast tabeli godzin napis "godziny elastyczne, po zapisie" (tak pracuje salon).
   Żeby pokazać stałe godziny: false i popraw listę "hours"; hours_confirmed: true dodaje je też do danych dla Google. */
window.SALON = {
  "demo": true,
  "name": "Beauty Studio Katrin",
  "phone": "+48 796 764 501",
  "whatsapp": true,
  "street": "ul. Dezyderego Chłapowskiego 33",
  "postcode": "63-100",
  "city": "Śrem",
  "instagram": "https://www.instagram.com/beauty.studio__katrin/",
  "google_maps": "https://www.google.com/maps/search/?api=1&query=Beauty+Studio+Katrin+Dezyderego+Ch%C5%82apowskiego+33+%C5%9Arem",
  "google_review": "https://g.page/r/CeY_Iew-ep_mEBM/review",
  "rating": { "value": "5,0", "count": 7 },
  "hours_flexible": true,
  "hours_confirmed": false,
  "hours": [
    ["Mo", "09:00", "18:00"], ["Tu", "09:00", "18:00"], ["We", "09:00", "18:00"],
    ["Th", "09:00", "18:00"], ["Fr", "09:00", "18:00"], ["Sa", "09:00", "14:00"], ["Su", null, null]
  ],

  "manicure": [
    { "pl": "Manicure klasyczny", "ru": "Классический маникюр", "ua": "Класичний манікюр", "price": 80 },
    { "pl": "Manicure męski", "ru": "Мужской маникюр", "ua": "Чоловічий манікюр", "price": 90 },
    { "pl": "Manicure hybrydowy", "ru": "Маникюр с гель-лаком", "ua": "Манікюр з гель-лаком", "price": 140 },
    { "pl": "Żel / akrylożel: uzupełnienie (długość S | M | L)", "ru": "Гель / акригель: коррекция (длина S | M | L)", "ua": "Гель / акригель: корекція (довжина S | M | L)", "price": [160, 170, 180], "sizes": true },
    { "pl": "Żel / akrylożel: przedłużenie (długość S | M | L)", "ru": "Гель / акригель: наращивание (длина S | M | L)", "ua": "Гель / акригель: нарощування (довжина S | M | L)", "price": [190, 200, 210], "sizes": true },
    { "pl": "Ściągnięcie żelu", "ru": "Снятие геля", "ua": "Зняття гелю", "price": 50 },
    { "pl": "Ściągnięcie żelu + manicure", "ru": "Снятие геля + маникюр", "ua": "Зняття гелю + манікюр", "price": 90 },
    { "pl": "Ściągnięcie hybrydy", "ru": "Снятие гель-лака", "ua": "Зняття гель-лаку", "price": 50 },
    { "pl": "Ściągnięcie hybrydy + manicure", "ru": "Снятие гель-лака + маникюр", "ua": "Зняття гель-лаку + манікюр", "price": 90 },
    { "pl": "Ściągnięcie po innej stylistce (dopłata)", "ru": "Снятие после другого мастера (доплата)", "ua": "Зняття після іншого майстра (доплата)", "price": [10, 20] }
  ],
  "dodatki": [
    { "pl": "Zdobienie, 1 paznokieć", "ru": "Дизайн, 1 ноготь", "ua": "Дизайн, 1 ніготь", "price": [5, 15] },
    { "pl": "French malowany", "ru": "Френч (роспись)", "ua": "Френч (розпис)", "price": 15 },
    { "pl": "Naprawa 1 paznokcia w trakcie uzupełnienia", "ru": "Ремонт 1 ногтя во время коррекции", "ua": "Ремонт 1 нігтя під час корекції", "price": [5, 10] },
    { "pl": "Przedłużenie 1 paznokcia w trakcie uzupełnienia", "ru": "Наращивание 1 ногтя во время коррекции", "ua": "Нарощування 1 нігтя під час корекції", "price": [10, 15] },
    { "pl": "Przedłużenie 1 paznokcia poza uzupełnieniem", "ru": "Наращивание 1 ногтя вне коррекции", "ua": "Нарощування 1 нігтя поза корекцією", "price": [20, 30] }
  ],
  "pedicure": [
    { "pl": "Opracowanie paznokci", "ru": "Обработка ногтей", "ua": "Обробка нігтів", "price": 110 },
    { "pl": "Pedicure kosmetyczny (paznokcie i stopy)", "ru": "Косметический педикюр (ногти и стопы)", "ua": "Косметичний педикюр (нігті та стопи)", "price": 150 },
    { "pl": "Pedicure kosmetyczny męski", "ru": "Мужской косметический педикюр", "ua": "Чоловічий косметичний педикюр", "price": 160 },
    { "pl": "Hybryda na stopach", "ru": "Гель-лак на ногах", "ua": "Гель-лак на ногах", "price": 140 },
    { "pl": "Pedicure kosmetyczny + hybryda", "ru": "Косметический педикюр + гель-лак", "ua": "Косметичний педикюр + гель-лак", "price": 190 },
    { "pl": "Obcięcie paznokci u stóp", "ru": "Стрижка ногтей на ногах", "ua": "Стрижка нігтів на ногах", "price": 50 }
  ],

  "laser_women": [
    { "id": "wasik", "pl": "Wąsik", "ru": "Усики", "ua": "Вусики", "price": 70 },
    { "id": "pachy", "pl": "Pachy", "ru": "Подмышки", "ua": "Пахви", "price": 130 },
    { "id": "rece", "pl": "Ręce całe", "ru": "Руки полностью", "ua": "Руки повністю", "price": 270, "excl": "rece_pol" },
    { "id": "rece_pol", "pl": "Ręce do lub od łokcia", "ru": "Руки до или от локтя", "ua": "Руки до або від ліктя", "price": 170, "excl": "rece" },
    { "id": "bikini", "pl": "Bikini klasyczne", "ru": "Классическое бикини", "ua": "Класичне бікіні", "price": 150, "excl": "bikini_gl" },
    { "id": "bikini_gl", "pl": "Bikini głębokie", "ru": "Глубокое бикини", "ua": "Глибоке бікіні", "price": 200, "excl": "bikini" },
    { "id": "nogi_pol", "pl": "Uda lub łydki", "ru": "Бёдра или голени", "ua": "Стегна або гомілки", "price": 250, "excl": "nogi" },
    { "id": "nogi", "pl": "Nogi całe", "ru": "Ноги полностью", "ua": "Ноги повністю", "price": 370, "excl": "nogi_pol" },
    { "id": "posladki", "pl": "Pośladki", "ru": "Ягодицы", "ua": "Сідниці", "price": 150 }
  ],
  "packages_women": [
    { "zones": ["pachy", "bikini_gl"], "price": 300 },
    { "zones": ["pachy", "nogi_pol"], "price": 310 },
    { "zones": ["bikini_gl", "nogi_pol"], "price": 400 },
    { "zones": ["pachy", "nogi"], "price": 430 },
    { "zones": ["pachy", "bikini_gl", "nogi_pol"], "price": 500 },
    { "zones": ["pachy", "bikini_gl", "nogi"], "price": 620 },
    { "zones": ["pachy", "rece", "nogi"], "price": 700 },
    { "zones": ["pachy", "bikini_gl", "nogi", "rece_pol"], "price": 820 }
  ],
  "laser_men": [
    { "id": "bokobrody", "pl": "Bokobrody", "ru": "Бакенбарды", "ua": "Бакенбарди", "price": 120 },
    { "id": "wasy", "pl": "Wąsy", "ru": "Усы", "ua": "Вуса", "price": 170 },
    { "id": "szyja", "pl": "Szyja", "ru": "Шея", "ua": "Шия", "price": 220 },
    { "id": "pachy", "pl": "Pachy", "ru": "Подмышки", "ua": "Пахви", "price": 180 },
    { "id": "klatka", "pl": "Klatka piersiowa", "ru": "Грудь", "ua": "Груди", "price": 270 },
    { "id": "brzuch", "pl": "Brzuch", "ru": "Живот", "ua": "Живіт", "price": 270 },
    { "id": "plecy_g", "pl": "Górna część pleców", "ru": "Верх спины", "ua": "Верх спини", "price": 270, "excl": "plecy" },
    { "id": "plecy_d", "pl": "Dolna część pleców", "ru": "Низ спины", "ua": "Низ спини", "price": 250, "excl": "plecy" },
    { "id": "plecy", "pl": "Całe plecy", "ru": "Спина полностью", "ua": "Спина повністю", "price": 420, "excl": "plecy_g plecy_d" },
    { "id": "rece_pol", "pl": "Ręce do lub od łokcia", "ru": "Руки до или от локтя", "ua": "Руки до або від ліктя", "price": 260, "excl": "rece" },
    { "id": "rece", "pl": "Ręce całe", "ru": "Руки полностью", "ua": "Руки повністю", "price": 360, "excl": "rece_pol" },
    { "id": "nogi", "pl": "Nogi całe", "ru": "Ноги полностью", "ua": "Ноги повністю", "price": 500 }
  ],
  "packages_men": [
    { "zones": ["pachy", "nogi"], "price": 600 },
    { "zones": ["pachy", "rece"], "price": 480 },
    { "zones": ["pachy", "szyja"], "price": 350 },
    { "zones": ["pachy", "brzuch"], "price": 400 },
    { "zones": ["pachy", "klatka"], "price": 390 }
  ],
  "sugaring": null
};
