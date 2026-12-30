# Konkurencja Szkico — analiza (dopisywana co tydzień przez autopilota)

Ograniczenie: Instagram konkurencji nie da się pobrać przez API (Business Discovery i wyszukiwanie hashtagów wymagają App Review Meta). Źródła: wyszukiwarka, strony i cenniki studiów, rolki przysłane przez właściciela (`studio/video/REFERENCES.md`).

## 15.12.2026 — punkt wyjścia
- Ceny rynku (poradniki/porównywarki, nie cenniki konkretnych firm): wizytówka u freelancera od ok. 1 500 zł, w agencji 2 500–4 000 zł (Orange); prosta wizytówka 1 000–3 000 zł (Landingi); średnia strona firmowa ~6 000 zł (cenauslug.pl). Domena i hosting zwykle osobno.
- Wniosek: Szkico (landing 499, wizytówka 799, firmowa 1 199, domena w cenie) jest wyraźnie tańsze, a konkurencja rzadko podaje cenę wprost → nasz hak: **stała cena na ekranie + domena w cenie**.
- Typowe treści konkurencji: porady „ile kosztuje strona”, portfolio bez kontekstu, długie rolki z lektorem. Nie powtarzać: generycznych mockupów, „AI”, stocku z laptopem.
- Co działa w referencjach właściciela: 7–13 s, słowo na ekran w bit, flip realizacji, jeden akcent → format „Reels w bit” (`studio/tools/beat_reel.js`).
- Pomysły hooków: „Ile kosztuje strona? Mówimy od razu”, „Domena w cenie”, „Strona w 3 tygodnie”, „Klient szuka Cię w Google”, „Menu nie w PDF”.

Źródła: cenauslug.pl (cennik 2026), orange.pl/poradnik-dla-firm, landingi.com/pl/blog/koszt-utrzymania-strony-internetowej, oferteo.pl.

## 23.12.2026
- Ceny w poradnikach i ofertach: wizytówka 1 500–4 000 zł, freelancer na Useme 2 490 zł netto (5–7 dni), strona firmowa 3 500–9 000 zł. Szkico dalej wyraźnie taniej, a prawie nikt nie mówi ceny wprost.
- Reels: poradniki (nie dane z polskiego rynku) powtarzają, że liczą się udostępnienia w wiadomościach, czas oglądania i zapisy; karuzele zbierają zapisy. Dlatego rolka zasięgowa kończy się „Wyślij to komuś…”.
- Nie powtarzać: ogólnych rad, „podsumowań roku”, reakcji z twarzą. Do sprawdzenia: format „tak, ale…” (zaleta i jej haczyk obok siebie) i „wpadki” na zmyślonych przykładach.
- Hooki na później: „Tania strona. Tak, ale…”, „Strona w cenie jednego ekspresu do kawy?”, „Co klient robi, gdy nie odbierasz”.

Źródła: orange.pl/poradnik-dla-firm, landingi.com, oferteo.pl (Venith), useme.com, blog.mean.ceo (grudzień 2026), socialbee.com, later.com.

## 30.12.2026
- **Etykieta AI na Instagramie (dotyczy nas).** Meta wymaga oznaczenia realistycznego obrazu, wideo i realistycznie brzmiącego głosu z AI. Od 2.12.2026 nieoznaczone treści nie trafiają do poleceń dla nowych osób, a konto, które robi to stale, może stracić polecenia w całości. Dodanie etykiety przywraca post do poleceń; sama etykieta według Instagrama nie obniża zasięgu. Nasze rolki mają głos ElevenLabs i dotąd szły bez etykiety. Render z Blendera to nie generatywne AI, ale przepis o fotorealistycznym wideo jest szeroki; przy rolkach z głosem i tak decyduje głos. Stron źródłowych nie dało się otworzyć z sesji, treść pochodzi z wyników wyszukiwarki.
- W API jest pole `is_ai_generated` (prawda/fałsz, przy tworzeniu kontenera; w karuzeli tylko kontener nadrzędny). Sprawdzone na naszym koncie bez publikacji: przyjmowane. W kolejce: `"ai": true`.
- Darmowy audyt strony dają głównie automaty (Semrush, SEOptimer) albo agencje SEO przy umowie. Nasz test wygrywa tym, że sprawdza człowiek i sprawdza rzeczy klienta: numer, formularz, mapę. Nie mówić „audyt SEO”.
- Ceny: nowych cenników na 2027 nie ma. kb.pl podaje one page 1 500–2 500 zł netto (dane z 2022), Orange: rozbudowane strony powyżej 12 000 zł.
- Zasięg: Mosseri dalej wymienia czas oglądania, polubienia i wysłania na zasięg. Potwierdzonej grudniowej zmiany dla małych kont nie znaleziono.

Źródła: transparency.meta.com (Transparency for AI-Generated Media), techcrunch.com (2.12.2026), help.instagram.com/761121959519495, developers.facebook.com (Content Publishing), socialpilot.co, semrush.com, seoptimer.com, kb.pl, orange.pl.
