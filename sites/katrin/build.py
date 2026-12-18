"""Generator stron Beauty Studio Katrin (PL / RU / UA).
    python sites/katrin/build.py && python design/tools/cache_bust.py sites/
Dane salonu (ceny, godziny, kontakt) są TYLKO w data/salon.js. Teksty stron są niżej w T (trzy języki)."""
import json, os, re
from pathlib import Path
from urllib.parse import quote, urlparse

HERE = Path(__file__).resolve().parent
# Kopia na github.io to demo (noindex). Na domenie buduje workflow cloudflare-katrin.yml: KATRIN_BASE=https://studiokatrin.pl/ KATRIN_LIVE=1
BASE = os.environ.get('KATRIN_BASE', 'https://hator1-full.github.io/hatori/katrin/')
ROOT = urlparse(BASE).path
_raw = (HERE / 'data/salon.js').read_text(encoding='utf-8')
S = json.loads(_raw[_raw.index('{'):_raw.rindex('}') + 1])
DEMO = S['demo'] and os.environ.get('KATRIN_LIVE') != '1'
TEL = re.sub(r'[^\d+]', '', S['phone'])
PHONE_L = S['phone'].replace('+48 ', '')
WA_NUM = TEL.lstrip('+')
LANGS = {'pl': ('', 'pl', 'pl_PL', 'PL'), 'ua': ('ua/', 'uk', 'uk_UA', 'UA'), 'ru': ('ru/', 'ru', 'ru_RU', 'RU')}
PAGES = ['', 'manicure-pedicure/', 'depilacja/', 'kontakt/', 'polityka-prywatnosci/']

# twarda spacja po jednoliterowych słowach: polskie + ukraińskie/rosyjskie (в, з, і, й, к, о, с, у, я, а, и)
NB = re.compile(r'(?<![\wА-яЁёІіЇїЄєҐґąćęłńóśźżĄĆĘŁŃÓŚŹŻ&#;-])([aiouwzAIOUWZвзійкосуяаиВЗІЙКОСУЯАИ]) (?=[\wА-яЁёІіЇїЄєҐґąćęłńóśźżĄĆĘŁŃÓŚŹŻ„«(0-9])')


def nbsp(html):
    parts = re.split(r'(<script[\s\S]*?</script>|<style[\s\S]*?</style>|<[^>]+>)', html)
    return ''.join(p if p.startswith('<') else NB.sub(lambda m: m[1] + '&nbsp;', p) for p in parts)


def zl(p):
    if isinstance(p, list):
        return (' · '.join(map(str, p)) if len(p) == 3 else f'{p[0]}–{p[1]}') + '&nbsp;zł'
    return f'{p}&nbsp;zł'


def low(items):  # cena „od”: pierwsza pozycja listy (podstawowa usługa), dopłaty i ściągnięcia nie liczą się
    p = items[0]['price']
    return p[0] if isinstance(p, list) else p


ARR = '<svg class="arr" viewBox="0 0 20 12" aria-hidden="true"><path d="M0 6h18M13 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
STAR = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L10 14.8l-5.2 2.8 1-5.8L1.5 7.7l5.9-.8z"/></svg>'
STARS = f'<span class="stars" aria-hidden="true">{STAR * 5}</span>'
ICO = {
    'phone': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 3h3l1.5 4-2 1.3a11 11 0 005.6 5.6l1.3-2 4 1.5v3a2 2 0 01-2 2A16 16 0 014.6 5a2 2 0 012-2z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>',
    'wa': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5a9.5 9.5 0 00-8.2 14.3L2.5 21.5l4.8-1.3A9.5 9.5 0 1012 2.5zm5.4 13.3c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7a11.6 11.6 0 01-4.6-4.1c-.4-.5-1-1.6-1-2.8a3 3 0 011-2.3c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.7-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.1.1.6-.1 1.2z" fill="currentColor"/></svg>',
    'ig': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="17.4" cy="6.6" r="1.1" fill="currentColor"/></svg>',
    'pin': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0114 0C19 14.8 12 21 12 21z" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="9.5" r="2.5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>',
}
MARK = '<svg class="mark" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="22.5" fill="none" stroke="currentColor" stroke-width="1.2"/><path d="M18 13v22M18 25.5L30 13M21.8 21.8L31 35" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="square"/></svg>'

