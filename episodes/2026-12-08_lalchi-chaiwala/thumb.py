"""16:9 video thumbnail: the Sarpanch with smoke from his ears after the greedy chaiwala's spicy chai, Kallu shocked."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
mela(c, t)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 40))
actor(c, 1380, 1420, 1.75, SARPANCH, t, face=-.15, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'))
red_face(c, 1380, 1420, 1.75, .85, -.15); smoke_ears(c, 1380, 1420, 1.75, .35, -.15); tears(c, 1380, 1420, 1.75, t, -.15)
sneeze_burst(c, 1380, 1420, 1.75, 1.2, 1.0)
actor(c, 470, 1350, 1.25, KALLU, t, face=.35, eyes='wide', mouth='o', brow_tilt=1, arms=('chin', 'down'))
bhagona(c, 820, 1080, 1.0, t, red=True)
for k, (mx, my, r) in enumerate(((760, 870, -30), (900, 840, 40), (830, 800, 10))): mirchi(c, mx, my, 1.3, rot=r)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('लालची', 330, 10, 140, '#FFD600')
word('चायवाला!', 350, 165, 120, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
