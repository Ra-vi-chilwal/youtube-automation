"""16:9 thumbnail: golden sunburst cave, the talking golden kalash HUGE (wide eyes) pouring laddoos, Vikram (disguised) laughing
with wide eyes, putli Chitralekha glowing; 2 big words on colour blocks + a small series tag."""
import sys, os, math
sys.path.insert(0, os.environ['CHS_ENGINE']); sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from cartoon import _grad
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
s = skia.Surface(1920, 1080); c = s.getCanvas(); t = 1.0
_grad(c, '#7A2A8E', '#FFB03A', 0, 1080)
for k in range(18):
    a0 = k * math.pi / 9; p = skia.Path(); p.moveTo(1150, 520)
    p.lineTo(1150 + 2200 * math.cos(a0), 520 + 2200 * math.sin(a0)); p.lineTo(1150 + 2200 * math.cos(a0 + .17), 520 + 2200 * math.sin(a0 + .17)); p.close()
    c.drawPath(p, fp('#FFF2A0', 55))
c.drawCircle(1150, 560, 520, fp('#FFE070', 200, blur=90))
anaj_dhara(c, 1340, 400, 1.7, 1.3, 'laddoo', dx=480, drop=560, n=34, heap=False)
akshay_kalash(c, 1180, 1070, 1.75, t, eyes='wide', mouth='open', glow=1.0)
coin_pile(c, 1720, 1060, 2.2)
actor(c, 360, 1700, 2.6, VIKRAM_VESH, t, face=.35, eyes='wide', mouth='open', arms=('hat', 'down'))
putli(c, 800, 1000, .6, t, spec=CHITRALEKHA, mouth='smile', arms=('down', 'hat'))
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
block('जादुई कलश!', 420, 40, 118, '#FFE14A', '#C8202A', rot=3)
block('सिंहासन बत्तीसी 2', 980, 610, 50, '#FFFFFF', '#2E2A8E', rot=-2)
im.save(os.path.join(D, 'thumbnail.jpg'), quality=92); os.remove(os.path.join(D, '_thumb_bg.png'))
