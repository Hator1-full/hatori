# Копирайтинг Szkico (PL) — статус: APPROVED как рабочее правило

Голос: pewny, nowoczesny, krótki, ludzki. Mówimy „Ty” w social i reklamie, „Państwo” w ofertach i e-mailach do firm, z którymi jeszcze nie rozmawialiśmy.

## Zawsze
- Jedno zdanie = jedna myśl. Do ~15 słów.
- Konkret: liczba stron, termin, cena „od”, co klient dostaje.
- Polska typografia: twarda spacja po jednoliterowych słowach (a, i, o, u, w, z) — `studio/tools/nbsp.py`.
- Cudzysłowy „…”, półpauza w zakresach (2–3 tygodnie).

## Nigdy
- „Kompleksowe rozwiązania”, „innowacyjne podejście”, „lider rynku”, „najwyższa jakość”.
- Formuła „to nie X, to Y”. Emoji w nagłówkach. Długi myślnik w każdym akapicie.
- Wymyślone liczby, opinie, wyniki („+300% zasięgu”). Obietnice wyników reklam.
- Kalki z angielskiego („dedykowany” w znaczeniu „przeznaczony”, „adresować problem”).

## Szablony według kanału
| Kanał | Struktura | Długość |
|---|---|---|
| Instagram post | hook (1 linia) → 2–4 krótkie akapity → CTA → 3–5 hashtagów niszowych | 300–900 znaków |
| Reels | hook na ekranie w 1 s → napisy co 1,5–2,5 s → CTA na końcu | 15–40 s |
| Stories | 3–5 kadrów: pytanie/ankieta → przykład → link/odpowiedź | 1 zdanie na kadr |
| Reklama | primary text 125 znaków przed „więcej”, nagłówek ≤ 40, CTA przyciskiem Meta | |
| Strona | nagłówek = korzyść, podtytuł = jak, przycisk = czynność („Umów konsultację”) | |
| Oferta | problem klienta jego słowami → zakres → harmonogram → cena → kolejny krok | 1–2 strony |
| E-mail | temat ≤ 6 słów, 4–6 zdań, jedno pytanie na końcu | |

Kontrola automatyczna: `python3 studio/tools/copy_lint.py plik` (zakazane frazy, emoji, myślniki, sieroty).
