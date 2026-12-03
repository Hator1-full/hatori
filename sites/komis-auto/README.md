# Brzozowa Auto — демо-сайт автокомиса

Комис подержанных авто в Лодзи со своим сервисом, эвакуатором и страхованием.
Пакет **«Strona firmowa»**: 4 страницы.
- **Start**
- **Samochody** — каталог и калькулятор рассрочки.
- **Serwis i usługi** — сервис, помощь на дороге и страхование.
- **Kontakt**

Компания, адрес, телефоны, машины, цены и отзывы выдуманы. На каждой странице есть плашка «Strona demonstracyjna».

## Что внутри
- **Шрифты:** Archivo для заголовков, Inter для текста. Оба локальные (woff2).
- **Палитра:** графит и «дорожный» сигнальный жёлтый `#F5B700`. Текст на жёлтом тёмный.
- **Логотип:** SVG-знак (дорога с разметкой) и слово «Brzozowa Auto». Тот же знак служит favicon.
- **Каталог авто** (`samochody.html`):
  - фильтры по кузову, топливу и цене, сортировка;
  - фильтры попадают в адрес (`?nadwozie=suv`, `?paliwo=hybryda`, `?cena=50000`), поэтому ссылки работают с главной;
  - если ничего не найдено, показывается сообщение и кнопка «Szukam konkretnego auta».
- **Страница каждого авто** (`auto-<id>.html`):
  - фото, характеристики, описание, комплектация, похожие авто, JSON-LD `Car`;
  - кнопки «Zapytaj o auto» и «Raty»; «Raty» на карточке в каталоге ведёт сразу к калькулятору (`#raty`).
- **Калькулятор рассрочки** (на странице авто):
  - цена (подставлена из объявления, можно изменить), первый взнос в злотых или процентах (ползунок 0–70%), срок 12–96 мес. ползунком или кнопками 24–84;
  - показывает ежемесячный платёж, сумму кредита, проценты и итог; ошибка, если взнос больше цены;
  - «Zapytaj o te raty» открывает форму с готовым текстом (цена, взнос, срок);
  - аннуитет, 9,9% годовых, помечен как ориентировочный.
- **Помощь на дороге 24/7:**
  - номер всегда в шапке, на телефоне есть нижняя панель «Pomoc 24/7 / Zobacz auta»;
  - кнопка «Wyślij lokalizację SMS-em» берёт геолокацию и готовит SMS со ссылкой на карту.
- **Форма:**
  - `kontakt.html?usluga=serwis&auto=rav4` сам выбирает тему и авто; параметры `cena`, `wklad`, `okres` заполняют сообщение;
  - валидация полей с текстом ошибки у поля;
  - это демо, заявка никуда не отправляется.
- **SEO:** JSON-LD `AutoDealer` с отделами `AutoRepair` и `EmergencyService`, OG-теги, sitemap.xml, robots.txt.

## Фото
Все фото с Unsplash по [Unsplash License](https://unsplash.com/license): бесплатно, в том числе для коммерции, указывать автора не требуется.
Номера и чужие логотипы дилеров размыты или закрашены.

| Файл | Автор | Unsplash |
|---|---|---|
| hero | Ivan Kazlouskij | euFJPwObDWI |
| serwis | Dextar Studio | XP8o9_Arwqg |
| silnik | Dextar Studio | erWc6mrOq_I |
| hala | Dextar Studio | ccgjEBvHTIU |
| laweta | fr0ggy5 | HZ_6ktzQWZ0 |
| klucze | yahdi yasya | iDSsOlqFa8w |
| octavia | Simon Rathgeb | gJb_AJhONsE |
| golf | Martin Katler | SuD4h8Gpgok |
| rav4 | Stephen Andrews | PNyyffLvWIs |
| corolla | Bestami Sarıkaya | 73XAgT8DOpo |
| sportage | Hyundai Motor Group | pT2Y5omhDHE |
| audi | Steven Shi | eEAZ_h-caig |
| focus | Emanuel Turbuc | qlc8MRYCsgQ |
| yaris | Zion C | dQiQlArXn-o |

Для реального клиента замените фото на снимки с его площадки.