# ---------------------------------------------------------------- teksty
T = {
 'pl': {
  'skip': 'Przejdź do treści', 'menu': 'Menu', 'home_aria': 'Beauty Studio Katrin, strona główna',
  'nav': ['Manicure i pedicure', 'Depilacja', 'Kontakt'], 'book': 'Umów wizytę', 'call': 'Zadzwoń',
  'days': ['Pn', 'Wt', 'Śr', 'Cz', 'Pt', 'Sob', 'Nd'], 'closed': 'zamknięte',
  'lang_label': 'Język strony',
  'rating': 'w Google', 'reviews': 'opinii',
  'foot_about': 'Manicure, pedicure, depilacja laserowa i cukrowa w Śremie. Dla kobiet i mężczyzn.',
  'foot_nav': 'Strony', 'foot_contact': 'Kontakt', 'foot_info': 'Informacje', 'privacy': 'Polityka prywatności', 'cookies_set': 'Ustawienia cookies',
  'credit': 'Zdjęcia: prace salonu.',
  'cookie_text': '<b>Pliki cookies.</b> Strona używa tylko niezbędnych. Mapę Google i ewentualne statystyki włączymy wyłącznie za Twoją zgodą.',
  'cookie_more': 'Szczegóły', 'ck_need': 'Niezbędne (zawsze włączone)', 'ck_an': 'Analityczne', 'ck_mk': 'Marketingowe i mapy',
  'ck_all': 'Akceptuję', 'ck_none': 'Odrzucam', 'ck_set': 'Ustawienia', 'ck_save': 'Zapisz wybór',
  'bar_call': 'Zadzwoń', 'bar_book': 'Umów wizytę',
  # strona główna
  'home_title': 'Beauty Studio Katrin Śrem: paznokcie i depilacja laserowa',
  'home_desc': 'Manicure, pedicure, depilacja laserowa i cukrowa w Śremie, ul. Chłapowskiego 33. Jawny cennik, pakiety lasera, także dla mężczyzn. Mówimy po ukraińsku i rosyjsku.',
  'h1a': 'Paznokcie i depilacja laserowa w&nbsp;Śremie', 'h1b': 'dla kobiet i mężczyzn.',
  'lead': 'Manicure, pedicure, laser i pasta cukrowa przy ulicy Chłapowskiego. Rozmawiamy po polsku, ukraińsku i rosyjsku.',
  'svc_h': 'Co robimy', 'svc_tone': 'i za ile.',
  'svc': [
   ('manicure-pedicure/', 'Manicure', 'manicure', 'Klasyczny, hybrydowy, żel i akrylożel. Manicure męski w osobnej cenie.', 'nude'),
   ('manicure-pedicure/#pedicure', 'Pedicure', 'pedicure', 'Kosmetyczny z opracowaniem stóp, hybryda na stopach, wersja męska.', 'pedicure'),
   ('depilacja/', 'Depilacja laserowa', 'laser', 'Dziewięć stref dla kobiet i dwanaście dla mężczyzn. W pakiecie taniej.', 'laser-glowica'),
   ('depilacja/#cukier', 'Depilacja cukrowa', 'sugar', 'Pasta cukrowa usuwa włoski razem z cebulką. Z czasem odrastają słabsze.', 'cukier'),
  ],
  'from': 'od', 'ask_price': 'cena w salonie',
  'men_h': 'Dla mężczyzn: laser i zadbane dłonie.',
  'men_p': 'Plecy, klatka, szyja, pachy. Pełny męski cennik lasera jest na stronie, razem z pakietami. Manicure męski kosztuje 90&nbsp;zł i zajmuje mniej czasu, niż się wydaje.',
  'men_btn': 'Męski cennik lasera', 'before': 'Przed', 'after': 'Po',
  'men_alt': ['Dłonie mężczyzny przed manicure: suche skórki', 'Te same dłonie po manicure męskim'],
  'gal_h': 'Prace z salonu', 'gal_more': 'Więcej na Instagramie',
  'gal_alt': {'bordo': 'Manicure hybrydowy w kolorze bordo, kształt kwadratowy', 'marmur': 'Ciemny brąz z marmurkowym zdobieniem na dwóch paznokciach', 'migdal': 'Przedłużone paznokcie w kształcie migdała z białym frenchem', 'wisnia': 'Wiśniowy manicure z połyskiem, kwadratowe paznokcie', 'nude': 'Manicure nude z delikatnym połyskiem', 'pedicure': 'Pedicure z hybrydą w kolorze grafitu z brokatem', 'hero-french': 'Manicure z brązowym frenchem i paznokciem w kropki', 'cukier': 'Złota pasta cukrowa spływa ze szpatułki do słoika', 'laser-okulary': 'Klientka zakłada okulary ochronne przed zabiegiem laserem', 'laser-ekran': 'Ekran urządzenia do depilacji laserowej w salonie', 'laser-glowica': 'Głowica lasera w dłoni stylistki', 'cukier-miska': 'Pasta cukrowa nabierana szpatułką z podgrzewacza'},
  'facts_h': 'Zanim przyjdziesz',
  'facts': [('Sterylizacja', 'Narzędzia sterylizujemy po każdej klientce. Zawsze, bez wyjątków.'),
            ('Szkolenia', 'Prowadzimy kursy manicure od podstaw, więc pracujemy według tego, czego uczymy.'),
            ('Trzy języki', 'Zapis i zabieg po polsku, ukraińsku albo rosyjsku. Jak Ci wygodniej.'),
            ('5,0 w Google', 'Średnia z opinii klientek i klientów w profilu salonu.')],
  'hours_flex': 'Godziny elastyczne, dopasowane do Twojego zapisu. Zadzwoń albo napisz, a umówimy wygodny termin.',
  'las_h': 'Laser dla kobiet', 'las_tone': 'strefy i pakiety.',
  'las_p': 'Dziewięć stref, od wąsika po całe nogi. Dwie lub trzy strefy w pakiecie wychodzą taniej, a kalkulator sam znajdzie najtańszy zestaw.',
  'las_pack': 'Pakiet', 'las_inst': 'zamiast', 'las_btn': 'Policz swój pakiet', 'las_all': 'Pełny cennik lasera',
  'book_h': 'Jak się umówić', 'book_p': 'Zadzwoń albo napisz, na co chcesz przyjść i kiedy Ci pasuje. Godzinę dopasujemy do Ciebie.',
  'book_form': 'Formularz zapisu',
  'faq_h': 'Częste pytania',
  'faq_q': ['Jak przygotować się do lasera?', 'Ile zabiegów laserem potrzeba?', 'Kiedy najlepiej zacząć laser?', 'Czy są przeciwwskazania?', 'Czy mogę przyjść bez zapisu?'],
  'faq_walkin': 'Lepiej się zapisać, bo godziny ustalamy pod konkretne wizyty. Zadzwoń albo napisz, a dobierzemy termin.',
  'visit_h': 'Gdzie jesteśmy', 'route': 'Wyznacz trasę', 'hours': 'Godziny',
  # manicure
  'mani_title': 'Manicure i pedicure Śrem: hybryda, żel, cennik | Katrin',
  'mani_desc': 'Manicure hybrydowy 140 zł, żel i akrylożel od 160 zł, manicure męski 90 zł, pedicure kosmetyczny 150 zł. Pełny cennik Beauty Studio Katrin w Śremie.',
  'mani_h1a': 'Manicure i pedicure', 'mani_h1b': 'hybryda, żel, french, wersja męska.',
  'mani_lead': 'Pełny cennik poniżej. Przy żelu cena zależy od długości paznokci: S, M albo L.',
  'pick_h': 'Który manicure wybrać?',
  'pick': [('Klasyczny', 'Opracowanie skórek i kształtu, zwykły lakier albo odżywka.', 'około tygodnia', 80),
           ('Hybrydowy', 'Lakier utwardzany lampą na naturalnej płytce. Nie odpryskuje, mocno błyszczy.', '2–3 tygodnie', 140),
           ('Żel lub akrylożel', 'Wzmocnienie albo przedłużenie płytki. Potem uzupełnienie co kilka tygodni.', '3–4 tygodnie', 160)],
  'pick_last': 'trzyma się', 'price_l': 'cena',
  'list_mani': 'Manicure', 'list_add': 'Dodatki i naprawy', 'list_pedi': 'Pedicure',
  'men_mani_h': 'Manicure męski', 'men_mani_p': 'Skórki, kształt, matowe wykończenie bez połysku. Dłonie wyglądają zadbanie, nikt nie zauważy, że to manicure.',
  'gal2_h': 'Ostatnie prace',
  # depilacja
  'dep_title': 'Depilacja laserowa Śrem: cennik kobiety i mężczyźni | Katrin',
  'dep_desc': 'Laser w Śremie: pachy 130 zł, bikini od 150 zł, nogi całe 370 zł, pakiety do 820 zł. Męski cennik: plecy, klatka, szyja. Kalkulator pakietów i depilacja cukrowa.',
  'dep_h1a': 'Depilacja laserowa', 'dep_h1b': 'dla kobiet i mężczyzn, z jawnym cennikiem.',
  'dep_lead': 'Zaznacz strefy w kalkulatorze, a sam dobierze najtańsze połączenie pakietów.',
  'calc_h': 'Kalkulator stref', 'women': 'Kobiety', 'men': 'Mężczyźni',
  'calc_hint': 'Zaznacz strefy',
  'women_list': 'Kobiety: strefy', 'women_pack': 'Kobiety: pakiety', 'men_list': 'Mężczyźni: strefy', 'men_pack': 'Mężczyźni: pakiety',
  'price_note': 'Cena za jeden zabieg. Pakiet to kilka stref na jednej wizycie.',
  'prep_h': 'Jak się przygotować',
  'prep': ['Dzień przed zabiegiem ogol strefę maszynką. Przez 4 tygodnie przed laserem nie używaj wosku ani pasty.',
           'Dwa tygodnie przed i po zabiegu unikaj opalania i solarium.',
           'Efekt daje seria kilku zabiegów w odstępach kilku tygodni. Ile dokładnie, powiemy na pierwszej wizycie.',
           'Przed pierwszym zabiegiem pytamy o przeciwwskazania, na przykład ciążę, świeżą opaleniznę czy leki.'],
  'season': 'Jesień i zima to najlepszy moment na start: mniej słońca, łatwiej utrzymać przerwy.',
  'sugar_h': 'Depilacja pastą cukrową',
  'sugar_p': 'Pasta z cukru, wody i soku z cytryny. Nakładamy ją pod włos i zdejmujemy z jego wzrostem, dlatego włoski wychodzą z cebulką, a skóra jest mniej podrażniona. Przy regularnych zabiegach włoski odrastają słabsze i delikatniejsze.',
  'sugar_price': 'Cenę strefy podamy przez telefon albo w wiadomości.',
  # kontakt
  'kon_title': 'Kontakt i zapisy: Beauty Studio Katrin, Śrem',
  'kon_desc': 'Zapisz się na manicure, pedicure lub depilację w Śremie: telefon 796 764 501, WhatsApp, SMS. Ul. Dezyderego Chłapowskiego 33, 63-100 Śrem.',
  'kon_h1a': 'Kontakt i zapisy', 'kon_h1b': 'telefon, SMS albo WhatsApp.',
  'form_h': 'Napisz, na co chcesz się zapisać',
  'f_service': 'Usługa', 'f_day': 'Kiedy', 'f_time': 'Pora dnia', 'f_name': 'Imię', 'f_note': 'Uwagi (opcjonalnie)',
  'f_choose': 'Wybierz usługę', 'f_other': 'Inna usługa / pytanie',
  'f_days': ['Najbliższy wolny termin', 'Poniedziałek', 'Wtorek', 'Środa', 'Czwartek', 'Piątek', 'Sobota'],
  'f_times': ['Obojętnie', 'Rano', 'W południe', 'Po południu'],
  'f_preview': 'Twoja wiadomość', 'f_wa': 'Wyślij przez WhatsApp', 'f_sms': 'Wyślij SMS',
  'f_info': 'Wiadomość otworzy się w Twojej aplikacji. Nic nie wysyłamy bez Ciebie, termin potwierdzimy w odpowiedzi.',
  'map_h': 'Mapa', 'map_btn': 'Pokaż mapę Google', 'map_note': 'Mapa ładuje się z serwerów Google, dlatego pokażemy ją dopiero po kliknięciu.',
  'review_btn': 'Wystaw opinię w Google',
  # polityka
  'pol_title': 'Polityka prywatności | Beauty Studio Katrin',
  'pol_desc': 'Jak Beauty Studio Katrin w Śremie przetwarza dane osobowe i jakich plików cookies używa strona.',
  'pol_h1': 'Polityka prywatności',
  'pol': [('Administrator', 'Administratorem danych jest Beauty Studio Katrin, {addr}, tel. {tel}.'),
          ('Jakie dane i po co', 'Strona nie ma formularza wysyłanego na serwer. Gdy piszesz SMS lub przez WhatsApp, Twoje imię, numer i treść wiadomości trafiają do salonu przez Twojego operatora albo komunikator. Używamy ich tylko do umówienia wizyty i kontaktu w jej sprawie (art. 6 ust. 1 lit. b RODO).'),
          ('Jak długo', 'Wiadomości trzymamy tak długo, jak to potrzebne do obsługi wizyty i rozliczeń, a potem je usuwamy.'),
          ('Cookies', 'Strona zapisuje w przeglądarce tylko Twój wybór w banerze cookies (localStorage). Mapa Google ładuje się dopiero po kliknięciu i zgodzie na kategorię „marketingowe i mapy”; wtedy Google może zapisać własne pliki cookies. Zgodę zmienisz w każdej chwili linkiem „Ustawienia cookies” w stopce.'),
          ('Twoje prawa', 'Masz prawo dostępu do swoich danych, ich poprawienia, usunięcia, ograniczenia przetwarzania, przeniesienia i sprzeciwu, a także skargi do Prezesa UODO (ul. Stawki 2, 00-193 Warszawa).'),
          ('Zewnętrzne serwisy', 'Linki do Instagrama, WhatsAppa i Map Google prowadzą do serwisów, które mają własne zasady prywatności.')],
  'nf_title': 'Nie ma takiej strony | Beauty Studio Katrin', 'nf_h1': 'Tej strony nie ma.', 'nf_p': 'Możliwe, że adres się zmienił. Wróć na stronę główną albo zadzwoń.', 'nf_btn': 'Strona główna',
 },
 'ru': {
  'skip': 'Перейти к содержанию', 'menu': 'Меню', 'home_aria': 'Beauty Studio Katrin, главная страница',
  'nav': ['Маникюр и педикюр', 'Эпиляция', 'Контакты'], 'book': 'Записаться', 'call': 'Позвонить',
  'days': ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс'], 'closed': 'выходной',
  'lang_label': 'Язык сайта',
  'rating': 'в Google', 'reviews': 'отзывов',
  'foot_about': 'Маникюр, педикюр, лазерная эпиляция и шугаринг в Шреме. Для женщин и мужчин.',
  'foot_nav': 'Страницы', 'foot_contact': 'Контакты', 'foot_info': 'Информация', 'privacy': 'Политика конфиденциальности', 'cookies_set': 'Настройки cookies',
  'credit': 'Фото: работы салона.',
  'cookie_text': '<b>Файлы cookies.</b> Сайт использует только необходимые. Карту Google и статистику включим только с вашего согласия.',
  'cookie_more': 'Подробнее', 'ck_need': 'Необходимые (всегда включены)', 'ck_an': 'Аналитические', 'ck_mk': 'Маркетинговые и карты',
  'ck_all': 'Принимаю', 'ck_none': 'Отказываюсь', 'ck_set': 'Настройки', 'ck_save': 'Сохранить выбор',
  'bar_call': 'Позвонить', 'bar_book': 'Записаться',
  'home_title': 'Beauty Studio Katrin, Шрем: маникюр и лазерная эпиляция',
  'home_desc': 'Маникюр, педикюр, лазерная эпиляция и шугаринг в Шреме, ul. Chłapowskiego 33. Открытый прайс, пакеты лазера, отдельный прайс для мужчин. Говорим по-русски.',
  'h1a': 'Ногти и лазерная эпиляция в&nbsp;Шреме', 'h1b': 'для женщин и мужчин.',
  'lead': 'Маникюр, педикюр, лазер и сахарная паста на улице Хлаповского. Говорим по-польски, по-украински и по-русски.',
  'svc_h': 'Что мы делаем', 'svc_tone': 'и сколько это стоит.',
  'svc': [
   ('manicure-pedicure/', 'Маникюр', 'manicure', 'Классический, гель-лак, гель и акригель. Мужской маникюр по отдельной цене.', 'nude'),
   ('manicure-pedicure/#pedicure', 'Педикюр', 'pedicure', 'Косметический с обработкой стоп, гель-лак на ногах, мужской педикюр.', 'pedicure'),
   ('depilacja/', 'Лазерная эпиляция', 'laser', 'Девять зон для женщин и двенадцать для мужчин. Пакетом дешевле.', 'laser-glowica'),
   ('depilacja/#cukier', 'Шугаринг', 'sugar', 'Сахарная паста удаляет волоски вместе с луковицей. Со временем они растут слабее.', 'cukier'),
  ],
  'from': 'от', 'ask_price': 'цена в салоне',
  'men_h': 'Для мужчин: лазер и ухоженные руки.',
  'men_p': 'Спина, грудь, шея, подмышки. Полный мужской прайс лазера есть на сайте, вместе с пакетами. Мужской маникюр стоит 90&nbsp;zł и занимает меньше времени, чем кажется.',
  'men_btn': 'Мужской прайс лазера', 'before': 'До', 'after': 'После',
  'men_alt': ['Мужские руки до маникюра: сухая кутикула', 'Те же руки после мужского маникюра'],
  'gal_h': 'Работы салона', 'gal_more': 'Больше в Instagram',
  'gal_alt': {'bordo': 'Маникюр гель-лаком цвета бордо, квадратная форма', 'marmur': 'Тёмно-коричневый маникюр с мраморным дизайном', 'migdal': 'Нарощенные ногти миндальной формы с белым френчем', 'wisnia': 'Вишнёвый глянцевый маникюр, квадратные ногти', 'nude': 'Нюдовый маникюр с лёгким блеском', 'pedicure': 'Педикюр с гель-лаком цвета графит с блёстками', 'hero-french': 'Маникюр с коричневым френчем и ногтем в горошек', 'cukier': 'Золотистая сахарная паста стекает со шпателя', 'laser-okulary': 'Клиентка надевает защитные очки перед лазером', 'laser-ekran': 'Экран аппарата для лазерной эпиляции в салоне', 'laser-glowica': 'Насадка лазера в руке мастера', 'cukier-miska': 'Сахарная паста на шпателе над нагревателем'},
  'facts_h': 'Перед визитом',
  'facts': [('Стерилизация', 'Инструменты стерилизуем после каждой клиентки. Всегда, без исключений.'),
            ('Обучение', 'Мы ведём курсы маникюра с нуля и работаем так же, как учим.'),
            ('Три языка', 'Запись и процедура на польском, украинском или русском. Как вам удобнее.'),
            ('5,0 в Google', 'Средняя оценка клиенток и клиентов в профиле салона.')],
  'hours_flex': 'Гибкий график: время подбираем под вашу запись. Позвоните или напишите, и мы договоримся.',
  'las_h': 'Лазер для женщин', 'las_tone': 'зоны и пакеты.',
  'las_p': 'Девять зон, от усиков до ног целиком. Две или три зоны в пакете выходят дешевле, а калькулятор сам найдёт самый выгодный набор.',
  'las_pack': 'Пакет', 'las_inst': 'вместо', 'las_btn': 'Посчитать пакет', 'las_all': 'Полный прайс лазера',
  'book_h': 'Как записаться', 'book_p': 'Позвоните или напишите, на какую услугу и когда вам удобно. Время подберём под вас.',
  'book_form': 'Форма записи',
  'faq_h': 'Частые вопросы',
  'faq_q': ['Как подготовиться к лазеру?', 'Сколько нужно процедур лазером?', 'Когда лучше начинать лазер?', 'Есть ли противопоказания?', 'Можно прийти без записи?'],
  'faq_walkin': 'Лучше записаться: время мы назначаем под конкретные визиты. Позвоните или напишите, и подберём день.',
  'visit_h': 'Где мы находимся', 'route': 'Проложить маршрут', 'hours': 'Время работы',
  'mani_title': 'Маникюр и педикюр в Шреме: гель-лак, гель, цены | Katrin',
  'mani_desc': 'Маникюр с гель-лаком 140 zł, гель и акригель от 160 zł, мужской маникюр 90 zł, косметический педикюр 150 zł. Полный прайс Beauty Studio Katrin в Шреме.',
  'mani_h1a': 'Маникюр и педикюр', 'mani_h1b': 'гель-лак, гель, френч, мужской маникюр.',
  'mani_lead': 'Полный прайс ниже. У геля цена зависит от длины ногтей: S, M или L.',
  'pick_h': 'Какой маникюр выбрать?',
  'pick': [('Классический', 'Обработка кутикулы и формы, обычный лак или укрепляющее средство.', 'около недели', 80),
           ('Гель-лак', 'Лак, который сушится в лампе, на натуральном ногте. Не скалывается, сильно блестит.', '2–3 недели', 140),
           ('Гель или акригель', 'Укрепление или наращивание ногтя. Потом коррекция раз в несколько недель.', '3–4 недели', 160)],
  'pick_last': 'держится', 'price_l': 'цена',
  'list_mani': 'Маникюр', 'list_add': 'Дополнительно и ремонт', 'list_pedi': 'Педикюр',
  'men_mani_h': 'Мужской маникюр', 'men_mani_p': 'Кутикула, форма, матовое покрытие без блеска. Руки выглядят ухоженно, а маникюр никто не заметит.',
  'gal2_h': 'Последние работы',
  'dep_title': 'Лазерная эпиляция в Шреме: цены для женщин и мужчин | Katrin',
  'dep_desc': 'Лазер в Шреме: подмышки 130 zł, бикини от 150 zł, ноги полностью 370 zł, пакеты до 820 zł. Мужской прайс: спина, грудь, шея. Калькулятор пакетов и шугаринг.',
  'dep_h1a': 'Лазерная эпиляция', 'dep_h1b': 'для женщин и мужчин, с открытыми ценами.',
  'dep_lead': 'Отметьте зоны в калькуляторе, и он сам подберёт самое выгодное сочетание пакетов.',
  'calc_h': 'Калькулятор зон', 'women': 'Женщины', 'men': 'Мужчины',
  'calc_hint': 'Отметьте зоны',
  'women_list': 'Женщины: зоны', 'women_pack': 'Женщины: пакеты', 'men_list': 'Мужчины: зоны', 'men_pack': 'Мужчины: пакеты',
  'price_note': 'Цена за одну процедуру. Пакет: несколько зон за один визит.',
  'prep_h': 'Как подготовиться',
  'prep': ['За день до процедуры побрейте зону станком. За 4 недели до лазера не используйте воск и пасту.',
           'За две недели до и после процедуры не загорайте и не ходите в солярий.',
           'Результат даёт курс из нескольких процедур с перерывами в несколько недель. Сколько именно, скажем на первом визите.',
           'Перед первой процедурой спрашиваем о противопоказаниях: беременность, свежий загар, лекарства.'],
  'season': 'Осень и зима — лучшее время начать: меньше солнца, проще выдерживать перерывы.',
  'sugar_h': 'Шугаринг: сахарная паста',
  'sugar_p': 'Паста из сахара, воды и лимонного сока. Наносим против роста волос и снимаем по росту, поэтому волоски выходят с луковицей, а кожа меньше раздражается. При регулярных процедурах волоски растут слабее и тоньше.',
  'sugar_price': 'Цену зоны скажем по телефону или в сообщении.',
  'kon_title': 'Контакты и запись: Beauty Studio Katrin, Шрем',
  'kon_desc': 'Запись на маникюр, педикюр или эпиляцию в Шреме: телефон 796 764 501, WhatsApp, SMS. Ul. Dezyderego Chłapowskiego 33, 63-100 Śrem.',
  'kon_h1a': 'Контакты и запись', 'kon_h1b': 'телефон, SMS или WhatsApp.',
  'form_h': 'Напишите, на что хотите записаться',
  'f_service': 'Услуга', 'f_day': 'Когда', 'f_time': 'Время дня', 'f_name': 'Имя', 'f_note': 'Комментарий (необязательно)',
  'f_choose': 'Выберите услугу', 'f_other': 'Другая услуга / вопрос',
  'f_days': ['Ближайшее свободное время', 'Понедельник', 'Вторник', 'Среда', 'Четверг', 'Пятница', 'Суббота'],
  'f_times': ['Не важно', 'Утром', 'Днём', 'После обеда'],
  'f_preview': 'Ваше сообщение', 'f_wa': 'Отправить в WhatsApp', 'f_sms': 'Отправить SMS',
  'f_info': 'Сообщение откроется в вашем приложении. Без вас ничего не отправится, время подтвердим в ответе.',
  'map_h': 'Карта', 'map_btn': 'Показать карту Google', 'map_note': 'Карта загружается с серверов Google, поэтому покажем её только после нажатия.',
  'review_btn': 'Оставить отзыв в Google',
  'pol_title': 'Политика конфиденциальности | Beauty Studio Katrin',
  'pol_desc': 'Как Beauty Studio Katrin в Шреме обрабатывает персональные данные и какие cookies использует сайт.',
  'pol_h1': 'Политика конфиденциальности',
  'pol': [('Администратор', 'Администратор данных: Beauty Studio Katrin, {addr}, тел. {tel}.'),
          ('Какие данные и зачем', 'На сайте нет формы, которая отправляет данные на сервер. Когда вы пишете SMS или в WhatsApp, имя, номер и текст сообщения приходят в салон через вашего оператора или мессенджер. Используем их только для записи и связи по визиту (ст. 6 п. 1 б RODO/GDPR).'),
          ('Как долго', 'Сообщения храним, пока они нужны для визита и расчётов, затем удаляем.'),
          ('Cookies', 'Сайт сохраняет в браузере только ваш выбор в баннере cookies (localStorage). Карта Google загружается только после нажатия и согласия на категорию «маркетинговые и карты»; тогда Google может сохранить свои cookies. Изменить согласие можно ссылкой «Настройки cookies» внизу страницы.'),
          ('Ваши права', 'Вы можете получить доступ к своим данным, исправить, удалить их, ограничить обработку, перенести данные и возразить против обработки, а также подать жалобу в UODO (ul. Stawki 2, 00-193 Warszawa).'),
          ('Внешние сервисы', 'Ссылки на Instagram, WhatsApp и Google Карты ведут на сервисы со своими правилами конфиденциальности.')],
  'nf_title': 'Страница не найдена | Beauty Studio Katrin', 'nf_h1': 'Такой страницы нет.', 'nf_p': 'Возможно, адрес изменился.', 'nf_btn': 'На главную',
 },
 'ua': {
  'skip': 'Перейти до змісту', 'menu': 'Меню', 'home_aria': 'Beauty Studio Katrin, головна сторінка',
  'nav': ['Манікюр і педикюр', 'Епіляція', 'Контакти'], 'book': 'Записатися', 'call': 'Зателефонувати',
  'days': ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Нд'], 'closed': 'вихідний',
  'lang_label': 'Мова сайту',
  'rating': 'у Google', 'reviews': 'відгуків',
  'foot_about': 'Манікюр, педикюр, лазерна епіляція та шугаринг у Шремі. Для жінок і чоловіків.',
  'foot_nav': 'Сторінки', 'foot_contact': 'Контакти', 'foot_info': 'Інформація', 'privacy': 'Політика конфіденційності', 'cookies_set': 'Налаштування cookies',
  'credit': 'Фото: роботи салону.',
  'cookie_text': '<b>Файли cookies.</b> Сайт використовує лише необхідні. Карту Google і статистику ввімкнемо тільки за вашою згодою.',
  'cookie_more': 'Детальніше', 'ck_need': 'Необхідні (завжди ввімкнені)', 'ck_an': 'Аналітичні', 'ck_mk': 'Маркетингові та карти',
  'ck_all': 'Приймаю', 'ck_none': 'Відмовляюся', 'ck_set': 'Налаштування', 'ck_save': 'Зберегти вибір',
  'bar_call': 'Подзвонити', 'bar_book': 'Записатися',
  'home_title': 'Beauty Studio Katrin, Шрем: манікюр і лазерна епіляція',
  'home_desc': 'Манікюр, педикюр, лазерна епіляція та шугаринг у Шремі, ul. Chłapowskiego 33. Відкритий прайс, пакети лазера, окремий прайс для чоловіків. Говоримо українською.',
  'h1a': 'Нігті та лазерна епіляція у&nbsp;Шремі', 'h1b': 'для жінок і чоловіків.',
  'lead': 'Манікюр, педикюр, лазер і цукрова паста на вулиці Хлаповського. Говоримо польською, українською та російською.',
  'svc_h': 'Що ми робимо', 'svc_tone': 'і скільки це коштує.',
  'svc': [
   ('manicure-pedicure/', 'Манікюр', 'manicure', 'Класичний, гель-лак, гель і акригель. Чоловічий манікюр за окремою ціною.', 'nude'),
   ('manicure-pedicure/#pedicure', 'Педикюр', 'pedicure', 'Косметичний з обробкою стоп, гель-лак на ногах, чоловічий педикюр.', 'pedicure'),
   ('depilacja/', 'Лазерна епіляція', 'laser', 'Дев’ять зон для жінок і дванадцять для чоловіків. Пакетом дешевше.', 'laser-glowica'),
   ('depilacja/#cukier', 'Шугаринг', 'sugar', 'Цукрова паста видаляє волосинки разом із цибулиною. З часом вони ростуть слабшими.', 'cukier'),
  ],
  'from': 'від', 'ask_price': 'ціна в салоні',
  'men_h': 'Для чоловіків: лазер і доглянуті руки.',
  'men_p': 'Спина, груди, шия, пахви. Повний чоловічий прайс лазера є на сайті, разом із пакетами. Чоловічий манікюр коштує 90&nbsp;zł і триває менше, ніж здається.',
  'men_btn': 'Чоловічий прайс лазера', 'before': 'До', 'after': 'Після',
  'men_alt': ['Чоловічі руки до манікюру: суха кутикула', 'Ті самі руки після чоловічого манікюру'],
  'gal_h': 'Роботи салону', 'gal_more': 'Більше в Instagram',
  'gal_alt': {'bordo': 'Манікюр гель-лаком кольору бордо, квадратна форма', 'marmur': 'Темно-коричневий манікюр з мармуровим дизайном', 'migdal': 'Нарощені нігті мигдалеподібної форми з білим френчем', 'wisnia': 'Вишневий глянцевий манікюр, квадратні нігті', 'nude': 'Нюдовий манікюр з легким блиском', 'pedicure': 'Педикюр з гель-лаком кольору графіт з блискітками', 'hero-french': 'Манікюр з коричневим френчем і нігтем у горошок', 'cukier': 'Золотава цукрова паста стікає зі шпателя', 'laser-okulary': 'Клієнтка вдягає захисні окуляри перед лазером', 'laser-ekran': 'Екран апарата для лазерної епіляції в салоні', 'laser-glowica': 'Насадка лазера в руці майстрині', 'cukier-miska': 'Цукрова паста на шпателі над нагрівачем'},
  'facts_h': 'Перед візитом',
  'facts': [('Стерилізація', 'Інструменти стерилізуємо після кожної клієнтки. Завжди, без винятків.'),
            ('Навчання', 'Ми ведемо курси манікюру з нуля і працюємо так само, як навчаємо.'),
            ('Три мови', 'Запис і процедура польською, українською або російською. Як вам зручніше.'),
            ('5,0 у Google', 'Середня оцінка клієнток і клієнтів у профілі салону.')],
  'hours_flex': 'Гнучкий графік: час підбираємо під ваш запис. Зателефонуйте або напишіть, і ми домовимося.',
  'las_h': 'Лазер для жінок', 'las_tone': 'зони і пакети.',
  'las_p': 'Дев’ять зон, від вусиків до ніг повністю. Дві або три зони в пакеті виходять дешевше, а калькулятор сам знайде найвигідніший набір.',
  'las_pack': 'Пакет', 'las_inst': 'замість', 'las_btn': 'Порахувати пакет', 'las_all': 'Повний прайс лазера',
  'book_h': 'Як записатися', 'book_p': 'Зателефонуйте або напишіть, на яку послугу і коли вам зручно. Час підберемо під вас.',
  'book_form': 'Форма запису',
  'faq_h': 'Часті питання',
  'faq_q': ['Як підготуватися до лазера?', 'Скільки потрібно процедур лазером?', 'Коли краще починати лазер?', 'Чи є протипоказання?', 'Можна прийти без запису?'],
  'faq_walkin': 'Краще записатися: час ми призначаємо під конкретні візити. Зателефонуйте або напишіть, і підберемо день.',
  'visit_h': 'Де ми знаходимося', 'route': 'Прокласти маршрут', 'hours': 'Час роботи',
  'mani_title': 'Манікюр і педикюр у Шремі: гель-лак, гель, ціни | Katrin',
  'mani_desc': 'Манікюр з гель-лаком 140 zł, гель і акригель від 160 zł, чоловічий манікюр 90 zł, косметичний педикюр 150 zł. Повний прайс Beauty Studio Katrin у Шремі.',
  'mani_h1a': 'Манікюр і педикюр', 'mani_h1b': 'гель-лак, гель, френч, чоловічий манікюр.',
  'mani_lead': 'Повний прайс нижче. У гелю ціна залежить від довжини нігтів: S, M або L.',
  'pick_h': 'Який манікюр обрати?',
  'pick': [('Класичний', 'Обробка кутикули та форми, звичайний лак або зміцнювач.', 'близько тижня', 80),
           ('Гель-лак', 'Лак, що висихає в лампі, на натуральному нігті. Не відколюється, гарно блищить.', '2–3 тижні', 140),
           ('Гель або акригель', 'Зміцнення або нарощування нігтя. Потім корекція раз на кілька тижнів.', '3–4 тижні', 160)],
  'pick_last': 'тримається', 'price_l': 'ціна',
  'list_mani': 'Манікюр', 'list_add': 'Додатково та ремонт', 'list_pedi': 'Педикюр',
  'men_mani_h': 'Чоловічий манікюр', 'men_mani_p': 'Кутикула, форма, матове покриття без блиску. Руки виглядають доглянуто, а манікюру ніхто не помітить.',
  'gal2_h': 'Останні роботи',
  'dep_title': 'Лазерна епіляція у Шремі: ціни для жінок і чоловіків | Katrin',
  'dep_desc': 'Лазер у Шремі: пахви 130 zł, бікіні від 150 zł, ноги повністю 370 zł, пакети до 820 zł. Чоловічий прайс: спина, груди, шия. Калькулятор пакетів і шугаринг.',
  'dep_h1a': 'Лазерна епіляція', 'dep_h1b': 'для жінок і чоловіків, з відкритими цінами.',
  'dep_lead': 'Позначте зони в калькуляторі, і він сам підбере найвигідніше поєднання пакетів.',
  'calc_h': 'Калькулятор зон', 'women': 'Жінки', 'men': 'Чоловіки',
  'calc_hint': 'Позначте зони',
  'women_list': 'Жінки: зони', 'women_pack': 'Жінки: пакети', 'men_list': 'Чоловіки: зони', 'men_pack': 'Чоловіки: пакети',
  'price_note': 'Ціна за одну процедуру. Пакет: кілька зон за один візит.',
  'prep_h': 'Як підготуватися',
  'prep': ['За день до процедури поголіть зону станком. За 4 тижні до лазера не використовуйте віск і пасту.',
           'За два тижні до і після процедури не засмагайте і не ходіть у солярій.',
           'Результат дає курс із кількох процедур з перервами в кілька тижнів. Скільки саме, скажемо на першому візиті.',
           'Перед першою процедурою питаємо про протипоказання: вагітність, свіжа засмага, ліки.'],
  'season': 'Осінь і зима — найкращий час почати: менше сонця, легше витримати перерви.',
  'sugar_h': 'Шугаринг: цукрова паста',
  'sugar_p': 'Паста з цукру, води та лимонного соку. Наносимо проти росту волосся і знімаємо за ростом, тому волосинки виходять із цибулиною, а шкіра менше подразнюється. При регулярних процедурах волосинки ростуть слабшими й тоншими.',
  'sugar_price': 'Ціну зони скажемо телефоном або в повідомленні.',
  'kon_title': 'Контакти і запис: Beauty Studio Katrin, Шрем',
  'kon_desc': 'Запис на манікюр, педикюр або епіляцію у Шремі: телефон 796 764 501, WhatsApp, SMS. Ul. Dezyderego Chłapowskiego 33, 63-100 Śrem.',
  'kon_h1a': 'Контакти і запис', 'kon_h1b': 'телефон, SMS або WhatsApp.',
  'form_h': 'Напишіть, на що хочете записатися',
  'f_service': 'Послуга', 'f_day': 'Коли', 'f_time': 'Час дня', 'f_name': 'Ім’я', 'f_note': 'Коментар (необов’язково)',
  'f_choose': 'Оберіть послугу', 'f_other': 'Інша послуга / питання',
  'f_days': ['Найближчий вільний час', 'Понеділок', 'Вівторок', 'Середа', 'Четвер', 'П’ятниця', 'Субота'],
  'f_times': ['Неважливо', 'Зранку', 'Вдень', 'Після обіду'],
  'f_preview': 'Ваше повідомлення', 'f_wa': 'Надіслати у WhatsApp', 'f_sms': 'Надіслати SMS',
  'f_info': 'Повідомлення відкриється у вашому застосунку. Без вас нічого не надішлеться, час підтвердимо у відповіді.',
  'map_h': 'Карта', 'map_btn': 'Показати карту Google', 'map_note': 'Карта завантажується з серверів Google, тому покажемо її лише після натискання.',
  'review_btn': 'Залишити відгук у Google',
  'pol_title': 'Політика конфіденційності | Beauty Studio Katrin',
  'pol_desc': 'Як Beauty Studio Katrin у Шремі обробляє персональні дані та які cookies використовує сайт.',
  'pol_h1': 'Політика конфіденційності',
  'pol': [('Адміністратор', 'Адміністратор даних: Beauty Studio Katrin, {addr}, тел. {tel}.'),
          ('Які дані і навіщо', 'На сайті немає форми, яка надсилає дані на сервер. Коли ви пишете SMS або у WhatsApp, ім’я, номер і текст повідомлення приходять у салон через вашого оператора чи месенджер. Використовуємо їх лише для запису та зв’язку щодо візиту (ст. 6 п. 1 б RODO/GDPR).'),
          ('Як довго', 'Повідомлення зберігаємо, поки вони потрібні для візиту та розрахунків, потім видаляємо.'),
          ('Cookies', 'Сайт зберігає в браузері лише ваш вибір у банері cookies (localStorage). Карта Google завантажується тільки після натискання і згоди на категорію «маркетингові та карти»; тоді Google може зберегти власні cookies. Змінити згоду можна посиланням «Налаштування cookies» унизу сторінки.'),
          ('Ваші права', 'Ви можете отримати доступ до своїх даних, виправити, видалити їх, обмежити обробку, перенести дані та заперечити проти обробки, а також подати скаргу до UODO (ul. Stawki 2, 00-193 Warszawa).'),
          ('Зовнішні сервіси', 'Посилання на Instagram, WhatsApp і Google Карти ведуть на сервіси з власними правилами конфіденційності.')],
  'nf_title': 'Сторінку не знайдено | Beauty Studio Katrin', 'nf_h1': 'Такої сторінки немає.', 'nf_p': 'Можливо, адреса змінилася.', 'nf_btn': 'На головну',
 },
}
# teksty dla skryptu (kalkulator, formularz)
JS = {
 'pl': {'sum': 'Osobno', 'best': 'Z pakietem', 'save': 'Oszczędzasz', 'none': 'Zaznacz co najmniej jedną strefę.', 'go': 'Zapisz się na te strefy', 'zones': 'Wybrane strefy', 'laser': 'Depilacja laserowa',
        'hello': 'Dzień dobry, chcę umówić wizytę.', 'svc': 'Usługa', 'when': 'Termin', 'name': 'Imię', 'note': 'Uwagi', 'err_svc': 'Wybierz usługę.', 'err_name': 'Wpisz imię.', 'pack': 'pakiet'},
 'ru': {'sum': 'По отдельности', 'best': 'С пакетом', 'save': 'Экономия', 'none': 'Отметьте хотя бы одну зону.', 'go': 'Записаться на эти зоны', 'zones': 'Выбрано зон', 'laser': 'Лазерная эпиляция',
        'hello': 'Здравствуйте! Хочу записаться.', 'svc': 'Услуга', 'when': 'Время', 'name': 'Имя', 'note': 'Комментарий', 'err_svc': 'Выберите услугу.', 'err_name': 'Введите имя.', 'pack': 'пакет'},
 'ua': {'sum': 'Окремо', 'best': 'З пакетом', 'save': 'Економія', 'none': 'Позначте хоча б одну зону.', 'go': 'Записатися на ці зони', 'zones': 'Обрано зон', 'laser': 'Лазерна епіляція',
        'hello': 'Добрий день! Хочу записатися.', 'svc': 'Послуга', 'when': 'Час', 'name': 'Ім’я', 'note': 'Коментар', 'err_svc': 'Оберіть послугу.', 'err_name': 'Введіть ім’я.', 'pack': 'пакет'},
}
ADDR = f"{S['street']}, {S['postcode']} {S['city']}"


