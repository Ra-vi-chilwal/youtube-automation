"""16:9 video thumbnail: big grinning Tenali, two shocked masked thieves at the well with the open chest full of stones."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
bagicha(c, t, night=True, lit=True, well_x=1000)
c.drawCircle(1250, 760, 420, fp('#FFE08A', 60, blur=80))
actor(c, 1080, 1230, 1.2, CHOR_MOTA, t, face=.3, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'), sweat=.5)
actor(c, 1700, 1230, 1.2, CHOR_PATLA, t, face=-.4, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'))
sandook(c, 1400, 1110, 1.1, open_=True, fill='stones')
actor(c, 470, 1500, 1.9, TENALI, t, face=.35, eyes='half', mouth='open', sparkle=1, arms=('down', 'chin'))
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('तेनाली की चाल!', 760, -6, 140, '#FFD600')
word('संदूक में पत्थर?', 900, 170, 76, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
