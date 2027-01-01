"""Vertical 1080x1920 thumbnail for the Short (its own story: हाथी और चूहे): the elephant king caught in the net, wide-eyed, and the
tiny crowned mouse Chinku gnawing the rope; words inside y 420..1500 (Instagram crop)."""
import sys, os, math
sys.path.insert(0, os.environ['CHS_ENGINE']); sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from cartoon import _grad
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K_ = 1920 / 1080.0; cx = 960; t = 1.3
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K_, K_); c.translate(-cx, 0)
_grad(c, '#2E8A3E', '#C8F08A', 0, 1080)
for k in range(16):
    a0 = k * math.pi / 8; p = skia.Path(); p.moveTo(cx, 640); p.lineTo(cx + 1500 * math.cos(a0), 640 + 1500 * math.sin(a0)); p.lineTo(cx + 1500 * math.cos(a0 + .2), 640 + 1500 * math.sin(a0 + .2)); p.close()
    c.drawPath(p, fp('#FFFFFF', 55))
rect(c, 0, 820, 1920, 1080, '#8EC46A', .1)
c.drawCircle(cx, 640, 240, fp('#FFE070', 150, blur=50))
hathi(c, cx - 30, 830, .55, t, eyes='wide', mouth='o', trunk='up')
jaal(c, cx + 10, 830, 440, 400, t)
chooha(c, cx - 225, 850, .5, t, cap='#F2C84A', talk=True, eyes='wide')
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#060404')
word('चूहा बचाएगा', 430, 120, '#FFFFFF')
word('हाथी?', 570, 160, '#FFE14A')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=92); os.remove(os.path.join(D, '_sthumb.png'))
