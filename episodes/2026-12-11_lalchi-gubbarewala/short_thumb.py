"""Vertical 1080x1920 thumbnail for the Short (its own story: दादी का चश्मा कहाँ गया?).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960
s = skia.Surface(1080, 1920); c = s.getCanvas(); t = 1.0
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
hut_yard(c, t, hay=False, peg=False)
GS = 900
c.drawCircle(1070, GS - 511 * .9, 80, fp('#FFF2A0', 120, blur=26))
actor(c, 1070, GS, .9, DADI_NOSPECS, t, face=-.2, eyes='half', mouth='o', brow_tilt=1, arms=('gesture', 'hip'))
specs_on_head(c, 1070, GS, .9, -.2)
actor(c, 830, GS, .68, CHINTU, t, face=.4, eyes='closed', mouth='open', arms=('hold', 'gesture'))
poly(c, [(1210, 430), (1150, 470), (1225, 475)], '#D94F4A', 4)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((540 - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('दादी का चश्मा', 425, 100, '#FFFFFF')
word('कहाँ गया?', 535, 120, '#FFD600')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
