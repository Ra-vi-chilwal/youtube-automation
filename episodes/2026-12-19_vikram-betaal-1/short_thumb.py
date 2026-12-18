"""Vertical 1080x1920 thumbnail for the Short (its own story: सबसे कोमल रानी कौन?).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960; t = 1.0; GS = 830
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
palace_terrace(c, t, mode='night')
chandni(c, 960, GS + 30, 340)
for k, (sp_, x) in enumerate(((RANI1, 790), (RANI2, 960), (RANI3, 1130))):
    actor(c, x, 760, .36, sp_, t, face=0, eyes='wide', mouth='o', arms=('present', 'present'), phase=k)
    for hx_ in (x - 208 * .36, x + 208 * .36): chhale(c, hx_, 760 - 338 * .36, .6, n=5, seed=k, spread=22)
betaal(c, 960, 500, .42, t, talk=True)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('सबसे कोमल', 430, 130, '#FFD600')
word('रानी कौन?', 1340, 130, '#FFFFFF')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
