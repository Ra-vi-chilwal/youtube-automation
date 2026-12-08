"""16:9 video thumbnail: the city seth shocked by his stone-hard bun, Champa Amma smiling with her big desi burger."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
chaupal_day(c, t, rate=None)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 50))
actor(c, 1420, 1460, 1.8, CHAMAN, t, face=-.2, eyes='wide', mouth='o', brow=1, arms=('present', 'hat'))
burger(c, 1420 - 208 * 1.8, 1460 - 338 * 1.8 + 30, 1.1, stone=True)
for k in range(5):
    a = -1.2 + k * .6; c.drawLine(1045 + 90 * math.cos(a), 840 + 90 * math.sin(a), 1045 + 150 * math.cos(a), 840 + 150 * math.sin(a), ink(9, '#F2C84A'))
actor(c, 470, 1400, 1.35, CHAMPA, t, face=.3, eyes='closed', mouth='open', arms=('down', 'present'))
c.drawCircle(470 + 208 * 1.35, 1400 - 338 * 1.35, 170, fp('#FFF4B8', 140, blur=40))
burger(c, 470 + 208 * 1.35, 1400 - 338 * 1.35 + 60, 1.5, desi=True)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('गाँव में', 640, 0, 120, '#FFFFFF')
word('बर्गर!', 640, 120, 150, '#FFD600')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
