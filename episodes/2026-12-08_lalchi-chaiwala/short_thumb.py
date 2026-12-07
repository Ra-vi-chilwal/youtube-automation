"""Vertical 1080x1920 thumbnail for the Short (its own story: बोलने वाली मछली).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from cartoon import _grad
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 900
s = skia.Surface(1080, 1920); c = s.getCanvas(); t = 1.0
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
_grad(c, '#A8D8EA', '#F6EBD0', 0, 600); circ(c, 560, 380, 150, '#5E8B3D', 5); rect(c, 600, 470, 650, 620, '#7A5A3A', 4)
rect(c, 0, 590, 1920, 1080, '#7EB86A', 0); oval(c, 990, 640, 1800, 800, '#4A9AC8', 6, '#2A6A98')
for (lx, ly) in ((1040, 705), (1150, 765), (1170, 672)): lotus(c, lx, ly, .55, t)
actor(c, 730, 830, .66, MUNNI, t, face=.35, eyes='wide', mouth='o', arms=('chin', 'down'))
actor(c, 900, 830, .66, CHHOTU, t, face=.2, eyes='wide', mouth='open', arms=('down', 'present'))
gold_fish(c, 1060, 560, .7, 0.15, talk=False, rot=-15)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((540 - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('बोलने वाली', 425, 130, '#FFFFFF')
word('मछली!', 560, 170, '#FFD600')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
