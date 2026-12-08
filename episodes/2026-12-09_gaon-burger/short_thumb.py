"""Vertical 1080x1920 thumbnail for the Short (its own story: कंजूस गोलू के लड्डू).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960
s = skia.Surface(1080, 1920); c = s.getCanvas(); t = 1.0
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
golu_tree(c, t)
GS = 830
actor(c, 1060, GS, .7, GOLU, t, face=-.2, eyes='wide', mouth='o', brow=1, arms=('present', 'hat'))
oval(c, 1060 - 208 * .7 - 80, GS - 330 * .7 - 26, 1060 - 208 * .7 + 80, GS - 330 * .7 + 6, '#D8D8DE', 4)
for (lx, ly) in ((-40, -30), (0, -32), (40, -30), (-20, -62), (20, -62)):
    circ(c, 1060 - 208 * .7 + lx, GS - 330 * .7 - 10 + ly, 22, '#E0A040', 3)
cat(c, 830, GS - 250, .85, t)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((540 - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('कंजूस गोलू के', 425, 110, '#FFFFFF')
word('लड्डू!', 550, 170, '#FFD600')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
