#!/usr/bin/env python3
"""og.png 1200x630 — Young Believers Child Care Center. Prairie-rising-sun motif:
cream ground, sage horizon band, marigold sun half-risen behind a spruce wordmark.
Facts-only copy: shop name + city + age bands (all from card sources)."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'public', 'og.png')
W, H = 1200, 630
CREAM = (251, 246, 235)
SAGE = (228, 237, 230)
SPRUCE = (31, 74, 56)
SPRUCE_DEEP = (22, 56, 42)
GOLD = (239, 166, 59)
GOLD_HI = (246, 190, 100)
RUST = (198, 93, 62)

def F(size, bold=False):
    for c in [f'/usr/local/share/fonts/Inter-{"Bold" if bold else "Medium"}.ttf',
              f'/System/Library/Fonts/Supplemental/Arial{" Bold" if bold else ""}.ttf',
              '/System/Library/Fonts/Helvetica.ttc',
              '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        if os.path.exists(c):
            try: return ImageFont.truetype(c, size)
            except Exception: pass
    return ImageFont.load_default()

img = Image.new('RGB', (W, H), CREAM)
d = ImageDraw.Draw(img)

# horizon bands (prairie)
d.rectangle([0, 470, W, H], fill=SAGE)
d.rectangle([0, 540, W, H], fill=(210, 224, 212))

# rising sun: half-disc + rays, gold, centered above horizon
cx, cy = 600, 470
for r, col in [(210, (243, 205, 148)), (170, GOLD), (130, GOLD_HI)]:
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=col)
import math
for i in range(13):
    a = math.pi + (i + 0.5) * (math.pi / 13)
    x0, y0 = cx + 225 * math.cos(a), cy + 225 * math.sin(a)
    x1, y1 = cx + 275 * math.cos(a), cy + 275 * math.sin(a)
    d.line([x0, y0, x1, y1], fill=GOLD, width=7)

# wordmark block, upper third
f1 = F(66, True)
f2 = F(30)
f3 = F(24, True)
def ctext(y, s, font, fill):
    w = d.textlength(s, font=font)
    d.text(((W - w) / 2, y), s, font=font, fill=fill)

ctext(70, 'Young Believers', f1, SPRUCE)
ctext(150, 'CHILD CARE CENTER', F(26, True), RUST)
ctext(215, 'Licensed child care in Holdrege, Nebraska', f2, SPRUCE_DEEP)
ctext(262, 'Infants  ·  Toddlers  ·  Preschool  ·  School Age', f3, (90, 100, 88))

# thin gold rule under the block
d.rectangle([430, 320, 770, 326], fill=GOLD)

img.save(OUT, optimize=True)
print('wrote', OUT, os.path.getsize(OUT), 'bytes')