def hours_html(L, cls='hours'):
    t = T[L]; rows = []; i = 0; H = S['hours']
    if S.get('hours_flexible'):
        return f'<p class="hours-flex">{t["hours_flex"]}</p>'
    while i < 7:
        j = i
        while j + 1 < 7 and H[j + 1][1:] == H[i][1:]:
            j += 1
        d = t['days'][i] + ('–' + t['days'][j] if j > i else '')
        v = f'{H[i][1].lstrip("0")}–{H[i][2].lstrip("0")}' if H[i][1] else t['closed']
        rows.append(f'<div><dt>{d}</dt><dd>{v}</dd></div>')
        i = j + 1
    return f'<dl class="{cls}">{"".join(rows)}</dl>'


def pic(name, alt, r, cls='ph', w=1080, h=1350, lazy=True, sizes='(max-width:800px) 100vw, 50vw'):
    return (f'<picture class="{cls}"><source media="(max-width:720px)" srcset="{r}img/{name}-m.webp">'
            f'<img src="{r}img/{name}.webp" alt="{alt}" width="{w}" height="{h}"{" loading=lazy decoding=async" if lazy else " fetchpriority=high"}></picture>')


def plist(items, L, cls='plist', ids=False):
    rows = ''.join(f'<li><span>{i[L]}</span><b>{zl(i["price"])}</b></li>' for i in items)
    return f'<ul class="{cls}">{rows}</ul>'


