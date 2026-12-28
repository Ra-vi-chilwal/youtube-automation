"""Vertical (Meera shocked, the green-eyed crowd of भूलपुर behind) 1080x1920 thumbnail for the Short (its own story: भूलपुर स्टेशन). Faces + words inside y 420..1500 (Instagram crop)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K_ = 1920 / 1080.0; cx = 650; t = 1.0; GS = 830
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K_, K_); c.translate(-cx, 0)
bhoolpur(c, t, cx, eyes=1.0, wave=True, board=False)
c.drawCircle(cx, 660, 260, fp('#5AFF8A', 50, blur=80))
actor(c, cx, GS + 200, 1.0, MEERA, t, face=0, eyes='wide', mouth='o', bob=0, pupil=0)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 0))
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#060404')
d.rounded_rectangle([210, 440, 870, 610], 18, fill='#E8D23A', outline='#14100A', width=8)
f = ImageFont.truetype(F, 120, layout_engine=ImageFont.Layout.RAQM); w = d.textlength('भूलपुर', font=f); d.text((540 - w / 2, 440), 'भूलपुर', font=f, fill='#14100A')
word('मत उतरना!', 1330, 140, '#5AFF8A')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
