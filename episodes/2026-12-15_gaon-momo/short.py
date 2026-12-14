"""Short (separate, complete mini-story): रज़ाई में कौन? — Instagram-safe layout (feet on GS, everything in the central square)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.17, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
SG = .62; SD = .85
RZ = '#D94F4A'
BED_X = 1040

def room(c, t):
    hut_room_night(c, t)
    c.drawRect(skia.Rect(0, 760, 1920, 1080), fp('#6A4A30'))
    c.drawCircle(700, 380, 90, fp('#FFD890', 90, blur=40)); circ(c, 700, 400, 26, '#FFE6A0', 3)     # little lamp glow on the wall
def bed(c, t, wiggle=0.0, lifted=0.0, kitten=False, sweater_on=False, cat_t=0.0):
    """cot with a quilt; wiggle>0 makes a bump move under it; lifted 0..1 folds the quilt back (kitten shows)"""
    khaat(c, BED_X, GS, .85)
    top = GS - 118 * .85
    if kitten and lifted > 0:
        cat(c, BED_X - 60, top + 4, .75, cat_t)
        if sweater_on: sweater(c, BED_X - 60, top - 70, .55, '#3A7EC8')
    w = 360; x = BED_X - 20 + 150 * ease(lifted); ww = w * (1 - .5 * ease(lifted))
    razai(c, x - (w - ww) / 2 + 0, top - 36, w=ww, h=70, col=RZ, patched=True)
    if wiggle > 0 and lifted <= 0:
        bx = BED_X - 30 + 50 * math.sin(t * 3.0) * wiggle; bh = 48 + 14 * abs(math.sin(t * 9)) * wiggle
        p = skia.Path(); p.moveTo(bx - 80, top - 34); p.cubicTo(bx - 60, top - 34 - bh * 1.5, bx + 60, top - 34 - bh * 1.5, bx + 80, top - 34); p.close()
        shape(c, p, RZ, 5)
        for k in (-1, 1): c.drawLine(bx + k * 90, top - 70, bx + k * 110, top - 80, ink(4))
def pinki(c, t, x, **kw): actor(c, x, GS, SG, PINKI, t, **kw)
def dadi(c, t, x, **kw): actor(c, x, GS, SD, DADI, t, **kw)
def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=.9):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def qmark(c, t, x, y): dtext(c, '?', x, y + 6 * math.sin(t * 6), 110, SERIF, '#3A7EC8', 'center', 255, wght=700)
def sparkles(c, t, x, y, r=110, col='#F2C84A'):
    for k in range(6):
        a = t * 1.4 + k * 1.05; sx_, sy_ = x + r * math.cos(a), y + r * .6 * math.sin(a * 1.3)
        c.drawLine(sx_ - 12, sy_, sx_ + 12, sy_, ink(3.5, col)); c.drawLine(sx_, sy_ - 12, sx_, sy_ + 12, ink(3.5, col))
def heart(c, x, y, s=1.0):
    p = skia.Path(); p.moveTo(x, y + 26 * s); p.cubicTo(x - 50 * s, y - 6 * s, x - 26 * s, y - 40 * s, x, y - 16 * s)
    p.cubicTo(x + 26 * s, y - 40 * s, x + 50 * s, y - 6 * s, x, y + 26 * s); p.close(); shape(c, p, '#E8506A', 3)
def hand(x, s): return x - 208 * s, GS - 338 * s

def s1(c, t):     # hook: the quilt moving by itself
    room(c, t); bed(c, t, wiggle=1.0); qmark(c, t, 1050, 560)
def s2(c, t):     # winter night, Pinki comes to sleep, sees it move
    room(c, t); wind(c, t, .3, 300, 700)
    k = K(t, T('पिंकी सोने आई'), 1.6)
    bed(c, t, wiggle=1.0 if t > T('तो देखा') else 0.0)
    pinki(c, t, lerp(620, 790, ease(k)), face=.4, walk=0 < k < 1, eyes='wide' if t > T('तो देखा') else 'half', mouth='o' if t > T('तो देखा') else 'smile')
def s3(c, t):     # Pinki shouts for Dadi
    room(c, t); bed(c, t, wiggle=1.0)
    pinki(c, t, 790, face=-.2, eyes='wide', mouth='open', arms=('hat', 'hat'), talk=sh.talking(t, 'पिंकी चिल्लाई', 'कोई है'))
    pop(c, t, T('दादी, मेरी') - .05, 'दादी!', 800, 400, 90, '#D94F4A', 1.4)
def s4(c, t):     # Dadi puts on her glasses and comes
    room(c, t); bed(c, t, wiggle=.6)
    k = K(t, T('दादी चश्मा'), 1.6)
    pinki(c, t, 790, face=.3, eyes='wide', mouth='flat', shiver=True) if False else pinki(c, t, 790 + 3 * math.sin(t * 40), face=.3, eyes='wide', mouth='flat')
    dadi(c, t, lerp(1250, 1160, ease(k)), face=-.3, walk=0 < k < 1, arms=('hat', 'down'), mouth='smile')
def s5(c, t):     # "Meow!" from under the quilt
    room(c, t); bed(c, t, wiggle=1.0)
    pinki(c, t, 790, face=.3, eyes='wide', mouth='o'); dadi(c, t, 1160, face=-.3, eyes='wide', mouth='o')
    pop(c, t, T('म्याऊँ') - .05, 'म्याऊँ!', 1040, 420, 100, '#9A5AC8', 1.4)
def s6(c, t):     # Dadi slowly lifts the quilt
    room(c, t); k = K(t, T('धीरे से रज़ाई') + .3, 1.6)
    bed(c, t, lifted=k, kitten=True, cat_t=t)
    pinki(c, t, 790, face=.3, eyes='wide', mouth='o'); dadi(c, t, 1160, face=-.3, arms=('present', 'down'), mouth='smile')
def s7(c, t):     # close-up: a shivering kitten
    room(c, t); c.drawCircle(960, 640, 220, fp('#FFE08A', 100, blur=40))
    razai(c, 960, 760, w=520, h=90, col=RZ, patched=True)
    cat(c, 960 + 4 * math.sin(t * 40), 770, 1.8, t)
    for k in (-1, 1): c.drawLine(960 + k * 170, 620, 960 + k * 200, 600, ink(4)); c.drawLine(960 + k * 175, 660, 960 + k * 210, 660, ink(4))
    pop(c, t, T('ठंड से काँपता') - .05, 'ब्र्र्र!', 960, 460, 80, '#3A7EC8', 1.4)
def s8(c, t):     # Pinki laughs: the quilt thief!
    room(c, t); bed(c, t, lifted=1, kitten=True, cat_t=t)
    actor(c, 790, GS - 30 * abs(math.sin(t * 6)), SG, PINKI, t, face=.3, eyes='closed', mouth='open', arms=('hat', 'down'),
          talk=sh.talking(t, 'अरे, ये तो', 'रज़ाई का चोर है'))
    dadi(c, t, 1165, face=-.3, mouth='smile')
    pop(c, t, T('रज़ाई का चोर') - .05, 'चोर!', 930, 400, 90, '#D94F4A', 1.4)
def s9(c, t):     # warm milk and an old sweater
    room(c, t); bed(c, t, lifted=1, kitten=True, sweater_on=t > T('अपना पुराना स्वेटर') + .4, cat_t=t)
    pinki(c, t, 820, face=.4, mouth='smile', arms=('present', 'down'))
    if t < T('अपना पुराना स्वेटर') + .4:
        hx, hy = hand(820, SG); milk_bowl(c, hx + 10, hy + 40, .6)
    else:
        milk_bowl(c, BED_X - 165, GS - 118 * .85 + 4, .6)
    dadi(c, t, 1175, face=-.3, mouth='smile')
def s10(c, t):    # kitten: "Meow! = thank you!"
    room(c, t); c.drawCircle(1000, 620, 230, fp('#FFE08A', 90, blur=40))
    bed(c, t, lifted=1, kitten=True, sweater_on=True, cat_t=t)
    pinki(c, t, 780, face=.4, eyes='closed', mouth='smile'); heart(c, 1060, 560, 1.2)
    pop(c, t, T('यानी, थैंक यू') - .05, 'थैंक यू!', 1040, 420, 84, '#2E9A4A', 1.6)
def s11(c, t):    # lesson
    room(c, t); c.drawCircle(960, 620, 230, fp('#FFE08A', 80, blur=40))
    bed(c, t, lifted=1, kitten=True, sweater_on=True, cat_t=t)
    pinki(c, t, 780, face=.4, mouth='smile'); dadi(c, t, 1165, face=-.3, mouth='smile', arms=('hat', 'down'))
    heart(c, 980, 540, 1.0); sparkles(c, t, 1000, 600, 200)

sh.scene(0, s1, cx=1040, zoom=(1.0, 1.08))
sh.scene(T('सर्दी की रात') - .1, s2, cx=960)
sh.scene(T('पिंकी चिल्लाई') - .1, s3, cx=920)
sh.scene(T('दादी चश्मा') - .1, s4, cx=980)
sh.scene(T('रज़ाई से आवाज़') - .1, s5, cx=980, zoom=(1.0, 1.06))
sh.scene(T('दादी ने धीरे') - .1, s6, cx=980)
sh.scene(T('अंदर था') - .1, s7, cx=960)
sh.scene(T('पिंकी हँस पड़ी') - .1, s8, cx=980)
sh.scene(T('पिंकी ने उसे') - .1, s9, cx=1000)
sh.scene(T('बिल्ली बोली') - .1, s10, cx=960, zoom=(1.0, 1.06))
sh.scene(T('ठंड में बेज़ुबान') - .1, s11, cx=1000, zoom=(1.0, 1.05))
sh.title('रज़ाई में कौन?', until=2.6)
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 40, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
