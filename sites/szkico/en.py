"""Angielska wersja stron Szkico: build.py buduje stronę po polsku, a to_en() podmienia teksty, ceny i adresy.
Tłumaczenia są w T (polski tekst → angielski). Brak tłumaczenia zatrzymuje budowanie, więc nic nie zostanie po polsku."""
import posixpath, re

# polska strona → angielska; strony dla Śremu i Poznania są tylko po polsku, przełącznik prowadzi z nich na /en/
PAGES = {'': 'en/', 'uslugi/': 'en/services/', 'realizacje/': 'en/work/', 'studio/': 'en/studio/', 'kontakt/': 'en/contact/',
         'strony-dla-motoryzacji/': 'en/automotive/', 'animacje-3d/': 'en/3d-animation/', 'wideo-dla-saas/': 'en/saas-video/', 'polityka-prywatnosci/': 'en/privacy-policy/', '404/': 'en/404/'}
T = {
    # nagłówek, stopka, cookies
    'Przejdź do treści': 'Skip to content', 'Szkico, strona główna': 'Szkico, home page', 'Główna': 'Main', 'Usługi': 'Services', 'Usługi i ceny': 'Services and prices', 'Realizacje': 'Work',
    'Kontakt': 'Contact', 'Bezpłatna konsultacja': 'Free consultation', '(otwiera się w nowej karcie)': '(opens in a new tab)',
    'Strony, wideo i 3D dla firm.': 'Websites, video and 3D for businesses.', 'Od szkicu do strony.': 'From sketch to site.', 'Dla kogo': 'Who we help',
    'Motoryzacja': 'Automotive', 'Mapa': 'Pages', 'Start': 'Home', 'Informacje': 'Information', 'Polityka prywatności': 'Privacy policy',
    'Ustawienia cookies': 'Cookie settings',
    'Zdjęcia: Unsplash (licencja Unsplash). Projekty w realizacjach są koncepcyjne.': 'Photos: Unsplash (Unsplash licence). Projects shown under Work are concepts.',
    'Dźwięk silnika w „Held by Air”: Mr.Alexandre, „Porsche 992 - engine and exhaust sound”, CC BY 3.0, zmieniony.': 'Engine sound in “Held by Air”: Mr.Alexandre, “Porsche 992 - engine and exhaust sound”, CC BY 3.0, modified.',
    'Dźwięk silnika w „BMW przed hotelem”: FiExhaust, MEC DESIGN, MOVE Automotive (YouTube, CC BY), zmieniony. Fasada hotelu na podstawie zdjęcia: Jakob Signer, CC BY 3.0.':
        'Engine sound in “BMW outside the hotel”: FiExhaust, MEC DESIGN, MOVE Automotive (YouTube, CC BY), modified. Hotel front based on a photo by Jakob Signer, CC BY 3.0.',
    'BMW przed hotelem': 'BMW outside the hotel', 'Rolka samochodowa 3D.': '3D car reel.',
    'Spot 3D wymyślonej marki mebli, od # zł': '3D commercial for an invented furniture brand, from #', 'Spot do 30 sekund': 'A commercial of up to 30 seconds:', ', prostszy film o jednym produkcie': ', a simpler film about one product:',
    'Meble': 'Furniture', 'w 3D': 'in 3D', 'Kamienna kula spada na sofę z kamienia, a kamień zmienia się w miękką tkaninę. Meble, wnętrze i światło powstały w komputerze.': 'A stone ball drops onto a stone sofa, and the stone turns into soft fabric. The furniture, the room and the light were all made on a computer.',
    'Od siatki do filmu': 'From mesh to film', 'Ta sama scena w Blenderze i po renderze.': 'The same scene in Blender and after rendering.',
    'Rolki': 'Reels', 'Policz cenę w kalkulatorze': 'Work out a price in the calculator',
    'OKTAN to wypożyczalnia aut sportowych: flota, cennik i rezerwacja z kalendarzem. Projekt otwiera się jako działająca strona.': 'OKTAN is a sports car rental site: fleet, prices and booking with a calendar. The project opens as a working website, in Polish.',
    'Rodzaj usługi': 'Type of service',
    'Wideo i 3D': 'Video and 3D',
    'Strona internetowa, dodatki do niej oraz wideo i 3D. Cenę ustalamy przed startem.': 'A website, extras for it, and video and 3D. The price is agreed before we start.',
    'Scenę, światło i ruch kamery robimy w komputerze, więc nie potrzebujesz planu zdjęciowego. W cenie: scenariusz, muzyka i dwie rundy poprawek.': 'We build the scene, the light and the camera moves on a computer, so you don’t need a film set. Included: a script, music and two rounds of changes.',
    'Zapytaj o wideo': 'Ask about a video',
    'Przykłady z ceną': 'Examples with prices',
    'Pod każdym filmem jest rodzaj i cena startowa podobnego zlecenia.': 'Under each film you’ll find its type and the starting price of a similar job.',
    'Animowane logo': 'Animated logo',
    'Do 8 sekund, na początek filmu, stronę i rolki. Zwykle 3–5 dni.': 'Up to 8 seconds, for film intros, your website and reels. Usually 3–5 days.',
    'Pokój w 3D': 'A room in 3D',
    'Pusty pokój ze zdjęcia, urządzony i pokazany w ruchu. Zwykle do tygodnia.': 'An empty room from a photo, furnished and shown in motion. Usually within a week.',
    'Rolka 3D': '3D reel',
    'Do 20 sekund, w pionie, na Instagram i TikTok. Zwykle do tygodnia.': 'Up to 20 seconds, vertical, for Instagram and TikTok. Usually within a week.',
    'Produkt w 3D': 'Product in 3D',
    'Do 20 sekund: mebel, opakowanie lub urządzenie z każdej strony. Zwykle do tygodnia.': 'Up to 20 seconds: furniture, packaging or a device from every side. Usually within a week.',
    'Spot reklamowy 3D': '3D commercial',
    'Do 30 sekund, kilka scen i własna historia. Termin podajemy po rozmowie.': 'Up to 30 seconds, several scenes and a story of its own. We give the date after we talk.',
    'Spot reklamowy 3D, od # zł': '3D commercial, from #',
    'Rolka 3D, od # zł': '3D reel, from #',
    'Rolka 3D ze sceną z Blendera, od # zł': '3D reel with the Blender scene, from #',
    'Rolka 3D na święta, od # zł': 'Christmas 3D reel, from #',
    'Pokój w 3D ze zdjęcia, od # zł': 'A room in 3D from a photo, from #',
    'Pytania o wideo': 'Questions about video',
    'Od czego zależy cena?': 'What does the price depend on?',
    'Od długości, liczby scen i tego, czy trzeba zbudować model od zera. Jeśli masz model 3D od producenta lub projektanta, wychodzi taniej. Dokładną kwotę podajemy przed startem.': 'On the length, the number of scenes and whether the model has to be built from scratch. If you have a 3D model from the manufacturer or designer, it costs less. You get the exact price before we start.',
    'Co muszę przygotować?': 'What do I need to prepare?',
    'Zdjęcia i wymiary produktu, plik z logo, zdjęcia pokoju albo zrzuty ekranu aplikacji. Jeśli czegoś brakuje, powiemy, co i jak sfotografować.': 'Photos and dimensions of the product, your logo file, photos of the room or screenshots of your app. If something is missing, we’ll tell you what to photograph and how.',
    'Od kiedy liczy się termin?': 'When does the clock start?',
    'Od dnia, gdy mamy materiały i zaliczkę. Najpierw pokazujemy nieruchome kadry, a po Twojej akceptacji robimy ruch.': 'On the day we have your materials and the deposit. First we show you still frames, and once you approve them we add the motion.',
    'W jakim formacie dostanę film?': 'What format will I get?',
    'W pionie na Instagram i TikTok albo w poziomie na stronę i YouTube. Drugi format wyceniamy razem z pierwszym.': 'Vertical for Instagram and TikTok, or horizontal for your website and YouTube. We quote the second format together with the first.',
    'Jak wygląda płatność za wideo?': 'How do I pay for a video?',
    '50% zaliczki na start, reszta po akceptacji filmu i przed wysłaniem gotowego pliku.': '50% upfront, the rest once you approve the film and before we send the final file.',
    'Rolka lub spot z samochodem w 3D.': 'A reel or a commercial with a 3D car.',
    'Strony, dodatki, wideo 3D: ceny | Szkico': 'Websites, extras and 3D video prices | Szkico',
    ', rolka 3D': ', 3D reel', 'Cennik wideo i 3D': 'Video and 3D prices',
    'Strony i wideo dla firm.': 'Websites and video for businesses.', 'Firmy usługowe': 'Service businesses', 'Producenci i sklepy': 'Manufacturers and shops', 'Nieruchomości': 'Real estate', 'Aplikacje i SaaS': 'Apps and SaaS',
    'Wideo dla SaaS': 'SaaS video', 'Do 30 sekund: ekran Twojej aplikacji w ruchu i jedna historia. Zwykle do tygodnia.': 'Up to 30 seconds: your app’s screen in motion and one story. Usually within a week.',
    'Wideo dla aplikacji i SaaS': 'Video for apps and SaaS', 'Wideo dla aplikacji': 'Video for apps', 'i SaaS': 'and SaaS',
    'Pokazujemy, co robi Twoja aplikacja, zanim ktoś założy konto. Film na stronę, do reklam i na premierę nowej funkcji.': 'We show what your app does before anyone signs up. A film for your website, your ads and the launch of a new feature.',
    'Do 30 sekund': 'Up to 30 seconds', ', zwykle do tygodnia. Wystarczą zrzuty ekranu albo dostęp testowy.': ', usually within a week. Screenshots or a test account are enough.',
    'ELAN': 'ELAN', 'Reklama wymyślonej aplikacji do planowania pracy. Projekt własny.': 'A commercial for a made-up work planning app. Our own project.',
    'Strony internetowe, wideo i 3D dla firm w całej Polsce.': 'Websites, video and 3D for businesses.',
    'Strony internetowe dla firm w całej Polsce | Szkico': 'Websites, video and 3D for businesses | Szkico',
    'Projektujemy strony internetowe, sklepy, wideo i animacje 3D dla firm w całej Polsce. Pracujemy zdalnie. Stała cena od # zł, domena w cenie.': 'We design websites, online shops, video and 3D animation for businesses. We work remotely. Fixed price from #, domain included.',
    'Cennik stron internetowych i wideo 3D | Szkico': 'Website and 3D video prices | Szkico',
    'Ile kosztuje strona internetowa dla firmy?': 'How much does a company website cost?',
    'Prosty landing page kosztuje # zł, strona firmowa do 5 podstron # zł, a sklep': 'A simple landing page costs #, a company website of up to 5 pages costs #, and a shop starts',
    '. Domena jest w cenie.': '. The domain is included.',
    'Czy pracujecie z firmami z całej Polski?': 'Do you work with companies outside Poland?',
    'Tak, zdalnie. Rozmawiamy przez telefon lub wideo, a projekt oglądasz pod prywatnym linkiem.': 'Yes, remotely. We talk by phone or video, and you view the project at a private link.',
    'Więcej o animacjach 3D': 'More about 3D animation',
    'Jak powstaje taki film': 'How a film like this is made',
    'Cała Polska, zdalnie': 'Remote, wherever you are',
    'Stronę i film robimy bez jednego spotkania. Rozmawiamy przez telefon lub wideo, zakres i cenę dostajesz na piśmie, a projekt oglądasz pod prywatnym linkiem.': 'We make websites and films without a single meeting in person. We talk by phone or video, you get the scope and price in writing, and you view the project at a private link.',
    'Animacja 3D dla firm: cennik i przykłady | Szkico': '3D animation for business: prices, examples | Szkico',
    'Animacja produktu 3D, rolka i spot reklamowy dla firm z całej Polski. Produkt od # zł, spot od # zł. Zobacz przykłady.': '3D product animation, reels and commercials for businesses. Product film from #, commercial from #. See the examples.',
    'Animacje 3D': '3D animation',
    'dla firm.': 'for business.',
    'Pokazujemy produkt, wnętrze albo auto w filmie 3D. Bez planu zdjęciowego i bez wysyłania towaru.': 'We show a product, an interior or a car in a 3D film. No film set and no shipping your goods.',
    'Kiedy film 3D ma sens': 'When a 3D film makes sense',
    'Produkt jeszcze nie istnieje, jest za duży do studia albo ma kilka kolorów. W 3D budujemy go raz, a potem zmieniamy kolor, tło i ujęcie bez nowych zdjęć.': 'The product doesn’t exist yet, is too big for a studio or comes in several colours. In 3D we build it once, then change the colour, background and angle without another shoot.',
    'Wnętrze można urządzić, zanim wejdzie ekipa. Deweloper pokazuje gotowe mieszkanie, a producent mebli sofę w kilku salonach.': 'An interior can be furnished before the builders arrive. A developer shows a finished flat, a furniture maker shows one sofa in several living rooms.',
    'Cennik animacji 3D': '3D animation prices',
    'Do 8 sekund, na początek filmu i rolki.': 'Up to 8 seconds, for film intros and reels.',
    'Pusty pokój ze zdjęcia, urządzony i pokazany w ruchu.': 'An empty room from a photo, furnished and shown in motion.',
    'Do 20 sekund, w pionie, na Instagram i TikTok.': 'Up to 20 seconds, vertical, for Instagram and TikTok.',
    'Do 20 sekund: mebel, opakowanie lub urządzenie z każdej strony.': 'Up to 20 seconds: furniture, packaging or a device from every side.',
    'Do 30 sekund, kilka scen i własna historia.': 'Up to 30 seconds, several scenes and a story of its own.',
    'Ile kosztuje animacja 3D?': 'How much does 3D animation cost?',
    'Rolka do 20 sekund kosztuje od # zł, a spot do 30 sekund od # zł. W cenie jest scenariusz, muzyka i dwie rundy poprawek.': 'A reel of up to 20 seconds starts at #, a commercial of up to 30 seconds at #. The price includes a script, music and two rounds of changes.',
    'Czy muszę wysłać produkt?': 'Do I have to send you the product?',
    'Nie. Wystarczą zdjęcia z kilku stron i wymiary, a najlepiej plik 3D od projektanta.': 'No. Photos from several sides and the dimensions are enough. A 3D file from the designer is best.',
    'Ile to trwa?': 'How long does it take?',
    'Rolka i produkt zwykle do tygodnia od dnia, gdy mamy materiały i zaliczkę. Termin spotu podajemy po rozmowie.': 'A reel or a product film usually takes up to a week from the day we have your materials and the deposit. For a commercial we give the date after we talk.',
    'Wideo dla SaaS i aplikacji: explainer | Szkico': 'SaaS explainer videos for apps | Szkico',
    'Explainer video i film promocyjny aplikacji do 30 sekund, od # zł. Ekran Twojego produktu w ruchu, na stronę i do reklam.': 'SaaS explainer and app promo videos of up to 30 seconds, from #. Your product’s screen in motion, for your website and ads.',
    'i aplikacji.': 'and app video.',
    'Krótki explainer, który pokazuje ekran Twojego produktu w ruchu i jedną historię użytkownika.': 'A short explainer that shows your product’s screen in motion and tells one user’s story.',
    'Jeden problem, jeden film': 'One problem, one film',
    'Lista funkcji nikogo nie zatrzyma. Zaczynamy od sytuacji, którą zna Twój klient, i pokazujemy, jak aplikacja ją rozwiązuje.': 'Nobody stops scrolling for a list of features. We start with a situation your customer knows and show how the app solves it.',
    'Interfejs rysujemy od nowa w dużej skali, więc napisy są czytelne także na telefonie.': 'We redraw the interface at a large scale, so the text is readable on a phone too.',
    'Jak powstaje': 'How it is made',
    'Scenariusz': 'Script',
    'Jedno zdanie, jeden problem i kolejność ekranów.': 'One sentence, one problem and the order of screens.',
    'w cenie': 'included',
    'Kadry': 'Still frames',
    'Nieruchome obrazy w kolorach Twojej marki, do akceptacji.': 'Still images in your brand colours, for you to approve.',
    'Ruch i dźwięk': 'Motion and sound',
    'Animacja, muzyka i dwie rundy poprawek.': 'Animation, music and two rounds of changes.',
    'Gotowy film': 'Finished film',
    'Do 30 sekund, zwykle do tygodnia.': 'Up to 30 seconds, usually within a week.',
    'Przykład: ELAN': 'Example: ELAN',
    'Co mam przygotować?': 'What should I prepare?',
    'Zrzuty ekranu albo dostęp testowy, logo i kolory. Jeśli aplikacja nie jest gotowa, wystarczą makiety.': 'Screenshots or a test account, your logo and colours. If the app isn’t ready, mockups are enough.',
    'W jakim języku będzie film?': 'What language will the film be in?',
    'Po polsku lub po angielsku. Drugą wersję językową wyceniamy razem z pierwszą.': 'Polish or English. We quote the second language together with the first.',
    'Gdzie użyć takiego filmu?': 'Where can I use a film like this?',
    'Na górze strony, w reklamach, w sklepie z aplikacjami i w mailu o nowej funkcji.': 'At the top of your website, in ads, in the app store and in an email about a new feature.',
    'Opisz film w dwóch zdaniach': 'Describe your film in two sentences',
    'Odpiszemy z pomysłem, ceną i terminem. Zwykle w ciągu jednego dnia roboczego.': 'We’ll reply with an idea, a price and a deadline. Usually within one working day.',
    'Strony internetowe, sklepy, wideo i animacje 3D dla firm w całej Polsce.': 'Websites, online shops, video and 3D animation for businesses.',
    'Polska': 'Poland',
    'Pliki cookies.': 'Cookies.', 'Analityczne i marketingowe włączymy tylko za Twoją zgodą.': 'We only turn on analytics and marketing cookies if you agree.',
    'Szczegóły': 'Details', 'Niezbędne (zawsze włączone)': 'Necessary (always on)', 'Analityczne': 'Analytics', 'Marketingowe': 'Marketing',
    'Akceptuję': 'Accept', 'Odrzucam': 'Decline', 'Ustawienia': 'Settings',
    # start
    'Szkico: strony internetowe dla firm': 'Szkico: websites, video and 3D for businesses',
    'Projektujemy i budujemy strony internetowe dla firm w Polsce: strony firmowe, redesign, sklepy, wideo i 3D. Stała cena od # zł, domena w cenie.':
        'We design and build websites for businesses: company sites, redesigns, online shops, video and 3D. Fixed price from #, domain included.',
    'Od szkicu': 'From sketch', 'do strony.': 'to site.',
    'Projektujemy i budujemy strony internetowe dla firm. Robimy do nich też wideo, animacje i 3D.': 'We design and build websites for businesses. We also make the video, animation and 3D to go with them.',
    'Zobacz realizacje': 'See our work', 'Zobacz wideo i 3D': 'Watch video and 3D', 'Strona': 'Websites', ', domena w cenie.': ', domain included.',
    'Wybrane realizacje': 'Selected work',
    'Projekty koncepcyjne dla prawdziwych branż. Każdy otwiera się jako działająca strona.': 'Concept projects for real industries. Each one opens as a working website, in Polish.',
    'Projekty koncepcyjne. Każdy otwiera się jako działająca strona.': 'Concept projects. Each one opens as a working website, in Polish.',
    'Fotograf plenerowy': 'Outdoor photographer', 'Wynajem aut sportowych, Warszawa': 'Sports car rental, Warsaw', 'Detailing, Poznań': 'Car detailing, Poznań',
    'Wszystkie realizacje (10)': 'All work (10)', 'Strony dla firm.': 'Websites for businesses.', 'Od projektu po opiekę.': 'From design to aftercare.',
    'Nowa strona firmowa': 'New company website', 'Projekt od zera pod Twoją branżę: od jednej strony po osiem podstron. Bez gotowych szablonów.': 'Designed from scratch for your industry, from a single page to eight. No ready-made templates.',
    'Redesign starej strony': 'Redesign of an old website', 'Nowy wygląd, szybkość i wersja na telefon. Zachowujemy adres i to, co działa w Google.': 'A new look, better speed and a proper phone version. We keep your address and whatever already works in Google.',
    'Wideo, animacja i 3D': 'Video, animation and 3D', 'Film na stronę główną, rolki, animowane logo i produkt w 3D.': 'A film for your home page, reels, an animated logo or your product in 3D.',
    'wycena po rozmowie': 'quoted after a call', 'Sklep internetowy': 'Online shop', 'Katalog, koszyk, płatności i dostawy. Produkty i ceny dodajesz sam.': 'Catalogue, basket, payments and delivery. You add products and prices yourself.',
    'Więcej klientów z Google': 'More customers from Google', 'Profil Firmy w Google, zestaw do zbierania opinii i automatyczny SMS lub e-mail po każdym zapytaniu.': 'Google Business Profile, a review kit and an automatic text or email after every enquiry.',
    'Opieka i zmiany': 'Care and changes', 'Aktualizacje, kopie zapasowe i drobne poprawki, gdy nie masz na nie czasu.': 'Updates, backups and small fixes when you have no time for them.',
    'Ta sama firma, inna strona.': 'Same company, different website.',
    'Przesuń suwak. Przykład poglądowy: obie wersje przygotowaliśmy sami dla fikcyjnego studia detailingu.': 'Drag the slider. This is an illustration: we made both versions ourselves for a fictional detailing studio in Poland.',
    'Po zmianie: ciemna strona z wyraźną ofertą, ceną i przyciskiem rezerwacji': 'After: a dark website with a clear offer, a price and a booking button',
    'Przed zmianą: przestarzała strona z drobnym tekstem i bez cennika': 'Before: an outdated website with tiny text and no prices',
    'Przed': 'Before', 'Po': 'After', 'Porównaj starą i nową stronę': 'Compare the old and the new website', 'Jak wygląda redesign i ile kosztuje': 'How a redesign works and what it costs',
    'Spot na stronę główną, rolka na Instagram albo produkt w 3D. W tym samym stylu co strona.': 'A spot for your home page, an Instagram reel or your product in 3D. In the same style as the website.',
    'Spot samochodowy 3D.': '3D car spot.',
    'Kto dziś odbiera telefony?': 'Who’s answering the phone today?', 'Rolka świąteczna 3D, projekt własny.': '3D Christmas reel, our own project. In Polish.',
    'Pusty pokój, urządzony': 'Empty room, furnished', 'Pokój ze zdjęcia 360°, meble dodane w 3D. Projekt własny.': 'A room from a 360° photo with furniture added in 3D. Our own project.',
    'Rozmawiasz z osobą, która robi Twoją stronę.': 'You talk to the person who builds your website.', 'prowadzi Szkico': 'runs Szkico',
    'Projektuję strony, piszę do nich kod i publikuję je pod Twoim adresem. Wideo i animacją zajmuję się od 2022 roku, więc film do strony też powstaje u mnie.': 'I design websites, write the code and publish them at your address. I have worked with video and animation since 2022, so I make the film for your site too.',
    'Mieszkam w Śremie pod Poznaniem, pracuję z firmami z całej Polski. Od pierwszej rozmowy do publikacji masz jeden numer telefonu.': 'I live in Śrem, near Poznań in Poland, and work remotely wherever your company is. From the first call to launch you have one phone number.',
    'Napisz na WhatsApp': 'Message on WhatsApp', 'Zasady i proces': 'Principles and process',
    # kalkulator
    'Ile kosztuje Twoja strona?': 'How much will your website cost?', 'Zaznacz pakiet i dodatki. Ostateczną kwotę podajemy po rozmowie, zawsze przed startem. Domena jest w cenie.': 'Pick a package and extras. We confirm the final price after a call, always before work starts. The domain is included.',
    'Wszystkie dodatki i opieka': 'All extras and care plans', 'Pakiet': 'Package', 'Wizytówka': 'Starter site', 'Strona firmowa': 'Company website', 'Sklep': 'Shop', 'Sklep (od)': 'Shop (from)',
    'Dodatki': 'Extras', 'Animacje': 'Animations', 'Treści': 'Copywriting', 'Strona (jednorazowo)': 'Website (one-off)', 'Wyślij to zestawienie': 'Send this estimate',
    # usługi
    'Strony internetowe: pakiety i ceny | Szkico': 'Website packages and prices | Szkico',
    'Landing od # zł, wizytówka # zł, strona firmowa # zł, sklep od # zł. Rolka 3D od # zł. Kalkulator ceny.': 'Landing page from #, starter site #, company website #, shop from #. 3D reel from #. Price calculator.',
    'Strony': 'Websites', 'i ceny.': 'and prices.', 'Stała cena przed startem. Domena w cenie. Każda strona działa na telefonie i ma podstawy SEO.': 'A fixed price before we start. Domain included. Every website works on phones and covers the SEO basics.',
    'Pakiety': 'Packages', 'Projekt od zera pod Twoją branżę, bez gotowych szablonów. Nie wiesz, który pakiet wybrać? Zacznij od bezpłatnej konsultacji, podpowiemy.': 'Designed from scratch for your industry, with no ready-made templates. Not sure which package to choose? Start with a free consultation and we will help.',
    'Jedna strona pod jedną usługę lub kampanię reklamową.': 'One page for a single service or ad campaign.', 'Oferta, cennik, godziny, kontakt z mapą. Do 3 sekcji.': 'Services, prices, opening hours, contact with a map. Up to 3 sections.',
    'Do 5 podstron: oferta, realizacje, o firmie, kontakt z formularzem.': 'Up to 5 pages: services, work, about, contact with a form.', 'Do 8 podstron, animacje, rozbudowane SEO i pomoc w tekstach.': 'Up to 8 pages, animations, extended SEO and help with copy.',
    'Katalog produktów, koszyk, płatności, dostawy. Produkty dodajesz sam.': 'Product catalogue, basket, payments, delivery. You add products yourself.',
    'Masz stronę, ale wstydzisz się ją wysłać klientowi? Robimy ją od nowa i zostawiamy to, co już pracuje.': 'You have a website but would rather not send it to a client? We rebuild it and keep what already works.',
    'Zachowujemy adres strony i domenę, przenosimy treści, które się sprawdzają, i ustawiamy przekierowania, żeby nie stracić pozycji w Google. Zmieniamy wygląd, szybkość, wersję na telefon i drogę klienta do kontaktu.':
        'We keep your address and domain, carry over the content that works and set up redirects to protect your Google rankings. We change the look, the speed, the phone version and the way customers reach you.',
    'Redesign kosztuje': 'A redesign costs', '. Przy większej stronie cena jest taka jak pakietu o tej samej liczbie podstron. Na bezpłatnej konsultacji powiemy, co w obecnej stronie zmienić.': '. For a larger website the price matches the package with the same number of pages. In a free consultation we will tell you what to change on your current site.',
    'Film na stronę główną, rolki do social mediów, animowane logo, produkt w 3D. Cenę podajemy po krótkiej rozmowie, przed startem.': 'A film for your home page, social media reels, an animated logo, your product in 3D. We quote after a short call, before work starts.',
    'Dobierasz tylko to, czego potrzebujesz. Wszystko wpisujemy do wyceny przed startem.': 'Choose only what you need. Everything goes into the quote before we start.',
    'Dodatkowa podstrona': 'Extra page', 'Np. osobna strona dla każdej usługi.': 'For example, a separate page for each service.', 'Płynne wejścia sekcji, efekty przy przewijaniu.': 'Smooth section reveals and scroll effects.',
    'Słowa kluczowe, opisy, wizytówka Google, dane strukturalne.': 'Keywords, descriptions, Google Business Profile, structured data.', 'Teksty pisane pod klienta i pod Google.': 'Copy written for your customers and for Google.',
    'Opieka': 'Care plan', 'Aktualizacje, kopie zapasowe, drobne poprawki.': 'Updates, backups, small fixes.', 'Zmiany na godziny': 'Changes by the hour', 'Gdy potrzebujesz czegoś raz na jakiś czas.': 'For when you need something once in a while.',
    'Więcej klientów': 'More customers', 'z Google': 'from Google',
    'Klient najpierw szuka firmy w Mapach Google i patrzy na opinie. Dopiero potem wchodzi na stronę albo dzwoni. Te trzy rzeczy można zamówić razem ze stroną albo osobno.': 'Customers look for a company in Google Maps and check its reviews first. Only then do they open the website or call. You can order these three with a website or separately.',
    'Profil Firmy w Google': 'Google Business Profile', 'Zakładamy lub porządkujemy wizytówkę w Mapach: kategorie, godziny, usługi, zdjęcia i link do strony. Weryfikację potwierdzasz kodem od Google.': 'We set up or tidy your Maps listing: categories, hours, services, photos and a link to your site. You confirm it with a code from Google.',
    'Zestaw do opinii': 'Review kit', 'Krótki link do wystawienia opinii, kod QR do druku na ladę lub paragon i gotowe wiadomości SMS i WhatsApp z prośbą o opinię.': 'A short review link, a QR code to print for your counter or receipt, and ready-made text and WhatsApp messages asking for a review.',
    'Odpowiedź na każde zapytanie': 'A reply to every enquiry', 'Wiadomość z formularza trafia do arkusza Google, a klient od razu dostaje SMS lub e-mail z potwierdzeniem. Żadne zapytanie nie ginie.': 'Form messages go into a Google Sheet and the customer gets a confirmation by text or email straight away. No enquiry gets lost.',
    'SMS-y': 'Texts', 'opłacasz u operatora, kilkanaście groszy za sztukę.': 'are billed by your SMS provider, usually a few cents each.',
    'W każdej stronie': 'In every website', 'bez dopłat.': 'at no extra cost.', 'Wersja na telefon': 'Phone version', 'Projektujemy najpierw na ekran telefonu, sprawdzamy na pięciu szerokościach.': 'We design for the phone first and check five screen widths.',
    'Podstawy SEO': 'SEO basics', 'Tytuły, opisy, mapa strony, dane firmy dla Google, szybkie ładowanie.': 'Titles, descriptions, a sitemap, company data for Google, fast loading.',
    'Cookies i RODO': 'Cookies and GDPR', 'Baner zgód, który naprawdę blokuje analitykę, i polityka prywatności.': 'A consent banner that really blocks analytics, and a privacy policy.',
    'Samodzielne zmiany': 'Changes you make yourself', 'Ceny, godziny i kontakt w jednym pliku lub panelu, z instrukcją.': 'Prices, hours and contact details in one file or panel, with instructions.',
    'Działający formularz': 'A form that works', 'Zapytania trafiają na Twój e-mail albo WhatsApp.': 'Enquiries reach your email or WhatsApp.',
    'Domena': 'Domain', 'Rejestracja lub przeniesienie domeny w cenie strony.': 'Domain registration or transfer is included in the price.',
    'Kalkulator': 'Website', 'ceny strony': 'price calculator', 'Wybierz pakiet i dodatki. Pozycje „od” to cena startowa: ostateczną kwotę podajemy po rozmowie, zawsze przed rozpoczęciem pracy.': 'Choose a package and extras. “From” marks a starting price: we confirm the final amount after a call, always before work begins.',
    'Dodatkowe podstrony': 'Extra pages', 'Mniej podstron': 'Fewer pages', 'Liczba dodatkowych podstron': 'Number of extra pages', 'Więcej podstron': 'More pages', '× # zł': '× #',
    'Po starcie': 'After launch', 'Bez opieki': 'No care plan', 'Opieka techniczna': 'Technical care', 'Miesięcznie': 'Monthly', 'Pytania': 'Questions',
    'Czy domena jest w cenie?': 'Is the domain included?', 'Tak, przy każdej stronie. Pomagamy też przenieść istniejącą domenę.': 'Yes, with every website. We can also help you transfer an existing domain.',
    'Co z hostingiem?': 'What about hosting?', 'Dobieramy hosting do projektu i omawiamy jego koszt przed startem. Prosta strona może działać bez miesięcznych opłat za serwer.': 'We choose hosting to suit the project and agree the cost before we start. A simple website can run without monthly server fees.',
    'Czy sam zmienię ceny albo godziny otwarcia?': 'Can I change prices or opening hours myself?', 'Tak. Dane, które zmieniają się najczęściej, trzymamy w jednym pliku lub prostym panelu. Dostajesz krótką instrukcję.': 'Yes. We keep the details that change most often in one file or a simple panel. You get short instructions.',
    'Ile trwa zrobienie strony?': 'How long does a website take?', 'Wizytówka zwykle 1–2 tygodnie, strona firmowa 2–3 tygodnie od momentu, gdy mamy treści i zdjęcia.': 'A starter site usually takes 1–2 weeks and a company website 2–3 weeks once we have the copy and photos.',
    'Czy muszę mieć zdjęcia i teksty?': 'Do I need my own photos and copy?', 'Nie. Na start możemy użyć licencjonowanych zdjęć, a teksty napisać za Ciebie (dodatek „Treści”).': 'No. We can start with licensed photos and write the copy for you (the “Copywriting” extra).',
    'Jak wygląda płatność?': 'How do I pay?', '50% zaliczki na start, reszta po akceptacji projektu i przed publikacją. Opieka płatna z góry za miesiąc.': 'A 50% deposit at the start, the rest once you approve the project and before launch. Care plans are paid monthly in advance.',
    # realizacje
    'Realizacje: strony internetowe i wideo 3D | Szkico': 'Work: website projects, video and 3D | Szkico', 'Projekty koncepcyjne stron dla wynajmu aut, detailingu, gastronomii, salonów i komisów. Zobacz działające strony i opis rozwiązań.': 'Concept websites for car rental, detailing, restaurants, salons and car dealers. Open the working sites and see how we solved each task.',
    'Strony i filmy to projekty koncepcyjne: przygotowaliśmy je dla prawdziwych branż, żeby pokazać sposób pracy. Każdą stronę można otworzyć, a każdy film obejrzeć z dźwiękiem.': 'The websites and films are concept projects: we made them for real industries to show how we work. You can open every site (they are in Polish) and watch every film with sound.', 'Rodzaj realizacji': 'Type of work',
    'Wynajem aut sportowych, projekt koncepcyjny': 'Sports car rental, concept project', 'Zadanie': 'Task', 'Rozwiązanie': 'Solution',
    'Wynajem drogich aut wymaga zaufania od pierwszego ekranu i prostej rezerwacji.': 'Renting out expensive cars takes trust from the first screen and simple booking.',
    'Pięć podstron: flota w poziomej galerii, cennik, warunki z FAQ i rezerwacja z kalendarzem wolnych dni. Formularz liczy dopłatę za odbiór poza godzinami pracy.': 'Five pages, including the fleet in a horizontal gallery, prices, terms with FAQ and booking with a calendar of free days. The form adds the surcharge for out-of-hours pick-up.',
    'Detailing samochodowy, projekt koncepcyjny': 'Car detailing, concept project', 'Klient detailingu chce znać cenę dla swojego auta, a nie „od… do…”.': 'Detailing customers want the price for their own car, not “from… to…”.',
    'Przełącznik cen według wielkości auta, galeria przed i po, czytelne pakiety. Ceny bez pytania w wiadomości prywatnej.': 'A price switch by car size, a before-and-after gallery and clear packages. Prices without having to send a private message.',
    'Bar i burgery, projekt koncepcyjny': 'Bar and burgers, concept project', 'Lokal jest jednocześnie burgerownią i barem. Goście szukali menu w zdjęciach na Facebooku.': 'The place is both a burger joint and a bar. Guests had to look for the menu among Facebook photos.',
    'Trzy strony: start, menu z przełącznikiem Burgery / Bar i kontakt ze statusem „otwarte teraz”. Butelkowa zieleń i złoto z wnętrza lokalu.': 'Three pages: home, a menu with a Burgers / Bar switch and contact with an “open now” status. Bottle green and gold taken from the interior.',
    'Wszystkie projekty': 'All projects', '10 stron, 37 podstron.': '10 websites, 37 pages.', 'Bar i burgery, Śrem': 'Bar and burgers, Śrem', 'Komis samochodowy': 'Used car dealer', 'Salon fryzjerski dla kobiet, Śrem': 'Women’s hair salon, Śrem',
    'Mechanik i opony, Śrem': 'Garage and tyres, Śrem', 'Sklep i warsztat, Śrem': 'Shop and workshop, Śrem', 'Filmowiec motoryzacyjny': 'Automotive filmmaker',
    'Spot, rolka i film dla nieruchomości. Kliknij, żeby obejrzeć z dźwiękiem.': 'A spot, a reel and a real estate film. Click to watch with sound.',
    # studio
    'Studio Szkico: kim jesteśmy i jak pracujemy': 'Studio Szkico: who we are and how we work', 'Szkico projektuje i buduje strony internetowe dla firm. Zasady współpracy, proces krok po kroku i osoba, która robi stronę.': 'Szkico designs and builds websites for businesses. How we work, the process step by step and the person who builds your site.',
    'Dobra firma często wygląda w internecie gorzej niż w rzeczywistości. Zmieniamy to, zaczynając od strony.': 'Good companies often look worse online than they do in real life. We change that, starting with the website.',
    'Po co jesteśmy': 'Why we do this', 'Stara strona, która nie działa na telefonie, przypadkowe zdjęcia, cennik „na zapytanie”. Tak wygląda w sieci wiele firm, które w rzeczywistości pracują świetnie. Klient widzi jednak tylko to, co na ekranie.': 'An old website that breaks on a phone, random photos, prices “on request”. Many companies that do excellent work look like this online. But customers only see what is on the screen.',
    'Pracujemy głównie z firmami z Polski: nieruchomości, budownictwo i produkcja, motoryzacja, gastronomia, usługi, aplikacje i SaaS.': 'We focus on real estate, construction and manufacturing, automotive, restaurants, services, apps and SaaS. We are based in Poland.',
    'Cennik': 'Pricing', 'Zasady': 'Principles', 'Zakres, termin i cena na piśmie': 'Scope, deadline and price in writing', 'Przed startem piszemy, co dostaniesz, kiedy i za ile.': 'Before we start, you get it in writing: what you receive, when and for how much.',
    'Uczciwie o Google': 'Honest about Google', 'Nikt nie może zagwarantować pierwszego miejsca. Robimy to, co od nas zależy, i pokazujemy efekty.': 'Nobody can guarantee first place. We do what is in our hands and show you the results.',
    'Strona, którą sam zmienisz': 'A website you can change yourself', 'Ceny, godziny i zdjęcia zmieniasz bez programisty. Nie uzależniamy Cię od siebie.': 'You change prices, hours and photos without a developer. We don’t make you depend on us.',
    'Liczy się zapytanie': 'Enquiries are what count', 'Każda strona prowadzi do telefonu, formularza albo rezerwacji.': 'Every website leads to a call, a form or a booking.',
    'Proces': 'Process', 'Dzień 1': 'Day 1', '20 minut rozmowy o Twojej firmie i klientach. Mówimy, jakiej strony potrzebujesz i ile będzie kosztować.': 'A 20-minute talk about your company and customers. We tell you what kind of website you need and what it will cost.',
    'Dzień 3': 'Day 3', 'Kierunek i wycena': 'Direction and quote', 'Moodboard, struktura i stała cena. Wiesz, co dostaniesz i za ile, zanim cokolwiek zapłacisz.': 'A moodboard, the structure and a fixed price. You know what you get and for how much before you pay anything.',
    'Tydzień 1–2': 'Weeks 1–2', 'Projekt i produkcja': 'Design and build', 'Najpierw pierwszy ekran, potem całość. Dwie rundy poprawek w cenie.': 'The first screen first, then everything else. Two rounds of changes are included.', 'Tydzień 3': 'Week 3', '<h3>Start': 'Launch',
    'Publikacja, podstawy SEO, wizytówka Google, krótka instrukcja zmian. Dalej opieka techniczna, jeśli chcesz.': 'Publishing, SEO basics, Google Business Profile and short instructions for making changes. Then technical care, if you want it.',
    'Od Ciebie potrzebujemy: dostępu do obecnej strony lub domeny, logo (jeśli jest), informacji o ofercie i cenach. Resztę przygotujemy razem.': 'What we need from you: access to your current website or domain, a logo (if you have one), and details of your services and prices. We prepare the rest together.',
    'Własny projekt i prawdziwe treści': 'Original design, real content', 'Nie sprzedajemy gotowego szablonu jako projektu na wyłączność i nie piszemy wymyślonych opinii ani statystyk.': 'We don’t sell a ready-made template as a one-off design, and we don’t write fake reviews or statistics.',
    'Filmy z autami to nieoficjalne projekty własne, niezwiązane z Porsche AG ani BMW AG.': 'The car films are unofficial projects of our own. Porsche AG and BMW AG are not involved.',
    # kontakt
    'Kontakt i bezpłatna konsultacja | Szkico': 'Contact and free consultation | Szkico', 'Napisz do Szkico: nowa strona, redesign, sklep albo opieka. Umów bezpłatną konsultację, odpowiadamy w ciągu dnia roboczego.': 'Write to Szkico about a new website, a redesign, a shop or a care plan. Book a free consultation; we usually reply within one working day.',
    'Napisz, czego potrzebujesz. Odpowiadamy zwykle w ciągu jednego dnia roboczego.': 'Tell us what you need. We usually reply within one working day.', 'Co dalej?': 'What happens next?',
    'Po wiadomości umawiamy 20-minutową rozmowę. Konsultacja jest bezpłatna i do niczego nie zobowiązuje: po niej dostajesz propozycję zakresu i stałą cenę.': 'After your message we arrange a 20-minute call. The consultation is free and without obligation: afterwards you get a proposed scope and a fixed price.',
    'E-mail': 'Email', 'Telefon': 'Phone', 'Imię': 'Name', 'Firma': 'Company', 'Podaj e-mail lub telefon, jak wolisz.': 'Leave an email or a phone number, whichever you prefer.', 'Czego potrzebujesz?': 'What do you need?', 'Nowa strona': 'New website',
    'Adres obecnej strony': 'Current website', '(opcjonalnie)': '(optional)', 'np. mojafirma.pl': 'e.g. mycompany.com', 'Wiadomość': 'Message', 'Nie wypełniaj': 'Leave this empty', 'Zgadzam się na kontakt w sprawie mojego zapytania. Szczegóły w': 'I agree to be contacted about my enquiry. Details in the',
    'polityce prywatności': 'privacy policy', 'Wyślij wiadomość': 'Send message',
    # motoryzacja
    'Strona dla warsztatu, detailingu i komisu | Szkico': 'Websites for automotive businesses | Szkico', 'Strona internetowa dla warsztatu, detailingu, komisu lub wypożyczalni: cennik według auta i rezerwacja terminu. Od # zł, cała Polska.': 'Websites for car rental, detailing, dealers and garages: prices by car, booking calendar, cars for sale. From #.',
    'Ile kosztuje strona internetowa dla warsztatu samochodowego?': 'How much does a website for a car workshop cost?',
    'Jedna strona z usługami, cennikiem i telefonem kosztuje # zł, a strona firmowa do 5 podstron # zł. Domena jest w cenie.': 'A one-page site with your services, prices and phone number costs #, and a company site with up to 5 pages costs #. The domain is included.',
    'dla motoryzacji.': 'for automotive.', 'Wypożyczalnie, detailing, komisy i warsztaty. Klient sprawdza cenę dla swojego auta i rezerwuje termin bez dzwonienia.': 'Rental, detailing, dealers and garages. Customers check the price for their car and book a slot without calling.',
    'Pierwsze pytanie brzmi: ile za moje auto?': 'The first question is: how much for my car?', 'W motoryzacji cena zależy od samochodu, dlatego „od… do…” niewiele mówi. Na stronie detailingu klient wybiera wielkość auta i widzi swoją cenę.': 'In this business the price depends on the car, so “from… to…” says very little. On a detailing website customers choose their car size and see their own price.',
    'W wypożyczalni liczy się wolny termin, a w komisie aktualna oferta. Każdy z tych projektów ma inną główną funkcję, bo klient przychodzi po coś innego.': 'For a rental company it is the free dates that matter, for a dealer the current stock. Each of these projects has a different main feature because customers come for something different.',
    'Funkcje, które warto mieć': 'Features worth having', 'Cennik według auta': 'Prices by car', 'Przełącznik wielkości samochodu zamiast tabeli z dziesięcioma wyjątkami.': 'A car size switch instead of a table with ten exceptions.', 'w stronie firmowej': 'in the company website',
    'Kalendarz rezerwacji': 'Booking calendar', 'Wolne dni i formularz, który liczy dopłaty za odbiór lub dostawę.': 'Free days and a form that adds pick-up or delivery charges.', 'Film o aucie': 'A film about the car', 'Spot lub rolka: od prostego montażu po samochód w 3D.': 'A spot or a reel, from a simple edit to a car in 3D.',
    'Trzy firmy, trzy różne zadania': 'Three companies, three different tasks', 'Czy sam dodam nowe auto do oferty?': 'Can I add a new car myself?', 'Tak. Listę samochodów trzymamy w jednym pliku lub prostym panelu i dostajesz do niego krótką instrukcję.': 'Yes. We keep the car list in one file or a simple panel and give you short instructions.',
    'Czy potrzebuję profesjonalnych zdjęć?': 'Do I need professional photos?', 'Na start wystarczą dobre zdjęcia z telefonu przy dziennym świetle. Podpowiemy, jak je zrobić, a film możemy przygotować osobno.': 'Good phone photos in daylight are enough to start. We will show you how to take them, and we can make a film separately.',
    'Ile trwa taka strona?': 'How long does it take?', 'Strona firmowa powstaje zwykle w 2–3 tygodnie od momentu, gdy mamy treści i zdjęcia.': 'A company website usually takes 2–3 weeks once we have the copy and photos.',
    # polityka prywatności, 404
    'Polityka prywatności | Szkico': 'Privacy policy | Szkico', 'Jak Szkico przetwarza dane z formularza kontaktowego i jakich plików cookies używa strona.': 'How Szkico processes data from the contact form and which cookies this website uses.', 'Obowiązuje od 15.12.2026.': 'In force since 15 December 2026.',
    'Administrator danych': 'Data controller', 'Administratorem danych jest Szkico (strony internetowe). Kontakt w sprawie danych:': 'The data controller is Szkico (websites). For anything about your data, contact:', ', tel.': ', tel.', 'Jakie dane zbieramy i po co': 'What data we collect and why',
    'Dane z formularza kontaktowego (imię, firma, e-mail lub telefon, treść wiadomości, adres strony) przetwarzamy wyłącznie, aby odpowiedzieć na zapytanie i przygotować ofertę (art. 6 ust. 1 lit. b i f RODO). Nie sprzedajemy danych i nie wysyłamy newslettera bez osobnej zgody.': 'We process data from the contact form (name, company, email or phone, message, website address) only to answer your enquiry and prepare an offer (Art. 6(1)(b) and (f) GDPR). We don’t sell data and don’t send a newsletter without separate consent.',
    'Jak długo': 'How long', 'Do zakończenia rozmowy o współpracy, a jeśli do niej nie dojdzie, najdłużej 12 miesięcy. Dane klientów przechowujemy tak długo, jak wymagają tego przepisy podatkowe.': 'Until our talks about working together end or, if we don’t end up working together, for no longer than 12 months. We keep client data for as long as tax law requires.',
    'Komu przekazujemy dane': 'Who we share data with', 'Dostawcy poczty e-mail i, jeśli jest włączony, dostawcy formularza (Web3Forms), wyłącznie w celu dostarczenia wiadomości. Strona jest hostowana na Cloudflare Pages (Cloudflare, Inc.), poczta e-mail w OVHcloud.': 'Our email provider and, if enabled, the form provider (Web3Forms), only to deliver your message. The website is hosted on Cloudflare Pages (Cloudflare, Inc.) and our email is with OVHcloud.',
    'Pliki cookies i pamięć przeglądarki': 'Cookies and browser storage', 'Strona zapisuje w pamięci przeglądarki (localStorage) Twój wybór dotyczący cookies pod kluczem': 'The website saves your cookie choice in browser storage (localStorage) under the key',
    '. Narzędzia analityczne (Google Analytics 4) ładujemy dopiero po zgodzie na kategorię „analityczne”. Piksel Meta (Facebook, Instagram) ładujemy dopiero po zgodzie na kategorię „marketingowe”; służy do mierzenia skuteczności naszych reklam (wyświetlenie strony i wysłanie formularza). Jeśli wejdziesz na stronę z naszej reklamy, w treści zapytania zapisujemy jej oznaczenie (np. nazwę kampanii), żeby wiedzieć, która reklama działa. Liczbę odwiedzin mierzymy też narzędziem Cloudflare Web Analytics: nie używa ono cookies ani pamięci przeglądarki i nie tworzy profilu odwiedzającego (zlicza tylko wyświetlenia stron). Zgodę zmienisz w każdej chwili:':
        '. We load analytics tools (Google Analytics 4) only after you agree to the “analytics” category. We load the Meta pixel (Facebook, Instagram) only after you agree to the “marketing” category; it measures how well our ads work (page views and form submissions). If you come from one of our ads, we save its label (such as the campaign name) in your enquiry so we know which ad works. We also count visits with Cloudflare Web Analytics: it uses no cookies or browser storage and builds no visitor profile (it only counts page views). You can change your consent at any time:',
    'Twoje prawa': 'Your rights', 'Masz prawo do dostępu do danych, ich sprostowania, usunięcia, ograniczenia przetwarzania, przeniesienia, sprzeciwu oraz skargi do Prezesa Urzędu Ochrony Danych Osobowych (uodo.gov.pl).': 'You have the right to access, correct, delete, restrict and transfer your data, to object to its processing, and to lodge a complaint with the President of the Polish Personal Data Protection Office (uodo.gov.pl).',
    'Nie znaleziono strony | Szkico': 'Page not found | Szkico', 'Ta strona nie istnieje.': 'This page does not exist.', 'Poza kadrem.': 'Out of frame.', 'Tej strony nie ma albo zmieniła adres.': 'This page is missing or has moved.', 'Strona główna': 'Home page',
}
# nazwy własne i słowa takie same w obu językach
SAME = {'Studio', 'Studio Szkico.', 'Szkico.', 'Menu', 'EN: English', 'PL: Polski', 'PL', 'EN', 'OKTAN', 'Połysk', 'Złota Godzina', 'Słodowa bar', 'Słodowa', 'Brzozowa Auto', 'Siejak HAIR', 'Bokobrody',
        'Barbershop, Śrem', 'Auto Centrum Skrzycki', 'Motoweiss', 'h3lo.visual', 'Held by Air', 'MOLLITH', 'Anton', 'Landing page', 'Premium', 'SEO', 'Redesign', 'WhatsApp', 'Instagram', '© 2026 Szkico', 'kontakt@szkico.pl', 'szkico-consent'}