def packs(zones, pk, L):
    n = {z['id']: z[L] for z in zones}
    return ''.join(f'<li><span>{" + ".join(n[z] for z in p["zones"])}</span><b>{zl(p["price"])}</b></li>' for p in pk)


def rating(t):
    r = S['rating']
    return f'<a class="rate" href="{S["google_maps"]}" target="_blank" rel="noopener">{STARS}<b>{r["value"]}</b> {t["rating"]} · {r["count"]} {t["reviews"]}</a>'


# ---------------------------------------------------------------- szkielet
def page(L, path, title, desc, body, cls=''):
    pre, hl, og, _ = LANGS[L]
    t = T[L]
    r = '../' * (pre + path).count('/')
    url = BASE + pre + path
    nav_paths = ['manicure-pedicure/', 'depilacja/', 'kontakt/']
    nav = ''.join(f'<a href="{r}{pre}{p}"{" aria-current=page" if path == p else ""}>{n}</a>' for p, n in zip(nav_paths, t['nav']))
    langs = ''.join(f'<a href="{r}{LANGS[k][0]}{path}" hreflang="{LANGS[k][1]}" lang="{LANGS[k][1]}"{" aria-current=true" if k == L else ""}>{LANGS[k][3]}</a>' for k in LANGS)
    alt = ''.join(f'<link rel="alternate" hreflang="{LANGS[k][1]}" href="{BASE}{LANGS[k][0]}{path}">' for k in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{BASE}{path}">'
    ld = {'@context': 'https://schema.org', '@type': 'BeautySalon', 'name': S['name'], 'url': BASE + pre, 'telephone': TEL,
          'image': BASE + 'img/og.jpg', 'priceRange': '50–820 zł', 'sameAs': [S['instagram']],
          'address': {'@type': 'PostalAddress', 'streetAddress': S['street'].replace('ul. ', 'ul. '), 'postalCode': S['postcode'], 'addressLocality': S['city'], 'addressCountry': 'PL'},
          'knowsLanguage': ['pl', 'uk', 'ru'], 'hasMap': S['google_maps']}
    if S['hours_confirmed']:
        ld['openingHoursSpecification'] = [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': 'https://schema.org/' + ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'][k], 'opens': h[1], 'closes': h[2]} for k, h in enumerate(S['hours']) if h[1]]
    foot_links = ''.join(f'<a href="{r}{pre}{p}">{n}</a>' for p, n in zip(nav_paths, t['nav']))
    wa = f'https://wa.me/{WA_NUM}'
    html = f'''<!doctype html>
<html lang="{hl}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{'<meta name="robots" content="noindex, nofollow">' if DEMO else ''}
<link rel="canonical" href="{url}">{alt}
<meta property="og:type" content="website"><meta property="og:locale" content="{og}"><meta property="og:site_name" content="{S['name']}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}img/og.jpg">
<meta name="theme-color" content="#F1F0EC">
<link rel="icon" href="{r}img/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{r}img/apple-touch-icon.png">
<link rel="preload" href="{r}fonts/tenor-sans-{'latin' if L == 'pl' else 'cyrillic'}-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}css/site.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="{cls}">
<a class="skip" href="#main">{t['skip']}</a>
<header class="hdr" id="hdr">
  <div class="wrap hdr-in">
    <a class="brand" href="{r}{pre or './'}" aria-label="{t['home_aria']}">{MARK}<span>Katrin<small>Beauty Studio</small></span></a>
    <nav class="nav" id="nav" aria-label="Menu">{nav}<span class="langs" aria-label="{t['lang_label']}">{langs}</span><a class="btn btn-ink nav-cta" href="{r}{pre}kontakt/">{t['book']}</a></nav>
    <span class="langs langs-top" aria-label="{t['lang_label']}">{langs}</span>
    <button class="burger" id="burger" aria-expanded="false" aria-controls="nav"><span class="sr">{t['menu']}</span><i></i><i></i></button>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="ftr">
  <div class="wrap ftr-grid">
    <div class="ftr-brand"><a class="brand" href="{r}{pre or './'}" aria-label="{t['home_aria']}">{MARK}<span>Katrin<small>Beauty Studio</small></span></a><p>{t['foot_about']}</p></div>
    <div><p class="ftr-h">{t['foot_nav']}</p>{foot_links}<a href="{r}{pre}polityka-prywatnosci/">{t['privacy']}</a></div>
    <div><p class="ftr-h">{t['foot_contact']}</p><a href="tel:{TEL}">{PHONE_L}</a>{f'<a href="{wa}" target="_blank" rel="noopener">WhatsApp</a>' if S['whatsapp'] else ''}<a href="{S['instagram']}" target="_blank" rel="noopener">Instagram</a><span>{ADDR}</span></div>
    <div><p class="ftr-h">{t['hours']}</p>{hours_html(L, 'hours hours-s')}<button type="button" class="linkbtn" data-cookie-settings>{t['cookies_set']}</button></div>
  </div>
  <div class="wrap ftr-low"><span>© 2026 {S['name']}</span><span>{t['credit']}</span><span class="langs">{langs}</span></div>
</footer>
<div class="bar" id="bar"><a class="btn btn-line" href="tel:{TEL}">{ICO['phone']}{t['bar_call']}</a><a class="btn btn-ink" href="{r}{pre}kontakt/">{t['bar_book']}</a></div>
<div class="cookie" id="cookie" role="dialog" aria-labelledby="cookie-t" hidden>
  <p id="cookie-t">{t['cookie_text']} <a href="{r}{pre}polityka-prywatnosci/">{t['cookie_more']}</a></p>
  <div class="cookie-opts" id="cookie-opts" hidden>
    <label><input type="checkbox" checked disabled> {t['ck_need']}</label>
    <label><input type="checkbox" id="ck-an"> {t['ck_an']}</label>
    <label><input type="checkbox" id="ck-mk"> {t['ck_mk']}</label>
  </div>
  <div class="cookie-btns">
    <button type="button" class="btn btn-ink" data-ck="all">{t['ck_all']}</button>
    <button type="button" class="btn btn-ink" data-ck="none">{t['ck_none']}</button>
    <button type="button" class="btn btn-line" data-ck="set" data-save="{t['ck_save']}" aria-expanded="false" aria-controls="cookie-opts">{t['ck_set']}</button>
  </div>
</div>
<script type="application/json" id="i18n">{json.dumps(JS[L], ensure_ascii=False)}</script>
<script src="{r}data/salon.js"></script>
<script src="{r}js/site.js"></script>
</body>
</html>
'''
    out = HERE / pre / path / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(nbsp(html), encoding='utf-8')


# ---------------------------------------------------------------- strony
def home(L):
    t = T[L]; pre = LANGS[L][0]; r = '../' * pre.count('/'); A = t['gal_alt']
    lows = {'manicure': low(S['manicure']), 'pedicure': low(S['pedicure']), 'laser': min(z['price'] for z in S['laser_women'] + S['laser_men'])}
    rows = ''.join(f'''<li><a class="srow" href="{h}"><span class="srow-t">{n}</span><span class="srow-d">{d}</span><span class="srow-p">{f"{t['from']} {zl(lows[k])}" if k in lows else t['ask_price']}</span>{pic(img, '', r, 'srow-ph', lazy=True)}</a></li>''' for h, n, k, d, img in t['svc'])
    gal = ''.join(f'<li>{pic(n, A[n], r, "ph")}</li>' for n in ['bordo', 'migdal', 'marmur', 'wisnia'])
    facts = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in t['facts'])
    W = {z['id']: z for z in S['laser_women']}
    lasw = [W[i] for i in ('wasik', 'pachy', 'bikini', 'bikini_gl', 'nogi_pol', 'nogi')]
    bp = S['packages_women'][0]; bp_sum = sum(W[i]['price'] for i in bp['zones']); bp_names = ' + '.join(W[i][L] for i in bp['zones'])
    qa = [t['prep'][0] + ' ' + t['prep'][1], t['prep'][2], t['season'], t['prep'][3], t['faq_walkin']]
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in zip(t['faq_q'], qa))
    menp = [z for z in S['laser_men'] if z['id'] in ('bokobrody', 'pachy', 'klatka', 'plecy')]
    body = f'''<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-txt">
      <h1 class="h1" data-enter>{t['h1a']} <span class="tone">{t['h1b']}</span></h1>
      <p class="lead" data-enter>{t['lead']}</p>
      <div class="btns" data-enter><a class="btn btn-ink" href="kontakt/">{t['book']} {ARR}</a><a class="btn btn-line" href="tel:{TEL}">{ICO['phone']}{PHONE_L}</a></div>
      <div class="hero-meta" data-enter>{rating(t)}<span class="addr">{ICO['pin']}{S['street']}</span></div>
    </div>
    <div class="hero-pics" data-enter>
      {pic('hero-french', A['hero-french'], r, 'ph hero-a', lazy=False)}
      {pic('cukier', A['cukier'], r, 'ph hero-b', 1080, 1350)}
    </div>
  </div>
</section>
<section class="sec" id="uslugi">
  <div class="wrap">
    <h2 class="h2">{t['svc_h']} <span class="tone">{t['svc_tone']}</span></h2>
    <ul class="srows">{rows}</ul>
  </div>
</section>
<section class="sec sec-tint" id="laser">
  <div class="wrap laser">
    <div>
      <h2 class="h2">{t['las_h']} <span class="tone">{t['las_tone']}</span></h2>
      <p class="lead">{t['las_p']}</p>
      <p class="las-pack">{t['las_pack']} {bp_names}: <b>{zl(bp['price'])}</b> <span class="tone">{t['las_inst']} <s>{zl(bp_sum)}</s></span></p>
      <div class="btns"><a class="btn btn-ink" href="depilacja/#kalkulator">{t['las_btn']} {ARR}</a><a class="btn btn-line" href="depilacja/#cennik">{t['las_all']}</a></div>
    </div>
    <ul class="plist">{''.join(f'<li><span>{z[L]}</span><b>{zl(z["price"])}</b></li>' for z in lasw)}</ul>
  </div>
</section>
<section class="sec sec-dark">
  <div class="wrap men">
    <div class="men-txt">
      <h2 class="h2">{t['men_h']}</h2>
      <p>{t['men_p']}</p>
      <ul class="plist plist-dark">{''.join(f'<li><span>{z[L]}</span><b>{zl(z["price"])}</b></li>' for z in menp)}</ul>
      <a class="btn btn-light" href="depilacja/#mezczyzni">{t['men_btn']}</a>
    </div>
    <div class="ba">
      <figure>{pic('men-przed', t['men_alt'][0], r, 'ph', 1080, 576)}<span class="tag">{t['before']}</span></figure>
      <figure>{pic('men-po', t['men_alt'][1], r, 'ph', 1080, 576)}<span class="tag">{t['after']}</span></figure>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">{t['gal_h']}</h2><a class="link" href="{S['instagram']}" target="_blank" rel="noopener">{ICO['ig']}{t['gal_more']}</a></div>
    <ul class="gal">{gal}</ul>
  </div>
</section>
<section class="sec sec-tint">
  <div class="wrap">
    <h2 class="h2">{t['facts_h']}</h2>
    <ul class="facts">{facts}</ul>
  </div>
</section>
<section class="sec" id="faq">
  <div class="wrap faq">
    <h2 class="h2">{t['faq_h']}</h2>
    <div class="faq-list">{faq}</div>
  </div>
</section>
<section class="sec sec-dark">
  <div class="wrap book">
    <div><h2 class="h2">{t['book_h']}</h2><p>{t['book_p']}</p></div>
    <div class="btns"><a class="btn btn-light" href="tel:{TEL}">{ICO['phone']}{PHONE_L}</a><a class="btn btn-line" href="https://wa.me/{WA_NUM}" target="_blank" rel="noopener">{ICO['wa']}WhatsApp</a><a class="btn btn-line" href="sms:{TEL}">SMS</a><a class="btn btn-line" href="kontakt/">{t['book_form']}</a></div>
  </div>
</section>
{visit(L, r, pre)}'''
    page(L, '', t['home_title'], t['home_desc'], body, 'home')


