"""Vertical 1080x1920 thumbnail for the Short (its own story: रसगुल्ले की जड़).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 1400; t = 1.0; GS = 830
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
darbar(c, t)
c.drawCircle(1400, 640, 260, fp('#FFE08A', 90, blur=60))
actor(c, 1220, 790, .5, TENALI, t, face=.3, eyes='half', mouth='open', sparkle=1, arms=('down', 'present'))
actor(c, 1590, 790, .5, MEHMAAN, t, face=-.3, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'))
ganna_tokri(c, 1400, 800, .5, open_=True, t=t)
rasgulla_katori(c, 1400, 560, .55, t=t)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('रसगुल्ले', 430, 140, '#FFD600')
word('की जड़?', 1330, 130, '#FFFFFF')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
