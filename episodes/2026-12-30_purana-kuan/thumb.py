"""16:9 video thumbnail: Kaki's huge wet face with glowing green eyes by the old well at night; Neha's pocket mirror shows the eyeless
white face; 'झाँकना मत!'."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
dhundhpur(c, t, 'amavas', well_x=1500, well_s=1.3, glow=1.0, lit=False)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#03040A', 110))
c.drawCircle(560, 560, 560, fp('#5AFF8A', 45, blur=110))
actor(c, 560, 1680, 2.75, KAKI_JAL, t, face=.12, mouth='smirk', eyes='half', bob=0)
glow_eyes(c, 560, 1680, 2.75, .12, '#5AFF8A', 1.0, bob=0)
drips(c, 560, 1680 - 120 * 2.75, 2.0, t, 7)
aaina(c, 1480, 330, 1.45, t, real=True, glow=.7)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#0A0404')
word('झाँकना', 985, 405, 120, '#5AFF8A')
word('मत!', 985, 540, 130, '#FFD600')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
