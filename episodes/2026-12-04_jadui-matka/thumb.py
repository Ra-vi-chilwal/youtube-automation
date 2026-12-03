import sys, os
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
house_inside(c, t, rich=True)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 40))
mud_blast(c, 960, 760, t, t - .55, 1.3)
actor(c, 470, 1400, 1.85, SETH, t, face=.35, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat')); mud_on(c, 470, 1400, 1.85, t, .55)
actor(c, 1500, 1250, 1.35, CHUTKI, t, face=-.35, eyes='dot', mouth='smile', arms=('hold', 'hold'))
magic_matka(c, 1520, 1065, 1.0, t, 'gold')
coin_pile(c, 980, 1080, 1.4, mud=True)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('जादुई', 640, 20, 150, '#FFFFFF')
word('मटका!', 640, 165, 175, '#FFD600')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
