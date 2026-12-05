import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
aangan_night(c, t)
alav(c, 960, 1080, 1.4, t)
wrapped(c, 520, 1400, 1.75, KARODIMAL, t, n=10, eyes='wide', mouth='o', brow=1)
actor(c, 1500, 1330, 1.45, MUNNI, t, face=-.35, eyes='closed', mouth='open', arms=('present', 'down'), sparkle=1)
kulhad(c, 1290, 980, 2.2, t)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('10 रज़ाई,', 880, 0, 150, '#FFD600')
word('फिर भी ठंड!', 900, 150, 110, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
