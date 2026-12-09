"""16:9 video thumbnail: Sethani shocked as her pakodas run away, Bittu smiling with the glowing magic kadhai."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
chandanpur(c, t, rate=None)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 50))
actor(c, 1460, 1480, 1.8, DHANWANTI, t, face=-.2, eyes='wide', mouth='o', brow=1, arms=('hat', 'present'))
tokra(c, 1460 + 208 * 1.8 - 30, 1480 - 300 * 1.8, .8, n=3)
for i, (px, py, r) in enumerate(((1060, 520, 20), (1180, 380, -30), (1320, 300, 40), (960, 700, 10), (1700, 330, -20))):
    pakoda(c, px, py, 2.2, rot=r, face=True)
for k in range(5):
    a = -2.4 + k * .35; c.drawLine(1460 + 150 * math.cos(a), 640 + 150 * math.sin(a), 1460 + 220 * math.cos(a), 640 + 220 * math.sin(a), ink(9, '#F2C84A'))
actor(c, 430, 1360, 1.15, BITTU, t, face=.3, eyes='closed', mouth='open', arms=('down', 'present'))
kadhai(c, 430 + 208 * 1.15 + 20, 1360 - 338 * 1.15 + 60, 1.1, t, n=7, glow=True)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('जादुई', 330, 10, 130, '#FFFFFF')
word('कढ़ाई!', 330, 140, 150, '#FFD600')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
