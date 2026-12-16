"""16:9 video thumbnail: shocked Akbar pointing at a sky full of crows, smug Birbal with a crow on his pagdi and his ledger."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
palace_terrace(c, t); crow_flock(c, t, n=16, y0=40, y1=520, seed=9, s=.55)
c.drawCircle(1350, 640, 420, fp('#FFE08A', 90, blur=60))
actor(c, 560, 1420, 1.75, AKBAR, t, face=.35, eyes='wide', mouth='o', brow=1, arms=('down', 'hat'))
actor(c, 1400, 1420, 1.75, BIRBAL, t, face=-.35, eyes='half', mouth='smirk', arms=('chin', 'down'))
kauwa(c, 1410, 1420 - 540 * 1.75 + 30, 1.0, t, face=-1, talk=True)
bahi(c, 1700, 860, 1.0, rot=-.12)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('कितने कौवे?', 640, -12, 150, '#FFD600')
word('अकबर-बीरबल', 640, 590, 90, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
