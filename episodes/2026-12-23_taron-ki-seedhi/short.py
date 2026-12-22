"""Short (separate, complete mini-tale, same परी series): ईमानदार लकड़हारा और जलपरी (सोने की कुल्हाड़ी) — पहेली hook.
Instagram-safe (feet on GS, everything within cx ± 280). Ends with the pull line + end card (long video's thumbnail) -> 'तारों की सीढ़ी'."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from cartoon import _water
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', voice='hf_beta', style='karaoke', speed=1.18, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
CX = 650; RX = 480; PX = 870; AS = .5

def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=1.0):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def bank(c, t): nadi(c, t, 'day', tree=True, tree_x=250)
def front_water(c, t):
    c.save(); c.clipRect(skia.Rect(775, GS + 50, 1920, 1080)); _water(c, t, GS + 40); c.restore()
def ramu(c, t, x=RX, **kw): actor(c, x, GS, AS, LAKADHARA, t, **{'face': .4, **kw})
def jalpari(c, t, rise=1.0, x=PX, **kw):
    pari(c, x, GS + 60 + 300 * (1 - ease(rise)), .45, t, spec=JALPARI, wand=False, wing_col='#C8F4F0', glow_col='#BFF4EE', **{'face': -.4, **kw})
def axe_in_hand(c, t, metal, x=PX, s=.45, side=1, arm='present', glow=True):
    hx, hy = hand_xy(x, GS + 60 - (50 + 16 * math.sin(t * 1.9)) * s, s, arm, side)
    kulhadi(c, hx, hy + 120, .5, metal, rot=-10, glow=glow, t=t)

def s1(c, t):     # hook: gold or old?
    bank(c, t); ramu(c, t, 560, face=0, eyes='wide', mouth='o', arms=('present', 'present'))
    kulhadi(c, 420, GS - 120, .6, 'gold', rot=-15, glow=True, t=t); kulhadi(c, 700, GS - 120, .6, 'iron', rot=15)
    pop(c, t, .4, '?', 560, 480, 130, '#FFD600', 2.0)
def s2(c, t):     # chopping wood
    bank(c, t); sw = 40 * math.sin(t * 6)
    ramu(c, t, RX + 40, face=-.4, arms=('down', 'hat'), mouth='smile')
    kulhadi(c, RX + 10, GS - 260, .55, 'iron', rot=-60 + sw)
def s3(c, t):     # axe falls in the river
    bank(c, t); t0 = T('अचानक उसकी कुल्हाड़ी')
    ramu(c, t, RX, eyes='wide', mouth='o', arms=('hat', 'hat'))
    k = K(t, t0 + .3, 1.0)
    if k < 1: kulhadi(c, lerp(RX + 80, PX, k), lerp(GS - 300, GS + 80, k * k), .55, 'iron', rot=k * 400)
    splash(c, PX, GS + 60, t, t0 + 1.2, .6); front_water(c, t)
    pop(c, t, T('छपाक से') - .1, 'छपाक!', 800, 560, 90, '#3A9AD8', 1.4)
def s4(c, t):     # Ramu cries
    bank(c, t); ramu(c, t, 520, face=.3, eyes='closed', mouth='flat', arms=('chin', 'chin')); tears(c, 520, GS, AS, t, .3)
def s5(c, t):     # the water fairy rises with a golden axe
    bank(c, t); t0 = T('तभी पानी से')
    ramu(c, t, RX, eyes='wide', mouth='o')
    jalpari(c, t, K(t, t0, 1.6), arms=('down', 'present')); axe_in_hand(c, t, 'gold'); front_water(c, t)
    magic_burst(c, t, t0, PX, GS - 120, 1.4, 300)
def s6(c, t):     # "is this yours?"
    bank(c, t); ramu(c, t, RX, eyes='wide', mouth='o')
    jalpari(c, t, arms=('down', 'present'), talk=sh.talking(t, 'परी बोली, क्या ये', 'तुम्हारी है')); axe_in_hand(c, t, 'gold'); front_water(c, t)
def s7(c, t):     # पहेली: what happened next?
    bank(c, t); ramu(c, t, RX, eyes='half', mouth='flat', arms=('chin', 'down'))
    jalpari(c, t, arms=('down', 'present'), mouth='smile'); axe_in_hand(c, t, 'gold'); front_water(c, t)
    a = 255 * min(1.0, K(t, T('बताओ बच्चो'), .3)); dtext(c, '?', 680, 560 + 10 * math.sin(t * 6), 150, SERIF, '#FFD600', 'center', a, wght=700)
def s8(c, t):     # "no, it's not mine"
    bank(c, t); ramu(c, t, RX + 6 * math.sin(t * 14), mouth=None, arms=('down', 'gesture'), talk=sh.talking(t, 'रामू बोला, नहीं', 'मेरी नहीं है'))
    jalpari(c, t, arms=('down', 'present'), eyes='wide'); axe_in_hand(c, t, 'gold'); front_water(c, t)
def s9(c, t):     # silver axe
    bank(c, t); ramu(c, t, RX + 6 * math.sin(t * 14), mouth=None, arms=('down', 'gesture'), talk=sh.talking(t, 'ये भी मेरी नहीं'))
    jalpari(c, t, arms=('down', 'present')); axe_in_hand(c, t, 'silver'); front_water(c, t)
    pop(c, t, T('चाँदी की कुल्हाड़ी') - .1, 'चाँदी!', 840, 560, 80, '#E8F2FF', 1.4)
def s10(c, t):    # the old iron axe - yes!
    bank(c, t); ramu(c, t, RX, eyes='closed', mouth=None, arms=('hat', 'present'), talk=sh.talking(t, 'हाँ, यही मेरी है'))
    jalpari(c, t, arms=('down', 'present'), mouth='smile'); axe_in_hand(c, t, 'iron', glow=False); front_water(c, t)
    pop(c, t, T('हाँ, यही मेरी है') - .1, 'हाँ!', 560, 560, 100, '#2E9A4A', 1.4)
def s11(c, t):    # gets all three
    bank(c, t); t0 = T('परी मुस्कुराई')
    ramu(c, t, 560, face=.2, eyes='closed', mouth='open', arms=('present', 'present'))
    for k, m in enumerate(('gold', 'silver', 'iron')): kulhadi(c, 470 + k * 95, GS + 30, .42, m, rot=-80, glow=m != 'iron', t=t)
    jalpari(c, t, x=PX, mouth='smile', arms=('down', ('hat', 'gesture', .5 + .5 * math.sin(t * 6)))); front_water(c, t)
    magic_burst(c, t, t0 + .6, 560, GS - 200, 1.4, 300)
def s12(c, t):    # सीख
    bank(c, t); ramu(c, t, 560, face=0, mouth='smile', arms=('gesture', 'down'))
    heart_icon(c, 700, 480, 1.6 + .1 * math.sin(t * 6))
    kulhadi(c, 420, GS - 60, .45, 'gold', rot=-20, glow=True, t=t)
def s13(c, t):    # pull to the long video: Gungun + the star fairy at the staircase of stars
    chandpur(c, t, 'night', chameli=False, home=None)
    taron_ki_seedhi(c, 700, GS - 40, 1300, 0, t, n=10, r=40)
    actor(c, 500, GS, .5, GUNGUN, t, face=.4, eyes='wide', mouth='o')
    pari(c, 660, GS, .42, t, spec=TARA_PARI, tiara='star', glow_col='#FFF2A0', wing_col='#FFF6D0', face=-.3)

sh.scene(0, s1, cx=560, zoom=(1.0, 1.06))
sh.scene(T('नदी किनारे') - .1, s2, cx=560)
sh.scene(T('अचानक उसकी कुल्हाड़ी') - .1, s3, cx=CX)
sh.scene(T('रामू रोने लगा') - .1, s4, cx=CX, zoom=(1.0, 1.08))
sh.scene(T('तभी पानी से') - .1, s5, cx=700)
sh.scene(T('परी बोली, क्या ये') - .1, s6, cx=700, zoom=(1.0, 1.05))
sh.scene(T('बताओ बच्चो') - .1, s7, cx=700, zoom=(1.0, 1.08))
sh.scene(T('रामू बोला, नहीं') - .1, s8, cx=700)
sh.scene(T('फिर परी चाँदी') - .1, s9, cx=700)
sh.scene(T('आख़िर में आई') - .1, s10, cx=700, zoom=(1.0, 1.05))
sh.scene(T('परी मुस्कुराई') - .1, s11, cx=700)
sh.scene(T('सीख, ईमानदारी') - .1, s12, cx=560, zoom=(1.0, 1.05))
sh.scene(T('तारों की सीढ़ी की') - .1, s13, cx=640)
sh.title('सोने की कुल्हाड़ी?', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('तारों की सीढ़ी की') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 42, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'short_music.mp3'))
