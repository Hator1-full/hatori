# Złota Godzina — демо-сайт фотографа (пакет «Strona firmowa»)

Пример сайта для портфолио: вымышленный фотограф из Кракова, специализация — пленэрные съёмки в «золотой час». Язык сайта — польский.

## Страницы

| Файл | Что на странице |
|---|---|
| `index.html` | Главная: hero с фото, живой виджет «złota godzina», избранные работы, этапы съёмки, цены, отзыв, призыв к записи |
| `portfolio.html` | Галерея (25 фото) с фильтрами «Portrety / Pary / Podróże» и просмотром на весь экран (стрелки, свайп, Esc) |
| `oferta.html` | 3 пакета с ценами, дополнительные услуги, FAQ |
| `o-mnie.html` | О фотографе |
| `kontakt.html` | Форма записи с проверкой полей, подсказка золотого часа на выбранную дату, контакты, соцсети, Google Maps |
| `polityka-prywatnosci.html` | Шаблон политики конфиденциальности (RODO) — заполняется под клиента |

Что из пакета «Strona firmowa» здесь показано: индивидуальный дизайн, анимации, галерея, форма обратной связи, SEO (title/description, Open Graph, schema.org, `sitemap.xml`, `robots.txt`), соцсети, адаптив под телефон.

## Особенность

Виджет «Złota godzina w Krakowie» в реальном времени считает по положению солнца, когда сегодня (или завтра утром) золотой час, а в форме записи — для выбранной даты. Расчёт сверен с библиотекой SunCalc: расхождение 0–2 минуты, переход на летнее время учтён. Координаты города — константа `KRAKOW` в `js/main.js`.

## Как адаптировать под реального клиента

1. Заменить фото в `img/` (две версии: `имя.webp` 1600 px и `имя-800.webp`), тексты, цены, контакты.
2. Форма: зарегистрироваться на formspree.io, вписать адрес в `action` формы в `kontakt.html` и удалить `data-demo="true"` — заявки пойдут на почту.
3. Домен: заменить `https://zlotagodzina.pl` в `<head>` страниц, `sitemap.xml` и `robots.txt`.
4. Ссылки на Instagram/Facebook/WhatsApp в шапке и футере.
5. Политику конфиденциальности должен заполнить клиент или юрист.
6. Удалить пометку «Strona demonstracyjna» в футере.

Сайт статический (HTML + CSS + JS, без сборки): можно выложить на GitHub Pages, Netlify, Vercel или любой хостинг.

## Ресурсы

- Шрифты: Cormorant и Jost (SIL OFL 1.1), лежат в `fonts/`.
- Иконки: Lucide (ISC), логотипы соцсетей — Simple Icons (CC0).
- Фото: Unsplash через Lorem Picsum, [лицензия Unsplash](https://unsplash.com/license) — бесплатно, в том числе для коммерческих проектов.

| Файл | Автор | Источник |
|---|---|---|
| `img/hero.webp` | Julia Caesar | https://unsplash.com/photos/DpoMKEARZe4 |
| `img/o-mnie.webp` | Mia Domenico | https://unsplash.com/photos/1z1F5Qc30Bs |
| `img/aparat.webp` | Kristian Karlsson | https://unsplash.com/photos/3V6ZTpZS-ag |
| `img/kontakt.webp` | Jennifer Trovato | https://unsplash.com/photos/baRYCsjO6z4 |
| `img/portret-1.webp` | Roksolana Zasiadko | https://unsplash.com/photos/LyeduBb2Auk |
| `img/portret-2.webp` | Alexander Shustov | https://unsplash.com/photos/2FrX56QL7P8 |
| `img/portret-3.webp` | Sunset Girl | https://unsplash.com/photos/FjAD28N8-IQ |
| `img/portret-4.webp` | Alexander Shustov | https://unsplash.com/photos/AHBiSKaENwc |
| `img/portret-5.webp` | Léa Dubedout | https://unsplash.com/photos/N6STB5KbRUU |
| `img/portret-6.webp` | Dominik Martin | https://unsplash.com/photos/vf29T22259I |
| `img/portret-7.webp` | Matthew Wiebe | https://unsplash.com/photos/tBtuxtLvAZs |
| `img/portret-8.webp` | Jordan Sanchez | https://unsplash.com/photos/sLraJyotfeY |
| `img/portret-9.webp` | Julia Caesar | https://unsplash.com/photos/3-3k_sYEJ1s |
| `img/para-1.webp` | Danielle MacInnes | https://unsplash.com/photos/1DkWWN1dr-s |
| `img/para-2.webp` | Charlie Foster | https://unsplash.com/photos/A88emaZe7d8 |
| `img/para-3.webp` | Mayur Gala | https://unsplash.com/photos/2PODhmrvLik |
| `img/para-4.webp` | Brooklyn Morgan | https://unsplash.com/photos/vlSyS1VLCoQ |
| `img/para-5.webp` | Roberto Nickson | https://unsplash.com/photos/7BjmDICVloE |
| `img/podroz-1.webp` | Alexey Topolyanskiy | https://unsplash.com/photos/-oWyJoSqBRM |
| `img/podroz-2.webp` | Philippe Wuyts | https://unsplash.com/photos/_h7aBovKia4 |
| `img/podroz-3.webp` | Wolfgang Lutz | https://unsplash.com/photos/yOujaSETXlo |
| `img/podroz-4.webp` | Andrew Coelho | https://unsplash.com/photos/VB-w_3dnyvI |
| `img/podroz-5.webp` | Christian Joudrey | https://unsplash.com/photos/mWRR1xj95hg |
| `img/podroz-6.webp` | Joshua Earle | https://unsplash.com/photos/Dwheufds6kQ |
| `img/podroz-7.webp` | Jordan McQueen | https://unsplash.com/photos/1vsFPX_DLTM |
| `img/podroz-8.webp` | Nelly Volkovich | https://unsplash.com/photos/ZSMgNjYrHRM |
| `img/podroz-9.webp` | Andrew Ridley | https://unsplash.com/photos/Kt5hRENuotI |
| `img/podroz-10.webp` | Joseph Barrientos | https://unsplash.com/photos/xcC5ozHk_N8 |
| `img/podroz-11.webp` | Danka & Peter | https://unsplash.com/photos/tvicgTdh7Fg |