def visit(L, r, pre):
    t = T[L]
    return f'''<section class="sec visit">
  <div class="wrap visit-in">
    <h2 class="h2">{t['visit_h']}</h2>
    <p class="big-addr">{S['street'].replace('ul. ', 'ul.&nbsp;').rsplit(' ', 1)[0]}&nbsp;{S['street'].rsplit(' ', 1)[1]}<br><span class="tone">{S['postcode']} {S['city']}</span></p>
    <div class="visit-row">
      <div><p class="ftr-h">{t['hours']}</p>{hours_html(L)}</div>
      <div class="btns"><a class="btn btn-ink" href="{S['google_maps']}" target="_blank" rel="noopener">{ICO['pin']}{t['route']}</a><a class="btn btn-line" href="tel:{TEL}">{ICO['phone']}{PHONE_L}</a></div>
    </div>
  </div>
</section>'''


def phead(t, a, b, lead, photo, alt, r):
    return f'''<section class="phead">
  <div class="wrap phead-in">
    <div class="phead-txt">
      <h1 class="h1" data-enter>{a} <span class="tone">{b}</span></h1>
      <p class="lead" data-enter>{lead}</p>
    </div>
    <div data-enter>{pic(photo, alt, r, 'ph phead-ph', lazy=False)}</div>
  </div>
</section>'''


