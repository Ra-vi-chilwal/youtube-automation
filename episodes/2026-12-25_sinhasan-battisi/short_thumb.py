"""Vertical 1080x1920 thumbnail for the Short (its own story: तेनाली की बिल्ली — the cat that runs from milk).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960; t = 1.0; GS = 830
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
darbar(c, t)
c.drawCircle(1000, 700, 260, fp('#FFE070', 120, blur=60))
actor(c, 1120, GS + 20, .52, TENALI, t, face=-.4, eyes='closed', mouth='open', arms=('down', 'chin'))
milk_bowl(c, 1010, GS, .9); bhaap(c, 1010, GS - 50, t, 4, 240)
billi(c, 860, GS, .95, t, face=-1, scared=True)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('दूध से डरी', 420, 130, '#FFD600')
word('बिल्ली?', 570, 130, '#FFFFFF')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
