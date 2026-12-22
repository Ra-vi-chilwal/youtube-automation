"""16:9 video thumbnail: amazed Gungun at the foot of the glowing staircase of stars, the little star fairy waving, the big & small box."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
chandpur(c, t, 'night', chameli=False)
taron_ki_seedhi(c, 980, 1000, 1880, 40, t, n=12, r=60)
c.drawCircle(560, 700, 480, fp('#FFE8A0', 90, blur=90))
actor(c, 560, 1500, 1.75, GUNGUN, t, face=.35, eyes='wide', mouth='o', brow=1, arms=('hat', 'down'))
pari(c, 1250, 980, .85, t, spec=TARA_PARI, tiara='star', glow_col='#FFF2A0', wing_col='#FFF6D0', face=-.3, mouth='smile', arms=('down', 'hat'))
pitara(c, 1700, 1060, .9, t, 'big', lid=.5); pitara(c, 1340, 1070, .9, t, 'small', glow=True)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('तारों की सीढ़ी', 840, 20, 118, '#FFD600')
word('जादुई परी!', 870, 175, 92, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
