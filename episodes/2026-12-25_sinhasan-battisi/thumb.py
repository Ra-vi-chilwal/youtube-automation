"""16:9 video thumbnail: the golden throne glowing, the living putli flying out, king Bhoj shocked (big faces, one bright glow, 3 words)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
mahal_aangan(c, t)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#2A1030', 70))
simhasan(c, 560, 1180, 1.25, t, glow=1.0, first_gone=True, first_lit=1)
putli(c, 1060, 1000, .95, t, face=.2, eyes='wide', mouth='open', arms=('hat', 'gesture'))
actor(c, 1600, 1300, 1.25, BHOJ, t, face=-.45, eyes='wide', mouth='o', brow=1, arms=('down', 'hat'))
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('पुतली बोली!', 360, -6, 128, '#FFD600')
word('सिंहासन बत्तीसी', 1000, 600, 74, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
