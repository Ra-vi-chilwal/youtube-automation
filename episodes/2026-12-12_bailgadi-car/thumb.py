"""16:9 video thumbnail: proud Seth Dhanpat shocked and muddy beside his red car stuck in the kichad; Kisan + Chanda on the bullock cart."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
kachi_sadak(c, t, px=560, cloudy=False)
sunk_car(c, 560, 930, t, 1.05, 1.0, spin=True, mud_spray=1.0)
actor(c, 1060, 1180, 1.25, DHANPAT, t, face=-.2, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat')); mud_on(c, 1060, 1180, 1.25, t, .7)
cart_riders(c, 1420, 1090, .62, t, [(KISAN, -170, 1.05, dict(face=-.3, mouth='smile')), (CHANDA, 20, .8, dict(face=-.2, eyes='closed', mouth='open', arms=('down', 'gesture')))],
            moving=False, garland=True)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('घमंडी सेठ', 330, 0, 130, '#FFFFFF')
word('कीचड़ में!', 340, 140, 130, '#FFD600')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
