"""16:9 video thumbnail: Tondumal shocked with a momo on his head, the giant pot's lid flying, Pappu smiling with a plate of momos."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
sundarpur(c, t, board='मोमो मुक़ाबला')
c.drawCircle(1450, 760, 430, fp('#FFE08A', 90, blur=60))
bada_bhagona(c, 980, 1160, 1.0, t, lid=False, puff=1)
for k, (mx, my, r) in enumerate(((820, 560, -.4), (1000, 470, .3), (1150, 600, .8), (900, 680, 1.2))): momo(c, mx, my, 1.5, rot=r)
dhakkan(c, 1180, 330, 1.0, .5)
actor(c, 1520, 1360, 1.45, TONDUMAL, t, face=-.2, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'))
momo_on_head(c, 1520, 1360, 1.45, -.2, t)
actor(c, 330, 1250, .95, PAPPU, t, face=.4, mouth='smile', arms=('present', 'down'))
momo_plate(c, 330 - 208 * .95, 1250 - 338 * .95 + 40, .9, n=6, t=t)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('गाँव में', 300, -5, 100, '#FFFFFF')
word('मोमो!', 300, 95, 150, '#FFD600')
word('फट्ट!', 1060, 10, 110, '#FF6A3A')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
