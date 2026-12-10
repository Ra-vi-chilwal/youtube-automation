"""16:9 video thumbnail: Lalchand shocked, flying away under his hundred balloons; Miku + Gudiya below with the smiley balloon."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
sky_over(c, t, 'fields', scroll=300)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 25))
sc = 1.3; x, y = 1380, 1060
balloon_bunch(c, x, y - 482 * sc, t, n=34, r=62, up=200, spread=1.1, seed=4)
actor(c, x, y, sc, LALCHAND, t, face=-.2, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'), walk=True)
wind(c, 0.4, 1.0, 300, 700, 6)
actor(c, 330, 1300, 1.0, MIKU, t, face=.4, eyes='closed', mouth='open', arms=('down', 'gesture'))
balloon(c, 330 + 152 + 10, 1300 - 352 - 210, 70, '#9A5AC8', t, face=True, to=(330 + 152, 1300 - 352))
actor(c, 640, 1330, .85, GUDDI, t, face=.4, eyes='wide', mouth='open', arms=('down', 'hat'))
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('लालची', 300, 0, 140, '#FFFFFF')
word('गुब्बारेवाला!', 330, 150, 118, '#FFD600')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
