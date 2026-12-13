"""Vertical 1080x1920 thumbnail for the Short (its own story: गरम आइसक्रीम?).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960; t = 1.0
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
ghar_kamra(c, t)
GS = 830
actor(c, 1090, GS, .85, DADI, t, face=-.3, mouth='smile', arms=('down', 'down'))
actor(c, 830, GS, .72, GOLU, t, face=.3, eyes='wide', mouth='open', arms=('hat', 'down'))
c.drawCircle(990, 640, 150, fp('#FFE08A', 150, blur=40))
def cone(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(0, 0); p.lineTo(-50, -130); p.lineTo(50, -130); p.close(); shape(c, p, '#D8A050', 4)
    for k in range(4):
        c.drawLine(-40 + k * 22, -128, -10 + k * 12, -20, ink(2, '#A8702A', 170)); c.drawLine(40 - k * 22, -128, 10 - k * 12, -20, ink(2, '#A8702A', 170))
    q = skia.Path(); q.moveTo(-58, -128); q.cubicTo(-70, -230, 70, -230, 58, -128); q.close(); shape(c, q, '#E8742A', 4)
    for k in range(9): circ(c, -36 + (k % 5) * 18, -150 - (k // 5) * 30 - (k % 2) * 6, 5, '#C8501A', 0.1)
    circ(c, -10, -206, 7, '#4CB050', 2)
    for k in range(3): c.drawCircle(-30 + k * 30, -250 - k * 30, 16 + k * 4, fp('#FFFFFF', 170 - k * 40, blur=5))
    c.restore()
cone(c, 990, 760, 1.1)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((540 - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('गरम आइसक्रीम?', 430, 120, '#FFD600')
word('दादी का जादू!', 585, 84, '#FFFFFF')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
