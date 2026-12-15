# Szkico na domenie szkico.pl

Strona studia ma osobne publiczne repozytorium (GitHub Pages za darmo działa tylko z publicznym).
Portfolio i demo klientów zostają na hator1-full.github.io/hatori/.

## Co robi właściciel (raz)
1. Kupić **szkico.pl** (dowolny rejestrator: OVH, home.pl, nazwa.pl, Cloudflare…).
2. Na GitHubie: New repository → nazwa `szkico`, **Public**, bez README.
3. W panelu domeny ustawić DNS:

| Typ   | Nazwa | Wartość                 |
|-------|-------|-------------------------|
| A     | @     | 185.199.108.153         |
| A     | @     | 185.199.109.153         |
| A     | @     | 185.199.110.153         |
| A     | @     | 185.199.111.153         |
| CNAME | www   | hator1-full.github.io.  |

(stare rekordy A/AAAA dla @ i www od rejestratora usunąć)

## Co robi Claude
1. `python3 studio/tools/export_szkico.py <klon repo szkico>`: kopiuje sites/szkico, zrzuty portfolio,
   zamienia adresy na https://szkico.pl/, dodaje CNAME.
2. Commit + push na main repo `szkico`; Settings → Pages: Deploy from branch, `main`, `/ (root)`;
   Custom domain szkico.pl, po wydaniu certyfikatu włączyć **Enforce HTTPS**.
3. Strony `sites/szkico/*` w hatori zamienić na przekierowania na https://szkico.pl/ (jak sites/orto).
4. Po każdej zmianie strony: `cd sites/szkico && python3 build.py`, potem ponownie eksport + push.

DNS rozchodzi się od kilku minut do 24 h.
