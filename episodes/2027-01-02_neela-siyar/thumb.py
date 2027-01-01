"""16:9 thumbnail: night jungle with a glowing full moon, the blue jackal king HUGE with crown + garland howling-grin, the lion shocked,
blue splash drops; 2 big words on colour blocks + a small series tag."""
import sys, os, math
sys.path.insert(0, os.environ['CHS_ENGINE']); sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from cartoon import _grad, _stars
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
_grad(c, '#0E1A4A', '#3A5AB0', 0, 1080); _stars(c, t, 60, 700)
for k in range(18):
    a0 = k * math.pi / 9; p = skia.Path(); p.moveTo(1250, 420)
    p.lineTo(1250 + 2200 * math.cos(a0), 420 + 2200 * math.sin(a0)); p.lineTo(1250 + 2200 * math.cos(a0 + .17), 420 + 2200 * math.sin(a0 + .17)); p.close()
    c.drawPath(p, fp('#BFD8FF', 40))
c.drawCircle(1250, 420, 420, fp('#DDE8FF', 160, blur=90)); circ(c, 1620, 190, 120, '#F4F0DC', 4)
rect(c, 0, 960, 1920, 1080, '#1E3A2A', .1)
for k in range(16): c.drawCircle(900 + 90 * math.cos(k), 900 + 60 * math.sin(k * 1.7), 18 + 10 * (k % 3), fp('#3A62D8', 230))
siyar(c, 1020, 1380, 2.3, t, blue=1, crown=True, mala=True, eyes='happy', mouth='grin', face=1)
sher(c, 280, 1250, 1.2, t, face=1, eyes='wide', mouth='o', brow=1)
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
block('नकली राजा!', 330, 40, 110, '#FFE14A', '#C8202A', rot=3)
block('नीला सियार', 300, 200, 56, '#FFFFFF', '#2A48C8', rot=-2)
im.save(os.path.join(D, 'thumbnail.jpg'), quality=92); os.remove(os.path.join(D, '_thumb_bg.png'))
