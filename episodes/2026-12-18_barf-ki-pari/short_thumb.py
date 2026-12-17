"""Vertical 1080x1920 thumbnail for the Short (its own story: पिघलता स्नोमैन).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960; t = 1.0; GS = 830
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
barf_gaon(c, t, 'day', home='hut', haveli_=False, snow=False)
sooraj(c, 1130, 200, 70, t)
snowman(c, 830, GS + 40, .5, t, melt=.3, cry=True, face=.2); drips(c, 830, GS + 40, .6, t)
pari(c, 1110, GS + 40, .5, t, face=-.4, arms=('down', 'gesture'), mouth='smile')
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#0A1030')
word('स्नोमैन रो रहा है!', 430, 105, '#FFE45A')
word('परी बचाएगी?', 1330, 105, '#FFFFFF')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
