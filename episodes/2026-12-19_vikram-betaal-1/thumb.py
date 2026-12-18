"""16:9 video thumbnail: Vikram (shocked) with the big grinning Betaal on his shoulder at the old tree, a glowing ruby fruit."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
betaal_tree(c, t, hang=False, owl=True)
c.drawCircle(1300, 640, 460, fp('#9FE0C8', 70, blur=70))
betaal(c, 1420, 880, 1.55, t, talk=True)
actor(c, 640, 1420, 1.75, VIKRAM, t, face=.4, eyes='wide', mouth='o', brow=1, arms=('down', 'hat'))
jadui_phal(c, 1760, 960, 1.3, t, bitten=True)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('दोषी कौन?', 640, -10, 150, '#FFD600')
word('विक्रम-बेताल 1', 640, 595, 88, '#FFFFFF')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
