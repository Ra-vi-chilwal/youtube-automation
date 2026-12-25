"""16:9 video thumbnail: the proud lion roaring into the glowing magic well, his reflection roaring back, clever Chintu grinning (big faces, 1 glow, 2 words)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
kuan_jungle(c, t, 'day', well_x=None)
c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#1A2A40', 60))
c.drawCircle(820, 560, 380, fp('#BFF4FF', 200, blur=80))
bolta_kuan(c, 820, 1180, 1.45, t, eyes='wide', mouth='o', glow=1.0)
# the reflection lion inside a glowing water circle above the well
c.save(); c.translate(820, 430); c.scale(.5, .5); c.translate(-960, -560)
c.clipPath(skia.Path().addCircle(960, 560, 520)); kuan_jhaank(c, t, 'sher', angry=True, roar=True, magic=.5)
c.restore(); c.drawCircle(820, 430, 260, ink(10, '#E8FAFF'))
sher(c, 2030, 1260, 1.6, t, face=-1, roar=True, eyes='wide', brow=1)
roar_lines(c, 1420, 640, t, -1)
khargosh(c, 260, 1160, 1.5, t, face=1, eyes='happy', mouth='grin', arms='hip')
sparkles_around(c, t, 820, 430, 330, 300, 10, '#FFFFFF', 22)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, cx, y, size, fill):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(8, size // 10), stroke_fill='#160C04')
word('दूसरा शेर?', 330, 0, 120, '#FFD600')
im.save(os.path.join(D, 'thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_thumb_bg.png'))
