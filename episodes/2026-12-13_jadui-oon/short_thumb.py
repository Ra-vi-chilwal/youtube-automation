"""Vertical 1080x1920 thumbnail for the Short (its own story: जादुई जूते?).
Words + face stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960
s = skia.Surface(1080, 1920); c = s.getCanvas(); t = 1.0
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
maidan(c, t, kites=False)
GS = 830
GS = 800
x, sm = 830, .78
actor(c, x, GS, sm, MONU, t, face=.4, eyes='wide', mouth='open', arms=('hat', 'gesture'))
for k in range(4):
    yy = GS - 150 - k * 50; c.drawLine(x - 260, yy, x - 150, yy, ink(6, '#FFFFFF', 220))
c.drawCircle(1100, GS - 60, 190, fp('#FFE08A', 140, blur=50))
def shoe(c, x, y, s=1.0, col='#D93A2A'):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-60, 0); p.lineTo(-60, -50); p.quadTo(-50, -60, -20, -56); p.lineTo(10, -30); p.quadTo(60, -30, 66, -8); p.lineTo(66, 0); p.close()
    shape(c, p, col, 4); rect(c, -62, -8, 68, 4, '#FFFFFF', 3, r=3)
    for k in range(3): c.drawLine(-14 + k * 10, -48 + k * 6, -4 + k * 10, -40 + k * 6, ink(3, '#FFFFFF'))
    c.restore()
shoe(c, 1050, GS - 10, 1.25); shoe(c, 1170, GS + 4, 1.25)
for k in range(6):
    a_ = k * 1.05; sx_, sy_ = 1110 + 170 * math.cos(a_), GS - 70 + 100 * math.sin(a_)
    c.drawLine(sx_ - 14, sy_, sx_ + 14, sy_, ink(4, '#FFF6C8')); c.drawLine(sx_, sy_ - 14, sx_, sy_ + 14, ink(4, '#FFF6C8'))
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((540 - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('जादुई जूते?', 430, 140, '#FFD600')
word('नानी का राज़!', 585, 84, '#FFFFFF')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