# powtarzalne podpisy
RULES = [
    (r'Strona (.+): widok na komputerze', lambda m: f'{m[1]} website on a desktop screen'),
    (r'Strona (.+): widok na telefonie', lambda m: f'{m[1]} website on a phone'),
    (r'Odtwórz film: (.+)', lambda m: 'Play film: ' + T.get(m[1], m[1])),
    (r'(Projekt koncepcyjny, )?(\d+) (?:stron[ay]?|podstron[ay]?)', lambda m: ('Concept project, ' if m[1] else '') + m[2] + (' page' if m[2] == '1' else ' pages')),
]

UNIT = {'/mies.': '/mo', '/godz.': '/h', '': ''}
PRICE = re.compile(r'(\bod )?(\d{1,3}(?: \d{3})*) zł(/mies\.|/godz\.)?')
TAG = re.compile(r'(<script[\s\S]*?</script>|<svg[\s\S]*?</svg>|<!doctype[^>]*>|<[^>]+>)')
TEXT_ATTR = re.compile(r'\b(alt|aria-label|placeholder|data-label)="([^"]+)"')
URL_ATTR = re.compile(r'\b(href|src|srcset|poster|data-tall|data-base)="([^"]*)"')
SUM = r'(\d{1,3}(?:[ \u00a0]\d{3})+|\d+) zł'
missing = []


