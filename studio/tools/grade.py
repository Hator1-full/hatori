"""Firmowa obróbka zdjęć Szkico: przygaszony kolor, chłodne cienie, lekki kontrast, ziarno.
    python3 -I studio/tools/grade.py wej.jpg wyj.webp [szerokość=1600]"""
import sys, random
from PIL import Image, ImageEnhance, ImageChops

def grade(src, dst, width=1600):
    im = Image.open(src).convert('RGB')
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.55)
    im = ImageEnhance.Contrast(im).enhance(1.1)
    r, g, b = im.split()
    # chłodne cienie, neutralne światła (split-toning)
    b = b.point(lambda v: min(255, v + int(10 * (1 - v / 255))))
    r = r.point(lambda v: max(0, v - int(6 * (1 - v / 255))))
    im = Image.merge('RGB', (r, g, b))
    random.seed(7)
    noise = Image.effect_noise(im.size, 18).convert('RGB')
    im = ImageChops.blend(im, ImageChops.overlay(im, noise), 0.12)
    im.save(dst, 'WEBP', quality=80)

if __name__ == '__main__':
    grade(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1600)
