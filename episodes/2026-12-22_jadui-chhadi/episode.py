"""जादुई छड़ी — Akbar-Birbal classic (the stick that 'grows' on the thief), kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
import sys, os, math, random
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _grad
from doc import text as dtext, SERIF

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'गायब अँगूठी': 'अम्मी वाली अँगूठी कहाँ गई?', 'पाँच सेवक': 'चोर कौन?', 'बीरबल की जादुई छड़ियाँ': 'दो अंगुल का जादू',
    'रात का डर': 'छड़ी बढ़ रही है?', 'सुबह की नाप': 'एक, दो, तीन, चार... पाँच!', 'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a), E(b or a, n))
GROUND = 1010
HEAD = lambda y, s: y - 419 * s
STICK = 560                                 # stick length in actor units (lakhan's after the cut: 440)
SERV = [('गोपाल', GOPAL), ('शंभू', SHAMBHU), ('मोती', MOTI), ('छगन', CHHAGAN), ('लखन', LAKHAN)]
LINE_X = (330, 630, 930, 1230, 1530)

# ---------------------------------------------------------------- scene builder
class X:
    """one actor: talk=[(a,b)], move=(t0,t1,x0,x1) or xf=f(t), shiver, look=(amp, speed), laugh, stick=length (held in the right hand),
    stick_glow, bounce=(t0,t1) a little hop, sweat"""
    def __init__(self, spec, x, y, s, talk=(), move=None, xf=None, shiver=False, look=None, laugh=False, stick=None, stick_glow=False,
                 bounce=None, wobble=False, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.xf = spec, x, y, s, talk, move, xf
        self.shiver, self.look, self.laugh, self.stick, self.stick_glow, self.bounce, self.wobble, self.kw = shiver, look, laugh, stick, stick_glow, bounce, wobble, kw
    def pos(self, t):
        x = self.x; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.xf: x, walking = self.xf(t)
        return x, walking
    def draw(self, c, t):
        x, walking = self.pos(t); kw = dict(self.kw); y = self.y
        if self.shiver: x += 3.5 * math.sin(t * 47)
        if self.look: kw['face'] = self.look[0] * math.sin(t * self.look[1])
        if self.laugh:
            kw.setdefault('eyes', 'closed'); kw.setdefault('mouth', 'open'); y -= 8 * self.s * abs(math.sin(t * 9))
        if self.bounce and self.bounce[0] <= t <= self.bounce[1]: y -= 30 * self.s * abs(math.sin((t - self.bounce[0]) * 7))
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **kw)
        if self.stick:
            arm = kw.get('arms', ('down', 'down'))[1]; arm = arm if isinstance(arm, str) else 'down'
            hx, hy = hand_xy(x, y, self.s, arm, 1); L = self.stick * self.s
            if self.wobble: L *= 1 + .06 * math.sin(t * 5)
            if arm == 'down': y0, y1 = y, y - L
            else: y0, y1 = hy + L * .4, hy - L * .6
            chhadi(c, hx, y0, y1, self.s, hand=(hx, hy), skin=self.spec['skin'], glow=self.stick_glow, t=t)

def scene(bg, *cast, bubbles=(), push=(1.0, 1.06), focus=(960, 600), after=None, before=None):
    def draw(c, t):
        bg(c, t)
        if before: before(c, t)
        for a in cast: a.draw(c, t)
        if after: after(c, t)
    def fn(c, t, u):
        z = push[0] + (push[1] - push[0]) * ease(u)
        c.save(); c.translate(focus[0], focus[1]); c.scale(z, z); c.translate(-focus[0], -focus[1]); draw(c, t); c.restore()
        for (txt, bx, by, tail, a, b) in bubbles: speech(c, t, a, b, txt, bx, by, tail=tail)
    return fn

SCENE_T = []
def S(t, *a, **k): SCENE_T.append(t); doc.scene(t, scene(*a, **k), paper_bg=False)
def B(txt, x, y, tail, a, b=None, extra=.6): return (txt, x, y, tail, T(a), E(b or a) + extra)

# ---------------------------------------------------------------- sets + effects
def court(c, t): darbar(c, t)
def kamra(c, t): shahi_kamra(c, t)
def kamra_ring(c, t): shahi_kamra(c, t); angoothi(c, 1380, 690, .45, t)
def aangan(c, t): mahal_aangan(c, t); gamla(c, 1800, 1000, .6, t)
def kothri(c, t): sevak_kothri(c, t)
def night_sky(c, t):
    palace_terrace(c, t, mode='night'); r = random.Random(7)
    for k in range(60): c.drawCircle(r.uniform(0, 1920), r.uniform(0, 560), r.uniform(1.5, 3.5), fp('#F2EEE0', 140 + 90 * math.sin(t * 2 + k)))
    c.drawCircle(1500, 200, 140, fp('#FFF2C0', 90, blur=40)); circ(c, 1500, 200, 80, '#FFF2C0', 4)

def pop(t0, txt, x, y, size=90, col='#D94F4A', dur=1.0):
    def f(c, t):
        if t0 <= t <= t0 + dur: dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
    return f
def many(*fs):
    def f(c, t):
        for g in fs: g(c, t)
    return f
def bulb(x, y):
    def f(c, t):
        c.drawCircle(x, y, 60, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=26)); circ(c, x, y, 34, '#FFF2A0', 3); rect(c, x - 14, y + 32, x + 14, y + 52, '#9A9AA8', 2.5, r=3)
    return f
def thought(x, y, r, inner, tail=(-1, 1)):
    def f(c, t):
        circ(c, x, y, r, '#FFFDF6', 6); circ(c, x + tail[0] * (r + 40), y + tail[1] * (r + 30), 26, '#FFFDF6', 4); circ(c, x + tail[0] * (r + 80), y + tail[1] * (r + 70), 15, '#FFFDF6', 3)
        c.save(); c.clipPath(skia.Path().addCircle(x, y, r - 6), doAntiAlias=True)
        k = 2.0 * r / 1000.0; c.translate(x, y); c.scale(k, k); c.translate(-960, -640); inner(c, t); c.restore()   # inner = a full 1920x1080 frame
    return f
def tear(x, y, s): return lambda c, t: tears(c, x, y, s, t)
def sweat_drops(x, y, s):
    def f(c, t):
        for k in range(2):
            u = (t * .9 + k * .5) % 1; dx = (-70 if k else 75) * s; yy = HEAD(y, s) - 40 * s + 120 * s * u
            p = skia.Path(); p.moveTo(x + dx, yy - 18 * s); p.quadTo(x + dx + 12 * s, yy, x + dx, yy + 8 * s); p.quadTo(x + dx - 12 * s, yy, x + dx, yy - 18 * s)
            shape(c, p, '#8AD0F0', 2.5)
    return f
def ring_float(x, y, s=1.0):
    return lambda c, t: angoothi(c, x, y + 10 * math.sin(t * 2), s, t)
def sticks_row(xc, y, s, short=None, glow=False, labels=False):
    """five sticks standing side by side, short = index of the shortened one"""
    def f(c, t):
        for i in range(5):
            x = xc + (i - 2) * 150 * s; L = (STICK - 120 if i == short else STICK) * s
            chhadi(c, x, y, y - L, s * 1.4, glow=glow, t=t)
            if labels: dtext(c, SERV[i][0], x, y + 70 * s, 44, SERIF, '#2A1D12', 'center', 255, wght=700)
        c.drawLine(xc - 380 * s, y - STICK * s, xc + 380 * s, y - STICK * s, ink(4, '#D94F4A'))
    return f
def zz(x, y): return lambda c, t: zzz(c, x, y, t)
def snap(t0, x, y, s=1.0):
    """the stick on the floor; at t0 a little piece breaks off and rolls away"""
    def f(c, t):
        k = K(t, t0, .6)
        rect(c, x - 330 * s, y - 10 * s, x + 200 * s, y + 10 * s, '#A8743E', 4, r=10)
        px = x + 210 * s + 220 * s * ease(k); py = y - 60 * s * math.sin(math.pi * k)
        c.save(); c.translate(px, py); c.rotate(360 * k); rect(c, -60 * s, -10 * s, 60 * s, 10 * s, '#A8743E', 4, r=10); c.restore()
        if t >= t0: dtext(c, 'कट!', x + 200 * s, y - 120 * s, 90, SERIF, '#D94F4A', 'center', 255 * min(1, max(0, 1 - (t - t0 - 1.2) / .4)), wght=700)
    return f
def mountains(c, t):
    _grad(c, '#9FD3E6', '#EAF6FA', 0, 1080)
    for x0, col in ((500, '#8A9AB8'), (960, '#7A8AA8'), (1420, '#8A9AB8')):
        poly(c, [(x0 - 420, 900), (x0, 200), (x0 + 420, 900)], col, 5); poly(c, [(x0 - 110, 370), (x0, 200), (x0 + 110, 370), (x0 + 40, 340), (x0 - 30, 380)], '#FFFFFF', 3)
    rect(c, 0, 880, 1920, 1080, '#8ABF6A', 0)
def sage_inner(c, t):
    mountains(c, t); actor(c, 1060, 1000, .95, SAGE, t, face=-.3, arms=('present', 'down'), mouth='smile')
    for k in range(3): chhadi(c, 780 + k * 26, 1000, 1000 - STICK * .9, .9, glow=True, t=t)
def caught_dream(c, t):
    mahal_aangan(c, t)
    actor(c, 960, 1010, .9, LAKHAN, t, face=0, eyes='wide', mouth='o', brow=1)
    hx, hy = hand_xy(960, 1010, .9, 'down', 1); chhadi(c, hx, 1010, 1010 - (STICK + 140) * .9, .9, hand=(hx, hy), skin=LAKHAN['skin'], glow=True, t=t)
    for x, f, sp_ in ((560, .5, COURTIER), (1360, -.5, COURTIER2)): actor(c, x, 1010, .8, sp_, t, face=f, eyes='wide', mouth='o', arms=('down', 'present') if x < 960 else ('present', 'down'))
    dtext(c, 'चोर!', 960, 330, 120, SERIF, '#D94F4A', 'center', 255, wght=700)
def floor_stick(c, t): rect(c, 1080, 990, 1400, 1008, '#A8743E', 3, r=6)
def night_cut(c, t):
    sevak_kothri(c, t); actor(c, 900, 1010, .95, LAKHAN, t, face=.2, eyes='half', mouth='smirk', arms=('present', 'down')); floor_stick(c, t)
    dtext(c, 'कट!', 1240, 900, 90, SERIF, '#D94F4A', 'center', 255, wght=700)
def ammi_gift(c, t):
    shahi_kamra(c, t, curtain=False, chauki_x=None)
    actor(c, 780, 1010, .95, QUEEN, t, face=.3, arms=('down', 'present'), mouth='smile')
    actor(c, 1220, 1010, .7, dict(AKBAR, plume=False), t, face=-.3, eyes='wide', mouth='smile', arms=('present', 'down'))
    angoothi(c, 1000, 600, .5, t)
def lineup(spot=None, y=GROUND, s=.78, sticks=False, scared=False, xs=LINE_X, **ex):
    """five servants in a row; spot=(i, t0, t1) highlights one with a hop + name"""
    out = []
    for i, ((nm, spec), x) in enumerate(zip(SERV, xs)):
        kw = dict(face=-.15 if x > 960 else .15)
        if scared: kw.update(eyes='wide', mouth='o', arms=('down', 'present'))
        kw.update(ex.get(i, {}))
        out.append(X(spec, x, y, s, stick=(STICK if not (sticks == 'cut' and i == 4) else STICK - 120) if sticks else None, **kw))
    return out

# =================================================================== cold open: the morning measuring
S(0, aangan, *lineup(sticks='cut', xs=(560, 800, 1040, 1280, 1520)), X(BIRBAL, 230, GROUND, .82, face=.5, arms=('chin', 'down')), push=(1.0, 1.05))
tm0 = T('बीरबल ने धीरे से पहली')
S(tm0 - .2, aangan, *lineup(sticks='cut'), X(BIRBAL, 0, GROUND + 40, .86, face=.6, arms=('chin', 'down'), move=(tm0 + .3, tm0 + 5.5, 150, 1380)), push=(1.0, 1.04))
ta0 = T('और अचानक रुक गए')
S(ta0 - .2, aangan, X(LAKHAN, 1250, 1300, 1.5, face=-.4, eyes='half', mouth='flat', stick=STICK - 120, arms=('down', 'down')),
  X(BIRBAL, 560, 1300, 1.5, face=.5, eyes='wide', brow=1, mouth='o'), after=pop(ta0 + .3, '?', 900, 260, 160, '#D94F4A', 2.4), push=(1.0, 1.04))
S(T('एक छड़ी बाक़ी सबसे छोटी') - .2, lambda c, t: mahal_aangan(c, t), after=many(sticks_row(960, 960, 1.15, short=4),
  pop(T('बाक़ी सबसे छोटी') + .2, 'छोटी!', 1560, 560, 110, '#D94F4A', 2.4)), push=(1.0, 1.05), focus=(960, 700))
S(T('बीरबल मुस्कुराए और बोले, जहाँपनाह') - .2, aangan, X(BIRBAL, 960, 1300, 1.6, face=.1, mouth=None, eyes='half', arms=('gesture', 'down'),
  talk=[sp('जहाँपनाह, चोर मिल गया')]), bubbles=[B('जहाँपनाह, चोर मिल गया!', 960, 170, (0, 1), 'जहाँपनाह, चोर मिल गया')])
S(T('पर एक छोटी सी छड़ी ने') - .2, aangan, X(AKBAR, 960, 1300, 1.6, face=-.1, eyes='wide', mouth='o', brow=1, arms=('chin', 'down')),
  after=pop(T('कैसे पकड़वाया') - .2, '?', 1340, 300, 150, '#3A7EC8', 1.8))
S(T('तो सुनो, ये है अकबर') - .2, aangan, X(AKBAR, 420, 1250, 1.3, face=.45, eyes='wide', mouth='o', arms=('down', 'hat')),
  X(BIRBAL, 1500, 1250, 1.3, face=-.45, eyes='half', mouth='smirk', arms=('down', 'hat'), stick=STICK, stick_glow=True), push=(1.0, 1.04))

# =================================================================== 1. the missing ring
t1 = CH('गायब अँगूठी') + 1.4
S(t1, court, X(AKBAR, 1510, 760, .62, face=-.4), X(COURTIER, 260, GROUND, .78, face=.3), X(BIRBAL, 760, GROUND, .86, face=.3, mouth='smile'),
  X(COURTIER2, 1180, GROUND, .78, face=-.3))
S(T('आगरा के महल में') - .2, court, X(AKBAR, 1510, 760, .62, face=-.4, mouth='smile', arms=('down', 'gesture')), X(BIRBAL, 760, GROUND, .86, face=.3),
  push=(1.0, 1.4), focus=(1500, 520))
S(T('अकबर बीरबल के ये किस्से') - .2, aangan, X(AKBAR, 760, GROUND, .86, face=.4, mouth='smile', arms=('down', 'gesture')),
  X(BIRBAL, 1160, GROUND, .86, face=-.4, mouth='smile', arms=('chin', 'down')))
S(T('बादशाह के पास एक बहुत प्यारी') - .2, kamra, X(AKBAR, 700, 1300, 1.5, face=.4, mouth='smile', eyes='dot', arms=('down', 'present')),
  after=ring_float(1350, 560, 1.4), push=(1.0, 1.05))
S(T('वो अँगूठी उन्हें उनकी अम्मी') - .2, kamra, X(AKBAR, 470, 1300, 1.5, face=.4, eyes='half', mouth='smile', arms=('chin', 'down')),
  after=thought(1360, 420, 310, ammi_gift))
tn = T('एक दिन नहाने से पहले')
S(tn - .2, kamra, X(AKBAR, 0, GROUND, .86, face=.4, arms=('down', 'present'), xf=lambda t: ((1180, False) if t < tn + 4.2 else (lerp(1180, 2200, ease(K(t, tn + 4.2, 2.4))), True))),
  after=lambda c, t: angoothi(c, 1380, 690, .45, t) if t > tn + 2.6 else angoothi(c, 1280, 690, .45, t))
tl = T('पर जब वो लौटे')
S(tl - .2, kamra, X(AKBAR, 0, GROUND, .86, face=.4, eyes='wide', mouth='o', brow=1, move=(tl, tl + 1.8, 2100, 1150)),
  after=pop(T('तो चौकी ख़ाली थी') + .2, 'ख़ाली!', 1380, 520, 100, '#D94F4A', 2.0))
S(T('बादशाह ने तकिए के नीचे') - .2, kamra, X(AKBAR, 0, GROUND, .86, look=(.8, 3), eyes='wide', mouth='o', arms=('down', 'hat'),
  xf=lambda t: (900 + 260 * math.sin(t * .9), True)))
S(T('अँगूठी कहीं नहीं थी') - .2, kamra, X(AKBAR, 960, 1300, 1.6, face=0, eyes='half', mouth='flat', brow_tilt=1), after=tear(960, 1300, 1.6), push=(1.0, 1.04))
tb = T('उन्होंने ताली बजाई')
S(tb - .2, kamra, X(AKBAR, 820, GROUND, .9, face=.4, brow=1, mouth=None, arms=('gesture', 'gesture'), talk=[sp('बीरबल को फ़ौरन बुलाओ')]),
  X(SOLDIER, 1400, GROUND, .82, face=.5, move=(E('बीरबल को फ़ौरन बुलाओ') - .3, E('बीरबल को फ़ौरन बुलाओ') + 2, 1400, 2200)),
  bubbles=[B('बीरबल को बुलाओ!', 820, 230, (0, 1), 'बीरबल को फ़ौरन बुलाओ')], after=pop(tb + .3, 'ताली!', 820, 420, 70, '#9A6A10', 1.0))

# =================================================================== 2. five servants
t2 = CH('पाँच सेवक') + 1.4
S(t2, kamra, X(AKBAR, 1250, GROUND, .88, face=-.4, eyes='half', mouth='flat'), X(BIRBAL, 760, GROUND, .88, face=.4, move=(t2 + .2, t2 + 2.4, -200, 760)))
S(T('बादशाह बोले, बीरबल, हमारी') - .2, kamra, X(AKBAR, 1250, GROUND, .9, face=-.4, brow_tilt=1, mouth=None, arms=('down', 'gesture'), talk=[sp('बीरबल, हमारी अम्मी', 'चोरी हो गई है')]),
  X(BIRBAL, 760, GROUND, .9, face=.4, eyes='wide', mouth='o'), bubbles=[B('अँगूठी चोरी हो गई!', 1250, 220, (0, 1), 'बीरबल, हमारी अम्मी', 'चोरी हो गई है')])
S(T('बीरबल ने पूछा, जहाँपनाह, उस') - .2, kamra, X(BIRBAL, 960, 1300, 1.6, face=.1, mouth=None, arms=('chin', 'down'), talk=[sp('जहाँपनाह, उस वक़्त', 'कौन आया था')]),
  bubbles=[B('कमरे में कौन कौन आया था?', 960, 170, (0, 1), 'जहाँपनाह, उस वक़्त', 'कौन आया था')])
NAMES = ['गोपाल पानी', 'शंभू ने झाड़ू', 'मोती फूल', 'छगन ने पर्दे', 'और लखन ने बिस्तर']
tps = T('पता चला, उस सुबह')
def name_tags(c, t):
    for i, ph in enumerate(NAMES):
        a = T(ph); b = T(NAMES[i + 1]) if i < 4 else a + 3.0
        if a - .1 <= t <= b:
            x = LINE_X[i]; c.drawCircle(x, 700, 230, fp('#FFE08A', 110, blur=40))
            dtext(c, SERV[i][0], x, 400, 76, SERIF, '#B3262A', 'center', 255, wght=700)
S(tps - .2, aangan, *[X(spec, x, GROUND, .78, face=.1 if x < 960 else -.1, move=(tps + .2 * i, tps + 1.6 + .2 * i, x + 1400, x), mouth='smile',
                       bounce=(T(NAMES[i]), T(NAMES[i]) + 1.2)) for i, ((nm, spec), x) in enumerate(zip(SERV, LINE_X))], after=name_tags, push=(1.0, 1.03))
FIVE = lambda k={}: [X(AKBAR, 1510, 760, .62, face=-.4, **k.get('ak', {}))] + [X(spec, 200 + i * 200, GROUND, .7, face=.25, **k.get(i, {})) for i, (nm, spec) in enumerate(SERV)]
S(T('पाँचों को बुलाया गया') - .2, court, *FIVE(), X(BIRBAL, 1250, GROUND, .82, face=-.4, arms=('chin', 'down')))
S(T('बीरबल ने पूछा, क्या तुम') - .2, court, *FIVE(), X(BIRBAL, 1250, GROUND, .82, face=-.4, mouth=None, arms=('down', 'gesture'), talk=[sp('क्या तुम में से', 'अँगूठी देखी')]),
  bubbles=[B('किसी ने अँगूठी देखी?', 1250, 230, (0, 1), 'क्या तुम में से', 'अँगूठी देखी')])
S(T('पाँचों ने एक साथ सिर') - .2, court, *FIVE({i: dict(look=(.6, 6 + i), talk=[sp('नहीं हुज़ूर', 'देखी भी नहीं')]) for i in range(5)}),
  X(BIRBAL, 1250, GROUND, .82, face=-.4, eyes='half', arms=('chin', 'down')), bubbles=[B('नहीं हुज़ूर!', 600, 330, (0, 1), 'नहीं हुज़ूर', 'देखी भी नहीं')])
S(T('गोपाल डर के मारे') - .2, aangan, X(GOPAL, 960, 1300, 1.6, face=.1, eyes='wide', mouth='o', brow=1, shiver=True, arms=('present', 'present')), push=(1.0, 1.04))
S(T('मोती की आँखों में') - .2, aangan, X(MOTI, 960, 1300, 1.6, face=-.1, eyes='half', mouth='flat', brow_tilt=1), after=tear(960, 1300, 1.6), push=(1.0, 1.04))
tlk = T('और लखन बार बार')
S(tlk - .2, aangan, X(LAKHAN, 960, 1300, 1.6, look=(.5, 4), eyes='wide', mouth='flat', arms=('down', ('down', 'hat', .5 + .5 * math.sin(tlk * 3)))),
  after=sweat_drops(960, 1300, 1.6), push=(1.0, 1.06))
S(T('बादशाह ने धीरे से कहा') - .2, court, X(AKBAR, 960, 1300, 1.6, face=.1, mouth=None, arms=('chin', 'down'), talk=[sp('बीरबल, सब तो सीधे', 'पहचानोगे कैसे')]),
  bubbles=[B('चोर पहचानोगे कैसे?', 960, 170, (0, 1), 'अब चोर को', 'पहचानोगे कैसे')])
S(T('बीरबल ने अपनी मूँछ पर') - .2, court, X(BIRBAL, 960, 1300, 1.6, face=.1, eyes='half', mouth=None, arms=('chin', 'down'), talk=[sp('जहाँपनाह, चोर को चोर', 'ख़ुद पकड़वाएगा')]),
  after=bulb(1350, 280), bubbles=[B('चोर ख़ुद पकड़वाएगा!', 960, 170, (0, 1), 'जहाँपनाह, चोर को चोर', 'ख़ुद पकड़वाएगा')])

# =================================================================== 3. the magic sticks
t3 = CH('बीरबल की जादुई छड़ियाँ') + 1.4
def soldier_bundle(c, t):
    x = lerp(2100, 1250, ease(K(t, t3 + .3, 3.1))) - 208 * .82
    for k in range(5): chhadi(c, x - 30 + k * 14, GROUND - 120 + k * 3, GROUND - 120 - STICK * .82 + k * 3, .82)
S(t3, court, X(BIRBAL, 560, GROUND, .86, face=.4, arms=('chin', 'down')),
  X(SOLDIER, 0, GROUND, .82, face=-.5, arms=('present', 'present'), move=(t3 + .3, t3 + 3.4, 2100, 1250)), after=soldier_bundle)
S(T('पाँचों छड़ियाँ बिल्कुल बराबर') - .2, court, after=many(sticks_row(960, 960, 1.15), pop(T('बिल्कुल बराबर') + .2, 'बराबर!', 960, 200, 100, '#2E9A4A', 2.2)),
  push=(1.0, 1.05), focus=(960, 700))
tu = T('बीरबल ने एक छड़ी ऊपर')
S(tu - .2, court, X(BIRBAL, 900, 1300, 1.6, face=.1, eyes='half', mouth=None, arms=('down', 'present'), stick=STICK, stick_glow=True,
  talk=[sp('सुनो सब लोग', 'जादुई छड़ियाँ हैं')]), after=lambda c, t: sparkles_around(c, t, 1240, 380, 180, 260, 9, '#FFF6C8', 16, 4),
  bubbles=[B('ये जादुई छड़ियाँ हैं!', 820, 150, (.2, 1), 'ये जादुई छड़ियाँ हैं')])
S(T('मुझे ये हिमालय वाले') - .2, court, X(BIRBAL, 560, 1300, 1.5, face=.3, eyes='half', mouth=None, arms=('chin', 'down'), talk=[sp('मुझे ये हिमालय वाले', 'दी थीं')]),
  after=thought(1360, 430, 300, sage_inner))
th = T('फिर बीरबल ने हर सेवक')
def hand_over(i): return th + .5 + i * .9
def receivers(c, t):
    for i in range(5):
        x = 300 + i * 300; got = t > hand_over(i)
        actor(c, x, GROUND, .74, SERV[i][1], t, face=.25, eyes='wide' if got else 'dot', mouth='o' if got else 'smile', phase=i)
        if got:
            hx, hy = hand_xy(x, GROUND, .74, 'down', 1); chhadi(c, hx, GROUND, GROUND - STICK * .74, .74, hand=(hx, hy), skin=SERV[i][1]['skin'])
S(th - .2, court, X(BIRBAL, 0, GROUND + 60, .82, face=-.4, arms=('down', 'present'), xf=lambda t: (lerp(150, 1650, ease(K(t, th + .2, 4.6))), th + .2 < t < th + 4.8)),
  before=receivers)
S(T('और बोले, आज रात') - .2, court, X(BIRBAL, 960, 1300, 1.6, face=.1, mouth=None, eyes='half', arms=('down', 'present'), stick=STICK, stick_glow=True,
  talk=[sp('आज रात ये छड़ियाँ', 'लंबी हो जाएगी')]), after=pop(T('दो अंगुल लंबी हो जाएगी') + .1, '+ दो अंगुल!', 1420, 300, 80, '#7A3E8E', 2.2),
  bubbles=[B('चोर की छड़ी बढ़ जाएगी!', 800, 150, (.2, 1), 'जिसने चोरी की होगी', 'लंबी हो जाएगी')])
S(T('कल सुबह सब अपनी छड़ी') - .2, court, *FIVE({i: dict(stick=STICK) for i in range(5)}),
  X(BIRBAL, 1250, GROUND, .82, face=-.4, mouth=None, arms=('down', 'gesture'), talk=[sp('कल सुबह सब अपनी छड़ी', 'यहीं आना')]))
S(T('सेवकों ने अपनी अपनी छड़ी') - .2, court, *FIVE({i: dict(stick=STICK, eyes='wide', mouth='o', arms=('down', 'present'), shiver=(i % 2 == 0)) for i in range(5)}),
  after=pop(T('जैसे वो कोई साँप') - .1, 'साँप?!', 560, 360, 90, '#2E9A4A', 1.6))
S(T('बादशाह ने बीरबल के कान में') - .2, court, X(AKBAR, 1120, 1250, 1.3, face=-.5, mouth=None, eyes='wide', arms=('down', 'chin'), talk=[sp('क्या सच में ये', 'बढ़ती हैं')]),
  X(BIRBAL, 640, 1250, 1.3, face=.5, eyes='half', mouth='smirk'), bubbles=[B('सच में बढ़ती हैं?', 1180, 160, (0, 1), 'क्या सच में ये', 'बढ़ती हैं')])
S(T('बीरबल बस मुस्कुरा दिए') - .2, court, X(BIRBAL, 960, 1300, 1.6, face=.1, eyes='half', mouth=None, arms=('chin', 'down'), talk=[sp('जहाँपनाह, कल सुबह देखिएगा')]),
  bubbles=[B('कल सुबह देखिएगा!', 960, 170, (0, 1), 'जहाँपनाह, कल सुबह देखिएगा')], push=(1.0, 1.05))

# =================================================================== 4. the night of fear
t4 = CH('रात का डर') + 1.4
S(t4, night_sky, push=(1.0, 1.08))
S(T('गोपाल ने अपनी छड़ी तकिए') - .2, kothri, X(GOPAL, 760, GROUND, .82, face=0, eyes='closed', mouth='smile'),
  after=many(lambda c, t: under_razai(c, [760], GROUND, .82, col='#5A8EC8'), lambda c, t: chhadi(c, 1060, GROUND, GROUND - STICK * .82, .82), zz(860, 520)))
S(T('शंभू ने तो छड़ी से ही') - .2, kothri, X(SHAMBHU, 960, GROUND, .9, face=.2, eyes='closed', mouth='open', arms=('down', 'hat'), shiver=True),
  after=many(lambda c, t: (c.save(), c.rotate(-25 + 6 * math.sin(t * 14), 1040, 560), chhadi(c, 1040, 760, 260, .9), c.restore()),
             pop(T('पीठ खुजाई') - .1, 'खुज खुज!', 560, 330, 80, '#F2C84A', 1.6)))
S(T('मोती ने छड़ी को देख कर') - .2, kothri, X(MOTI, 900, GROUND, .9, face=.3, mouth=None, eyes='half', stick=STICK, arms=('down', 'down'), talk=[sp('मुझे क्या डर', 'किया ही नहीं')]),
  bubbles=[B('मुझे क्या डर!', 900, 230, (0, 1), 'मुझे क्या डर', 'किया ही नहीं')])
S(T('पर लखन की आँखों में नींद') - .2, kothri, X(LAKHAN, 960, 1300, 1.6, face=.2, eyes='wide', mouth='flat', brow_tilt=1), push=(1.0, 1.06))
tw = T('वो बार बार अपनी छड़ी')
S(tw - .2, kothri, X(LAKHAN, 700, GROUND, .9, look=(.6, 2.5), eyes='wide', mouth='o', arms=('down', 'down')),
  after=many(lambda c, t: chhadi(c, 1100, GROUND, GROUND - STICK * .9 * (1 + .1 * math.sin(t * 4)), .9, glow=True, t=t),
             pop(T('छड़ी हिल रही है') - .1, 'बढ़ रही है?!', 1100, 250, 80, '#7A3E8E', 2.0)))
S(T('उसने सोचा, अगर सुबह तक') - .2, kothri, X(LAKHAN, 520, 1300, 1.5, face=.3, eyes='wide', mouth='o', brow=1, shiver=True),
  after=thought(1360, 430, 300, caught_dream))
S(T('फिर उसे एक तरकीब सूझी') - .2, kothri, X(LAKHAN, 960, 1300, 1.6, face=.1, eyes='half', mouth='smirk'), after=bulb(620, 280))
tc = T('वो चुपके से उठा')
S(tc - .2, kothri, X(LAKHAN, 0, GROUND, .82, face=.5, eyes='half', mouth='flat', arms=('present', 'present'), move=(tc, tc + 2.2, 300, 1000)),
  after=pop(tc + .3, 'श्श्श...', 650, 420, 70, '#F4E6C8', 1.8))
S(T('और उसने अपनी छड़ी के दो') - .2, kothri, after=snap(T('दो अंगुल काट दिए') + .2, 900, 900, 1.6), push=(1.0, 1.05), focus=(960, 800))
S(T('लखन ख़ुश हो कर बोला') - .2, lambda c, t: (sevak_kothri(c, t), floor_stick(c, t)), X(LAKHAN, 900, 1300, 1.5, face=.3, mouth=None, eyes='half', arms=('chin', 'down'), talk=[sp('अब छड़ी बढ़ भी', 'पकड़ पाएगा')]),
  bubbles=[B('कोई नहीं पकड़ पाएगा!', 900, 160, (0, 1), 'कोई नहीं पकड़ पाएगा')])
S(T('और वो चैन से सो गया') - .2, kothri, X(LAKHAN, 900, GROUND, .82, eyes='closed', mouth='smile'),
  after=many(lambda c, t: under_razai(c, [900], GROUND, .82, col='#C8402A'), lambda c, t: chhadi(c, 1200, GROUND, GROUND - (STICK - 120) * .82, .82), zz(1000, 520)))
S(T('उधर खिड़की के बाहर चाँद') - .2, kothri, push=(1.0, 2.2), focus=(1440, 340))

# =================================================================== 5. the morning measure
t5 = CH('सुबह की नाप') + 1.4
S(t5, aangan, X(AKBAR, 1720, GROUND, .82, face=-.4), *lineup(sticks='cut', s=.72, xs=(480, 720, 960, 1200, 1440)),
  X(BIRBAL, 200, GROUND, .8, face=.5, arms=('chin', 'down')))
S(T('पाँचों सेवक अपनी अपनी छड़ी ले कर') - .2, aangan, *lineup(sticks='cut'), push=(1.0, 1.06), focus=(960, 640))
CHK = ['गोपाल की छड़ी', 'शंभू की छड़ी', 'मोती की छड़ी', 'छगन की छड़ी', 'और लखन की छड़ी']
tme = T('बीरबल ने एक एक करके')
def birbal_x(t):
    x = 150; walking = False
    for i, ph in enumerate(CHK):
        a = T(ph) - .8
        if t >= a: x = lerp(x if i else 150, LINE_X[i] - 150, ease(K(t, a, .8))); walking = t < a + .8
    return x, walking
def ticks(c, t):
    for i, ph in enumerate(CHK):
        a = T(ph) + .4
        if t > a:
            if i < 4: dtext(c, 'पूरी', LINE_X[i], 470, 60, SERIF, '#2E9A4A', 'center', 255, wght=700)
            else:
                dtext(c, 'छोटी!', LINE_X[i], 470, 76, SERIF, '#D94F4A', 'center', 255, wght=700)
                c.drawLine(LINE_X[i] - 140, GROUND - STICK * .78, LINE_X[i] + 140, GROUND - STICK * .78, ink(5, '#D94F4A'))
S(tme - .2, aangan, *lineup(sticks='cut'), X(BIRBAL, 0, GROUND + 50, .84, face=.5, arms=('chin', 'down'), xf=birbal_x), after=ticks, push=(1.0, 1.03))
S(T('बीरबल ने छड़ी ऊपर उठा कर') - .2, aangan, X(BIRBAL, 960, 1300, 1.6, face=.1, mouth=None, eyes='half', arms=('down', 'present'), stick=STICK - 120,
  talk=[sp('जहाँपनाह, चोर मिल गया', n=2)]), bubbles=[('चोर मिल गया!', 760, 160, (.2, 1), T('जहाँपनाह, चोर मिल गया', 2), E('जहाँपनाह, चोर मिल गया', 2) + .6)])
S(T('लखन का चेहरा सफ़ेद') - .2, aangan, X(LAKHAN, 960, 1300, 1.6, face=0, eyes='wide', mouth='o', brow=1, shiver=True),
  after=lambda c, t: c.drawCircle(960, HEAD(1300, 1.6), 165, fp('#FFFFFF', 80)), push=(1.0, 1.04))
S(T('बादशाह हैरान हो कर बोले') - .2, aangan, X(AKBAR, 960, 1300, 1.6, face=.1, eyes='wide', mouth=None, brow=1, arms=('gesture', 'down'),
  talk=[sp('पर बीरबल, छड़ी तो', 'छोटी हो गई')]), bubbles=[B('ये तो छोटी हो गई!', 960, 170, (0, 1), 'ये तो छोटी हो गई')])
S(T('बीरबल हँस कर बोले') - .2, aangan, X(BIRBAL, 960, 1300, 1.6, face=.1, mouth=None, arms=('present', 'present'), talk=[sp('जहाँपनाह, छड़ियाँ जादुई', 'आम लकड़ी थीं')]),
  bubbles=[B('छड़ियाँ जादुई थीं ही नहीं!', 960, 170, (0, 1), 'जहाँपनाह, छड़ियाँ जादुई', 'थीं ही नहीं')])
S(T('जिसके मन में चोर था') - .2, aangan, X(BIRBAL, 560, 1300, 1.5, face=.3, mouth=None, arms=('chin', 'down'), talk=[sp('जिसके मन में चोर था', 'ख़ुद काट दी')]),
  after=thought(1360, 430, 300, night_cut))
S(T('लखन रोने लगा') - .2, aangan, X(LAKHAN, 960, 1300, 1.6, face=0, eyes='half', mouth=None, brow_tilt=1, arms=('present', 'present'),
  talk=[sp('माफ़ कर दीजिए हुज़ूर', 'छुपा दिया है')]), after=tear(960, 1300, 1.6),
  bubbles=[B('माफ़ कर दीजिए हुज़ूर!', 960, 170, (0, 1), 'माफ़ कर दीजिए हुज़ूर', 'मन ललचा गया')])
S(T('मैंने उसे बगीचे के गमले') - .2, aangan, X(LAKHAN, 1300, GROUND, .86, face=.5, eyes='half', mouth=None, arms=('present', 'down'), talk=[sp('मैंने उसे बगीचे', 'छुपा दिया है')]),
  X(AKBAR, 600, GROUND, .86, face=.4, eyes='wide', mouth='o'), push=(1.0, 1.05), focus=(1300, 640))
tsd = T('सिपाही दौड़े')
S(tsd - .2, lambda c, t: (mahal_aangan(c, t), gamla(c, 1500, 1000, .9, t, dug=K(t, tsd + 2.0, 1.4))),
  X(SOLDIER, 0, GROUND, .84, face=.5, move=(tsd, tsd + 1.8, -200, 1150), arms=('down', 'present')),
  after=pop(tsd + 3.0, 'मिल गई!', 1500, 260, 100, '#2E9A4A', 2.2))
S(T('बादशाह ने अँगूठी पहनी') - .2, aangan, X(AKBAR, 960, 1300, 1.6, face=.1, eyes='closed', mouth='open', arms=('down', 'present')),
  after=many(lambda c, t: angoothi(c, hand_xy(960, 1300, 1.6, 'present', 1)[0], hand_xy(960, 1300, 1.6, 'present', 1)[1] + 30, .35, t),
             lambda c, t: sparkles_around(c, t, 960, 500, 380, 260, 10, '#FFF6C8', 16, 7)))
S(T('फिर बीरबल बोले, जहाँपनाह, लखन') - .2, aangan, X(BIRBAL, 760, GROUND, .9, face=.4, mouth=None, arms=('down', 'gesture'), talk=[sp('जहाँपनाह, लखन ने सच', 'मौक़ा दीजिए')]),
  X(AKBAR, 1250, GROUND, .9, face=-.4, arms=('chin', 'down')), X(LAKHAN, 300, GROUND, .78, face=.4, eyes='half', mouth='flat', arms=('present', 'present')),
  bubbles=[B('इसे एक मौक़ा दीजिए.', 760, 230, (0, 1), 'इसे एक मौक़ा दीजिए')])
S(T('बादशाह ने कहा, ठीक है. लखन') - .2, aangan, X(AKBAR, 1250, GROUND, .9, face=-.4, mouth=None, arms=('down', 'gesture'), talk=[sp('ठीक है. लखन', 'देखभाल करोगे')]),
  X(LAKHAN, 760, GROUND, .86, face=.4, eyes='wide', mouth='smile', arms=('present', 'present')),
  bubbles=[B('बगीचे की देखभाल करोगे!', 1150, 230, (.2, 1), 'आज से तुम महल', 'देखभाल करोगे')])
S(T('और याद रखना, ईमानदारी') - .2, aangan, X(AKBAR, 960, 1300, 1.6, face=.1, mouth=None, arms=('gesture', 'down'), talk=[sp('और याद रखना', 'कोई ख़ज़ाना नहीं')]),
  after=lambda c, t: sparkles_around(c, t, 960, 450, 400, 260, 8, '#FFF6C8', 14, 3))
S(T('लखन ने कान पकड़ कर') - .2, aangan, X(LAKHAN, 960, 1300, 1.6, face=0, eyes='closed', mouth=None, arms=('hat', 'hat'), talk=[sp('अब कभी चोरी नहीं करूँगा')], bounce=(0, 999)),
  bubbles=[B('अब कभी चोरी नहीं!', 960, 150, (0, 1), 'अब कभी चोरी नहीं करूँगा')])
tr = T('और बादशाह ने बीरबल को मोतियों')
S(tr - .2, court, X(AKBAR, 1510, 760, .62, face=-.4, mouth='smile', arms=('down', 'gesture')), X(SERVANT, 1230, GROUND, .8, face=-.4, arms=('present', 'present')),
  X(BIRBAL, 800, GROUND, .86, face=.4, mouth='smile', arms=('present', 'present')), after=lambda c, t: gold_haar(c, 1080, GROUND - 330 * .8 + 30, .7, t))

# =================================================================== 6. lessons
def garden(c, t):
    mahal_aangan(c, t); gamla(c, 1250, 1000, .8, t); gamla(c, 1600, 1000, .7, t)
S(T('तो बच्चो, इस कहानी की पहली') - .2, kothri, X(LAKHAN, 960, 1300, 1.6, face=0, eyes='wide', mouth='o', shiver=True, stick=STICK - 120, arms=('down', 'down')))
S(T('दूसरी सीख') - .2, court, X(BIRBAL, 960, 1300, 1.6, face=.1, eyes='half', mouth='smirk', arms=('chin', 'down')), after=bulb(1350, 300))
S(T('और तीसरी सीख') - .2, garden, X(LAKHAN, 800, GROUND, .9, face=.4, mouth='smile', arms=('down', 'present')),
  after=lambda c, t: lota(c, 800 + 208 * .9 + 30, GROUND - 338 * .9, .8, t, pour=True))
S(T('अब तुम बताओ') - .2, aangan, X(BIRBAL, 860, GROUND, .95, face=.3, mouth=None, arms=('down', 'present'), stick=STICK, stick_glow=True, talk=[sp('अब तुम बताओ', 'ज़रूर बताना')]),
  after=lambda c, t: sparkles_around(c, t, 1100, 500, 260, 260, 10, '#FFF6C8', 16, 5))
S(T('ऐसी ही और कहानियों') - .2, aangan, X(AKBAR, 470, 1250, 1.3, face=.45, mouth='smile', arms=('down', 'present')),
  X(BIRBAL, 1450, 1250, 1.3, face=-.45, mouth='smile', arms=('gesture', 'down')), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('तो सुनो, ये है अकबर') + .6, CH('गायब अँगूठी') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#EDE0FF', 170 * a, blur=80))
        dtext(c, 'अकबर-बीरबल', 960, 360, 56, SERIF, '#7A3E8E', 'center', 255 * a, wght=700)
        dtext(c, 'जादुई', 960, 545, 150, SERIF, '#2A1D12', 'center', 255 * a, wght=700)
        dtext(c, 'छड़ी', 960, 735, 190, SERIF, '#B3262A', 'center', 255 * a, wght=700)
    statement(c, t, T('अकबर बीरबल के ये किस्से') + .3, T('बादशाह के पास एक बहुत प्यारी') - .3, 'लोककथा, इतिहास नहीं', y=200, size=70)
    statement(c, t, T('तो बच्चो, इस कहानी की पहली') + .2, T('दूसरी सीख') - .3, 'झूठ और चोरी ज़्यादा देर नहीं छुपते', y=200, size=56)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'घबराओ मत, दिमाग़ लगाओ', y=200, size=62)
    statement(c, t, T('और तीसरी सीख') + .2, T('अब तुम बताओ') - .3, 'ग़लती हो, तो सच बोलो', y=200, size=62)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'जादुई छड़ी मिले तो?', sub='तुम क्या करोगे?', y=200, size=64)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('तो सुनो, ये है अकबर'))],
                  pulse=[(T('पर लखन की आँखों में नींद'), T('लखन ख़ुश हो कर बोला'))],
                  hits=[T('बाक़ी सबसे छोटी') + .1, T('और लखन की छड़ी') + .4, T('सिपाही दौड़े') + 3.0],
                  drops=[(T('ये जादुई छड़ियाँ हैं') - .2, T('ये जादुई छड़ियाँ हैं') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
