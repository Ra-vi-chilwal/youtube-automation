"""Vertical 1080x1920 thumbnail for the Short (its own story: मुकुट किसका? — the rakshas, the princess, 3 friends, a race
against the sunset). The rakshas' big face with the whistle-arrow in his horn, the archer with his bow, the crown; words
inside y 420..1500 (Instagram crop)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
K_ = 1920 / 1080.0; cx = 960; t = 1.0
s = skia.Surface(1080, 1920); c = s.getCanvas()
c.save(); c.translate(540, 0); c.scale(K_, K_); c.translate(-cx, 0)
pahad_saat(c, t, 'eve', rakshas_cave=False)
c.drawCircle(cx + 120, 520, 330, fp('#7AFF8A', 60, blur=60))
actor(c, cx + 110, 1240, 1.15, RAKSHAS, t, face=-.2, eyes='wide', mouth='o', bob=0)
raakshas_seeng(c, cx + 110, 1240, 1.15, -.2, bob=0, arrow=True)
actor(c, cx - 190, 860, .5, TIRANDAAZ, t, face=.4, arms=('down', 'present'), bob=0); dhanush(c, cx - 190 + 208 * .5, 860 - 338 * .5, .5, .9)
hx, hy = cx - 215, 470; cw = skia.Path(); cw.moveTo(hx - 60, hy + 30); cw.lineTo(hx - 66, hy - 30); cw.lineTo(hx - 30, hy); cw.lineTo(hx, hy - 50)
cw.lineTo(hx + 30, hy); cw.lineTo(hx + 66, hy - 30); cw.lineTo(hx + 60, hy + 30); cw.close()
c.drawCircle(hx, hy, 90, fp('#FFE08A', 200, blur=24)); shape(c, cw, '#F2C84A', 4); sparkles_around(c, t, hx, hy, 100, 70, 6, '#FFFFFF', 12)
c.restore()
s.makeImageSnapshot().save(os.path.join(D, '_sthumb.png'), skia.kPNG)
im = Image.open(os.path.join(D, '_sthumb.png')).convert('RGB')
F = os.path.join(os.environ['DEVA_FONTS'], 'RozhaOne-Regular.ttf')
d = ImageDraw.Draw(im)
def word(txt, y, size, fill, cx=540):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=max(10, size // 9), stroke_fill='#060404')
word('मुकुट', 430, 150, '#FFD600', 600)
word('किसका?', 590, 140, '#FFFFFF', 600)
im.save(os.path.join(D, 'short_thumbnail.jpg'), quality=90); os.remove(os.path.join(D, '_sthumb.png'))
