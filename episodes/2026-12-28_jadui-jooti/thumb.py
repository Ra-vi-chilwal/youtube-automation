"""16:9 video thumbnail: amazed Gauri in her shining lehenga holding the glowing magic slipper, the fairy mother with her wand,
the golden pumpkin chariot behind; 'जादुई जूती!'."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
mahal_bahar(c, t, 12)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A0830', 70))
c.drawCircle(560, 640, 480, fp('#7AB8FF', 70, blur=90))
rath(c, 1220, 1080, .85, t)
actor(c, 560, 1430, 1.75, GAURI_RANI, t, face=.3, eyes='wide', mouth='o', arms=('down', 'present'))
sparkles_around(c, t, 560, 700, 380, 380, 14, '#FFFFFF', 26, 2)
c.drawCircle(1000, 600, 170, fp('#0A0830', 160, blur=40)); jooti(c, 1000, 640, 2.2, t, rot=-.15)
pari(c, 1600, 1360, 1.3, t, arms=('down', 'hat'), face=-.3, mouth='smile', **PM)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('जादुई जूती!', 840, 14, 128, '#FFD600')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
