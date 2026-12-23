"""Vertical 1080x1920 thumbnail for the Short (its own story: शेर में जान डालने वाला, सबसे मूर्ख कौन?).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 900; t = 1.0; GS = 830
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
jungle_ped(c, t, by=530)
sher(c, 1060, GS + 10, .5, t, face=-1, roar=True); roar_lines(c, 1060 - 260 * .5 - 20, GS - 290 * .5, t, dir=-1)
for k, (sp_, x) in enumerate(((PADHAKU1, 690), (PADHAKU2, 770), (PADHAKU3, 850), (SAMAJHDAR, 930))):
    actor(c, x, 545, .3, sp_, t, face=.2, eyes='wide', mouth='o', arms=('hat', 'hat') if k < 3 else ('down', 'down'), phase=k)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('सबसे मूर्ख', 410, 125, '#FFD600')
word('कौन?', 555, 125, '#FFFFFF')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
