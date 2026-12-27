"""Vertical 1080x1920 thumbnail for the Short (its own story: सुनहरी मछली).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 700; t = 1.0; GS = 800
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
nadi(c, t, 'day', tree=True, tree_x=250)
c.drawCircle(820, 560, 230, fp('#FFE45A', 150, blur=60))
actor(c, 500, GS, .62, MACHHUARA, t, face=.4, eyes='wide', mouth='o', arms=('hat', 'present'))
actor(c, 930, GS + 60, .5, AMMA_RANI, t, face=-.4, eyes='half', mouth='smirk', arms=('hip', 'hip'))
gold_fish(c, 800, 540, 1.3, t, talk=True)
sparkles_around(c, t, 760, 540, 200, 120, 10, '#FFFFFF', 16, 3)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('सुनहरी मछली', 430, 140, '#FFD600')
word('क्या माँगोगे?', 1300, 110, '#FFFFFF')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
