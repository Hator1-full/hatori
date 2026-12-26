# Сдача сайта клиенту — чеклист

Две части: **A** — для себя (по-русски, проходить перед сдачей), **B** — протокол для клиента (по-польски, отдать и подписать).
Копировать файл на каждого клиента: `studio/crm/klienci/<firma>-sdacha.md`.

---

## A. Перед сдачей (для себя)

### 1. Владение и доступы
- [ ] Домен зарегистрирован **на клиента** (его имя/фирма, его e-mail), оплачен, срок продления записан.
- [ ] Аккаунт Cloudflare — на e-mail клиента; мне выдан доступ (Members) или токен с ограниченными правами.
- [ ] Репозиторий GitHub — у клиента или у меня с передачей прав (записать, где).
- [ ] Почта на домене (если есть) работает: письмо туда и обратно дошло.
- [ ] Все пароли переданы клиенту лично, не в мессенджере открытым текстом. Себе — только доступы, без его паролей.

### 2. Сайт работает
- [ ] Открывается по `https://домен` и `https://www.домен` (www → редирект), замок HTTPS.
- [ ] Все страницы открываются, нет пустых блоков, битых ссылок и картинок, страница 404 есть.
- [ ] Телефон и компьютер: проверено на 320, 360, 375, 390, 430 и 1280 px — без горизонтальной прокрутки, кнопки ≥ 44 px.
- [ ] Контраст всех текстов ≥ 4.5 (крупный ≥ 3) — скриптом.
- [ ] Шрифты: все буквы ąćęłńóśźż на месте (`design/tools/glyphs.js` → 0 проблем), строки не наезжают (`overlap.js` → 0).
- [ ] Фото — по нише клиента, со свободной лицензией или его собственные. Демо-подписи («projekt koncepcyjny», примерные цены) убраны.
- [ ] Ошибок в консоли браузера нет.

### 3. Форма и контакты
- [ ] Форма реально отправляет (Web3Forms/другое) на e-mail клиента — тестовая заявка пришла.
- [ ] Кнопки «Zadzwoń», WhatsApp, e-mail, карта — работают.
- [ ] Название, адрес, телефон одинаковые везде (сайт, Google, соцсети).

### 4. Закон (RODO)
- [ ] Cookie-баннер: «Akceptuję» и «Odrzucam» равные, «Ustawienia» с категориями; «Odrzucam» реально блокирует аналитику/пиксель; ссылка «Ustawienia cookies» в подвале.
- [ ] Polityka prywatności с данными клиента (администратор, NIP, что делается с данными формы).
- [ ] Карты/видео — только после согласия (заглушка «Pokaż mapę»).

### 5. SEO и поиск
- [ ] noindex снят, `robots.txt` и `sitemap.xml` на месте.
- [ ] На каждой странице свой title (≤ 60) и description (≤ 155), один h1, alt у фото.
- [ ] Open Graph-картинка 1200×630, favicon, apple-touch-icon.
- [ ] JSON-LD (LocalBusiness/Restaurant/…) с адресом, часами, телефоном.
- [ ] Сайт добавлен в Google Search Console, sitemap отправлен.
- [ ] Ссылка на сайт стоит в карточке Google (Profil Firmy w Google) и в соцсетях.

### 6. Защита
- [ ] Cloudflare: SSL Full (strict), Always HTTPS, TLS ≥ 1.2.
- [ ] Заголовки безопасности (CSP, HSTS, X-Frame-Options, nosniff) — проверено, что форма и аналитика с ними работают.
- [ ] DMARC/SPF/DKIM у почты домена (если есть почта).
- [ ] Временные ключи после запуска удалены или сужены.

### 7. Как клиент меняет сайт
- [ ] Что меняет сам: _(цены / меню / часы / фото / тексты)_ — через админку `/admin` или файл данных; показано вживую, клиент сам поменял одну цену.
- [ ] Что меняю я: дизайн, новые страницы, крупные правки — по опеке или почасово.
- [ ] Короткая инструкция с картинками отдана клиенту.

### 8. Деньги и документы
- [ ] Финальный платёж получен (zaliczka 50 % + остаток).
- [ ] Протокол B подписан, копия у меня.
- [ ] Предложена опека (od 149 zł/mies.), ответ записан в CRM.
- [ ] Через 2 недели — напомнить: всё ли работает, попросить отзыв (только настоящий).

---

## B. Protokół przekazania strony internetowej

**Klient:** ______________________________ **NIP:** ______________
**Wykonawca:** Szkico (strony internetowe)
**Adres strony:** https://______________________ **Data przekazania:** ____ . ____ . ______

### Co zostało przekazane
| | Opis | ✔ |
|---|---|---|
| Strona | Liczba podstron: ____ (lista: ___________________________) | ☐ |
| Domena | ______________ zarejestrowana na Klienta, opłacona do ____ . ____ . ______ | ☐ |
| Hosting | Cloudflare (bezpłatny plan), konto na adres e-mail Klienta | ☐ |
| Formularz | Wiadomości trafiają na: ______________________ | ☐ |
| Poczta w domenie | ______________________ (jeśli dotyczy) | ☐ |
| Dostępy | Loginy i hasła przekazane Klientowi osobiście | ☐ |
| Wersja na telefon | Sprawdzona na telefonach i komputerze | ☐ |
| Bezpieczeństwo | HTTPS, ochrona Cloudflare, nagłówki bezpieczeństwa | ☐ |
| RODO | Baner cookies z możliwością odmowy, polityka prywatności | ☐ |
| Google | Strona zgłoszona do Google, podpięta w Profilu Firmy w Google | ☐ |

### Samodzielne zmiany
Klient może sam zmieniać: ______________________________________
Sposób: panel pod adresem https://______________/admin  ☐   plik z danymi  ☐   przez Wykonawcę  ☐

### Opieka
☐ Klient wybiera opiekę Szkico: ____ zł/mies. (drobne zmiany, aktualizacje, kontrola działania)
☐ Klient nie wybiera opieki; zmiany wyceniane osobno: 100 zł/godz.

### Gwarancja
Błędy w działaniu strony zgłoszone w ciągu 30 dni od przekazania Wykonawca poprawia bezpłatnie.
Nie dotyczy zmian treści, nowych funkcji ani zmian wprowadzonych przez Klienta lub osoby trzecie.

Klient potwierdza odbiór strony i dostępów.

__________________________  __________________________
Klient (podpis)                         Wykonawca (podpis)
