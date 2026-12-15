/* ORTO (strony internetowe): jedyne miejsce na dane, które zmieniają się bez programisty.
   Ceny, kontakt, formularz, analityka. Po zmianie: python3 sites/orto/build.py (przelicza ceny w HTML dla SEO)
   i python3 design/tools/cache_bust.py sites/
   Puste pole = element się nie pokazuje. */
window.ORTO = {
  name: 'ORTO',
  demo: true, // true = strona robocza (noindex, dane kontaktowe do uzupełnienia)
  contact: {
    email: 'kontakt@orto.studio',      // DO UZUPEŁNIENIA: prawdziwy adres
    phone: '',                         // np. '+48 600 000 000'
    instagram: '',                     // np. 'https://www.instagram.com/orto.studio/' po rejestracji
    city: 'Polska, praca zdalnie i na miejscu',
    hours: 'pon.–pt. 9:00–17:00'
  },
  form: {
    // Web3Forms: darmowy klucz na web3forms.com (klucz publiczny, nie jest sekretem).
    // Pusty = formularz otwiera program pocztowy z gotową wiadomością (mailto).
    web3formsKey: ''
  },
  analytics: {
    // Ładuje się WYŁĄCZNIE po zgodzie „analityczne” w banerze cookies.
    ga4: '',   // np. 'G-XXXXXXX'
    // Ładuje się WYŁĄCZNIE po zgodzie „marketingowe”. Zdarzenie Lead po wysłaniu formularza.
    metaPixel: ''   // np. '123456789012345' (Menedżer zdarzeń Meta)
  },
  // Ceny w zł (zatwierdzony cennik). Klucze: kalkulator i teksty (data-price="...").
  prices: {
    landing: 499, wizytowka: 799, firmowa: 1199, premium: 1899, sklep: 1999,
    podstrona: 80, animacje: 100, seo: 150, tresci: 80,
    opieka: 69, zmiany: 50
  }
};
