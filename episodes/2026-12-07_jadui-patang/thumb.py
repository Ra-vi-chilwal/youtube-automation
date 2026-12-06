"""16:9 video thumbnail: the greedy seth flying away on the magic kite, Bholu laughing below."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
sky_over(c, t, 'fields', 0); sky_kites(c, t, 5, 430, 560, seed=5, s=.35)
kite(c, 1660, 190, 1.5, t, paper=True, glow=True)
flyer(c, 1230, 680, 1.0, DHANIRAM, t, 1660, 350, eyes='wide', mouth='o', brow=1)
actor(c, 420, 1400, 1.55, BHOLU, t, face=.35, eyes='closed', mouth='open', arms=('present', 'down'), sparkle=1)
actor(c, 760, 1300, 1.0, GUDIYA, t, face=.3, eyes='wide', mouth='o', arms=('hat', 'down'))
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('जादुई पतंग', 400, 10, 130, '#FFD600')
word('सेठ उड़ गया!', 410, 165, 100, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
