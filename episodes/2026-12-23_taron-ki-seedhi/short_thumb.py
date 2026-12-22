"""Vertical 1080x1920 thumbnail for the Short (its own story: ईमानदार लकड़हारा और जलपरी).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from cartoon import _water
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 700; t = 1.0; GS = 830
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
nadi(c, t, 'day', tree=True, tree_x=250)
actor(c, 540, GS, .55, LAKADHARA, t, face=.4, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'))
pari(c, 870, GS + 60, .5, t, spec=JALPARI, wand=False, wing_col='#C8F4F0', glow_col='#BFF4EE', face=-.4, mouth='smile', arms=('down', 'present'))
hx, hy = hand_xy(870, GS + 60 - 60 * .5, .5, 'present', 1); kulhadi(c, hx, hy + 130, .6, 'gold', rot=-10, glow=True, t=t)
c.save(); c.clipRect(skia.Rect(775, GS + 50, 1920, 1080)); _water(c, t, GS + 50); c.restore()
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('सोने की कुल्हाड़ी', 430, 118, '#FFD600')
word('लोगे?', 580, 130, '#FFFFFF')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
