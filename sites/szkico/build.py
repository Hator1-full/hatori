"""Generator stron Szkico: wspólny nagłówek, stopka, baner cookies i SEO dla wszystkich podstron.
    python3 sites/szkico/build.py && python3 design/tools/cache_bust.py sites/
Treści stron są niżej w PAGES. Ceny bierze z data/config.js (jedno miejsce)."""
import json, re, subprocess, sys
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'studio/tools'))
from nbsp import fix_text  # noqa: E402
import cases  # noqa: E402
import en  # noqa: E402

BASE = 'https://hator1-full.github.io/hatori/szkico/'
CFG = (HERE / 'data/config.js').read_text(encoding='utf-8')
EN = sys.argv[1:] == ['en']  # drugi przebieg: wersja angielska z własnym cennikiem (pricesEn, w dolarach)
EN_PUBLIC = True  # decyzja właściciela 25.12.2026: przełącznik PL/EN w nagłówku na telefonie i komputerze (wcześniej /en/ było tylko z linku)
P = {k: int(v) for k, v in re.findall(r'(\w+):\s*(\d+)\s*[,\n]', CFG.split('pricesEn:' if EN else 'prices:')[1].split('}')[0])}
DEMO = 'demo: true' in CFG
EMAIL = re.search(r"email:\s*'([^']*)'", CFG)[1]
PHONE = re.search(r"phone:\s*'([^']*)'", CFG)[1]
WA = "https://wa.me/" + re.sub(r"\D", "", PHONE) + "?text=" + quote("Dzień dobry, chcę umówić bezpłatną konsultację.")
WA_EN = WA.split("?")[0] + "?text=" + quote("Hello, I'd like to book a free consultation.")
LOGO = (HERE.parents[1] / 'studio/brand/logo/szkico-lockup-current.svg').read_text(encoding='utf-8').strip()
LOGO = LOGO.replace('<svg ', '<svg class="logo" ', 1)

def zl(n):
    return f'{n:,}'.replace(',', ' ') + ' zł'

def price(key, prefix='od ', suffix=''):
    return f'<span data-price="{key}" data-prefix="{prefix}" data-suffix="{suffix}">{prefix}{zl(P[key])}{suffix}</span>'

WORKS = [(s, c['name'], c['trade'][0], c['pages'][0], f'realizacje/{s}/') for s, c in cases.CASES.items()] + [
    ('zlota-godzina', 'Złota Godzina', 'Fotograf plenerowy', '6 podstron', 'demo/zlota-godzina/'),
    ('h3lo-visual', 'h3lo.visual', 'Filmowiec motoryzacyjny', '1 strona', 'https://hator1-full.github.io/h3lo-visual/'),
]
FOR_WHOM = [('uslugi/#strony', 'Firmy usługowe'), ('animacje-3d/', 'Producenci i sklepy'), ('uslugi/#wideo', 'Nieruchomości'), ('wideo-dla-saas/', 'Aplikacje i SaaS'), ('strony-dla-motoryzacji/', 'Motoryzacja')]
NAV = [('uslugi/', 'Usługi i ceny'), ('realizacje/', 'Realizacje'), ('studio/', 'Studio'), ('kontakt/', 'Kontakt')]
ARROW = '<svg class="arr" viewBox="0 0 20 12" aria-hidden="true"><path d="M0 6h18M13 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
EXT = '<span class="sr"> (otwiera się w nowej karcie)</span>'


def langs(cur, pl, en_):
    """Jeden przycisk do drugiej wersji językowej: adres względem bieżącej strony."""
    if not EN_PUBLIC:
        return ''
    code, name, h = ('en', 'English', en_) if cur == 'pl' else ('pl', 'Polski', pl)
    return f'<a class="lang" data-lang href="{h}" lang="{code}" hreflang="{code}" aria-label="{code.upper()}: {name}">{code.upper()}</a>'


CREDITS = [('held-by-air', 'Dźwięk silnika w „Held by Air”: Mr.Alexandre, „Porsche 992 - engine and exhaust sound”, CC BY 3.0, zmieniony.'),
           ('bmw-hotel', 'Dźwięk silnika w „BMW przed hotelem”: FiExhaust, MEC DESIGN, MOVE Automotive (YouTube, CC BY), zmieniony. Fasada hotelu na podstawie zdjęcia: Jakob Signer, CC BY 3.0.')]


SITE_LD = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Szkico', 'url': BASE}) + '</script>'  # nazwa witryny w wynikach Google


def page(path, title, desc, body, photo=None, dark_top=True, area='Polska'):
    r = '../' * path.count('/')
    url = BASE + path
    nav = ''.join(f'<a href="{r}{h}"{" aria-current=page" if path.startswith(h) else ""}>{t}</a>' for h, t in NAV)
    ld = {
        '@context': 'https://schema.org', '@type': 'ProfessionalService', 'name': 'Szkico',
        'description': 'Strony internetowe, sklepy, wideo i animacje 3D dla firm w całej Polsce.',
        'url': BASE, 'email': EMAIL, 'telephone': PHONE.replace(' ', ''), 'areaServed': area if isinstance(area, dict) else {'@type': 'Country', 'name': area}, 'image': BASE + 'img/og.jpg',
        'priceRange': f'od {P["landing"]} zł',
    }
    pre = f'<link rel="preload" href="{r}img/{photo}-m.webp" as="image" media="(max-width:800px)"><link rel="preload" href="{r}img/{photo}.webp" as="image" media="(min-width:801px)">' if photo else ''
    credit = ''.join(f'<span class="meta">{t}</span>' for k, t in CREDITS if f'video/{k}.mp4' in body)
    other = en.PAGES.get(path)
    alt = f'<link rel="alternate" hreflang="pl" href="{url}"><link rel="alternate" hreflang="en" href="{BASE + other}"><link rel="alternate" hreflang="x-default" href="{BASE + other}">' if EN_PUBLIC and other and path != '404/' else ''
    html = f'''<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{'<meta name="robots" content="noindex, nofollow">' if DEMO or (EN and not EN_PUBLIC) else ''}
<link rel="canonical" href="{url}">{alt}
<meta property="og:type" content="website"><meta property="og:locale" content="pl_PL"><meta property="og:site_name" content="Szkico">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/og.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}img/og.jpg">
<meta name="theme-color" content="#111213">
<link rel="icon" href="{r}img/favicon.svg" type="image/svg+xml"><link rel="alternate icon" href="{r}favicon.ico" sizes="16x16 32x32 48x48"><link rel="apple-touch-icon" href="{r}img/apple-touch-icon.png">
<link rel="preload" href="{r}fonts/jost-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
{pre}
<link rel="stylesheet" href="{r}css/site.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>{SITE_LD if not path and not EN else ''}
</head>
<body class="{'top-dark' if dark_top else 'top-light'}">
<a class="skip" href="#main">Przejdź do treści</a>
<header class="hdr" id="hdr">
  <div class="wrap hdr-in">
    <a class="brand" href="{r or './'}" aria-label="Szkico, strona główna">{LOGO}</a>
    <nav class="nav" id="nav" aria-label="Główna">{nav}<a class="btn btn-sm btn-solid nav-cta" href="{r}kontakt/?temat=konsultacja">Bezpłatna konsultacja</a></nav>
    {langs('pl', './', r + (other or 'en/'))}
    <button class="burger" id="burger" aria-expanded="false" aria-controls="nav"><span class="sr">Menu</span><i></i><i></i></button>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="ftr">
  <div class="wrap ftr-grid">
    <div class="ftr-brand">{LOGO}<p>Strony, wideo i 3D dla firm.<br>Od szkicu do strony.</p></div>
    <div><p class="meta">Dla kogo</p>{''.join(f'<a href="{r}{h}">{t}</a>' for h, t in FOR_WHOM)}</div>
    <div><p class="meta">Mapa</p><a href="{r or './'}">Start</a>{''.join(f'<a href="{r}{h}">{t}</a>' for h, t in NAV)}</div>
    <div><p class="meta">Kontakt</p><a data-contact="email" href="mailto:{EMAIL}">{EMAIL}</a><span data-contact="phone"></span><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a data-contact="instagram" href="#" hidden>Instagram</a><span data-contact="hours"></span></div>
    <div><p class="meta">Informacje</p><a href="{r}polityka-prywatnosci/">Polityka prywatności</a><button type="button" class="linkbtn" data-cookie-settings>Ustawienia cookies</button></div>
  </div>
  <div class="wrap ftr-low"><span>© 2026 Szkico</span><span class="meta">Zdjęcia: Unsplash (licencja Unsplash). Projekty w realizacjach są koncepcyjne.</span>{credit}</div>
</footer>
<div class="cookie" id="cookie" role="dialog" aria-modal="false" aria-labelledby="cookie-t" hidden>
  <p id="cookie-t"><b>Pliki cookies.</b> Analityczne i marketingowe włączymy tylko za Twoją zgodą. <a href="{r}polityka-prywatnosci/">Szczegóły</a></p>
  <div class="cookie-opts" id="cookie-opts" hidden>
    <label><input type="checkbox" checked disabled> Niezbędne (zawsze włączone)</label>
    <label><input type="checkbox" id="ck-an"> Analityczne</label>
    <label><input type="checkbox" id="ck-mk"> Marketingowe</label>
  </div>
  <div class="cookie-btns">
    <button type="button" class="btn btn-sm btn-solid" data-ck="all">Akceptuję</button>
    <button type="button" class="btn btn-sm btn-solid" data-ck="none">Odrzucam</button>
    <button type="button" class="btn btn-sm btn-line" data-ck="set" aria-expanded="false" aria-controls="cookie-opts">Ustawienia</button>
  </div>
</div>
<script src="{r}data/config.js"></script>
<script src="{r}js/site.js"></script>
</body>
</html>
'''
    if not EN:
        out = HERE / path / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(fix_text(html, html=True), encoding='utf-8')
    elif other:
        back = '../' * other.count('/')
        ld.pop('areaServed')  # po angielsku bez ograniczenia do Polski
        ld |= {'description': 'Websites, online shops, video and 3D animation for businesses.', 'url': BASE + 'en/', 'priceRange': f'from ${P["landing"]}'}
        h = (html.replace(langs('pl', './', r + other), langs('en', back + path, './')) if EN_PUBLIC else html).replace('<html lang="pl">', '<html lang="en">').replace('pl_PL', 'en_GB').replace(WA, WA_EN)
        h = h.replace(f'rel="canonical" href="{url}"', f'rel="canonical" href="{BASE + other}"').replace(f'og:url" content="{url}"', f'og:url" content="{BASE + other}"')
        h = re.sub(r'(<script type="application/ld\+json">).*?(</script>)', lambda m: m[1] + json.dumps(ld, ensure_ascii=False) + m[2], h)
        out = HERE / other / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(en.to_en(h, path), encoding='utf-8')
    return url