def manicure(L):
    t = T[L]; pre = LANGS[L][0]; r = '../' * (pre.count('/') + 1); A = t['gal_alt']
    pick = ''.join(f'<li><h3>{a}</h3><p>{b}</p><dl><div><dt>{t["pick_last"]}</dt><dd>{c}</dd></div><div><dt>{t["price_l"]}</dt><dd>{t["from"] if i == 2 else ""} {zl(p)}</dd></div></dl></li>' for i, (a, b, c, p) in enumerate(t['pick']))
    gal = ''.join(f'<li>{pic(n, A[n], r, "ph")}</li>' for n in ['hero-french', 'nude', 'bordo', 'marmur'])
    body = phead(t, t['mani_h1a'], t['mani_h1b'], t['mani_lead'], 'migdal', A['migdal'], r) + f'''
<section class="sec">
  <div class="wrap">
    <h2 class="h2">{t['pick_h']}</h2>
    <ul class="pick">{pick}</ul>
  </div>
</section>
<section class="sec sec-tint" id="cennik">
  <div class="wrap prices">
    <div><h2 class="h3">{t['list_mani']}</h2>{plist(S['manicure'], L)}<h2 class="h3">{t['list_add']}</h2>{plist(S['dodatki'], L)}</div>
    <div id="pedicure"><h2 class="h3">{t['list_pedi']}</h2>{plist(S['pedicure'], L)}{pic('pedicure', A['pedicure'], r, 'ph prices-ph')}</div>
  </div>
</section>
<section class="sec sec-dark">
  <div class="wrap men">
    <div class="men-txt"><h2 class="h2">{t['men_mani_h']} <span class="tone">{zl(90)}</span></h2><p>{t['men_mani_p']}</p><a class="btn btn-light" href="../kontakt/">{t['book']}</a></div>
    <div class="ba">
      <figure>{pic('men-przed', t['men_alt'][0], r, 'ph', 1080, 576)}<span class="tag">{t['before']}</span></figure>
      <figure>{pic('men-po', t['men_alt'][1], r, 'ph', 1080, 576)}<span class="tag">{t['after']}</span></figure>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2 class="h2">{t['gal2_h']}</h2><a class="link" href="{S['instagram']}" target="_blank" rel="noopener">{ICO['ig']}{t['gal_more']}</a></div>
    <ul class="gal">{gal}</ul>
  </div>
</section>'''
    page(L, 'manicure-pedicure/', t['mani_title'], t['mani_desc'], body)


