"""Vertical 1080x1920 thumbnail for the Short (its own story: खिड़की वाली गुड़िया): the doll's big face with glowing blue eyes,
the red-eyed chudail at the window behind. Faces + words inside y 420..1500 (Instagram crop)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K_ = 1920 / 1080.0; cx = 650; t = 1.0
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K_, K_); c.translate(-cx, 0)
riya_kamra(c, t, cx, chair=False, outside=lambda cc, tt: chudail(cc, cx - 160, 1150, 1.0, tt, arms='knock', eyes=1.0, feet=False))
gudiya(c, cx + 70, 840, 2.0, t, 1.0)
for ex in (-22, 22): c.drawCircle(cx + 70 + ex * 2.0, 840 - 175 * 2.0 + 16, 46, fp('#5AB4FF', 230, blur=12))
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#060404')
word('खिड़की', 1170, 140, '#FFD600')
word('देखो!', 1320, 150, '#FF4A3A')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