def pagehead(photo, h1a, h1b, lead, r='../'):
    return f'''<section class="phead{' phead-btn' if photo == 'przycisk' else ''}">
  <picture class="bg"><source media="(max-width:800px)" srcset="{r}img/{photo}-m.webp"><img src="{r}img/{photo}.webp" alt="" width="1600" height="1067"></picture>
  <div class="wrap phead-in">
    <h1 class="h1 rv">{h1a} <span class="tone">{h1b}</span></h1>
    <p class="lead rv">{lead}</p>
  </div>
</section>'''


def href(u, r):
    return u if u.startswith('http') else r + u


def nowa(u):
    return '' if u.startswith('realizacje/') else ' target="_blank" rel="noopener"'  # własna strona otwiera się tutaj, demo w nowej karcie


def shot(slug, name, r):
    return f'''<span class="shot"><img src="{r}../portfolio/{slug}-d.webp" alt="Strona {name}: widok na komputerze" width="960" height="600" loading="lazy"></span>
<span class="phone"><img src="{r}../portfolio/{slug}-m.webp" alt="Strona {name}: widok na telefonie" width="390" height="844" loading="lazy"></span>'''


SERVICES = [
    ('strony', 'Nowa strona firmowa', 'Projekt od zera pod Twoją branżę: od jednej strony po osiem podstron. Bez gotowych szablonów.', price('landing')),
    ('redesign' if EN else 'przebudowa-strony/', 'Redesign starej strony', 'Nowy wygląd, szybkość i wersja na telefon. Zachowujemy adres i to, co działa w Google.', price('wizytowka')),
    ('strony', 'Sklep internetowy', 'Katalog, koszyk, płatności i dostawy. Produkty i ceny dodajesz sam.', price('sklep')),
    ('dodatki', 'SEO i treści', 'Teksty, które odpowiadają na pytania klientów, i konfiguracja pod Google.', price('seo')),
    ('google', 'Więcej klientów z Google', 'Profil Firmy w Google, zestaw do zbierania opinii i automatyczny SMS lub e-mail po każdym zapytaniu.', price('zapytania')),
    ('dodatki', 'Opieka i zmiany', 'Aktualizacje, kopie zapasowe i drobne poprawki, gdy nie masz na nie czasu.', price('opieka', suffix='/mies.')),
    ('wideo-dla-saas/', 'Wideo dla aplikacji i SaaS', 'Ekran aplikacji w ruchu: na stronę, do reklam i na premierę.', price('saas')),
    ('animacje-3d/', 'Wideo i 3D', 'Film na stronę główną, rolki, animowane logo i produkt w 3D.', price('logo')),
]

INCLUDED = [
    ('Wersja na telefon', 'Projektujemy najpierw na ekran telefonu, sprawdzamy na pięciu szerokościach.'),
    ('Podstawy SEO', 'Tytuły, opisy, mapa strony, dane firmy dla Google, szybkie ładowanie.'),
    ('Cookies i RODO', 'Baner zgód, który naprawdę blokuje analitykę, i polityka prywatności.'),
    ('Samodzielne zmiany', 'Ceny, godziny i kontakt w jednym pliku lub panelu, z instrukcją.'),
    ('Działający formularz', 'Zapytania trafiają na Twój e-mail albo WhatsApp.'),
    ('Domena', 'Rejestracja lub przeniesienie domeny w cenie strony.'),
]

STEPS = [
    ('Dzień 1', 'Bezpłatna konsultacja', '20 minut rozmowy o Twojej firmie i klientach. Mówimy, jakiej strony potrzebujesz i ile będzie kosztować.'),
    ('Dzień 3', 'Kierunek i wycena', 'Moodboard, struktura i stała cena. Wiesz, co dostaniesz i za ile, zanim cokolwiek zapłacisz.'),
    ('Tydzień 1–2', 'Projekt i produkcja', 'Najpierw pierwszy ekran, potem całość. Dwie rundy poprawek w cenie.'),
    ('Tydzień 3', 'Start', 'Publikacja, podstawy SEO, wizytówka Google, krótka instrukcja zmian. Dalej opieka techniczna, jeśli chcesz.'),
]


def works(slugs, r=''):
    """Karty prac: na komputerze lekko obracają się za kursorem, a strona w środku się przewija."""
    out = ''
    for slug in slugs:
        s, n, w, pg, u = next(x for x in WORKS if x[0] == slug)
        out += f'''<a class="work rv" href="{href(u, r)}"{nowa(u)}><span class="tilt" data-tall="{r}img/new/{s}-tall.webp">{shot(s, n, r)}</span><span class="work-cap"><b>{n}</b><span>{w}</span><span class="meta">Projekt koncepcyjny, {pg}</span></span>{EXT if nowa(u) else ''}</a>'''
    return f'<div class="works">{out}</div>'


def film(slug, title, desc, w, h, r=''):
    v = '?v=5' if slug == 'held-by-air' else ''  # nowa wersja pliku pod tą samą nazwą: zmienić numer, inaczej przeglądarka pokaże starą
    return f'''<figure class="film{' film-v' if h > w else ''}"><div class="film-box"><video poster="{r}img/new/{slug}.webp{v}" width="{w}" height="{h}" preload="none" playsinline><source src="{r}video/{slug}-m.mp4{v}" media="(max-width:860px)" type="video/mp4"><source src="{r}video/{slug}.mp4{v}" type="video/mp4"></video><button type="button" class="play" aria-label="Odtwórz film: {title}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l12.5-7.5z" fill="currentColor"/></svg></button></div><figcaption><b>{title}</b><span>{desc}</span></figcaption></figure>'''


FILMS = {
    'mollith': ('MOLLITH', f'Spot 3D wymyślonej marki mebli, od {zl(P["spot"])}', 1280, 720),
    'mollith-pion': ('MOLLITH', f'Spot 3D wymyślonej marki mebli, od {zl(P["spot"])}', 720, 1280),
    'held-by-air': ('Held by Air', f'Spot reklamowy 3D, od {zl(P["spot"])}', 1280, 720),
    'bmw-hotel': ('BMW przed hotelem', f'Rolka 3D, od {zl(P["rolka"])}', 720, 1280),
    'bmw-zima': ('Od siatki do filmu', f'Rolka 3D ze sceną z Blendera, od {zl(P["rolka"])}', 720, 1280),
    'kula': ('Kto dziś odbiera telefony?', f'Rolka 3D na święta, od {zl(P["rolka"])}', 720, 1280),
    'pusty-pokoj': ('Pusty pokój, urządzony', f'Pokój w 3D ze zdjęcia, od {zl(P["pokoj"])}', 720, 1280)}


def saas(r):
    return f'''<section class="sec sec-paper" id="saas"><div class="wrap split">
  <div><h2 class="h2 rv">Wideo dla aplikacji <span class="tone">i SaaS</span></h2><p class="rv">Pokazujemy, co robi Twoja aplikacja, zanim ktoś założy konto. Film na stronę, do reklam i na premierę nowej funkcji.</p><p class="rv">Do 30 sekund {price('saas')}, zwykle do tygodnia. Wystarczą zrzuty ekranu albo dostęp testowy.</p><p class="rv"><a class="more" href="{r}wideo-dla-saas/">Jak powstaje taki film</a></p></div>
  {film('elan', 'ELAN', 'Reklama wymyślonej aplikacji do planowania pracy. Projekt własny.', 1280, 720, r)}
</div></section>'''


def meble(r):
    return f'''<section class="sec sec-paper" id="meble"><div class="wrap split">
  <div><h2 class="h2 rv">Meble <span class="tone">w 3D</span></h2><p class="rv">Kamienna kula spada na sofę z kamienia, a kamień zmienia się w miękką tkaninę. Meble, wnętrze i światło powstały w komputerze.</p><p class="rv">Spot do 30 sekund {price('spot')}, prostszy film o jednym produkcie {price('produkt')}.</p><p class="rv"><a class="more" href="{r}animacje-3d/">Więcej o animacjach 3D</a></p></div>
  {film('mollith', *FILMS['mollith'], r)}
</div></section>'''


def films(reels, r='', lead='held-by-air'):
    """Jeden film szeroko, obok pionowe rolki; na telefonie rolki przesuwa się palcem."""
    one = lambda s: film(s, *FILMS[s], r)
    return f'<div class="films" style="--n:{len(reels)}">{one(lead)}<div class="reels" tabindex="0" role="group" aria-label="Rolki">{"".join(map(one, reels))}</div></div><p class="meta films-note">Filmy z autami to nieoficjalne projekty własne, niezwiązane z Porsche AG ani BMW AG.</p>'


