"""16:9 video thumbnail: greedy Mangalu shocked, pebbles sinking in the water tub, clever Mini smiling with a peanut."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
chaupal_peepal(c, t)
c.drawCircle(1450, 760, 420, fp('#FFE08A', 90, blur=60))
actor(c, 1460, 1330, 1.45, MANGALU, t, face=-.2, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'))
tub(c, 760, 1140, 1.5, t, floats=6, sinks=18, splash_k=.5)
actor(c, 330, 1250, .95, MINI, t, face=.4, mouth='smile', arms=('present', 'down'))
moongfali(c, 330 - 208 * .95, 1250 - 338 * .95, 2.6)
for k in range(5): kankad(c, 1100 + k * 70, 1060 - (k % 2) * 30, 2.0, k)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('लालची', 330, -10, 120, '#FFD600')
word('मूँगफलीवाला', 360, 120, 96, '#FFFFFF')
word('कंकड़ पकड़े गए!', 960, 10, 70, '#FF8A3A')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