def depilacja(L):
    t = T[L]; pre = LANGS[L][0]; r = '../' * (pre.count('/') + 1); A = t['gal_alt']
    prep = ''.join(f'<li>{p}</li>' for p in t['prep'])
    sugar = plist(S['sugaring'], L) if S['sugaring'] else f'<p class="note">{t["sugar_price"]}</p>'
    body = phead(t, t['dep_h1a'], t['dep_h1b'], t['dep_lead'], 'laser-okulary', A['laser-okulary'], r) + f'''
<section class="sec" id="kalkulator">
  <div class="wrap calc" data-calc>
    <div class="calc-main">
      <h2 class="h2">{t['calc_h']}</h2>
      <div class="seg" role="group" aria-label="{t['calc_h']}"><button type="button" aria-pressed="true" data-sex="women">{t['women']}</button><button type="button" aria-pressed="false" data-sex="men">{t['men']}</button></div>
      <p class="calc-hint" id="calc-hint">{t['calc_hint']}</p>
      <div class="chips" id="chips" aria-describedby="calc-hint"><p class="note">…</p></div>
    </div>
    <aside class="calc-out" aria-live="polite" id="calc-out"><p class="note">{JS[L]['none']}</p></aside>
  </div>
</section>
<section class="sec sec-tint" id="cennik">
  <div class="wrap prices">
    <div><h2 class="h3">{t['women_list']}</h2>{plist(S['laser_women'], L)}<h2 class="h3">{t['women_pack']}</h2><ul class="plist">{packs(S['laser_women'], S['packages_women'], L)}</ul></div>
    <div id="mezczyzni"><h2 class="h3">{t['men_list']}</h2>{plist(S['laser_men'], L)}<h2 class="h3">{t['men_pack']}</h2><ul class="plist">{packs(S['laser_men'], S['packages_men'], L)}</ul></div>
    <p class="note prices-note">{t['price_note']}</p>
  </div>
</section>
<section class="sec">
  <div class="wrap prep">
    <div><h2 class="h2">{t['prep_h']}</h2><ul class="steps">{prep}</ul><p class="season">{t['season']}</p></div>
    <div class="prep-pics">{pic('laser-ekran', A['laser-ekran'], r, 'ph', 900, 366)}{pic('laser-glowica', A['laser-glowica'], r, 'ph', 1080, 436)}</div>
  </div>
</section>
<section class="sec sec-dark" id="cukier">
  <div class="wrap sugar">
    {pic('cukier-miska', A['cukier-miska'], r, 'ph')}
    <div><h2 class="h2">{t['sugar_h']}</h2><p>{t['sugar_p']}</p>{sugar}<a class="btn btn-light" href="../kontakt/">{t['book']}</a></div>
  </div>
</section>'''
    page(L, 'depilacja/', t['dep_title'], t['dep_desc'], body)


