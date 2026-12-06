"""Vertical 1080x1920 thumbnail for the Short (separate from the 16:9 video thumbnail)."""
import sys, os
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
# draw the 1920x1080 set scaled up so a 9:16 window centred on cx fills 1080x1920
K = 1920 / 1080.0; cx = 960
s = skia.Surface(1080, 1920); c = s.getCanvas(); t = 1.0
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
aangan_night(c, t)
alav(c, 770, 1075, .5, t)
wrapped(c, 960, 1000, .95, KARODIMAL, t, n=10, eyes='wide', mouth='o', brow=1)
actor(c, 1170, 1075, .6, MUNNI, t, face=-.4, eyes='closed', mouth='open', arms=('present', 'down'), sparkle=1)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((540 - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('10 रज़ाई', 90, 210, '#FFD600')
word('फिर भी ठंड!', 330, 150, '#FFFFFF')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
