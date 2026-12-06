"""Vertical 1080x1920 thumbnail for the Short (its own story, separate from the video thumbnail).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960
s = skia.Surface(1080, 1920); c = s.getCanvas(); t = 1.0
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
courtyard(c, t)
mango_tree(c, 1080, 900, .75, t, fruit=True)
actor(c, 870, 910, .8, CHHOTU, t, face=.35, eyes='wide', mouth='open', arms=('hat', 'present'), sparkle=1)
coins_out(c, 1080, 630, 1.4, n=6); coins_out(c, 1000, 710, 1.2, n=5)
gullak(c, 1150, 910, .9)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((540 - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('पैसों का', 425, 130, '#FFFFFF')
word('पेड़?', 550, 190, '#FFD600')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