def person(r='', more=True):
    link = f'<a class="btn btn-line btn-line-dark" href="{r}studio/">Zasady i proces</a>' if more else ''
    return f'''<section class="sec sec-paper" id="kto"><div class="wrap split">
  <h2 class="h2 rv">Rozmawiasz z osobą, która robi Twoją stronę.</h2>
  <div class="prose who rv"><div class="who-top"><img src="{r}img/new/anton.webp" alt="" width="288" height="288" loading="lazy"><p><b>Anton</b><span>prowadzi Szkico</span></p></div>
    <p>Projektuję strony, piszę do nich kod i publikuję je pod Twoim adresem. Wideo i animacją zajmuję się od 2022 roku, więc film do strony też powstaje u mnie.</p>
    <p>Mieszkam w Śremie pod Poznaniem, pracuję z firmami z całej Polski. Od pierwszej rozmowy do publikacji masz jeden numer telefonu.</p>
    <div class="btns"><a class="btn btn-solid" href="{WA}" target="_blank" rel="noopener">Napisz na WhatsApp</a>{link}</div></div>
</div></section>'''


def quickcalc(r=''):
    packs = ''.join(opt('s', n, n + (' (od)' if k == 'sklep' else ''), P[k], checked=(k == 'firmowa')) for k, n, _ in PACKS)
    adds = ''.join(opt('x', n, n, P[k], kind='checkbox', note='od ' + zl(P[k])) for k, n in (('animacje', 'Animacje'), ('seo', 'SEO'), ('tresci', 'Treści')))
    return f'''<section class="sec sec-dark" id="cena"><div class="wrap calc">
  <div><h2 class="h2 rv">Ile kosztuje Twoja strona?</h2><p class="rv">Zaznacz pakiet i dodatki. Ostateczną kwotę podajemy po rozmowie, zawsze przed startem. Domena jest w cenie.</p><p class="rv"><a class="more" href="{r}uslugi/#kalkulator">Wszystkie dodatki i opieka</a></p></div>
  <form class="calc-f rv" id="calc" aria-describedby="calc-sum">
    <fieldset><legend>Pakiet</legend>{packs}</fieldset>
    <fieldset><legend>Dodatki</legend>{adds}</fieldset>
    <div class="calc-sum" id="calc-sum" aria-live="polite"><div><span class="meta">Strona (jednorazowo)</span><b id="c-once">{zl(P['firmowa'])}</b></div><a class="btn btn-light" id="c-send" href="{r}kontakt/">Wyślij to zestawienie {ARROW}</a></div>
  </form>
</div></section>'''


BEFORE_AFTER = '''<section class="sec sec-paper" id="przed-po"><div class="wrap">
  <div class="sec-head"><h2 class="h2 rv">Ta sama firma, inna strona.</h2><p class="rv">Przesuń suwak. Przykład poglądowy: obie wersje przygotowaliśmy sami dla fikcyjnego studia detailingu.</p></div>
  <div class="ba rv" id="ba"><img src="{r}img/new/po.webp" alt="Po zmianie: ciemna strona z wyraźną ofertą, ceną i przyciskiem rezerwacji" width="1440" height="900" loading="lazy">
    <div class="ba-old"><img src="{r}img/new/przed.webp" alt="Przed zmianą: przestarzała strona z drobnym tekstem i bez cennika" width="1440" height="900" loading="lazy"></div>
    <span class="ba-tag ba-l">Przed</span><span class="ba-tag ba-r">Po</span><i class="ba-bar"></i>
    <input type="range" min="0" max="100" value="42" aria-label="Porównaj starą i nową stronę"></div>
</div></section>'''


def home():
    rows = ''.join(f'''<a class="srow rv" href="{i if "/" in i else "uslugi/#" + i}"><h3>{t}</h3><span class="srow-p">{p}</span></a>''' for i, t, d, p in SERVICES if t != 'SEO i treści')  # SEO jest w dodatkach
    body = f'''<section class="hero hero3d" id="hero">
  <div class="hero-pin">
    <canvas id="scene" aria-hidden="true" data-base="img/3d/"></canvas><i class="hero-shade"></i>
    <noscript><img class="hero-still" src="img/3d/still.webp" alt="" width="1600" height="1000"></noscript>
    <div class="wrap hero-in">
      <p class="h1 hero-h rv">Od szkicu <span class="tone">do strony.</span></p>
      <h1 class="lead rv">Strony internetowe, wideo i 3D dla firm w całej Polsce.</h1>
      <div class="btns rv"><a class="btn btn-light" href="kontakt/?temat=konsultacja">Bezpłatna konsultacja {ARROW}</a><a class="btn btn-line" href="realizacje/">Zobacz realizacje</a></div>
      <a class="hero-vid rv" href="#wideo"><span><img src="img/new/held-by-air.webp?v=5" alt="" width="1280" height="720"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg></span>Zobacz wideo i 3D</a>
      <p class="hero-fact rv">Strona {price('landing')}, rolka 3D {price('rolka')}.</p>
    </div>
  </div>
</section>
<section class="sec sec-dark" id="realizacje"><div class="wrap one">
  {works(['widno'])}
  <div><h2 class="h2 rv">Realizacje</h2>
    <p class="rv">{cases.CASES['widno']['lead'][0]}</p>
    <a class="btn btn-line rv" href="realizacje/">Wszystkie realizacje</a></div>
</div></section>
<section class="sec sec-dark sec-next" id="wideo"><div class="wrap">
  <div class="sec-head"><h2 class="h2 rv">Wideo, animacja i 3D</h2><p class="rv">Spot na stronę główną, rolka na Instagram albo produkt w 3D. W tym samym stylu co strona.</p></div>
  {films(['mollith-pion', 'bmw-hotel', 'kula'])}
  <a class="btn btn-line films-cta" href="uslugi/#wideo">Cennik wideo i 3D</a>
</div></section>
<section class="sec"><div class="wrap split">
  <div><h2 class="h2 rv">Strony i wideo dla firm.<br><span class="tone">Od projektu po opiekę.</span></h2><a class="more rv" href="uslugi/#kalkulator">Policz cenę w kalkulatorze</a></div>
  <div class="srows">{rows}</div>
</div></section>
{person()}'''
    return page('', 'Strony internetowe dla firm w całej Polsce | Szkico', f'Projektujemy strony internetowe, sklepy, wideo i animacje 3D dla firm w całej Polsce. Pracujemy zdalnie. Stała cena od {P["landing"]} zł, domena w cenie.', body)


def opt(group, val, label, cost, unit='', checked=False, kind='radio', note=None):
    c = ' checked' if checked else ''
    em = note or zl(cost) + unit
    return f'<label class="opt"><input type="{kind}" name="{group}" value="{val}" data-cost="{cost}" data-unit="{unit}"{c}><span>{label}<em>{em}</em></span></label>'


PACKS = [('landing', 'Landing page', 'Jedna strona pod jedną usługę lub kampanię reklamową.'),
         ('wizytowka', 'Wizytówka', 'Oferta, cennik, godziny, kontakt z mapą. Do 3 sekcji.'),
         ('firmowa', 'Strona firmowa', 'Do 5 podstron: oferta, realizacje, o firmie, kontakt z formularzem.'),
         ('premium', 'Premium', 'Do 8 podstron, animacje, rozbudowane SEO i pomoc w tekstach.'),
         ('sklep', 'Sklep', 'Katalog produktów, koszyk, płatności, dostawy. Produkty dodajesz sam.')]


GOOGLE = [('Profil Firmy w Google', 'Zakładamy lub porządkujemy wizytówkę w Mapach: kategorie, godziny, usługi, zdjęcia i link do strony. Weryfikację potwierdzasz kodem od Google.', price('google', '')),
          ('Zestaw do opinii', 'Krótki link do wystawienia opinii, kod QR do druku na ladę lub paragon i gotowe wiadomości SMS i WhatsApp z prośbą o opinię.', price('opinie', '')),
          ('Odpowiedź na każde zapytanie', 'Wiadomość z formularza trafia do arkusza Google, a klient od razu dostaje SMS lub e-mail z potwierdzeniem. Żadne zapytanie nie ginie. <span class="nw">SMS-y</span> opłacasz u operatora, kilkanaście groszy za sztukę.', price('zapytania', ''))]
GKEYS = ['google', 'opinie', 'zapytania']


VIDEO = [
    ('logo', 'Animowane logo', 'Do 8 sekund, na początek filmu, stronę i rolki. Zwykle 3–5 dni.'),
    ('pokoj', 'Pokój w 3D', 'Pusty pokój ze zdjęcia, urządzony i pokazany w ruchu. Zwykle do tygodnia.'),
    ('rolka', 'Rolka 3D', 'Do 20 sekund, w pionie, na Instagram i TikTok. Zwykle do tygodnia.'),
    ('produkt', 'Produkt w 3D', 'Do 20 sekund: mebel, opakowanie lub urządzenie z każdej strony. Zwykle do tygodnia.'),
    ('saas', 'Wideo dla SaaS', 'Do 30 sekund: ekran Twojej aplikacji w ruchu i jedna historia. Zwykle do tygodnia.'),
    ('spot', 'Spot reklamowy 3D', 'Do 30 sekund, kilka scen i własna historia. Termin podajemy po rozmowie.'),
]


