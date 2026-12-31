"""Vertical 1080x1920 thumbnail for the Short (its own story: तेनाली और सात रंगों वाली चिड़िया): the painted 'rare' bird big in its
golden cage with colour drips, Tenali grinning; words inside y 420..1500 (Instagram crop)."""
import sys, os, math
sys.path.insert(0, os.environ['CHS_ENGINE']); sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from cartoon import _grad
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K_ = 1920 / 1080.0; cx = 960; t = 1.3
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K_, K_); c.translate(-cx, 0)
_grad(c, '#2A8EC8', '#9AE0FF', 0, 1080)
for k in range(16):
    a0 = k * math.pi / 8; p = skia.Path(); p.moveTo(cx, 600); p.lineTo(cx + 1500 * math.cos(a0), 600 + 1500 * math.sin(a0)); p.lineTo(cx + 1500 * math.cos(a0 + .2), 600 + 1500 * math.sin(a0 + .2)); p.close()
    c.drawPath(p, fp('#FFFFFF', 60))
rect(c, 0, 840, 1920, 1080, '#8E3E26', 0.1)
c.drawCircle(cx + 40, 640, 220, fp('#FFE070', 170, blur=50))
pinjra(c, cx + 60, 845, 1.05, t, bird=False)
kabootar(c, cx + 50, 825, .95, t, paint=.75, drip=1.0, eyes='wide')
actor(c, cx - 200, 1100, .85, TENALI, t, face=.4, eyes='closed', mouth='open', arms=('down', 'present'))
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#060404')
word('रंगी हुई', 430, 140, '#FFFFFF')
word('चिड़िया?', 590, 150, '#FFE14A')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=92); os.remove(os.path.join(D, '_sthumb.png'))
