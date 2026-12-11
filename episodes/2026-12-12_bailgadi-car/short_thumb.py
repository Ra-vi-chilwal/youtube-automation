"""Vertical 1080x1920 thumbnail for the Short (its own story: गुल्लक में सिक्का कौन डालता था?).
Words + faces stay inside the central area (y 420..1500) so Instagram's square / 4:5 crop keeps them."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K = 1920 / 1080.0; cx = 960
s = skia.Surface(1080, 1920); c = s.getCanvas(); t = 1.0
c.save(); c.translate(540, 0); c.scale(K, K); c.translate(-cx, 0)
hut_room_night(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', 60))
GS = 900
c.drawCircle(1150, GS - 300, 150, fp('#FFC85A', 90, blur=40))
actor(c, 1080, GS, .9, DADAJI, t, face=-.3, eyes='wide', mouth='o', brow=1, arms=('down', 'gesture'))
coin(c, 1080 + 152 * .9, GS - 352 * .9 - 50, 1.0, t)
small_table(c, 1180, GS, .7); gullak(c, 1180, GS - 140 - 4, .6)
actor(c, 830, GS, .68, GOLU, t, face=.4, eyes='wide', mouth='open', arms=('gesture', 'gesture'))
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((540 - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#160C04')
word('गुल्लक में सिक्का', 425, 96, '#FFFFFF')
word('कौन डालता था?', 535, 110, '#FFD600')
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
