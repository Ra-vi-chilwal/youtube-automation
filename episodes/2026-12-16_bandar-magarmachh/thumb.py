"""16:9 video thumbnail: Chanchal grinning on the crocodile's back mid-river, Magru shocked, a heart hanging on the jamun tree (thought bubble)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
mid_river(c, t, fish=False)
c.drawCircle(820, 560, 380, fp('#FFE08A', 90, blur=60))
magar(c, 1130, 960, 1.55, t, face=1, eyes='wide', jaw=.55, water=975)
monkey(c, 860, 860, 1.45, t, face=.5, pose='sit', mouth='grin', eyes='happy', arms=('down', 'up'))
circ(c, 1560, 270, 210, '#FFFDF6', 6); circ(c, 1320, 470, 30, '#FFFDF6', 4); circ(c, 1260, 530, 18, '#FFFDF6', 3)
c.save(); c.clipPath(skia.Path().addCircle(1560, 270, 205)); jamun_tree(c, 1480, 560, .42, t)
c.drawLine(1610, 220, 1610, 245, ink(4)); heart_icon(c, 1610, 285, 1.6); c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('दिल पेड़ पर?', 380, -10, 120, '#FFD600')
word('बंदर और मगरमच्छ', 640, 585, 92, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
