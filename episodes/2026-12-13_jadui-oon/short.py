"""Short (separate, complete mini-story): जादुई जूते? — Instagram-safe layout (feet on GS, everything in the central square)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from core import walk_legs
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.14, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
SM = .62; SN = .85
MONU_S = dict(MONU) if 'MONU' in globals() else dict(BOY)

def shoes_on(c, x, y, s, t, walk=False, face=0.3):
    legs = walk_legs(t * 11, 46, 20) if walk else ((-24, 0, 0), (24, 0, 0))
    d = 1 if face >= 0 else -1
    for (hx0, fx, lift) in legs:
        fx_, fy_ = x + (hx0 + fx) * s, y - lift * s
        p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(fx_ - 22 * s + d * 8 * s, fy_ - 22 * s, fx_ + 22 * s + d * 22 * s, fy_ + 6 * s), 12 * s, 12 * s))
        shape(c, p, '#D93A2A', 3); c.drawLine(fx_ - 20 * s + d * 8 * s, fy_ + 2 * s, fx_ + 20 * s + d * 22 * s, fy_ + 2 * s, ink(3, '#FFFFFF'))
def shoe(c, x, y, s=1.0, rot=0.0, col='#D93A2A'):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = skia.Path(); p.moveTo(-60, 0); p.lineTo(-60, -50); p.quadTo(-50, -60, -20, -56); p.lineTo(10, -30); p.quadTo(60, -30, 66, -8); p.lineTo(66, 0); p.close()
    shape(c, p, col, 4); rect(c, -62, -8, 68, 4, '#FFFFFF', 3, r=3)
    for k in range(3): c.drawLine(-14 + k * 10, -48 + k * 6, -4 + k * 10, -40 + k * 6, ink(3, '#FFFFFF'))
    c.restore()
def shoe_box(c, x, y, s=1.0, t=0.0, glow=False):
    if glow: c.drawCircle(x, y - 70 * s, 160 * s, fp('#FFE08A', 100 + 30 * math.sin(t * 4), blur=40))
    rect(c, x - 110 * s, y - 60 * s, x + 110 * s, y, '#F2E6C8', 4, r=6)
    shoe(c, x - 48 * s, y - 60 * s, .7 * s); shoe(c, x + 48 * s, y - 62 * s, .7 * s)
def monu(c, t, x, walk=False, y=GS, **kw):
    face = kw.get('face', 0)
    actor(c, x, y, SM, MONU_S, t, walk=walk, **kw); shoes_on(c, x, y, SM, t, walk, face)
def nani(c, t, x, **kw): actor(c, x, GS, SN, NANI, t, **kw)
def kid(c, t, x, spec, walk=True, **kw): actor(c, x, GS, SM, spec, t, walk=walk, **kw)
def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=.9):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def qmark(c, t, x, y): dtext(c, '?', x, y + 6 * math.sin(t * 6), 110, SERIF, '#3A7EC8', 'center', 255, wght=700)
def sparkles(c, t, x, y, r=110, col='#F2C84A'):
    for k in range(6):
        a = t * 1.4 + k * 1.05; sx_, sy_ = x + r * math.cos(a), y + r * .6 * math.sin(a * 1.3)
        c.drawLine(sx_ - 12, sy_, sx_ + 12, sy_, ink(3.5, col)); c.drawLine(sx_, sy_ - 12, sx_, sy_ + 12, ink(3.5, col))
def speed_lines(c, t, x, y):
    for k in range(5):
        yy = y - 60 - k * 40; off = (t * 900 + k * 70) % 160
        c.drawLine(x - 120 - off, yy, x - 40 - off, yy, ink(5, '#FFFFFF', 200))
def finish(c, x, broken=False):
    for px in (x - 150, x + 150): rect(c, px - 8, GS - 260, px + 8, GS, '#F2F0E8', 3)
    if broken:
        c.drawLine(x - 150, GS - 220, x - 90, GS - 160, ink(8, '#D94F4A')); c.drawLine(x + 150, GS - 220, x + 90, GS - 160, ink(8, '#D94F4A'))
    else: c.drawLine(x - 150, GS - 220, x + 150, GS - 220, ink(8, '#D94F4A'))
def field(c, t): maidan(c, t, kites=False)
def home(c, t): ghar_kamra(c, t)

def s1(c, t):     # hook: glowing red shoes + question
    field(c, t); shoe_box(c, 960, GS - 40, 1.6, t, glow=True); sparkles(c, t, 960, 640, 200); qmark(c, t, 1180, 600)
def s2(c, t):     # Monu always last
    field(c, t); kid(c, t, 1170, CHINTU, face=.4, mouth='open'); kid(c, t, 1040, MINI, face=.4, mouth='open')
    actor(c, 790, GS, SM, MONU_S, t, walk=True, face=.4, eyes='half', mouth='open', sweat=1)
    pop(c, t, T('आख़िरी') - .1, 'आख़िरी!', 800, 410, 70, '#D94F4A', 1.4)
def s3(c, t):     # Nani gives red shoes
    home(c, t); nani(c, t, 1100, face=-.3, mouth='smile', arms=('present', 'down'))
    shoe_box(c, 1100 - 208 * SN, GS - 338 * SN + 50, .55, t, glow=True)
    actor(c, 800, GS, SM, MONU_S, t, face=.4, eyes='wide', mouth='o')
def s4(c, t):     # "these are magic shoes!"
    home(c, t); nani(c, t, 1100, face=-.3, arms=('gesture', 'down'), talk=sh.talking(t, 'बोलीं', 'दौड़ोगे')); sparkles(c, t, 940, 700, 120)
    monu(c, t, 820, face=.4, eyes='wide', mouth='open', arms=('hat', 'down'))
    if t > T('हवा से तेज़'): pop(c, t, T('हवा से तेज़'), 'हवा से तेज़!', 880, 410, 80, '#3A7EC8', 1.6)
def s5(c, t):     # race starts
    field(c, t); kid(c, t, 780, CHINTU, walk=False, face=.4, arms=('down', 'gesture')); kid(c, t, 960, MINI, walk=False, face=.4)
    monu(c, t, 1140, face=.4, mouth='smile', arms=('down', 'gesture'))
    pop(c, t, T('शुरू हुई') - .1, 'गो!', 960, 410, 110, '#2E9A4A', 1.2)
def s6(c, t):     # Monu runs, runs and goes ahead
    field(c, t); k = K(t, T('मोनू भागा'), 2.6); off = lerp(0, 260, ease(k))
    kid(c, t, 900 - off * .3, CHINTU, face=.4, mouth='open'); kid(c, t, 760 - off * .2, MINI, face=.4, mouth='open')
    speed_lines(c, t, 820 + off, GS); monu(c, t, 820 + off, walk=True, face=.4, eyes='wide', mouth='open', arms=('gesture', 'gesture'))
    pop(c, t, T('सबसे आगे') - .05, 'सबसे आगे!', 960, 410, 80, '#E8602A', 1.4)
def s7(c, t):     # first prize
    field(c, t); finish(c, 960, True); actor(c, 1150, GS, .85, MASTERJI, t, face=-.3, mouth='smile', arms=('present', 'down'))
    y = GS - 40 * abs(math.sin(t * 6)); monu(c, t, 850, y=y, face=.3, eyes='closed', mouth='open', arms=('hat', 'down'))
    trophy(c, 850 + 104 * SM + 0, y - 482 * SM - 10, .55, t); sparkles(c, t, 900, 560, 150)
    pop(c, t, T('पहला इनाम'), 'पहला इनाम!', 940, 360, 70, '#C9A227', 1.6)
def s8(c, t):     # "your shoes did magic!"
    home(c, t); nani(c, t, 1110, face=-.3, mouth='smile')
    monu(c, t, 830, face=.4, mouth='open', arms=('gesture', 'down'), talk=sh.talking(t, 'नानी, आपके', 'कर दिया'))
    trophy(c, 830 + 152 * SM * -1 + 0, GS - 352 * SM - 40, .5, t)
def s9(c, t):     # Nani laughs: plain market shoes
    home(c, t); nani(c, t, 1110, face=-.3, eyes='closed' if t < T('बेटा') else 'dot', mouth='open', arms=('down', 'gesture'),
                     talk=sh.talking(t, 'बेटा', 'सादे जूते हैं'))
    monu(c, t, 830, face=.4, eyes='wide', mouth='o', brow=1)
    if t > T('सादे जूते'): pop(c, t, T('सादे जूते'), 'सादे जूते!', 870, 410, 80, '#D94F4A', 1.6)
def heart(c, x, y, s=1.0):
    p = skia.Path(); p.moveTo(x, y + 26 * s); p.cubicTo(x - 50 * s, y - 6 * s, x - 26 * s, y - 40 * s, x, y - 16 * s)
    p.cubicTo(x + 26 * s, y - 40 * s, x + 50 * s, y - 6 * s, x, y + 26 * s); p.close(); shape(c, p, '#E8506A', 3)
def s10(c, t):    # magic was in your belief
    home(c, t); c.drawCircle(830, 650, 170, fp('#FFE08A', 90, blur=40))
    nani(c, t, 1110, face=-.3, arms=('present', 'down'), talk=sh.talking(t, 'जादू जूतों', 'भरोसे में था'))
    monu(c, t, 830, face=.4, eyes='wide', mouth='smile'); heart(c, 830, GS - 250 * SM, .8); sparkles(c, t, 830, 640, 140)
    if t > T('भरोसे में'): pop(c, t, T('भरोसे में'), 'भरोसा!', 860, 410, 90, '#2E9A4A', 1.6)
def s11(c, t):    # lesson
    field(c, t); c.drawCircle(960, 600, 220, fp('#FFE08A', 70, blur=30))
    monu(c, t, 900, face=.2, mouth='smile', arms=('hip', 'hat')); trophy(c, 900 + 104 * SM, GS - 482 * SM - 10, .55, t)
    nani(c, t, 1120, face=-.3, mouth='smile'); sparkles(c, t, 960, 560, 200)

sh.scene(0, s1, cx=960, zoom=(1.0, 1.08))
sh.scene(T('मोनू हर रेस') - .1, s2, cx=960)
sh.scene(T('रेस से एक दिन') - .1, s3, cx=960)
sh.scene(T('बोलीं') - .1, s4, cx=960)
sh.scene(T('अगले दिन') - .1, s5, cx=960)
sh.scene(T('मोनू भागा') - .1, s6, cx=980)
sh.scene(T('पहला इनाम') - .1, s7, cx=980)
sh.scene(T('मोनू बोला') - .1, s8, cx=960)
sh.scene(T('नानी हँसीं') - .1, s9, cx=960)
sh.scene(T('जादू जूतों') - .1, s10, cx=960)
sh.scene(T('ख़ुद पर भरोसा') - .1, s11, cx=980, zoom=(1.0, 1.05))
sh.title('जादुई जूते?', until=2.6)
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 40, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
