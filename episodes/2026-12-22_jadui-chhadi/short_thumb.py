"""Vertical 1080x1920 thumbnail for the Short (its own story: हथेली पर बाल क्यों नहीं?).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960; t = 1.0; GS = 790
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
darbar(c, t)
c.drawCircle(960, 600, 300, fp('#FFE08A', 110, blur=60))
actor(c, 1150, GS, .55, AKBAR, t, face=-.4, eyes='wide', mouth='o', brow=1, arms=('down', 'hat'))
actor(c, 800, GS, .6, BIRBAL, t, face=.35, eyes='half', mouth='smirk', arms=('chin', 'down'))
hatheli(c, 975, GS - 120, .42)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('हथेली पर बाल', 430, 130, '#FFD600')
word('क्यों नहीं?', 590, 120, '#FFFFFF')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
