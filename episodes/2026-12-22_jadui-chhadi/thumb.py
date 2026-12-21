"""16:9 video thumbnail: smug Birbal holding up a glowing 'magic' stick, shocked Akbar, nervous Lakhan with a too-short stick."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
mahal_aangan(c, t)
c.drawCircle(1000, 560, 460, fp('#D8C0FF', 120, blur=80))
actor(c, 1520, 1380, 1.55, AKBAR, t, face=-.45, eyes='wide', mouth='o', brow=1, arms=('down', 'hat'))
actor(c, 900, 1330, 1.55, BIRBAL, t, face=.35, eyes='half', mouth='smirk', arms=('down', 'present'))
hx, hy = hand_xy(900, 1330, 1.55, 'present', 1)
chhadi(c, hx, hy + 300, hy - 520, 1.5, hand=(hx, hy), glow=True, t=t)
sparkles_around(c, t, hx, hy - 300, 150, 260, 10, '#FFFFFF', 22, 3)
actor(c, 260, 1230, 1.0, LAKHAN, t, face=.4, eyes='wide', mouth='o', brow=1, sweat=1.0)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('चोर कौन?', 300, 40, 120, '#FFD600')
word('जादुई छड़ी', 1010, 30, 104, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
