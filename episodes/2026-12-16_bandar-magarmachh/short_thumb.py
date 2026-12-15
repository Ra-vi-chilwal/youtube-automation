"""Vertical 1080x1920 thumbnail for the Short (its own story: टोपीवाला और बंदर).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960; t = 1.0; GS = 830
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
jungle_path(c, t); bargad(c, 960, GS + 60, .6, t)
for k, (x, y) in enumerate(((725, 578), (845, 590), (1075, 590), (1195, 578))):
    monkey(c, x, y, .5, t, face=1 if x < 960 else -1, pose='sit', cap=TOPI_COLS[k * 2], arms=('down', 'wave' if k % 2 else 'down'), mouth='grin', eyes='happy')
actor(c, 1000, GS + 40, .62, dict(TOPIWALA, topi=None), t, face=-.2, eyes='wide', mouth='o', arms=('hat', 'hat'))
topi_tokri(c, 820, GS + 40, .6, n=0)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('टोपी चोर बंदर!', 430, 120, '#FFD600')
word('मेरी टोपियाँ?!', 1330, 90, '#FFFFFF')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
