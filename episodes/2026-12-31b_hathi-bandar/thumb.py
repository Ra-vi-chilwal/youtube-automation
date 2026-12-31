"""16:9 thumbnail (owner 2026-12-31: "thumbnail thoda attractive"): bright sunburst background, the two heroes HUGE —
Gajju falling with a big splash (shocked), Chintu laughing upside down from a branch with the banana peel, the glowing golden
mango between them; 3 big words on bright colour blocks."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from cartoon import _grad, _water
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
_grad(c, '#2EA8E8', '#9AE0FF', 0, 1080)
for k in range(18):                                            # sunburst rays
    a0 = k * math.pi / 9; p = skia.Path(); p.moveTo(960, 470)
    p.lineTo(960 + 2000 * math.cos(a0), 470 + 2000 * math.sin(a0)); p.lineTo(960 + 2000 * math.cos(a0 + .17), 470 + 2000 * math.sin(a0 + .17)); p.close()
    c.drawPath(p, fp('#FFFFFF', 45))
_water(c, t, 860, '#3AA0E0', '#1A5A9E')
hathi(c, 1380, 1480, 1.75, t, face=-1, eyes='wide', mouth='o', trunk='up')
water_front(c, t, 960, a=230, x0=850, x1=1920)
splash(c, 1150, 980, .35, 0, 3.0)
c.drawCircle(960, 150, 230, fp('#FFF2A0', 200, blur=60))
sona_aam(c, 960, 70, 2.1, t, 1.0)
monkey(c, 430, 1180, 2.6, t, face=1, eyes='closed', mouth='open', arms=('down', 'throw'))
chhilka(c, 760, 1060, 2.0)
s.makeImageSnapshot().save(os.path.join(D, '_thumb_bg.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_thumb_bg.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def block(txt, cx, y, size, fill, bg, rot=0):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f); h = size * 1.25
    lay = Image.new('RGBA', (int(w + 70), int(h + 40)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([8, 8, w + 62, h + 32], 22, fill='#120A04'); ld.rounded_rectangle([0, 0, w + 54, h + 24], 22, fill=bg)
    ld.text((27, 2), txt, font=f, fill=fill, stroke_width=max(6, size // 12), stroke_fill='#120A04')
    lay = lay.rotate(rot, expand=True, resample=Image.BICUBIC)
    im.paste(lay, (int(cx - lay.width / 2), int(y)), lay)
block('धड़ाम!', 930, 300, 120, '#FFFFFF', '#E8302A', rot=6)
block('हाथी vs बंदर', 640, 560, 76, '#FFE14A', '#2E2A8E', rot=-2)
im.save(os.path.join(D, 'thumbnail.jpg'), quality=92); os.remove(os.path.join(D, '_thumb_bg.png'))
