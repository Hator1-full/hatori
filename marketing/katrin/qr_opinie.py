# Karta "Zostaw opinię" z kodem QR do druku (A6, 1240x1748 = 300 dpi) na ladę / do lustra.
# Użycie: python marketing/katrin/qr_opinie.py "https://g.page/r/XXXX/review"
# Link do opinii: Profil Firmy w Google -> "Poproś o opinie" -> skopiuj link.  (pip install qrcode pillow fonttools)
import io, sys, pathlib, qrcode
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

link = sys.argv[1] if len(sys.argv) > 1 else sys.exit('Podaj link do opinii Google.')
here = pathlib.Path(__file__).parent
fonts = here.parent.parent / 'sites/katrin/fonts'

def ttf(name, size):  # woff2 -> ttf w pamięci
    f = TTFont(fonts / f'{name}.woff2'); f.flavor = None; b = io.BytesIO(); f.save(b); b.seek(0)
    return ImageFont.truetype(b, size), set(f.getBestCmap())

def fam(names, size): return [ttf(n, size) for n in names]
T = ['tenor-sans-latin-400-normal', 'tenor-sans-latin-ext-400-normal', 'tenor-sans-cyrillic-400-normal']
O = ['onest-latin-wght-normal', 'onest-latin-ext-wght-normal', 'onest-cyrillic-wght-normal']

def text(d, y, s, F, fill, W=1240):  # wyśrodkowany tekst z fallbackiem znaków między plikami fontu
    pick = lambda c: next((fo for fo, cm in F if ord(c) in cm), F[0][0])
    x = (W - sum(pick(c).getlength(c) for c in s)) / 2
    for c in s: d.text((x, y), c, font=pick(c), fill=fill); x += pick(c).getlength(c)

im = Image.new('RGB', (1240, 1748), '#F1F0EC'); d = ImageDraw.Draw(im)
q = qrcode.QRCode(border=0, box_size=1, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(link); q.make()
qi = q.make_image(fill_color='#1C1815', back_color='#F1F0EC').convert('RGB').resize((640, 640), Image.NEAREST)
text(d, 150, 'Beauty Studio Katrin', fam(T, 84), '#1C1815')
text(d, 290, 'Dziękujemy za wizytę!', fam(O, 50), '#5B544E')
text(d, 370, 'Zostaw nam opinię w Google, to dla nas bardzo ważne.', fam(O, 38), '#5B544E')
im.paste(qi, (300, 520))
text(d, 1230, 'Zeskanuj aparatem telefonu', fam(O, 42), '#1C1815')
text(d, 1380, 'Дякуємо за візит! Залиште відгук у Google.', fam(O, 36), '#5B544E')
text(d, 1440, 'Спасибо за визит! Оставьте отзыв в Google.', fam(O, 36), '#5B544E')
text(d, 1600, 'ul. Chłapowskiego 33, Śrem · 796 764 501', fam(O, 32), '#2D5642')
out = here / 'qr-opinie.png'; im.save(out, dpi=(300, 300)); print('ok:', out)
