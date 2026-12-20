"""16:9 video thumbnail: Kambu hanging from the stick between the two flying swans, mouth wide open (about to talk!), swans shocked."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
aasmaan(c, t, 'village', scroll=300)
c.drawCircle(980, 560, 420, fp('#FFE08A', 110, blur=70))
udaan(c, 1000, 330, 1.35, t, gap=880, tortoise=False, sway=False, swan_kw=dict(eyes='wide', mood='worried'))
kachhua(c, 1000, 335, 1.35, t, pose='hang', mouth='open', eyes='wide', brow=-1, blush=True)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('मुँह मत', 1070, 250, 130, '#FFD600')
word('खोलना!', 1070, 390, 130, '#FFD600')
word('बातूनी कछुआ', 290, 570, 92, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