def uslugi():
    srows = ''.join(f'<div class="prow"><b>{n}</b><span>{d}</span>{price(k, "od " if k == "sklep" else "")}</div>' for k, n, d in PACKS)
    adds = [('Dodatkowa podstrona', 'Np. osobna strona dla każdej usługi.', price('podstrona', '')),
            ('Animacje', 'Płynne wejścia sekcji, efekty przy przewijaniu.', price('animacje')),
            ('SEO', 'Słowa kluczowe, opisy, wizytówka Google, dane strukturalne.', price('seo')),
            ('Treści', 'Teksty pisane pod klienta i pod Google.', price('tresci')),
            ('Opieka', 'Aktualizacje, kopie zapasowe, drobne poprawki.', price('opieka', suffix='/mies.')),
            ('Zmiany na godziny', 'Gdy potrzebujesz czegoś raz na jakiś czas.', price('zmiany', '', '/godz.'))]
    arows = ''.join(f'<div class="prow"><b>{a}</b><span>{b}</span>{c}</div>' for a, b, c in adds)
    grows = ''.join(f'<div class="prow"><b>{a}</b><span>{b}</span>{c}</div>' for a, b, c in GOOGLE)
    gopts = ''.join(opt('g', a, a, P[k], kind='checkbox') for (a, _, _), k in zip(GOOGLE, GKEYS))
    packs = ''.join(opt('s', n, n + (' (od)' if k == 'sklep' else ''), P[k], checked=(k == 'firmowa')) for k, n, _ in PACKS)
    inc = ''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a, b in INCLUDED)
    vrows = ''.join(f'<div class="prow"><b>{n}</b><span>{d}</span>{price(k)}</div>' for k, n, d in VIDEO)
    calc = f'''<section class="sec sec-paper" id="kalkulator">
  <div class="wrap calc">
    <div><h2 class="h2 rv">Kalkulator <span class="tone">ceny strony</span></h2>
      <p class="rv">Wybierz pakiet i dodatki. Pozycje „od” to cena startowa: ostateczną kwotę podajemy po rozmowie, zawsze przed rozpoczęciem pracy.</p></div>
    <form class="calc-f" id="calc" aria-describedby="calc-sum">
      <fieldset><legend>Pakiet</legend>{packs}</fieldset>
      <fieldset><legend>Dodatkowe podstrony</legend>
        <div class="step"><button type="button" class="step-b" data-step="-1" aria-label="Mniej podstron">−</button><input type="number" name="pod" id="pod" value="0" min="0" max="30" inputmode="numeric" data-cost="{P['podstrona']}" data-label="Dodatkowe podstrony" aria-label="Liczba dodatkowych podstron"><button type="button" class="step-b" data-step="1" aria-label="Więcej podstron">+</button><span class="meta">× {zl(P['podstrona'])}</span></div>
      </fieldset>
      <fieldset><legend>Dodatki</legend>{opt('x', 'Animacje', 'Animacje', P['animacje'], kind='checkbox', note='od ' + zl(P['animacje']))}{opt('x', 'SEO', 'SEO', P['seo'], kind='checkbox', note='od ' + zl(P['seo']))}{opt('x', 'Treści', 'Treści', P['tresci'], kind='checkbox', note='od ' + zl(P['tresci']))}</fieldset>
      <fieldset><legend>Więcej klientów z Google</legend>{gopts}</fieldset>
      <fieldset><legend>Po starcie</legend>{opt('o', '', 'Bez opieki', 0, checked=True)}{opt('o', 'Opieka', 'Opieka techniczna', P['opieka'], '/mies.', note='od ' + zl(P['opieka']) + '/mies.')}</fieldset>
      <div class="calc-sum" id="calc-sum" aria-live="polite">
        <div><span class="meta">Strona (jednorazowo)</span><b id="c-once">0 zł</b></div>
        <div><span class="meta">Miesięcznie</span><b id="c-month">0 zł</b></div>
        <a class="btn btn-solid" id="c-send" href="../kontakt/">Wyślij to zestawienie {ARROW}</a>
      </div>
    </form>
  </div>
</section>'''
    body = pagehead('p618', 'Usługi', 'i ceny.', 'Strona internetowa, dodatki do niej oraz wideo i 3D. Cenę ustalamy przed startem.') + f'''
<nav class="tabs" aria-label="Rodzaj usługi"><div class="wrap"><a href="#strony" aria-current="true">Strony</a><a href="#dodatki">Dodatki</a><a href="#wideo">Wideo i 3D</a></div></nav>
<div class="panel on">
<section class="sec" id="strony"><div class="wrap split">
  <div><h2 class="h2 rv">Pakiety</h2><p class="rv">Projekt od zera pod Twoją branżę, bez gotowych szablonów. Nie wiesz, który pakiet wybrać? Zacznij od bezpłatnej konsultacji, podpowiemy.</p></div>
  <div class="prows rv">{srows}</div>
</div></section>
<section class="sec sec-paper" id="redesign"><div class="wrap split">
  <div><h2 class="h2 rv">Redesign</h2><p class="rv">Masz stronę, ale wstydzisz się ją wysłać klientowi? Robimy ją od nowa i zostawiamy to, co już pracuje.</p></div>
  <div class="prose rv"><p>Zachowujemy adres strony i domenę, przenosimy treści, które się sprawdzają, i ustawiamy przekierowania, żeby nie stracić pozycji w Google. Zmieniamy wygląd, szybkość, wersję na telefon i drogę klienta do kontaktu.</p><p>Redesign kosztuje {price('wizytowka')}. Przy większej stronie cena jest taka jak pakietu o tej samej liczbie podstron. Na bezpłatnej konsultacji powiemy, co w obecnej stronie zmienić.</p>{'' if EN else '<p><a class="more" href="../przebudowa-strony/">Jak przebiega przebudowa strony</a></p>'}</div>
</div></section>
{BEFORE_AFTER.replace('{r}', '../')}
<section class="sec" id="w-cenie"><div class="wrap split">
  <h2 class="h2 rv">W każdej stronie <span class="tone">bez dopłat.</span></h2>
  <div class="faq rv">{inc}</div>
</div></section>
{calc}
<section class="sec"><div class="wrap split">
  <h2 class="h2 rv">Pytania</h2>
  <div class="faq rv">
    <details><summary>Ile kosztuje strona internetowa dla firmy?</summary><p>Prosty landing page kosztuje {zl(P['landing'])}, strona firmowa do 5 podstron {zl(P['firmowa'])}, a sklep {price('sklep')}. Domena jest w cenie.</p></details>
    <details><summary>Czy pracujecie z firmami z całej Polski?</summary><p>Tak, zdalnie. Rozmawiamy przez telefon lub wideo, a projekt oglądasz pod prywatnym linkiem.</p></details>
    <details><summary>Czy domena jest w cenie?</summary><p>Tak, przy każdej stronie. Pomagamy też przenieść istniejącą domenę.</p></details>
    <details><summary>Co z hostingiem?</summary><p>Dobieramy hosting do projektu i omawiamy jego koszt przed startem. Prosta strona może działać bez miesięcznych opłat za serwer.</p></details>
    <details><summary>Czy sam zmienię ceny albo godziny otwarcia?</summary><p>Tak. Dane, które zmieniają się najczęściej, trzymamy w jednym pliku lub prostym panelu. Dostajesz krótką instrukcję.</p></details>
    <details><summary>Ile trwa zrobienie strony?</summary><p>Wizytówka zwykle 1–2 tygodnie, strona firmowa 2–3 tygodnie od momentu, gdy mamy treści i zdjęcia.</p></details>
    <details><summary>Czy muszę mieć zdjęcia i teksty?</summary><p>Nie. Na start możemy użyć licencjonowanych zdjęć, a teksty napisać za Ciebie (dodatek „Treści”).</p></details>
    <details><summary>Jak wygląda płatność?</summary><p>50% zaliczki na start, reszta po akceptacji projektu i przed publikacją. Opieka płatna z góry za miesiąc.</p></details>
  </div>
</div></section>
</div>
<div class="panel">
<section class="sec" id="dodatki"><div class="wrap split">
  <div><h2 class="h2 rv">Dodatki</h2><p class="rv">Dobierasz tylko to, czego potrzebujesz. Wszystko wpisujemy do wyceny przed startem.</p></div>
  <div class="prows rv">{arows}</div>
</div></section>
<section class="sec sec-paper" id="google"><div class="wrap split">
  <div><h2 class="h2 rv">Więcej klientów <span class="tone">z Google</span></h2><p class="rv">Klient najpierw szuka firmy w Mapach Google i patrzy na opinie. Dopiero potem wchodzi na stronę albo dzwoni. Te trzy rzeczy można zamówić razem ze stroną albo osobno.</p></div>
  <div class="prows rv">{grows}</div>
</div></section>
</div>
<div class="panel">
<section class="sec" id="wideo"><div class="wrap split">
  <div><h2 class="h2 rv">Wideo i 3D</h2><p class="rv">Scenę, światło i ruch kamery robimy w komputerze, więc nie potrzebujesz planu zdjęciowego. W cenie: scenariusz, muzyka i dwie rundy poprawek.</p><a class="btn btn-solid rv" href="../kontakt/">Zapytaj o wideo</a><p class="rv"><a class="more" href="../animacje-3d/">Więcej o animacjach 3D</a></p></div>
  <div class="prows rv">{vrows}</div>
</div></section>
<section class="sec sec-dark"><div class="wrap">
  <div class="sec-head"><h2 class="h2 rv">Przykłady z ceną</h2><p class="rv">Pod każdym filmem jest rodzaj i cena startowa podobnego zlecenia.</p></div>
  {films(['bmw-hotel', 'kula', 'pusty-pokoj'], '../', 'mollith')}
</div></section>
{saas('../')}
<section class="sec"><div class="wrap split">
  <h2 class="h2 rv">Pytania o wideo</h2>
  <div class="faq rv">
    <details><summary>Od czego zależy cena?</summary><p>Od długości, liczby scen i tego, czy trzeba zbudować model od zera. Jeśli masz model 3D od producenta lub projektanta, wychodzi taniej. Dokładną kwotę podajemy przed startem.</p></details>
    <details><summary>Co muszę przygotować?</summary><p>Zdjęcia i wymiary produktu, plik z logo, zdjęcia pokoju albo zrzuty ekranu aplikacji. Jeśli czegoś brakuje, powiemy, co i jak sfotografować.</p></details>
    <details><summary>Od kiedy liczy się termin?</summary><p>Od dnia, gdy mamy materiały i zaliczkę. Najpierw pokazujemy nieruchome kadry, a po Twojej akceptacji robimy ruch.</p></details>
    <details><summary>W jakim formacie dostanę film?</summary><p>W pionie na Instagram i TikTok albo w poziomie na stronę i YouTube. Drugi format wyceniamy razem z pierwszym.</p></details>
    <details><summary>Jak wygląda płatność za wideo?</summary><p>50% zaliczki na start, reszta po akceptacji filmu i przed wysłaniem gotowego pliku.</p></details>
  </div>
</div></section>
</div>'''

    return page('uslugi/', 'Cennik stron internetowych i wideo 3D | Szkico', f'Landing od {P["landing"]} zł, wizytówka {P["wizytowka"]} zł, strona firmowa {P["firmowa"]} zł, sklep od {P["sklep"]} zł. Rolka 3D od {P["rolka"]} zł. Kalkulator ceny.', body, photo='p618')




