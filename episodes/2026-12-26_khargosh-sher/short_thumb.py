"""Vertical 1080x1920 thumbnail for the Short (its own story: प्यासा कौआ — the thirsty crow and 10 pebbles).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960; t = 1.0; GS = 830
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
bagicha(c, t, house=False, well_x=-999)
c.drawCircle(980, 640, 230, fp('#BFF4FF', 170, blur=60))
ghada(c, 980, GS + 10, .72, t, .55, 6)
c.save(); c.translate(960, GS + 10 - 330 * .72); c.rotate(-8); kauwa(c, 0, 0, 1.25, t, face=1, eyes='wide', talk=True)
pathar(c, 92 * 1.25, -100 * 1.25, .55, 1); c.restore()
for k in range(5): pathar(c, 760 + (k % 3) * 46, GS + 6 - (k // 3) * 24, .55, k)
sparkles_around(c, t, 980, 640, 200, 120, 8, '#FFFFFF', 16)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('प्यासा कौआ', 420, 130, '#FFD600')
word('१० कंकड़!', 570, 120, '#FFFFFF')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
