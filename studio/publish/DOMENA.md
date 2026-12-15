# Szkico na domenie szkico.pl

**Działa od 15.12.2026: https://szkico.pl** (OVH: domena + DNS, Vercel: hosting). Poniżej instrukcja na wypadek ponownej konfiguracji.

Hosting: Vercel (albo Netlify) prosto z repo hatori, bez osobnego repozytorium.
Przy każdym pushu na main, który zmienia sites/szkico, strona buduje się sama
(`vercel.json` / `netlify.toml`: `python3 studio/tools/export_szkico.py out`, adresy → https://szkico.pl/).
Portfolio i demo klientów zostają na hator1-full.github.io/hatori/.

Uwaga: darmowy plan Vercel (Hobby) jest w regulaminie tylko do użytku niekomercyjnego.
Netlify Free i Cloudflare Pages pozwalają na stronę firmy za darmo. Konfiguracja jest gotowa dla obu.

## Vercel
1. vercel.com → Sign up with GitHub → Add New → Project → Import `hatori` (ustawienia czyta z vercel.json, niczego nie zmieniać) → Deploy.
2. Project → Settings → Domains → Add `szkico.pl` (i `www.szkico.pl`).
3. U rejestratora domeny DNS:

| Typ   | Nazwa | Wartość              |
|-------|-------|----------------------|
| A     | @     | 76.76.21.21          |
| CNAME | www   | cname.vercel-dns.com |

## Netlify (zamiast Vercel)
1. app.netlify.com → Sign up with GitHub → Add new site → Import `hatori` (czyta netlify.toml) → Deploy.
2. Domain management → Add domain `szkico.pl`.
3. DNS: A `@` → 75.2.60.5, CNAME `www` → `<nazwa-strony>.netlify.app`.

## Po uruchomieniu (Claude)
- Strony `sites/szkico/*` w hatori zamienić na przekierowania na https://szkico.pl/ (jak sites/orto);
  wtedy eksport musi brać treść ze źródła przed przekierowaniem (przenieść build do eksportu).
- HTTPS włącza się samo. DNS rozchodzi się od kilku minut do 24 h.