def kejs(slug, nast):
    """Strona jednej realizacji: film z ekranu, zadanie, rozwiązanie, funkcje i podgląd na telefonie."""
    c, r, n = cases.CASES[slug], '../../', cases.CASES[nast]
    t = lambda k: c[k][0]
    demo = f'{r}demo/{c["demo"]}/'
    funcs = ''.join(f'<div class="srow srow-static rv"><h3>{h[0]}</h3><p>{p[0]}</p></div>' for h, p in c['funcs'])
    phones = ''.join(f'<img src="{r}img/new/{slug}-t{i}.webp" alt="{c["name"]} na telefonie, widok {i}" width="585" height="1266" loading="lazy">' for i in (1, 2, 3))
    body = f'''<section class="sec sec-dark kejs-top"><div class="wrap">
  <h1 class="h1 rv">{c["name"]}</h1><p class="lead rv">{t("lead")}</p>
  <div class="btns rv"><a class="btn btn-light" href="{demo}" target="_blank" rel="noopener">Otwórz stronę{EXT}</a><a class="btn btn-line" href="{r}kontakt/">Zapytaj o podobną</a></div>
  {film('strona-' + slug, 'Zobacz stronę w działaniu', 'Film z ekranu, bez dźwięku', 1280, 800, r)}
</div></section>
<section class="sec"><div class="wrap kejs-dwa">
  <div class="prose rv"><h2 class="h2">Zadanie</h2><p>{t("task")}</p></div>
  <div class="prose rv"><h2 class="h2">Rozwiązanie</h2><p>{t("solution")}</p></div>
</div></section>
<section class="sec sec-paper"><div class="wrap split">
  <h2 class="h2 rv">Co potrafi</h2><div class="srows">{funcs}</div>
</div></section>
<section class="sec sec-dark"><div class="wrap kejs-tel"><h2 class="h2 rv">Na telefonie</h2><div class="kejs-t" tabindex="0" role="group" aria-label="Na telefonie">{phones}</div></div></section>
<section class="sec"><div class="wrap split">
  <h2 class="h2 rv">Co z tego ma właściciel</h2>
  <div class="prose rv"><p>{t("gain")}</p><p>Strona firmowa do 5 podstron kosztuje {price('firmowa', '')}. Kalendarz, konfigurator albo katalog wyceniamy przed startem.</p><p class="meta">To projekt koncepcyjny. Marka, ceny i dane na stronie są przykładowe.</p>
  <div class="btns"><a class="btn btn-solid" href="{r}kontakt/">Zapytaj o podobną</a></div></div>
</div></section>
<a class="kejs-dalej" href="../{nast}/"><span class="wrap"><span class="meta">Następna realizacja</span><span class="h2">{n["name"]}</span><span>{n["trade"][0]}</span></span></a>'''
    return page(f'realizacje/{slug}/', f'{c["name"]}: {t("trade")[0].lower() + t("trade")[1:]} | Szkico', t('lead'), body)


def kejsy():
    k = list(cases.CASES)
    return [kejs(s, k[(i + 1) % len(k)]) for i, s in enumerate(k)]


def realizacje():
    r = '../'
    prace = ''.join(f'''<a class="praca rv" href="{s}/"><span class="praca-img"><img src="../../portfolio/{s}-d.webp" alt="Strona {c['name']}: widok na komputerze" width="1440" height="900" loading="{'eager' if i == 0 else 'lazy'}"><video muted loop playsinline preload="none" src="{r}video/strona-{s}-m.mp4" aria-hidden="true" tabindex="-1"></video></span><span class="praca-txt"><b>{c['name']}</b><span class="meta">{c['trade'][0]}</span><span>{c['lead'][0]}</span></span></a>''' for i, (s, c) in enumerate(cases.CASES.items()))
    rows = ''.join(f'''<a class="wrow rv" href="{href(u, r)}" target="_blank" rel="noopener"><span class="wrow-img"><img src="../../portfolio/{s}-d.webp" alt="" width="960" height="600" loading="lazy"></span><b>{n}</b><span>{w}</span><span class="meta">{pg}</span>{EXT}</a>''' for s, n, w, pg, u in WORKS[len(cases.CASES):])
    body = pagehead('p887', 'Realizacje', '', 'Strony i filmy to projekty koncepcyjne: przygotowaliśmy je dla prawdziwych branż, żeby pokazać sposób pracy. Każdą stronę można otworzyć, a każdy film obejrzeć z dźwiękiem.') + f'''
<nav class="tabs" aria-label="Rodzaj realizacji"><div class="wrap"><a href="#strony" aria-current="true">Strony</a><a href="#wideo">Wideo i 3D</a></div></nav>
<div class="panel on">
<section class="sec" id="strony"><div class="wrap prace">{prace}</div></section>
<section class="sec sec-paper"><div class="wrap">
  <h2 class="h2 rv">Starsze projekty</h2>
  <div class="wrows">{rows}</div>
</div></section>
</div>
<div class="panel">
<section class="sec sec-dark" id="wideo"><div class="wrap">
  <div class="sec-head"><h2 class="h2 rv">Wideo, animacja i 3D</h2><p class="rv">Spot, rolka i film dla nieruchomości. Kliknij, żeby obejrzeć z dźwiękiem.</p></div>
  {films(['bmw-hotel', 'bmw-zima', 'kula', 'pusty-pokoj'], r)}
</div></section>
{meble(r)}
{saas(r)}
</div>'''
    body = body.replace('src="../../../portfolio', 'src="../../portfolio')
    return page('realizacje/', 'Realizacje: strony internetowe i wideo 3D | Szkico', 'Projekty koncepcyjne stron dla wynajmu aut, detailingu, gastronomii, salonów i komisów. Zobacz działające strony i opis rozwiązań.', body, photo='p887')


def studio():
    rules = [('Zakres, termin i cena na piśmie', 'Przed startem piszemy, co dostaniesz, kiedy i za ile.'),
             ('Uczciwie o Google', 'Nikt nie może zagwarantować pierwszego miejsca. Robimy to, co od nas zależy, i pokazujemy efekty.'),
             ('Strona, którą sam zmienisz', 'Ceny, godziny i zdjęcia zmieniasz bez programisty. Nie uzależniamy Cię od siebie.'),
             ('Liczy się zapytanie', 'Każda strona prowadzi do telefonu, formularza albo rezerwacji.'),
             ('Własny projekt i prawdziwe treści', 'Nie sprzedajemy gotowego szablonu jako projektu na wyłączność i nie piszemy wymyślonych opinii ani statystyk.')]
    rr = ''.join(f'<div class="srow srow-static rv"><h3>{a}</h3><p>{b}</p></div>' for a, b in rules)
    steps = ''.join(f'<li class="rv"><span class="meta">{a}</span><h3>{b}</h3><p>{c}</p></li>' for a, b, c in STEPS)
    near = '' if EN else '<p>Jesteś blisko? Możemy się spotkać na miejscu: <a class="more" href="../strony-internetowe-srem/">Śrem</a> i <a class="more" href="../strony-internetowe-poznan/">Poznań</a>.</p>'  # strony miast są tylko po polsku
    body = pagehead('p952', 'Studio', 'Szkico.', 'Dobra firma często wygląda w internecie gorzej niż w rzeczywistości. Zmieniamy to, zaczynając od strony.') + f'''
<section class="sec"><div class="wrap split">
  <h2 class="h2 rv">Po co jesteśmy</h2>
  <div class="prose rv"><p>Stara strona, która nie działa na telefonie, przypadkowe zdjęcia, cennik „na zapytanie”. Tak wygląda w sieci wiele firm, które w rzeczywistości pracują świetnie. Klient widzi jednak tylko to, co na ekranie.</p>
  <p>Pracujemy głównie z firmami z Polski: nieruchomości, budownictwo i produkcja, motoryzacja, gastronomia, usługi, aplikacje i SaaS.</p></div>
</div></section>
<section class="sec sec-dark"><div class="wrap split">
  <h2 class="h2 rv">Cała Polska, zdalnie</h2>
  <div class="prose rv"><p>Stronę i film robimy bez jednego spotkania. Rozmawiamy przez telefon lub wideo, zakres i cenę dostajesz na piśmie, a projekt oglądasz pod prywatnym linkiem.</p>{near}</div>
</div></section>
{person('../', more=False)}
<section class="sec"><div class="wrap split"><h2 class="h2 rv">Zasady</h2><div class="srows">{rr}</div></div></section>
<section class="sec sec-paper"><div class="wrap"><h2 class="h2 rv">Proces</h2><ol class="steps">{steps}</ol>
  <p class="rv note">Od Ciebie potrzebujemy: dostępu do obecnej strony lub domeny, logo (jeśli jest), informacji o ofercie i cenach. Resztę przygotujemy razem.</p></div></section>'''
    return page('studio/', 'Studio Szkico: kim jesteśmy i jak pracujemy', 'Szkico projektuje i buduje strony internetowe dla firm. Zasady współpracy, proces krok po kroku i osoba, która robi stronę.', body, photo='p952')


