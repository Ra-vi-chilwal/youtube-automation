import sys, os
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
mela(c, t)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 35))
# Lallu flying under the giant dough balloon (left), Golu with a pizza (right)
bx, by, bs, hs = 520, 230, .85, 1.0
fy = by + 300 * bs + 640 * hs
for dx in (-1, 1): c.drawLine(bx + dx * 70 * bs, by + 240 * bs, bx + dx * 90 * hs, fy - 560 * hs, ink(6))
actor(c, bx, fy, hs, HALWAI, t, face=.3, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'), walk=True, phase=.4)
dough_balloon(c, bx, by, bs, t)
actor(c, 1480, 1330, 1.55, GOLU, t, face=-.35, eyes='closed', mouth='open', arms=('present', 'down'), sparkle=1)
pizza(c, 1150, 860, 1.3, t)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('गाँव में', 960, 10, 120, '#FFFFFF')
word('पिज़्ज़ा!', 960, 130, 165, '#FFD600')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