def usd(n):
    return '$' + f'{int(re.sub(chr(92) + "D", "", n)):,}'


def tr(s, before=''):
    """Tłumaczy jeden fragment tekstu, zachowuje spacje na brzegach. before = poprzedni znacznik, gdy to samo słowo znaczy co innego."""
    core = ' '.join(s.split())
    if not re.search(r'[^\W\d_]', core) or core in SAME:
        return s
    lead, tail = s[:len(s) - len(s.lstrip())], s[len(s.rstrip()):]
    if m := PRICE.fullmatch(core):
        return lead + ('from ' if m[1] else '') + usd(m[2]) + UNIT[m[3] or ''] + tail
    sums = iter(re.findall(SUM, core))
    key = re.sub(SUM, '# zł', core)
    if (hit := T.get(before + key, T.get(key))) is not None:
        return lead + re.sub('#', lambda _: usd(next(sums)), hit) + tail
    for pat, f in RULES:
        if m := re.fullmatch(pat, core):
            return lead + f(m) + tail
    missing.append(core)
    return s


def url(u, src, dst):
    if not u or re.match(r'[a-z]+:|#|/', u):
        return u
    path, rest = re.match(r'([^?#]*)(.*)', u).groups()
    full = posixpath.normpath(posixpath.join('/r/s', src, path))
    page = '' if full == '/r/s' else posixpath.relpath(full, '/r/s') + '/'
    goal = PAGES.get(page, page) if path.endswith('/') else None
    out = posixpath.relpath('/r/s/' + goal if goal is not None else full, '/r/s/' + dst)
    return (out + '/' if goal is not None else out) + rest