def kontakt():
    body = pagehead('p605', 'Kontakt', '', 'Napisz, czego potrzebujesz. Odpowiadamy zwykle w ciągu jednego dnia roboczego.') + f'''
<section class="sec"><div class="wrap split">
  <div class="rv"><h2 class="h2">Co dalej?</h2>
    <p>Po wiadomości umawiamy 20-minutową rozmowę. Konsultacja jest bezpłatna i do niczego nie zobowiązuje: po niej dostajesz propozycję zakresu i stałą cenę.</p>
    {'' if EN else '<p>Masz już stronę? <a class="more" href="../test/">Zrobimy jej darmowy test.</a></p>'}
    <p class="cinfo"><span class="meta">E-mail</span><a data-contact="email" href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p class="cinfo" data-contact-wrap="phone" hidden><span class="meta">Telefon</span><span data-contact="phone"></span></p>
    <div class="btns"><a class="btn btn-line btn-line-dark" href="{WA}" target="_blank" rel="noopener">Napisz na WhatsApp</a><a class="btn btn-line btn-line-dark" data-contact="instagram" href="#" hidden>Instagram</a></div>
  </div>
  <form class="form rv" id="lead" novalidate>
    <div class="f2"><label>Imię<input name="imie" autocomplete="given-name" required></label><label>Firma<input name="firma" autocomplete="organization"></label></div>
    <div class="f2"><label>E-mail<input name="email" type="email" autocomplete="email" inputmode="email"></label><label>Telefon<input name="telefon" type="tel" autocomplete="tel" inputmode="tel"></label></div>
    <p class="hint" id="contact-hint">Podaj e-mail lub telefon, jak wolisz.</p>
    <fieldset class="chips"><legend>Czego potrzebujesz?</legend>
      <label><input type="checkbox" name="temat" value="konsultacja"> Bezpłatna konsultacja</label><label><input type="checkbox" name="temat" value="nowa strona"> Nowa strona</label><label><input type="checkbox" name="temat" value="redesign"> Redesign</label><label><input type="checkbox" name="temat" value="sklep"> Sklep</label><label><input type="checkbox" name="temat" value="wideo"> Wideo i 3D</label><label><input type="checkbox" name="temat" value="opieka"> Opieka i zmiany</label>
    </fieldset>
    <label><span>Adres obecnej strony <span class="opt-l">(opcjonalnie)</span></span><input name="link" inputmode="url" placeholder="np. mojafirma.pl"></label>
    <label>Wiadomość<textarea name="wiadomosc" rows="5"></textarea></label>
    <label class="hp" aria-hidden="true">Nie wypełniaj<input name="botcheck" tabindex="-1" autocomplete="off"></label>
    <label class="consent"><input type="checkbox" name="zgoda" required><span>Zgadzam się na kontakt w sprawie mojego zapytania. Szczegóły w <a href="../polityka-prywatnosci/">polityce prywatności</a>.</span></label>
    <button class="btn btn-solid" type="submit">Wyślij wiadomość {ARROW}</button>
    <p class="status" id="lead-status" role="status" aria-live="polite"></p>
  </form>
</div></section>'''
    return page('kontakt/', 'Kontakt i bezpłatna konsultacja | Szkico', 'Napisz do Szkico: nowa strona, redesign, sklep albo opieka. Umów bezpłatną konsultację, odpowiadamy w ciągu dnia roboczego.', body, photo='p605')


def crashtest():
    """Darmowy test strony: pierwszy, lekki krok dla osób z Instagrama (link w bio). Osobny adres, żeby było widać wejścia w Cloudflare."""
    proby = [('Mały telefon', 'Ściskamy stronę do najwęższego ekranu i patrzymy, co się rozjeżdża.'),
             ('Numer i przyciski', 'Klikamy każdy. Numer ma dzwonić, a przycisk dokądś prowadzić.'),
             ('Formularz', 'Wysyłamy próbne zapytanie i pytamy Cię, czy doszło.'),
             ('Cena i godziny', 'Szukamy ich jak klient, który się spieszy. Liczymy, ile to trwa.'),
             ('Szybkość', 'Mierzymy, kiedy na telefonie widać cokolwiek.'),
             ('Google', 'Sprawdzamy, co klient czyta o Tobie, zanim kliknie.')]
    rows = ''.join(f'<div class="prow"><b>{a}</b><span>{b}</span></div>' for a, b in proby)
    faq = [('Naprawdę za darmo?', 'Tak. Część osób zleca nam potem poprawki albo nową stronę i dlatego nam się to opłaca. Z listą możesz też pójść do kogoś innego.'),
           ('Potrzebujecie haseł?', 'Nie. Wystarczy adres strony, oglądamy ją z zewnątrz jak każdy klient.'),
           ('Będziecie wydzwaniać?', 'Nie. Odpiszemy raz, tam, gdzie wskażesz.'),
           ('Pokażecie wynik publicznie?', 'Nie. Wynik dostajesz tylko Ty.')]
    qa = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    body = pagehead('przycisk', 'Wyślij adres strony.', 'Spróbujemy ją zepsuć.', 'Sprawdzimy ją jak klient: na telefonie, w pośpiechu, jednym kciukiem. Napiszemy, co pęka pierwsze. Za darmo.') + f'''
<section class="sec"><div class="wrap split">
  <div class="rv"><h2 class="h2">Darmowy test</h2>
    <p>Dostajesz wiadomość z trzema rzeczami do poprawy, od najważniejszej. Zwykle w ciągu jednego dnia roboczego.</p>
    <p>Jeśli strona jest w porządku, napiszemy to wprost.</p></div>
  <form class="form rv" id="lead" novalidate>
    <input type="checkbox" name="temat" value="test strony" checked hidden>
    <label>Adres strony<input name="link" inputmode="url" autocapitalize="none" autocomplete="url" placeholder="np. mojafirma.pl" required></label>
    <div class="f2"><label>E-mail<input name="email" type="email" autocomplete="email" inputmode="email"></label><label>Telefon<input name="telefon" type="tel" autocomplete="tel" inputmode="tel"></label></div>
    <p class="hint" id="contact-hint">Podaj e-mail lub telefon, jak wolisz.</p>
    <label class="hp" aria-hidden="true">Nie wypełniaj<input name="botcheck" tabindex="-1" autocomplete="off"></label>
    <label class="consent"><input type="checkbox" name="zgoda" required><span>Zgadzam się na kontakt w sprawie mojego zapytania. Szczegóły w <a href="../polityka-prywatnosci/">polityce prywatności</a>.</span></label>
    <button class="btn btn-solid" type="submit">Sprawdźcie moją stronę {ARROW}</button>
    <p class="status" id="lead-status" role="status" aria-live="polite"></p>
  </form>
</div></section>
<section class="sec sec-paper"><div class="wrap split"><h2 class="h2 rv">Sześć prób</h2><div class="prows rv">{rows}</div></div></section>
<section class="sec sec-dark"><div class="wrap split"><h2 class="h2 rv">Tak to wygląda</h2><div class="rv test-film">{film('test-strony', 'Crash test', 'Film 3D. Strona w filmie to projekt koncepcyjny.', 720, 1280, '../')}</div></div></section>
<section class="sec"><div class="wrap split"><h2 class="h2 rv">Nie masz jeszcze strony?</h2><div class="rv"><div class="prows">
  <div class="prow"><b>Landing</b><span>Jedna usługa, jedna strona.</span>{price('landing', '')}</div>
  <div class="prow"><b>Wizytówka</b><span>Oferta, cennik, godziny i mapa.</span>{price('wizytowka', '')}</div>
  <div class="prow"><b>Strona firmowa</b><span>Do 5 podstron z realizacjami i formularzem.</span>{price('firmowa', '')}</div></div>
  <p class="prow-x">Cenę dostajesz na piśmie przed startem, a domenę rejestrujemy na Ciebie.</p>
  <div class="btns"><a class="btn btn-solid" href="{WA}" target="_blank" rel="noopener">Napisz na WhatsApp</a><a class="btn btn-line btn-line-dark" href="../uslugi/">Zobacz cennik</a></div></div></div></section>
<section class="sec sec-paper"><div class="wrap split"><h2 class="h2 rv">Pytania</h2><div class="faq rv">{qa}</div></div></section>'''
    return page('test/', 'Darmowy test strony internetowej | Szkico', 'Wyślij adres swojej strony. Sprawdzimy ją na telefonie, klikniemy każdy przycisk i napiszemy, co poprawić najpierw. Za darmo, bez haseł.', body, photo='przycisk')


def local(path, title, desc, photo, h1a, h1b, lead, why_h, why, needs_h, needs, slugs, works_h, faq, area='Polska', media=None, extra=''):
    """Strona dla miasta, branży lub usługi. Każda ma własną treść: bez kopiowania między stronami. media: filmy zamiast projektów stron."""
    r = '../'
    rows = ''.join(f'<div class="prow"><b>{a}</b><span>{b}</span>{c}</div>' for a, b, c in needs)
    qa = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    body = pagehead(photo, h1a, h1b, lead) + f'''
<section class="sec"><div class="wrap split"><h2 class="h2 rv">{why_h}</h2><div class="prose rv">{''.join(f'<p>{x}</p>' for x in why)}</div></div></section>
<section class="sec sec-paper"><div class="wrap split"><h2 class="h2 rv">{needs_h}</h2><div class="prows rv">{rows}</div></div></section>
{extra}<section class="sec sec-dark"><div class="wrap"><div class="sec-head"><h2 class="h2 rv">{works_h}</h2><p class="rv">Projekty koncepcyjne. Każdy otwiera się jako działająca strona.</p></div>{works(slugs, r)}<a class="btn btn-line rv" href="../realizacje/">Wszystkie realizacje</a></div></section>
<section class="sec"><div class="wrap split"><h2 class="h2 rv">Pytania</h2><div class="faq rv">{qa}</div></div></section>
{quickcalc(r) if not media else ASK}'''
    if media:
        a, b = body.index('<section class="sec sec-dark">'), body.index('<section class="sec"><div class="wrap split"><h2 class="h2 rv">Pytania')
        body = body[:a] + f'<section class="sec sec-dark"><div class="wrap"><div class="sec-head"><h2 class="h2 rv">{works_h}</h2></div>{media}</div></section>\n' + body[b:]
    return page(path, title, desc, body, photo=photo, area=area)


