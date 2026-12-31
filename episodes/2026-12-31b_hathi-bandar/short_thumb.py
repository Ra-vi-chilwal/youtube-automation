"""Vertical 1080x1920 thumbnail for the Short (its own story: हाथी, बंदर और तीतर — सबसे बड़ा कौन?): the tiny partridge big and proud
in the middle, the shocked elephant and monkey on both sides, sunburst; words inside y 420..1500 (Instagram crop)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from cartoon import _grad
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K_ = 1920 / 1080.0; cx = 960; t = 1.0
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K_, K_); c.translate(-cx, 0)
_grad(c, '#FFB03A', '#FFE08A', 0, 1080)
for k in range(16):
    a0 = k * math.pi / 8; p = skia.Path(); p.moveTo(cx, 620); p.lineTo(cx + 1500 * math.cos(a0), 620 + 1500 * math.sin(a0)); p.lineTo(cx + 1500 * math.cos(a0 + .2), 620 + 1500 * math.sin(a0 + .2)); p.close()
    c.drawPath(p, fp('#FFFFFF', 60))
rect(c, 0, 840, 1920, 1080, '#7EBA5A', 0.1)
hathi(c, cx + 250, 850, .4, t, face=-1, eyes='wide', mouth='o', trunk='up')
monkey(c, cx - 215, 850, .55, t, face=1, eyes='wide', mouth='o', arms=('down', 'scratch'))
c.drawCircle(cx, 690, 170, fp('#FFFFFF', 160, blur=40))
titar(c, cx - 20, 845, .85, t, face=1, mouth='smile')
tiara_y = 840 - 300
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#060404')
word('सबसे बड़ा', 430, 140, '#FFFFFF')
word('कौन?', 590, 150, '#E8302A')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=92); os.remove(os.path.join(D, '_sthumb.png'))
