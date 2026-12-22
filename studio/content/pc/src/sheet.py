"""Arkusz stykowy: python sheet.py out.png kolumny szer pliki..."""
import sys; from PIL import Image
o, c, w, *f = sys.argv[1:]; c, w = int(c), int(w); im = [Image.open(x).convert('RGB') for x in f]; h = round(w * im[0].height / im[0].width)
s = Image.new('RGB', (w * c, h * -(-len(im) // c)))
for i, x in enumerate(im): s.paste(x.resize((w, h), Image.LANCZOS), (i % c * w, i // c * h))
s.save(o, quality=92)