ASK = f'''<section class="sec sec-dark"><div class="wrap split"><h2 class="h2 rv">Opisz film w dwóch zdaniach</h2><div class="prose rv"><p>Odpiszemy z pomysłem, ceną i terminem. Zwykle w ciągu jednego dnia roboczego.</p><div class="btns"><a class="btn btn-light" href="../kontakt/?temat=wideo">Zapytaj o wideo</a><a class="btn btn-line" href="{WA}" target="_blank" rel="noopener">Napisz na WhatsApp</a></div></div></div></section>'''


def locals_():
    city = lambda n: {'@type': 'City', 'name': n}
    a = local('strony-internetowe-srem/', 'Strony internetowe Śrem | Szkico', f'Strony internetowe dla firm ze Śremu i okolic. Spotkanie na miejscu, stała cena od {P["landing"]} zł, domena w cenie.', 'p892',
        'Strony internetowe', 'w Śremie.', 'Dla warsztatów, salonów, lokali i usług ze Śremu i okolic. Spotkamy się u Ciebie i pokażemy, jak może wyglądać Twoja strona.',
        'Pracujemy na miejscu', ['Szkico działa ze Śremu. Przyjedziemy do firmy, zobaczymy, jak pracujesz, i na tej podstawie ułożymy stronę. Nie musisz pisać długich opisów w mailach.',
         'W mieście tej wielkości klienci często znają firmę z polecenia i szukają tylko telefonu, godzin albo ceny. Dobra strona podaje te trzy rzeczy od razu, zanim ktoś zadzwoni do konkurencji.'],
        'Od czego zacząć', [('Wizytówka', 'Oferta, cennik, godziny i mapa na jednej stronie. Wystarcza większości lokalnych firm.', price('wizytowka', '')),
         ('Profil w Google', 'Żeby firma pojawiała się w Mapach z aktualnymi godzinami i zdjęciami.', price('google', '')),
         ('Zestaw do opinii', 'Kod QR na ladę i krótki link, dzięki którym zadowolony klient wystawi opinię od ręki.', price('opinie', ''))],
        ['polysk', 'widno', 'od-sciany'], 'Jak to wygląda w praktyce',
        [('Czy możemy spotkać się w Śremie?', 'Tak. Pierwsza rozmowa trwa około 20 minut i jest bezpłatna, u Ciebie w firmie albo przez telefon.'),
         ('Mam tylko Facebooka. Czy strona ma sens?', 'Facebook nie pokaże cennika w wyszukiwarce i część osób nie ma tam konta. Strona zbiera ofertę w jednym miejscu, a z Facebooka możesz do niej linkować.'),
         ('Pracujecie też poza Śremem?', 'Tak, w okolicznych miejscowościach spotykamy się na miejscu, a z resztą Polski pracujemy zdalnie.')], city('Śrem'))
    b = local('strony-internetowe-poznan/', 'Strony internetowe Poznań | Szkico', f'Strony internetowe dla firm z Poznania: osobne podstrony usług, szybkie ładowanie, stała cena od {P["landing"]} zł.', 'p1031',
        'Strony internetowe', 'w Poznaniu.', 'W dużym mieście klient porównuje kilka firm naraz. Pomożemy mu szybko zrozumieć, czym się różnisz i ile to kosztuje.',
        'Klient ma otwartych pięć kart', ['W Poznaniu na każdą usługę jest wielu wykonawców. O wyborze decydują pierwsze sekundy: co robisz, w której dzielnicy, za ile i jak się umówić.',
         'Dlatego zamiast jednej strony „o wszystkim” robimy osobną podstronę dla każdej ważnej usługi. Klient trafia od razu na to, czego szukał, a Google wie, na jakie pytanie odpowiada dana podstrona.'],
        'Co się przydaje w Poznaniu', [('Strona firmowa', 'Do 5 podstron: oferta, realizacje, o firmie, cennik i kontakt.', price('firmowa', '')),
         ('Podstrona usługi', 'Osobny adres dla każdej usługi lub dzielnicy, w której pracujesz.', price('podstrona', '')),
         ('Odpowiedź na zapytanie', 'Klient od razu dostaje SMS lub e-mail z potwierdzeniem, więc nie szuka dalej.', price('zapytania', ''))],
        ['zapadka', 'od-sciany', 'polysk'], 'Projekty dla usług z dużego miasta',
        [('Czy przyjedziecie do Poznania?', 'Tak, pracujemy ze Śremu, więc spotkanie w Poznaniu nie jest problemem. Można też wszystko ustalić przez telefon.'),
         ('Czy strona będzie pierwsza w Google na „Poznań”?', 'Tego nikt uczciwie nie obieca. Przygotujemy podstrony, treści i Profil Firmy tak, żeby Google rozumiał ofertę, a efekty sprawdzisz w Search Console.'),
         ('Mam starą stronę. Zaczynać od zera?', 'Nie zawsze. Przy redesignie zostawiamy adres, dobre treści i przekierowania, a zmieniamy wygląd, szybkość i wersję na telefon.')], city('Poznań'))
    c = local('strony-dla-motoryzacji/', 'Strona dla warsztatu, detailingu i komisu | Szkico', f'Strona internetowa dla warsztatu, detailingu, komisu lub wypożyczalni: cennik według auta i rezerwacja terminu. Od {P["landing"]} zł, cała Polska.', 'p1076',
        'Strony', 'dla motoryzacji.', 'Wypożyczalnie, detailing, komisy i warsztaty. Klient sprawdza cenę dla swojego auta i rezerwuje termin bez dzwonienia.',
        'Pierwsze pytanie brzmi: ile za moje auto?', ['W motoryzacji cena zależy od samochodu, dlatego „od… do…” niewiele mówi. Na stronie detailingu klient wybiera wielkość auta i widzi swoją cenę.',
         'W wypożyczalni liczy się wolny termin, a w komisie aktualna oferta. Każdy z tych projektów ma inną główną funkcję, bo klient przychodzi po coś innego.'],
        'Funkcje, które warto mieć', [('Cennik według auta', 'Przełącznik wielkości samochodu zamiast tabeli z dziesięcioma wyjątkami.', 'w stronie firmowej'),
         ('Kalendarz rezerwacji', 'Wolne dni i formularz, który liczy dopłaty za odbiór lub dostawę.', 'wycena po rozmowie'),
         ('Film o aucie', 'Rolka lub spot z samochodem w 3D.', price('rolka'))],
        ['oktan', 'brzozowa', 'zapadka'], 'Trzy firmy, trzy różne zadania',
        [('Ile kosztuje strona internetowa dla warsztatu samochodowego?', f'Jedna strona z usługami, cennikiem i telefonem kosztuje {zl(P["wizytowka"])}, a strona firmowa do 5 podstron {zl(P["firmowa"])}. Domena jest w cenie.'),
         ('Czy sam dodam nowe auto do oferty?', 'Tak. Listę samochodów trzymamy w jednym pliku lub prostym panelu i dostajesz do niego krótką instrukcję.'),
         ('Czy potrzebuję profesjonalnych zdjęć?', 'Na start wystarczą dobre zdjęcia z telefonu przy dziennym świetle. Podpowiemy, jak je zrobić, a film możemy przygotować osobno.'),
         ('Ile trwa taka strona?', 'Strona firmowa powstaje zwykle w 2–3 tygodnie od momentu, gdy mamy treści i zdjęcia.')])
    d = local('animacje-3d/', 'Animacja 3D dla firm: cennik i przykłady | Szkico', f'Animacja produktu 3D, rolka i spot reklamowy dla firm z całej Polski. Produkt od {P["produkt"]} zł, spot od {P["spot"]} zł. Zobacz przykłady.', 'p893',
        'Animacje 3D', 'dla firm.', 'Pokazujemy produkt, wnętrze albo auto w filmie 3D. Bez planu zdjęciowego i bez wysyłania towaru.',
        'Kiedy film 3D ma sens', ['Produkt jeszcze nie istnieje, jest za duży do studia albo ma kilka kolorów. W 3D budujemy go raz, a potem zmieniamy kolor, tło i ujęcie bez nowych zdjęć.',
         'Wnętrze można urządzić, zanim wejdzie ekipa. Deweloper pokazuje gotowe mieszkanie, a producent mebli sofę w kilku salonach.'],
        'Cennik animacji 3D', [('Animowane logo', 'Do 8 sekund, na początek filmu i rolki.', price('logo')),
         ('Pokój w 3D', 'Pusty pokój ze zdjęcia, urządzony i pokazany w ruchu.', price('pokoj')),
         ('Rolka 3D', 'Do 20 sekund, w pionie, na Instagram i TikTok.', price('rolka')),
         ('Produkt w 3D', 'Do 20 sekund: mebel, opakowanie lub urządzenie z każdej strony.', price('produkt')),
         ('Spot reklamowy 3D', 'Do 30 sekund, kilka scen i własna historia.', price('spot'))],
        [], 'Przykłady z ceną',
        [('Ile kosztuje animacja 3D?', f'Rolka do 20 sekund kosztuje od {zl(P["rolka"])}, a spot do 30 sekund od {zl(P["spot"])}. W cenie jest scenariusz, muzyka i dwie rundy poprawek.'),
         ('Czy muszę wysłać produkt?', 'Nie. Wystarczą zdjęcia z kilku stron i wymiary, a najlepiej plik 3D od projektanta.'),
         ('Ile to trwa?', 'Rolka i produkt zwykle do tygodnia od dnia, gdy mamy materiały i zaliczkę. Termin spotu podajemy po rozmowie.')],
        media=films(['bmw-hotel', 'kula', 'pusty-pokoj'], '../', 'mollith'))
    e = local('wideo-dla-saas/', 'Wideo dla SaaS i aplikacji: explainer | Szkico', f'Explainer video i film promocyjny aplikacji do 30 sekund, od {P["saas"]} zł. Ekran Twojego produktu w ruchu, na stronę i do reklam.', 'p983',
        'Wideo dla SaaS', 'i aplikacji.', 'Krótki explainer, który pokazuje ekran Twojego produktu w ruchu i jedną historię użytkownika.',
        'Jeden problem, jeden film', ['Lista funkcji nikogo nie zatrzyma. Zaczynamy od sytuacji, którą zna Twój klient, i pokazujemy, jak aplikacja ją rozwiązuje.',
         'Interfejs rysujemy od nowa w dużej skali, więc napisy są czytelne także na telefonie.'],
        'Jak powstaje', [('Scenariusz', 'Jedno zdanie, jeden problem i kolejność ekranów.', 'w cenie'),
         ('Kadry', 'Nieruchome obrazy w kolorach Twojej marki, do akceptacji.', 'w cenie'),
         ('Ruch i dźwięk', 'Animacja, muzyka i dwie rundy poprawek.', 'w cenie'),
         ('Gotowy film', 'Do 30 sekund, zwykle do tygodnia.', price('saas'))],
        [], 'Przykład: ELAN',
        [('Co mam przygotować?', 'Zrzuty ekranu albo dostęp testowy, logo i kolory. Jeśli aplikacja nie jest gotowa, wystarczą makiety.'),
         ('W jakim języku będzie film?', 'Po polsku lub po angielsku. Drugą wersję językową wyceniamy razem z pierwszą.'),
         ('Gdzie użyć takiego filmu?', 'Na górze strony, w reklamach, w sklepie z aplikacjami i w mailu o nowej funkcji.')],
        media=film('elan', 'ELAN', 'Reklama wymyślonej aplikacji do planowania pracy. Projekt własny.', 1280, 720, '../'))
    # tylko po polsku: strona odpowiada na polskie zapytania „przebudowa / modernizacja strony internetowej”
    f = local('przebudowa-strony/', 'Przebudowa strony internetowej: cena | Szkico', f'Modernizacja starej strony firmowej od {P["wizytowka"]} zł: nowy wygląd, szybkość i wersja na telefon. Adres zostaje, pracujemy w całej Polsce.', 'p616',
        'Przebudowa', 'strony internetowej.', 'Stara strona dostaje nowy wygląd, szybkość i wersję na telefon. Adres i dobre treści zostają.',
        'Kiedy przebudowa ma sens', ['Strona wolno się otwiera na telefonie, ceny są sprzed dwóch lat, a każda zmiana wymaga szukania informatyka. Wtedy taniej zrobić ją od nowa niż łatać.',
         f'Jeśli przeszkadza tylko jeden element, powiemy to wprost. Drobne zmiany robimy na godziny, {zl(P["zmiany"])} za godzinę.'],
        'Jak to przebiega', [('Przegląd', 'Sprawdzamy, które podstrony mają wejścia z Google i czego szukają klienci.', 'w cenie'),
         ('Nowy projekt', 'Wygląd, układ i wersja na telefon od zera. Aktualne teksty i zdjęcia przenosimy.', price('wizytowka')),
         ('Przekierowania', 'Stary adres każdej podstrony prowadzi do nowego, więc linki dalej działają.', 'w cenie'),
         ('Zamiana', 'Stara strona działa do dnia, w którym publikujemy nową.', 'w cenie')],
        ['widno', 'polysk', 'od-sciany'], 'Strony, które zrobiliśmy',
        [('Ile kosztuje przebudowa strony internetowej?', f'Mała strona od {zl(P["wizytowka"])}, strona firmowa do 5 podstron {zl(P["firmowa"])}, sklep od {zl(P["sklep"])}. Kwotę podajemy przed startem.'),
         ('Czy stracę pozycje w Google?', 'Po dużej zmianie pozycje mogą się wahać przez kilka tygodni. Dlatego zostawiamy adresy albo ustawiamy przekierowania i pilnujemy ich w Search Console. Konkretnego miejsca nikt uczciwie nie obieca.'),
         ('Ile to trwa?', 'Mała strona zwykle 1–2 tygodnie, strona firmowa 2–3 tygodnie od dnia, gdy mamy treści i dostępy.'),
         ('Nie mam dostępu do starej strony. Co wtedy?', 'Najpierw ustalamy, kto opłaca domenę i hosting. Treści możemy przenieść z tego, co widać w przeglądarce, ale domena musi należeć do Ciebie.')],
        extra=BEFORE_AFTER.replace('{r}', '../') + '\n')
    return [a, b, c, d, e, f]


