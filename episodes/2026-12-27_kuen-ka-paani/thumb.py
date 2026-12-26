"""16:9 video thumbnail: smug Birbal pointing at the glowing magic well, shocked Govardhan (bucket in hand), happy Madhav; 'पानी किसका?'."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
haripur_khet(c, t, 'day', 'gold', 980, 1.15, 1.0, huts=False)
c.drawCircle(980, 560, 420, fp('#BFF0FF', 70, blur=80))
actor(c, 1560, 1400, 1.65, GOVARDHAN, t, face=-.4, eyes='wide', mouth='o', brow=1, arms=('hat', 'down'))
hx, hy = hand_xy(1560, 1400, 1.65, 'down', 1); balti(c, hx, hy + 120, .9, t)
actor(c, 380, 1380, 1.6, BIRBAL, t, face=.4, eyes='half', mouth='smirk', arms=('down', 'present'))
sparkles_around(c, t, 980, 640, 260, 140, 12, '#FFFFFF', 24, 3)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('पानी किसका?', 640, 20, 132, '#FFD600')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
