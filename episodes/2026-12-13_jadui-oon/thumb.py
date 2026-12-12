"""16:9 video thumbnail: greedy Sethani Kanchan wrapped in golden wool (only eyes showing), Sarla Dadi smiling with the glowing magic ball + golden sparrow."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
house_inside(c, t, rich=True)
wool_swirl(c, 1380, 560, t, r=420, n=8)
tangled(c, 1380, 1250, 1.35, KANCHAN, t, 1.0, eyes='wide')
actor(c, 640, 1260, 1.25, SARLA, t, face=.4, mouth='open', arms=('present', 'down'))
oon_gola(c, 640 - 208 * 1.25, 1260 - 338 * 1.25, 80, GOLD_WOOL, t, glow=True, tail=False)
chidiya(c, 1000, 560, 1.6, t, gold=True, cap=True, face=-1)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('जादुई ऊन', 330, 0, 130, '#FFD600')
word('लालची सेठानी फँसी!', 900, 10, 76, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
