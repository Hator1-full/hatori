/* Szkico (strony internetowe): jedyne miejsce na dane, które zmieniają się bez programisty.
   Ceny, kontakt, formularz, analityka. Po zmianie: python3 sites/szkico/build.py (przelicza ceny w HTML dla SEO)
   i python3 design/tools/cache_bust.py sites/
   Puste pole = element się nie pokazuje. */
window.SZKICO = {
  name: 'Szkico',
  demo: false, // true = strona robocza (noindex w Google)
  contact: {
    email: 'kontakt@szkico.pl',
    phone: '+48 796 764 404',
    instagram: 'https://www.instagram.com/szkico.pl/',                     // np. 'https://www.instagram.com/szkico.studio/' po rejestracji
    city: 'Polska, praca zdalnie i na miejscu',
    hours: 'pon.–pt. 9:00–17:00',
    hoursEn: 'Mon–Fri 9:00–17:00, Polish time'
  },
  form: {
    // Web3Forms: darmowy klucz na web3forms.com (klucz publiczny, nie jest sekretem).
    // Pusty = formularz otwiera program pocztowy z gotową wiadomością (mailto).
    web3formsKey: '20615d60-95e8-4ded-94f1-333569410a7d'
  },
  analytics: {
    // Ładuje się WYŁĄCZNIE po zgodzie „analityczne” w banerze cookies. Strumień „Szkico” (szkico.pl).
    ga4: 'G-43GGN6GM97',
    // Ładuje się WYŁĄCZNIE po zgodzie „marketingowe”. Zdarzenie Lead po wysłaniu formularza.
    metaPixel: ''   // np. '123456789012345' (Menedżer zdarzeń Meta)
  },
  // Ceny w zł (cennik od 30.12.2026, ceny jednej osoby, nie studia; decyzja właściciela). Klucze: kalkulator i teksty (data-price="...").
  prices: {
    landing: 790, wizytowka: 1190, firmowa: 1690, premium: 2290, sklep: 2490,
    podstrona: 200, animacje: 300, seo: 400, tresci: 200,
    google: 499, opinie: 349, zapytania: 499,
    opieka: 149, zmiany: 100,
    logo: 390, pokoj: 390, rolka: 690, produkt: 790, saas: 990, spot: 1900
  },
  // Ceny wersji angielskiej (/en/) w dolarach, dla klientów z zagranicy. Te same klucze.
  pricesEn: {
    landing: 210, wizytowka: 320, firmowa: 450, premium: 600, sklep: 650,
    podstrona: 90, animacje: 150, seo: 200, tresci: 120,
    google: 190, opinie: 120, zapytania: 190,
    opieka: 49, zmiany: 35,
    logo: 100, pokoj: 100, rolka: 180, produkt: 220, saas: 270, spot: 450
  }
};