def polityka():
    body = f'''<section class="sec sec-top"><div class="wrap prose legal">
<h1 class="h2">Polityka prywatności</h1>
<p class="meta">Obowiązuje od 15.12.2026.</p>
<h2>Administrator danych</h2><p>Administratorem danych jest Szkico (strony internetowe). Kontakt w sprawie danych: <a data-contact="email" href="mailto:{EMAIL}">{EMAIL}</a>, tel. <a href="tel:{PHONE.replace(" ", "")}">{PHONE}</a>.</p>
<h2>Jakie dane zbieramy i po co</h2><p>Dane z formularza kontaktowego (imię, firma, e-mail lub telefon, treść wiadomości, adres strony) przetwarzamy wyłącznie, aby odpowiedzieć na zapytanie i przygotować ofertę (art. 6 ust. 1 lit. b i f RODO). Nie sprzedajemy danych i nie wysyłamy newslettera bez osobnej zgody.</p>
<h2>Jak długo</h2><p>Do zakończenia rozmowy o współpracy, a jeśli do niej nie dojdzie, najdłużej 12 miesięcy. Dane klientów przechowujemy tak długo, jak wymagają tego przepisy podatkowe.</p>
<h2>Komu przekazujemy dane</h2><p>Dostawcy poczty e-mail i, jeśli jest włączony, dostawcy formularza (Web3Forms), wyłącznie w celu dostarczenia wiadomości. Strona jest hostowana na Cloudflare Pages (Cloudflare, Inc.), poczta e-mail w OVHcloud.</p>
<h2>Pliki cookies i pamięć przeglądarki</h2><p>Strona zapisuje w pamięci przeglądarki (localStorage) Twój wybór dotyczący cookies pod kluczem <code>szkico-consent</code>. Narzędzia analityczne (Google Analytics 4) ładujemy dopiero po zgodzie na kategorię „analityczne”. Piksel Meta (Facebook, Instagram) ładujemy dopiero po zgodzie na kategorię „marketingowe”; służy do mierzenia skuteczności naszych reklam (wyświetlenie strony i wysłanie formularza). Jeśli wejdziesz na stronę z naszej reklamy, w treści zapytania zapisujemy jej oznaczenie (np. nazwę kampanii), żeby wiedzieć, która reklama działa. Liczbę odwiedzin mierzymy też narzędziem Cloudflare Web Analytics: nie używa ono cookies ani pamięci przeglądarki i nie tworzy profilu odwiedzającego (zlicza tylko wyświetlenia stron). Zgodę zmienisz w każdej chwili: <button type="button" class="linkbtn" data-cookie-settings>Ustawienia cookies</button>.</p>
<h2>Twoje prawa</h2><p>Masz prawo do dostępu do danych, ich sprostowania, usunięcia, ograniczenia przetwarzania, przeniesienia, sprzeciwu oraz skargi do Prezesa Urzędu Ochrony Danych Osobowych (uodo.gov.pl).</p>
</div></section>'''
    return page('polityka-prywatnosci/', 'Polityka prywatności | Szkico', 'Jak Szkico przetwarza dane z formularza kontaktowego i jakich plików cookies używa strona.', body, dark_top=False)


def notfound():
    body = '''<section class="sec sec-top"><div class="wrap nf"><p class="meta">404</p><h1 class="h1">Poza kadrem.</h1><p class="lead">Tej strony nie ma albo zmieniła adres.</p><div class="btns"><a class="btn btn-solid" href="/hatori/szkico/">Strona główna</a><a class="btn btn-line btn-line-dark" href="/hatori/szkico/kontakt/">Kontakt</a></div></div></section>'''
    url = page('404/', 'Nie znaleziono strony | Szkico', 'Ta strona nie istnieje.', body, dark_top=False)
    for d, up in [(HERE / 'en', '../../') if EN else (HERE, '../')]:  # adresy bezwzględne: 404 otwiera się pod dowolnym adresem
        s = (d / '404/index.html').read_text(encoding='utf-8')
        if d != HERE:  # odnośniki do angielskich stron
            s = re.sub(r'(href=")\.\./(?!\.\./)', r'\1/hatori/szkico/en/', s).replace('href="/hatori/szkico/"', 'href="/hatori/szkico/en/"').replace('href="/hatori/szkico/kontakt/"', 'href="/hatori/szkico/en/contact/"')
        s = s.replace(f'href="{up}', 'href="/hatori/szkico/').replace(f'src="{up}', 'src="/hatori/szkico/')
        if EN_PUBLIC:
            s = s.replace(langs('pl', './', '/hatori/szkico/en/404/'), langs('pl', '/hatori/szkico/', '/hatori/szkico/en/')).replace(langs('en', '/hatori/szkico/404/', './'), langs('en', '/hatori/szkico/', '/hatori/szkico/en/'))
        (d / '404.html').write_text(s, encoding='utf-8')
        (d / '404/index.html').unlink(); (d / '404').rmdir()


if __name__ == '__main__':
    urls = [home(), uslugi(), realizacje(), *kejsy(), studio(), kontakt(), crashtest(), *locals_(), polityka()]
    notfound()
    if EN:
        sys.exit()
    subprocess.run([sys.executable, '-X', 'utf8', __file__, 'en'], check=True)
    urls += [BASE + v for k, v in en.PAGES.items() if k != '404/' and EN_PUBLIC]
    (HERE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n')
    (HERE / 'robots.txt').write_text(('User-agent: *\nDisallow: /\n' if DEMO else 'User-agent: *\nAllow: /\n') + f'Sitemap: {BASE}sitemap.xml\n')
    print('zbudowano', len(urls), 'stron (pl + en) + 404')
