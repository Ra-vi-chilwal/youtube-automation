"""16:9 video thumbnail: the snow fairy with her wand, amazed Muniya holding the little white bird, the ice palace behind."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
barf_gaon(c, t, 'night', home=None, haveli_=False)
barf_mahal(c, 960, 860, .75, t)
c.drawCircle(1350, 600, 460, fp('#CFF4FF', 110, blur=70))
actor(c, 560, 1330, 1.45, MUNIYA, t, face=.35, eyes='wide', mouth='o', brow=1, arms=('hold', 'hold'))
chidiya(c, 560, 1330 - 215 * 1.45, 1.25, t, white=True, glow=True)
pari(c, 1380, 1420, 1.4, t, face=-.3, mouth='smile', arms=('down', 'hat'))
magic_burst(c, 1.0, .4, 1500, 260, 1.6, 300)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#0A1030')
word('बर्फ़ की परी', 640, -14, 150, '#FFE45A')
word('जादुई महल!', 640, 590, 90, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
