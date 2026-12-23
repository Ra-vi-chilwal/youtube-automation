"""16:9 video thumbnail: Madhu asleep on the flower cot under blue magic, the 3 shocked suitors, the grinning Betaal asking."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
vaman_jhopdi(c, t)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101838', 90))
c.drawCircle(560, 820, 420, fp('#7AA8FF', 110, blur=80))
palang(c, 600, 1080, 1.75, t, k=0)
neend_jadu(c, t, 420, 640)
for k, (sp_, x) in enumerate(((VAMAN, 1180), (GOVIND, 1440), (MADHUSUDAN, 1700))):
    actor(c, x, 1150, .78, sp_, t, face=-.4, eyes='wide', mouth='o', brow=1, arms=('down', 'gesture') if k != 1 else ('hat', 'hat'), phase=k)
c.drawCircle(1600, 360, 260, fp('#9FE0C8', 80, blur=60))
betaal(c, 1620, 560, 1.05, t, talk=True)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('किसकी दुल्हन?', 470, -10, 132, '#FFD600')
word('विक्रम-बेताल 2', 400, 180, 70, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
