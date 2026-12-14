"""Vertical 1080x1920 thumbnail for the Short (its own story: रज़ाई में कौन?).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960; t = 1.0
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
hut_room_night(c, t); c.drawRect(skia.Rect(0, 760, 1920, 1080), fp('#6A4A30'))
GS = 830
c.drawCircle(1040, 700, 170, fp('#FFE08A', 120, blur=40))
khaat(c, 1040, GS, .85); top = GS - 118 * .85
cat(c, 1175, top + 30, .62, t)          # kitten, mostly hidden: only its head peeks out at the quilt's right end
razai(c, 1020, top - 36, w=330, h=70, col='#D94F4A', patched=True)
p = skia.Path(); p.moveTo(940, top - 34); p.cubicTo(960, top - 120, 1080, top - 120, 1100, top - 34); p.close(); shape(c, p, '#D94F4A', 5)
for k in (-1, 1): c.drawLine(1020 + k * 95, top - 90, 1020 + k * 118, top - 104, ink(4))
actor(c, 800, GS, .66, PINKI, t, face=.3, eyes='wide', mouth='o', arms=('hat', 'hat'))
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('रज़ाई में कौन?', 430, 116, '#FFD600')
word('म्याऊँ!', 590, 90, '#FFFFFF', 760)
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