def kontakt(L):
    t = T[L]; pre = LANGS[L][0]
    groups = [(t['list_mani'], S['manicure']), (t['list_pedi'], S['pedicure']), (JS[L]['laser'] + ': ' + t['women'], S['laser_women']), (JS[L]['laser'] + ': ' + t['men'], S['laser_men'])]
    opts = ''.join(f'<optgroup label="{g}">' + ''.join(f'<option>{i[L]}</option>' for i in items) + '</optgroup>' for g, items in groups)
    opts += f'<option>{t["svc"][3][1]}</option><option>{t["f_other"]}</option>'
    days = ''.join(f'<option>{d}</option>' for d in t['f_days'])
    times = ''.join(f'<option>{d}</option>' for d in t['f_times'])
    wa = f'https://wa.me/{WA_NUM}'
    review = f'<a class="btn btn-line" href="{S["google_review"]}" target="_blank" rel="noopener">{t["review_btn"]}</a>' if S['google_review'] else ''
    body = f'''<section class="phead phead-plain">
  <div class="wrap"><h1 class="h1" data-enter>{t['kon_h1a']} <span class="tone">{t['kon_h1b']}</span></h1></div>
</section>
<section class="sec sec-first">
  <div class="wrap kon">
    <form class="form" id="book" novalidate data-wa="{wa}" data-sms="{TEL}">
      <h2 class="h3">{t['form_h']}</h2>
      <div class="field"><label for="f-svc">{t['f_service']}</label><select id="f-svc" name="svc" required aria-describedby="e-svc"><option value="">{t['f_choose']}</option>{opts}</select><p class="err" id="e-svc" hidden></p></div>
      <div class="field-row">
        <div class="field"><label for="f-day">{t['f_day']}</label><select id="f-day" name="day">{days}</select></div>
        <div class="field"><label for="f-time">{t['f_time']}</label><select id="f-time" name="time">{times}</select></div>
      </div>
      <div class="field"><label for="f-name">{t['f_name']}</label><input id="f-name" name="name" autocomplete="given-name" required aria-describedby="e-name"><p class="err" id="e-name" hidden></p></div>
      <div class="field"><label for="f-note">{t['f_note']}</label><input id="f-note" name="note" maxlength="200"></div>
      <div class="preview"><p class="ftr-h">{t['f_preview']}</p><p id="f-prev"></p></div>
      <div class="btns">{f'<button class="btn btn-ink" type="submit" value="wa">{ICO["wa"]}{t["f_wa"]}</button>' if S['whatsapp'] else ''}<button class="btn btn-line" type="submit" value="sms">{t['f_sms']}</button></div>
      <p class="note">{t['f_info']}</p>
    </form>
    <div class="kon-side">
      <a class="kon-phone" href="tel:{TEL}">{ICO['phone']}<span>{PHONE_L}</span></a>
      <div class="kon-links">{f'<a class="link" href="{wa}" target="_blank" rel="noopener">{ICO["wa"]}WhatsApp</a>' if S['whatsapp'] else ''}<a class="link" href="{S['instagram']}" target="_blank" rel="noopener">{ICO['ig']}Instagram</a></div>
      <p class="kon-addr">{ICO['pin']}<span>{S['street']}<br>{S['postcode']} {S['city']}</span></p>
      <p class="ftr-h">{t['hours']}</p>{hours_html(L)}
      <div class="map" id="map" data-q="{quote(S['name'] + ', ' + ADDR)}"><p>{t['map_note']}</p><button type="button" class="btn btn-line" data-map>{t['map_btn']}</button></div>
      <div class="btns"><a class="btn btn-line" href="{S['google_maps']}" target="_blank" rel="noopener">{t['route']}</a>{review}</div>
    </div>
  </div>
</section>'''
    page(L, 'kontakt/', t['kon_title'], t['kon_desc'], body, 'kontakt')


def polityka(L):
    t = T[L]
    sec = ''.join(f'<h2 class="h3">{a}</h2><p>{b.format(addr=ADDR, tel=PHONE_L)}</p>' for a, b in t['pol'])
    body = f'''<section class="phead phead-plain"><div class="wrap"><h1 class="h1">{t['pol_h1']}</h1></div></section>
<section class="sec sec-first"><div class="wrap prose">{sec}<p class="note">18.12.2026</p></div></section>'''
    page(L, 'polityka-prywatnosci/', t['pol_title'], t['pol_desc'], body)


for L in LANGS:
    home(L); manicure(L); depilacja(L); kontakt(L); polityka(L)

# 404 (polska, ścieżki bezwzględne, bo serwer pokazuje ją pod dowolnym adresem)
t = T['pl']
page('pl', '404/', t['nf_title'], t['nf_p'], f'''<section class="phead phead-plain"><div class="wrap"><h1 class="h1">{t['nf_h1']}</h1><p class="lead">{t['nf_p']}</p><div class="btns"><a class="btn btn-ink" href="{ROOT}">{t['nf_btn']}</a><a class="btn btn-line" href="tel:{TEL}">{PHONE_L}</a></div></div></section>''')
nf = HERE / '404/index.html'
(HERE / '404.html').write_text(nf.read_text(encoding='utf-8').replace('href="../', f'href="{ROOT}').replace('src="../', f'src="{ROOT}'), encoding='utf-8')
nf.unlink(); nf.parent.rmdir()

urls = ''.join(f'<url><loc>{BASE}{LANGS[k][0]}{p}</loc>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{LANGS[j][1]}" href="{BASE}{LANGS[j][0]}{p}"/>' for j in LANGS) + '</url>\n' for p in PAGES for k in LANGS)
(HERE / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}</urlset>\n', encoding='utf-8')
(HERE / 'robots.txt').write_text(('User-agent: *\nDisallow: /\n' if DEMO else 'User-agent: *\nAllow: /\n') + f'Sitemap: {BASE}sitemap.xml\n', encoding='utf-8')
print('ok:', len(PAGES) * len(LANGS), 'stron + 404')
