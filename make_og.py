#!/usr/bin/env python3
"""og.png for one-stop-asian-grocery — 1200x630, rice-paper/slate/lantern/jade/gold palette,
no photography. Living-stone wordmark + hours band."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
INK = (32, 38, 46)        # slate ink
PAPER = (247, 243, 232)   # rice paper
LANTERN = (178, 58, 42)
JADE = (39, 107, 86)
GOLD = (207, 157, 63)
SAND = (138, 125, 102)

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'public', 'og.png')


def font(names, size):
    for n in names:
        for base in ('/System/Library/Fonts', '/Library/Fonts', os.path.expanduser('~/Library/Fonts')):
            p = os.path.join(base, n)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()


serif = lambda s: font(['Iowan Old Style.ttc', 'Palatino.ttc', 'Georgia.ttf'], s)
sans = lambda s: font(['Helvetica.ttc', 'Arial.ttf'], s)


def center(d, y, text, f, fill, tracking=0):
    if tracking:
        widths = [d.textlength(c, font=f) for c in text]
        total = sum(widths) + tracking * (len(text) - 1)
        x = (W - total) / 2
        for c, w in zip(text, widths):
            d.text((x, y), c, font=f, fill=fill)
            x += w + tracking
    else:
        w = d.textlength(text, font=f)
        d.text(((W - w) / 2, y), text, font=f, fill=fill)


img = Image.new('RGB', (W, H), PAPER)
d = ImageDraw.Draw(img)

# top border stripe: jade with gold hairline
d.rectangle([0, 0, W, 14], fill=JADE)
d.rectangle([0, 14, W, 17], fill=GOLD)

# kicker
center(d, 92, 'NORTH CANTON, OHIO  ·  PORTAGE SQUARE PLAZA', sans(24), SAND, tracking=4)

# wordmark — serif, lantern
center(d, 150, 'One Stop', serif(112), LANTERN)
center(d, 280, 'Asian Grocery', serif(60), JADE, tracking=10)

# divider dots
for i, cx in enumerate((W // 2 - 60, W // 2, W // 2 + 60)):
    d.ellipse([cx - 5, 380, cx + 5, 390], fill=LANTERN if i == 1 else GOLD)

# line: shelf families
center(d, 420, 'ASIAN INGREDIENTS  ·  MIDDLE EASTERN  ·  FILIPINO BREADS', sans(26), INK, tracking=3)
center(d, 462, 'RAMEN  ·  SPICES  ·  LITCHI  ·  PANDESAL  ·  UBE', sans(26), INK, tracking=3)

# hours band
d.rectangle([330, 520, 870, 588], fill=JADE)
center(d, 541, 'OPEN DAILY 9A–9P   ·   4271 PORTAGE ST NW', sans(28), PAPER, tracking=2)

img.save(OUT, optimize=True)
print('wrote', OUT, os.path.getsize(OUT), 'bytes')