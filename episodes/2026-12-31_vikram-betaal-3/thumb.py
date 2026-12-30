"""16:9 video thumbnail: Veervar's big face, half turned to stone (golden line climbing), the golden magic lamp with its face,
the shocked king in his dark shawl and Betaal; 'पत्थर क्यों?'."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
deep_pahadi(c, t, 'dawn', rain=False)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A0820', 90))
bhagya_deep(c, 1560, 1180, 1.5, t, flame=1.5, gold=.35, eyes='wide', mouth='o')
patthar_actor(c, 560, 1800, 2.3, VEERVAR, t, k=.8, eyes='wide', mouth='o', face=.15)
betaal(c, 1180, 300, .55, t)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#0A0404')
word('पत्थर', 760, 400, 150, '#FFD600')
word('क्यों?', 760, 548, 130, '#FFFFFF')
word('विक्रम-बेताल 3', 1050, 18, 58, '#9FE0C8')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
