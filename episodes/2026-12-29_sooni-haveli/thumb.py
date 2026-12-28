"""16:9 video thumbnail: Amma's huge face with glowing yellow eyes in the clock hall, a big clock at 3:33 glowing red; '3:33' + 'मत खोलना!'."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
haveli_hall(c, t, .55, portrait=False, big_clock=False)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#05030A', 90))
c.drawCircle(1460, 400, 420, fp('#FF2A1A', 110, blur=90))
ghadi_333(c, 1460, 400, 3.0, t, 0)
c.drawCircle(560, 560, 520, fp('#FFD23A', 40, blur=100))
actor(c, 560, 1660, 2.7, AMMA_BHOOT, t, face=.15, mouth='flat', bob=0)
glow_eyes(c, 560, 1660, 2.7, .15, '#FFD23A', 1.0, bob=0)
jaala(c, 1920, 0, 1.4, -1, 180)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#0A0404')
word('3:33', 975, 395, 150, '#FF3A2A')
word('मत खोलना!', 975, 545, 112, '#FFD600')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
