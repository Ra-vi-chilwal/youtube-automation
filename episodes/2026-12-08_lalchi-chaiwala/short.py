"""Short (separate, complete mini-story): बोलने वाली सुनहरी मछली — Instagram-safe layout (feet on GS, everything in the central square)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from cartoon import _grad
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.18, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
PX0, PX1, PY0, PY1 = 990, 1800, 640, 800          # the pond (right of the kids), behind them

def bank(c, t, lotus_k=0.0):
    _grad(c, '#A8D8EA', '#F6EBD0', 0, 600)
    circ(c, 560, 380, 150, '#5E8B3D', 5); circ(c, 680, 330, 120, '#6E9B4A', 5); rect(c, 600, 470, 650, 620, '#7A5A3A', 4)
    rect(c, 0, 590, 1920, 1080, '#7EB86A', 0)
    oval(c, PX0, PY0, PX1, PY1, '#4A9AC8', 6, '#2A6A98')
    for k in range(7):
        x0 = PX0 + 60 + (k * 113 + t * 30) % 600; yy = PY0 + 40 + (k % 3) * 35; c.drawLine(x0, yy, x0 + 60, yy, ink(3, '#BEE4F4', 180))
    if lotus_k > 0:
        for i, (lx, ly) in enumerate(((1040, 705), (1150, 765), (1170, 672), (1060, 778), (1260, 720), (1110, 715), (1400, 690), (1520, 760))):
            k = min(1, max(0, lotus_k * 8 - i));
            if k > 0: lotus(c, lx, ly, .55 * k, t)
    for k in range(30): r_ = random.Random(k + 7); x_ = r_.uniform(0, 1000); y_ = r_.uniform(850, 1060); c.drawLine(x_, y_, x_ + 6, y_ - 20, ink(3, '#5E9A3A'))

def chhotu(c, t, x=900, **kw): actor(c, x, GS, .62, CHHOTU, t, **kw)
def munni(c, t, x=720, **kw): actor(c, x, GS, .62, MUNNI, t, **kw)
def held_fish(c, x, t, talk=False): gold_fish(c, x + 208 * .62 + 20, GS - 338 * .62 - 30, .45, t, talk=talk, rot=-10)
def wet(c, x, t):
    for k in range(7):
        ph = (t * .8 + k * .14) % 1; circ(c, x - 60 + k * 20, GS - 520 * .62 + 260 * ph * .62, 7, '#8ED0F4', 2)

def s1(c, t):    # hook: a golden fish leaps from the pond
    bank(c, t); k = (t * .7) % 1
    gold_fish(c, 1180 + 120 * k, 700 - 260 * math.sin(math.pi * k), .7, t, rot=-40 + 80 * k)
    splash(c, 1180, 720, t % (1 / .7), 0, .4)
def s2(c, t):    # Chhotu catches it
    bank(c, t)
    munni(c, t, 720, face=.4, eyes='wide', mouth='o', arms=('chin', 'down'))
    chhotu(c, t, 930, face=-.3, eyes='wide', mouth='open', arms=('down', 'present')); held_fish(c, 930, t)
def s3(c, t):    # the fish talks (close)
    bank(c, t)
    chhotu(c, t, 930, face=-.3, eyes='wide', mouth='o', arms=('down', 'present'))
    held_fish(c, 930, t, talk=sh.talking(t, 'मुझे छोड़ दो', 'इच्छाएँ दूँगी'))
    speech(c, t, T('मुझे छोड़ दो'), E('इच्छाएँ दूँगी') + .5, 'तीन इच्छाएँ!', 960, 400, size=46, tail=(-.4, 1))
def s4(c, t):    # Munni whispers: laddoo mountain, new cycle
    bank(c, t)
    munni(c, t, 760, face=.5, eyes='wide', mouth='open', arms=('chin', 'gesture'), sparkle=1, talk=sh.talking(t, 'लड्डुओं का पहाड़', 'साइकिल माँगो'))
    chhotu(c, t, 960, face=-.3, mouth='flat', arms=('down', 'present')); held_fish(c, 960, t)
    # thought cloud with laddoos / cycle
    circ(c, 1090, 430, 95, '#FFFDF6', 4)
    if t < T('साइकिल माँगो'):
        for i, (lx, ly) in enumerate(((1070, 470), (1110, 470), (1150, 470), (1090, 435), (1130, 435), (1110, 400))): circ(c, lx, ly, 20, '#F2B23A', 3)
    else:
        for wx in (1060, 1160): circ(c, wx, 455, 34, '#FFFDF6', 5)
        c.drawLine(1060, 455, 1110, 410, ink(6, '#D94F4A')); c.drawLine(1110, 410, 1160, 455, ink(6, '#D94F4A')); c.drawLine(1080, 410, 1140, 410, ink(6, '#D94F4A'))
def s5(c, t):    # Chhotu thinks, then: first wish, go home
    bank(c, t)
    munni(c, t, 720, face=.4, eyes='wide' if t > T('पहली इच्छा') else 'dot', mouth='o' if t > T('पहली इच्छा') else 'smile')
    thinking = t < T('पहली इच्छा') - .5
    chhotu(c, t, 930, face=-.1, eyes='half' if thinking else 'dot', mouth='smile', arms=('chin', 'present') if thinking else ('gesture', 'present'),
           talk=sh.talking(t, 'पहली इच्छा', 'घर लौट जाओ')); held_fish(c, 930, t)
    speech(c, t, T('पहली इच्छा'), E('घर लौट जाओ') + .5, 'घर लौट जाओ!', 960, 400, size=46, tail=(-.2, 1))
def s6(c, t):    # lets it go: arc into the pond
    t0 = T('और मछली को पानी'); k = ease(K(t, t0 + .3, 1.6))
    bank(c, t)
    munni(c, t, 720, face=.4, eyes='wide', mouth='o')
    chhotu(c, t, 930, face=.4, mouth='smile', arms=('present', 'present') if k < .1 else ('down', 'down'))
    if k < 1:
        x = lerp(930 + 208 * .62, 1150, k); y = lerp(GS - 360 * .62, 720, k) - 220 * math.sin(math.pi * k)
        gold_fish(c, x, y, .45, t, rot=-20 + 120 * k)
    splash(c, 1150, 720, t, t0 + 1.9, .45)
def s7(c, t):    # fish laughs: the other two wishes
    bank(c, t)
    fx_, fy_ = 1110, 650
    oval(c, fx_ - 90, fy_ + 10, fx_ + 90, fy_ + 50, '#3A8AB8', 0.1)
    gold_fish(c, fx_, fy_, .5, t, talk=sh.talking(t, 'मछली हँसी', 'बाकी दो'), rot=-60)
    munni(c, t, 720, face=.4, mouth='smile', eyes='wide' if t > T('तीसरी') else 'dot', sparkle=1 if t > T('मेरी दोस्त') else 0)
    chhotu(c, t, 920, face=.4, mouth='smile', arms=('gesture', 'down'), talk=sh.talking(t, 'दूसरी, तुम', 'दोस्त साथ रहे'))
    speech(c, t, T('और बाकी दो'), E('बाकी दो') + .5, 'और बाकी दो?', 1020, 420, size=46, tail=(.4, 1))
    speech(c, t, T('मेरी दोस्त साथ'), E('दोस्त साथ रहे') + .6, 'दोस्त हमेशा साथ!', 900, 400, size=46, tail=(-.1, 1))
def s8(c, t):    # splash! Munni soaked, both giggle
    t0 = T('मछली ने छलाँग'); k = K(t, t0 + .2, 1.2)
    bank(c, t)
    soaked = t > T('छपाक') + .2
    munni(c, t, 760, face=.4, eyes='closed' if soaked else 'wide', mouth='open', arms=('hat', 'hat') if soaked else ('down', 'down'))
    if soaked: wet(c, 760, t)
    chhotu(c, t, 960, face=-.2, eyes='closed' if t > T('दोनों हँस पड़े') else 'wide', mouth='open')
    if k < 1: gold_fish(c, lerp(1150, 1000, k), 700 - 330 * math.sin(math.pi * k), .5, t, rot=-50 + 100 * k)
    splash(c, 900, 700, t, T('छपाक') - .1, .7)
    speech(c, t, T('छपाक'), E('छपाक') + .7, 'छपाक!', 1060, 420, size=56, tail=(0, 1))
def s9(c, t):    # the pond fills with lotus flowers
    bank(c, t, lotus_k=K(t, T('तालाब कमल'), 2.0))
    gold_fish(c, 1100, 650, .4, t, rot=-60)
    munni(c, t, 720, face=.4, eyes='wide', mouth='o'); wet(c, 720, t)
    chhotu(c, t, 900, face=.4, eyes='wide', mouth='o', arms=('down', 'chin'))
def s10(c, t):   # lesson
    bank(c, t, lotus_k=1)
    c.drawCircle(1100, 610, 120, fp('#FFE08A', 70, blur=30)); gold_fish(c, 1100, 620, .42, t, rot=-60)
    munni(c, t, 720, face=.3, mouth='smile'); chhotu(c, t, 900, face=.3, mouth='smile', arms=('down', 'present'))
def s11(c, t):   # outro
    bank(c, t, lotus_k=1); munni(c, t, 780, face=.2, mouth='smile'); chhotu(c, t, 960, face=-.1, mouth='smile', arms=('down', 'gesture'))
    gold_fish(c, 1110, 640, .4, t, rot=-60)

sh.scene(0, s1, cx=1180, zoom=(1.0, 1.06))
sh.scene(T('छोटू ने एक सुनहरी') - .1, s2, cx=900)
sh.scene(T('मछली बोली') - .1, s3, cx=900, zoom=(1.0, 1.12))
sh.scene(T('मुन्नी फुसफुसाई') - .1, s4, cx=900)
sh.scene(T('छोटू बोला, पहली') - .9, s5, cx=900)
sh.scene(T('और मछली को पानी') - .1, s6, cx=900)
sh.scene(T('मछली हँसी') - .1, s7, cx=900)
sh.scene(T('मछली ने छलाँग') - .1, s8, cx=900)
sh.scene(T('तालाब कमल') - .1, s9, cx=900)
sh.scene(T('जो बिना लालच') - .1, s10, cx=900)
sh.scene(T('और कहानियों के लिए') - .1, s11, cx=900, zoom=(1.0, 1.04))
sh.title('बोलने वाली मछली', until=2.6)
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 45, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
