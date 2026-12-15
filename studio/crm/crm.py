"""CRM Szkico w jednym pliku CSV: ocena leadów i raport.
    python3 studio/crm/crm.py score  [studio/crm/leads.csv]   → kolumny ocena + klasa (A/B/C), zapis w miejscu
    python3 studio/crm/crm.py report [studio/crm/leads.csv]   → raport w konsoli (lejek, źródła, zaległe kroki, RODO)
Prawdziwe leady trzymaj w studio/crm/leads.csv (w .gitignore, nie trafia do Gita). Wzór kolumn: leads.example.csv."""
import csv, sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).parent
ETAPY = ['NOWY', 'KONTAKT', 'KONSULTACJA', 'OFERTA', 'WYGRANY', 'PRZEGRANY', 'ARCHIWUM']
NISZE = {'nieruchomosci', 'budowlanka', 'produkcja', 'auto'}
CIEPLE = ('meta', 'formularz', 'instagram', 'polecenie', 'strona')

def score(r):
    s = 0
    s += 25 if r['branza'] in NISZE else 10
    s += 20 if any(r['zrodlo'].lower().startswith(c) for c in CIEPLE) else 5      # sam napisał > my napisaliśmy
    s += 20 if r['strona_obecna'].lower().startswith(('brak', 'stara')) else 5
    s += 20 if r['pakiet'] in ('firmowa', 'premium', 'sklep') else 10 if r['pakiet'] else 0
    s += 15 if r['etap'] in ('KONSULTACJA', 'OFERTA') else 0
    return min(s, 100)

def load(p):
    with open(p, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'report'
    p = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'leads.csv'
    if not p.exists():
        p = HERE / 'leads.example.csv'; print(f'(brak leads.csv, używam {p.name})')
    rows = load(p)
    bad = [r['id'] for r in rows if r['etap'] not in ETAPY]
    if bad: sys.exit(f'Nieznany etap w: {bad}. Dozwolone: {ETAPY}')
    if cmd == 'score':
        for r in rows:
            r['ocena'] = score(r); r['klasa'] = 'A' if r['ocena'] >= 80 else 'B' if r['ocena'] >= 55 else 'C'
        with open(p, 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
        for r in sorted(rows, key=lambda r: -r['ocena']): print(f"{r['klasa']} {r['ocena']:>3}  {r['id']}  {r['firma']}  ({r['etap']})")
        return
    today = date.today()
    otwarte = [r for r in rows if r['etap'] not in ('WYGRANY', 'PRZEGRANY', 'ARCHIWUM')]
    won = [r for r in rows if r['etap'] == 'WYGRANY']
    val = lambda rs: sum(int(r['wartosc_zl'] or 0) for r in rs)
    print(f'Raport CRM Szkico · {today} · {p.name}\n')
    print('Lejek:'); [print(f'  {e:<12} {Counter(r["etap"] for r in rows)[e]}') for e in ETAPY]
    print(f'\nW toku: {len(otwarte)} leadów, {val(otwarte)} zł · Wygrane: {len(won)}, {val(won)} zł')
    zamkn = len(won) + sum(r['etap'] == 'PRZEGRANY' for r in rows)
    if zamkn: print(f'Skuteczność zamykania: {100 * len(won) // zamkn}% ({len(won)}/{zamkn})')
    print('\nŹródła:'); [print(f'  {k:<28} {v}') for k, v in Counter(r['zrodlo'] for r in rows).most_common()]
    late = [r for r in otwarte if r['data_kroku'] and date.fromisoformat(r['data_kroku']) < today]
    print('\nZaległe kroki:' if late else '\nZaległych kroków brak.'); [print(f"  {r['id']} {r['firma']}: {r['nastepny_krok']} (do {r['data_kroku']})") for r in late]
    old = [r for r in rows if r['etap'] in ('PRZEGRANY', 'ARCHIWUM') and date.fromisoformat(r['data']) < today - timedelta(days=365)]
    if old: print('\nRODO: usuń dane (zamknięte > 12 mies.):', ', '.join(r['id'] for r in old))

if __name__ == '__main__':
    main()
