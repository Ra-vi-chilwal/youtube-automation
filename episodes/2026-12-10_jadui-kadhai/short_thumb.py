"""Vertical 1080x1920 thumbnail for the Short (its own story: दूध किसने पिया?).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960
s = skia.Surface(1080, 1920); c = s.getCanvas(); t = 1.0
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
ghar_kamra(c, t)
GS = 830
small_table(c, 760, GS, .85); milk_glass(c, 800, GS - 170, .8, 0)
actor(c, 1000, GS, .75, MONU, t, face=-.1, eyes='half', mouth='smile', arms=('hold', 'hold'))
milk_moustache(c, 1000, GS, .75, -.1)
cat(c, 1120, GS, .8, t)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((540 - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('दूध किसने', 425, 120, '#FFFFFF')
word('पिया?', 560, 170, '#FFD600')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