import cases  # noqa: E402
PAGES |= {f'realizacje/{s}/': f'en/work/{s}/' for s in cases.CASES}
T |= cases.teksty()
SAME |= {c['name'] for c in cases.CASES.values()}
T |= {f"Strona {c['name']}: widok na komputerze": f"{c['name']} website on a computer" for c in cases.CASES.values()} | {f"Strona {c['name']}: widok na telefonie": f"{c['name']} website on a phone" for c in cases.CASES.values()} | {'Starsze projekty': 'Earlier projects', 'Wszystkie realizacje': 'All our work'}
for _s, _c in cases.CASES.items():
    _t = [x[0].lower() + x[1:] for x in _c['trade']]
    T[f'{_c["name"]}: {_t[0]} | Szkico'] = f'{_c["name"]}: {_t[1]} | Szkico'
    T |= {f'{_c["name"]} na telefonie, widok {i}': f'{_c["name"]} on a phone, view {i}' for i in (1, 2, 3)}


def to_en(html, src):
    dst = PAGES[src]
    def tag(t):
        if t.startswith('<meta') and re.search(r'name="description"|og:title|og:description', t):
            t = re.sub(r'content="([^"]*)"', lambda m: f'content="{tr(m[1])}"', t)
        if t.startswith('<input') and 'data-cost' in t:  # nazwa pozycji kalkulatora trafia do wiadomości klienta
            t = re.sub(r'value="([^"\d]+)"', lambda m: f'value="{tr(m[1])}"', t)
            t = re.sub(r'data-unit="([^"]*)"', lambda m: f'data-unit="{UNIT[m[1]]}"', t)
        if 'data-price' in t:
            t = t.replace('data-prefix="od "', 'data-prefix="from "')
            t = re.sub(r'data-suffix="([^"]*)"', lambda m: f'data-suffix="{UNIT[m[1]]}"', t)
        t = TEXT_ATTR.sub(lambda m: f'{m[1]}="{tr(m[2])}"', t)
        return t if 'data-lang' in t else URL_ATTR.sub(lambda m: f'{m[1]}="{url(m[2], src, dst)}"', t)
    parts = TAG.split(html)
    out = ''.join(p if p.startswith(('<script type', '<svg')) else tag(p) if p.startswith('<') else tr(p, parts[i - 1] if i else '') for i, p in enumerate(parts))
    if missing:
        raise SystemExit('Brak tłumaczenia w en.py (' + src + '):\n  ' + '\n  '.join(dict.fromkeys(missing)))
    return out
