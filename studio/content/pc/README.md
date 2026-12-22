# Rolki na 25.12.2026

| Plik | Długość | Hook |
|---|---|---|
| `reel-swieta.mp4` | 20,8 s | «25 grudnia. Kto dziś odbiera telefony?» |
| `reel-crash.mp4` | 22,6 s | «Zanim oddamy stronę, próbujemy ją zepsuć.» |

## Czym zrobione

- **Blender 5.3 (Cycles)**: cała scena 3D, modele zbudowane w kodzie, bez kupionych zasobów.
- **HTML + Playwright**: ekrany telefonów, hook, napisy i logo, klatka po klatce.
- **Python + ffmpeg**: miks dźwięku (gotowy lektor z repo, muzyka i efekty z `studio/video`) i złożenie pliku.
- After Effects, Premiere i DaVinci nie były potrzebne. Źródła i licencje: `studio/video/CREDITS.md`.

Ponowny render (Windows, Git Bash, w `src/`):

```bash
python vojs.py                                            # tylko gdy zmienił się lektor
python capture.py ui-swieta.html <robo>/scr-swieta 3 14.6 # ekrany telefonu; cały zakres, bo zapisuje też współrzędne przycisków
JOBS=2 CRF=15 bash draft.sh swieta <robo> 100 48          # szkic: 50 32
python check.py <robo>/swieta-100.mp4
```

Wszystkie czasy zdarzeń są w jednym miejscu: `src/cues.js`. Kod Blendera pomija klatki, które już istnieją, więc po zmianie sceny renderuj do nowego katalogu.

Gdy zabraknie pamięci karty (OOM), uruchom brakujące klatki jednym procesem do tego samego katalogu: gotowe zostaną pominięte.

## Co sprawdzone

- 1080×1920, 30 kl/s, H.264 yuv420p (CRF 15), AAC 48 kHz, faststart, ok. 21 MB na plik.
- −14,1 LUFS, szczyt −2,4 dBFS, bez czarnych i zamrożonych klatek (`check.py`); `earshot`: brak poważnych uwag.
- Obejrzane w pełnym rozmiarze: pierwsza klatka, najważniejsze kliknięcia, końcówka z logo, polskie litery.
- Właściciel obejrzał szkice 22.12.2026 i je zaakceptował; finał ma tę samą treść w pełnej rozdzielczości.

## Najlepsze sekundy na okładkę

- **swieta**: 0,0 s (kula śnieżna z hookiem) albo 13,3 s (telefon z rezerwacją i widelec w serniku).
- **crash**: 15,6 s (pieczęć «GOTOWA») albo 0,0 s (tor testowy z hookiem).

## Co się nie udało / o czym wiedzieć

- W «swieta» przejście przez okno domku (2,6–3,1 s) jest przez chwilę prawie czarne.
- Drobny tekst na ekranach telefonów jest czytelny tylko w zbliżeniach.
- Firmy «Glancuś» i «Połysk» są wymyślone. Wyszukiwarka nie pokazała takiej firmy detailingowej «Glancuś» w Poznaniu, ale rejestru CEIDG nie sprawdzano.
- Ocena jakości była własna, bez niezależnego jury.
