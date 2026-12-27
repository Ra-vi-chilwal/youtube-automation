"""गौरी और जादुई जूती — a desi retelling of the fairy tale Cinderella (परी कथा day), told by दादी to three kids (frame story).
100% cartoon (tools/cartoon.py)."""
import sys, os, math, random
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _grad, _head_xy
from doc import text as dtext, SERIF

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'राख वाली गौरी': 'सोनपुर की गौरी', 'राजमहल का न्योता': 'ढम ढम ढम!', 'परी माँ का जादू': 'कद्दू बना रथ!',
    'महल में उत्सव': 'ये कौन राजकुमारी है?', 'बारह बज गए': 'टन! टन!', 'जूती किसकी?': 'किसके पैर में आएगी?'})

def sp(a, b=None, n=1): return (T(a), E(b or a, n))
G = 1010                     # ground
GS_ = .7                     # Gauri / sisters scale
CU = (960, 1330, 1.4)        # close-up position

# ---------------------------------------------------------------- scene builder (as in 2026-12-23_taron-ki-seedhi)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, path=None, shiver=False, laugh=False, tear=False, ash=None, shake=False,
                 jump=None, sweat=False, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.path = spec, x, y, s, talk, move, path
        self.shiver, self.laugh, self.tear, self.shake, self.jump, self.sweat, self.kw = shiver, laugh, tear, shake, jump, sweat, kw
        self.ash = (spec is GAURI) if ash is None else ash
    def pos(self, t):
        x, y = self.x, self.y; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.path:
            t0, t1, p0, p1 = self.path[:4]; k = K(t, t0, t1 - t0); x, y = lerp(p0[0], p1[0], ease(k)), lerp(p0[1], p1[1], ease(k)); walking = 0 < k < 1
        return x, y, walking
    def draw(self, c, t):
        x, y, walking = self.pos(t); kw = dict(self.kw); s = self.s
        if self.path and len(self.path) > 4:     # (t0, t1, p0, p1, s0, s1) perspective scale
            k = K(t, self.path[0], self.path[1] - self.path[0]); s = lerp(self.path[4], self.path[5], ease(k))
        if self.shiver or self.shake: x += (3.5 if self.shiver else 9) * math.sin(t * 47)
        if self.laugh:
            kw.setdefault('eyes', 'closed'); kw.setdefault('mouth', 'open'); y -= 8 * s * abs(math.sin(t * 9))
        if self.jump: y -= self.jump * s * abs(math.sin(t * 7))
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, y, s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **kw)
        f = kw.get('face', 0)
        if self.ash: raakh(c, x, y, s, f)
        if self.spec is TINKI: joora(c, x, y, s, f, t=t)
        if self.tear: tears(c, x, y, s, t, f)
        if self.sweat: drips(c, x, y - 300 * s, s, t, 3)

class P:
    """परी माँ"""
    def __init__(self, x, y, s, talk=(), appear=None, path=None, **kw):
        self.x, self.y, self.s, self.talk, self.appear, self.path = x, y, s, talk, appear, path; self.kw = dict(PM); self.kw.update(kw)
    def draw(self, c, t):
        if self.appear is not None and t < self.appear: return
        x, y = self.x, self.y
        if self.path:
            t0, t1, p0, p1 = self.path; k = K(t, t0, t1 - t0); x, y = lerp(p0[0], p1[0], ease(k)), lerp(p0[1], p1[1], ease(k))
        a = 1.0 if self.appear is None else min(1.0, (t - self.appear) / .6)
        pari(c, x, y, self.s, t, talk=any(a_ <= t <= b for a_, b in self.talk), a=a, **self.kw)

class Fn:
    def __init__(self, f): self.f = f
    def draw(self, c, t): self.f(c, t)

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
def pop(t0, txt, x, y, size=90, col='#D94F4A', dur=1.0):
    def f(c, t):
        if t0 <= t <= t0 + dur: dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
    return f
def many(*fs):
    def f(c, t):
        for g in fs: g(c, t)
    return f
def burst(t0, x, y, dur=1.6, r=600, col='#BFE8FF'): return lambda c, t: magic_burst(c, t, t0, x, y, dur, r, col=col)
def thought(x, y, r, inner, tail=(-1, 1)):
    def f(c, t):
        circ(c, x, y, r, '#FFFDF6', 6); circ(c, x + tail[0] * (r + 40), y + tail[1] * (r + 30), 26, '#FFFDF6', 4); circ(c, x + tail[0] * (r + 80), y + tail[1] * (r + 70), 15, '#FFFDF6', 3)
        c.save(); c.clipPath(skia.Path().addCircle(x, y, r - 6), doAntiAlias=True); c.translate(x, y); c.scale(r * 2.2 / 1920, r * 2.2 / 1920); c.translate(-960, -540); inner(c, t); c.restore()
    return f
def hearts(x, y): return lambda c, t: heart_icon(c, x, y, 2.2 + .2 * math.sin(t * 6))
def cu(spec, **kw): return X(spec, CU[0], CU[1], CU[2], **kw)

# ---------------------------------------------------------------- sets
def ghar(c, t): sonpur_ghar(c, t, 'day')
def ghar_night(c, t): sonpur_ghar(c, t, 'night')
def ghar_glow(t0, dur=2.0): return lambda c, t: sonpur_ghar(c, t, 'night', glow=ease(K(t, t0, dur)))
GLOW = lambda c, t: sonpur_ghar(c, t, 'night', glow=1.0)
def rich(c, t): house_inside(c, t, rich=True)
def rasoi(c, t):
    house_inside(c, t, rich=False); chulha(c, 1450, 1000, 1.2, t)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#3A2A1A', 40))
def rasoi_dawn(c, t):
    rasoi(c, t); c.drawRect(skia.Rect(760, 260, 1060, 480), fp('#FFB86A', 120))
def mahal(c, t): rang_mahal(c, t)
def bahar(h=10.0, h1=None, t0=0.0, dur=1.0):
    return lambda c, t: mahal_bahar(c, t, h if h1 is None else lerp(h, h1, ease(K(t, t0, dur))))
def shahar(c, t): market(c, t)
def chhat_(c, t): mirchi_chhat(c, t)
def bag(c, t):
    bagicha(c, t, house=False)
def door_room(c, t):
    rich(c, t)
    rect(c, 1180, 470, 1440, 1000, '#7A4A2A', 6); rect(c, 1200, 490, 1420, 1000, '#2A1A10', 0.1)
def rice_pile(c, t, k=0.0, x=900):
    """rice heap with pebbles; k = 0..1 how many pebbles have been picked out to the small pile on the right"""
    sack(c, x - 330, 1010, 1.1, 'चावल')
    p = skia.Path(); p.moveTo(x - 330, 1010); p.quadTo(x, 640, x + 330, 1010); p.close(); shape(c, p, '#FFF8E8', 5)
    r = random.Random(3)
    for j in range(70): c.drawCircle(x + r.uniform(-240, 240), r.uniform(800, 1000), 4, fp('#E8DCC4'))
    for j in range(16):
        if j / 16 >= k: kankad(c, x + r.uniform(-200, 200), r.uniform(840, 990), .9, j)
        else: kankad(c, x + 520 + (j % 5) * 26, 1000 - (j // 5) * 20, .9, j)
def mice(x=1350, y=G, s=.75, talk1=(), talk2=(), run=False, eyes='dot', move=None):
    def f(c, t):
        dx = 0
        if move: dx = lerp(move[2], 0, ease(K(t, move[0], move[1] - move[0])))
        chooha(c, x + dx, y, s, t, face=-1, cap='#D94F4A', talk=any(a <= t <= b for a, b in talk1), run=run and dx != 0, eyes=eyes)
        chooha(c, x + 130 * s + dx, y, s, t, face=-1, col='#C8A890', talk=any(a <= t <= b for a, b in talk2), run=run and dx != 0, eyes=eyes)
    return f
def bird(x, y, s=1.0, fly=False, talk=(), cap=False, face=-1):
    return lambda c, t: chidiya(c, x, y, s, t, fly=fly, face=face, cap=cap, talk=any(a <= t <= b for a, b in talk))
def bagghi(t0, t1, x0=600, x1=2600):
    """the stepmother's carriage (brown horse + box carriage) leaving to the palace"""
    def f(c, t):
        x = lerp(x0, x1, ease(K(t, t0, t1 - t0)))
        ghoda(c, x + 360, G, .62, t, run=True, white=False)
        rect(c, x - 240, 640, x + 140, 900, '#8A3A6A', 5, r=20); rect(c, x - 180, 680, x + 80, 800, '#F2E2C4', 4, r=10)
        for k, sp_ in enumerate((PINKI, SAUTELI_MAA, TINKI)):
            hx_ = x - 140 + k * 90
            c.save(); c.clipRect(skia.Rect(x - 180, 600, x + 80, 800)); actor(c, hx_, 1010, .45, sp_, t, face=.4, mouth='smile'); c.restore()
        for wx in (x - 170, x + 70):
            circ(c, wx, 930, 70, '#C9A227', 5)
            for k in range(6): a_ = t * 6 + k * 1.047; c.drawLine(wx, 930, wx + 62 * math.cos(a_), 930 + 62 * math.sin(a_), ink(4))
    return f
def feet_jooti(c, t, fit=0.0):
    """insert shot: a foot slipping into the glowing slipper on a cushion"""
    _grad(c, '#3A2A5A', '#6A4A8A', 0, 1080)
    oval(c, 560, 760, 1360, 980, '#C8283A', 5); c.drawLine(600, 870, 1320, 870, ink(4, '#F2C84A'))
    jooti(c, 960, 840, 3.0, t)
    fx = lerp(-300, 900, ease(fit)); fy = 700
    p = skia.Path(); p.moveTo(fx - 600, fy - 140); p.lineTo(fx - 90, fy - 40); p.quadTo(fx + 40, fy - 30, fx + 60, fy + 40)
    p.quadTo(fx + 20, fy + 90, fx - 120, fy + 80); p.lineTo(fx - 600, fy + 40); p.close(); shape(c, p, SKIN, 5)
    for k in range(5): circ(c, fx + 40 - k * 20, fy - 34 + k * 6, 16 - k * 1.5, SKIN, 3)
    for k in range(7): circ(c, fx - 330 + k * 18, fy - 92 + k * 15, 9, '#E8E8F0', 2)
    rect(c, fx - 620, fy - 160, fx - 360, fy + 60, '#CFC4B0', 5)

# =================================================================== cold open: the clock strikes 12 + दादी's frame
S(0, bahar(11.9, 12.0, .5, 1.6), push=(1.25, 1.1), focus=(960, 260),
  after=many(pop(.3, 'टन!', 640, 200, 110, '#FFE45A', .8), pop(1.2, 'टन!', 1280, 260, 110, '#FFE45A', .8), pop(2.1, 'टन!', 700, 420, 110, '#FFE45A', .8)))
tr = T('एक लड़की, चमकते लहँगे')
S(tr - .2, bahar(12), X(GAURI_RANI, 960, seedhi_y(0), seedhi_s(0), face=.2, eyes='wide', mouth='o',
  path=(tr + .3, tr + 3.2, (960, seedhi_y(0)), (1120, seedhi_y(8)), seedhi_s(0) * .9, seedhi_s(8) * .9)), push=(1.0, 1.05))
tj = T('भागते भागते, उसकी एक')
def shoe_falls(c, t):
    k = K(t, tj + 1.0, .9)
    if k <= 0: return
    jooti(c, lerp(980, 1100, k), lerp(seedhi_y(3) - 160, seedhi_y(5), k * k), 1.1, t, rot=(1 - k) * 2)
S(tj - .2, bahar(12), X(GAURI_RANI, 0, 0, .6, face=.3, eyes='wide', mouth='o', path=(tj, tj + 2.6, (960, seedhi_y(3)), (1500, seedhi_y(8)), .62, .72)),
  Fn(shoe_falls), push=(1.0, 1.25), focus=(1060, 820))
S(T('और पीछे से राजकुमार') - .2, bahar(12), Fn(lambda c, t: jooti(c, 1100, seedhi_y(5), 1.1, t)),
  X(RAJKUMAR, 960, seedhi_y(0), seedhi_s(0), face=.3, arms=('down', 'present'), talk=[sp('रुको! तुम कौन हो')], mouth=None),
  bubbles=[B('रुको! तुम कौन हो?', 620, 200, (.4, 1), 'रुको! तुम कौन हो')], push=(1.4, 1.5), focus=(960, 480))
S(T('दादी की रज़ाई में घुसे') - .2, lambda c, t: dadi_frame(c, t, kids_talk=sp('एक साथ बोले, दादी', 'लड़की कौन थी')[0] <= t <= E('लड़की कौन थी')), push=(1.0, 1.06),
  bubbles=[B('वो लड़की कौन थी?', 700, 250, (0, 1), 'एक साथ बोले, दादी', 'लड़की कौन थी')])
S(T('दादी हँसीं, और बोलीं') - .2, lambda c, t: dadi_frame(c, t, talk=T('आओ बच्चो, आज सुनो') <= t <= E('जादुई जूती की कहानी'), point=True), push=(1.0, 1.1), focus=(1100, 500))

# =================================================================== 1. Gauri of the ashes
t1 = CH('राख वाली गौरी') + 1.4
S(t1, lambda c, t: dadi_frame(c, t, talk=True), push=(1.06, 1.0))
S(T('बहुत पुरानी बात है') - .2, ghar, push=(1.0, 1.1), focus=(1100, 500))
tw = T('गौरी नाम की एक प्यारी')
S(T('सोनपुर नाम के एक शहर') - .2, ghar, X(GAURI, 760, G, GS_, face=-.4, mouth='smile', move=(tw - .5, tw + 2.4, 1500, 760)),
  after=lambda c, t: jhadu(c, *hand_xy(lerp(1500, 760, ease(K(t, tw - .5, 2.9))), G, GS_, 'down', -1), .7, -.3), push=(1.0, 1.08), focus=(700, 700))
tsm = T('उसके साथ रहती थीं, उसकी')
S(tsm - .2, rich, X(SAUTELI_MAA, 960, G, .92, face=0, mouth='smirk', eyes='half', arms=('hip', 'hip'), move=(tsm, tsm + 1.8, 1400, 960)),
  X(PINKI, 620, G, GS_, face=.4, mouth='smirk', arms=('hip', 'down')), X(TINKI, 1330, G, GS_, face=-.4, mouth='smirk', arms=('down', 'hip')),
  after=many(pop(T('पिंकी और टिंकी. सौतेली') if False else T('दो सौतेली बहनें, पिंकी'), 'पिंकी', 620, 380, 70, '#F2509A', 2.4),
             pop(T('दो सौतेली बहनें, पिंकी') + .8, 'टिंकी', 1330, 200, 70, '#F29A1A', 2.0), lambda c, t: gold_haar(c, 1600, 760, 1.0, t)))
S(T('सौतेली माँ को बस अपनी') - .2, rich, X(SAUTELI_MAA, 960, 1330, 1.35, face=0, mouth='smile', eyes='closed', arms=('hold', 'hold')),
  after=many(hearts(600, 400), hearts(1320, 420)), push=(1.0, 1.05))
tu = T('गौरी सुबह सबसे पहले उठती')
S(tu - .2, rasoi_dawn, X(GAURI, 760, G, GS_, face=.3, eyes='closed', mouth='o', arms=('hat', 'hat')), after=lambda c, t: zzz(c, 900, 520, t) if 'zzz' in globals() else None,
  push=(1.0, 1.08), focus=(900, 700))
tjh = T('झाड़ू लगाती, पानी भरती')
def sweeping(c, t):
    x = 960 + 260 * math.sin((t - tjh) * 1.6)
    actor(c, x, G, GS_, GAURI, t, face=.4 * math.cos((t - tjh) * 1.6), arms=('down', 'down'), walk=True, phase=1)
    raakh(c, x, G, GS_, 0)
    hx_, hy_ = hand_xy(x, G, GS_, 'down', 1); jhadu(c, hx_ + 40, G, .9, .6 * math.sin(t * 8))
    for k in range(4): c.drawCircle(hx_ + 60 + k * 30, G - 20 - ((t * 60 + k * 20) % 60), 14, fp('#C8B48A', 140))
S(tjh - .2, ghar, Fn(sweeping), push=(1.0, 1.06), focus=(960, 760))
tpani = T('पानी भरती, और चूल्हे') if False else T('और चूल्हे पर रोटियाँ')
S(T('पानी भरती') - .1, ghar, X(GAURI, 1000, G, GS_, face=-.4, mouth='smile', arms=('hold', 'down'), move=(T('पानी भरती'), T('पानी भरती') + 2.0, 600, 1000)),
  after=lambda c, t: ghada(c, lerp(600, 1000, ease(K(t, T('पानी भरती'), 2.0))), _head_xy(0, G, GS_)[1] - 70 * GS_ - 60, .45, t, level=.8, xray=False), push=(1.0, 1.12), focus=(900, 720))
S(tpani - .2, rasoi, X(GAURI, 1150, G, GS_, face=.4, mouth='smile', arms=('present', 'present')),
  after=lambda c, t: [roti(c, 1560 + 40 * k, 760 - 30 * k, .8) for k in range(3)] if 'roti' in globals() else None, push=(1.0, 1.15), focus=(1300, 760))
tash = T('चूल्हे की राख से, उसका')
def ash_face(c, t):
    actor(c, 960, 1330, 1.4, GAURI, t, face=0, eyes='closed', mouth='o', arms=('chin', 'chin'))
    raakh(c, 960, 1330, 1.4, 0, a=150 + 90 * min(1, K(t, tash, 1.5)))
    k = K(t, tash + .4, 1.4)
    if 0 < k < 1:
        for j in range(8): c.drawCircle(760 + j * 60, 640 - 200 * k - (j % 3) * 30, 50 * (1 - k * .5), fp('#7A7A80', 160 * (1 - k), blur=10))
S(tash - .2, rasoi, Fn(ash_face), after=pop(tash + .8, 'खों खों!', 1400, 300, 80, '#5A5A60', 1.4), push=(1.0, 1.05))
S(T('पिंकी और टिंकी हँसतीं') - .2, ghar, X(GAURI, 620, G, GS_, face=.4, mouth='flat', eyes='half'),
  X(PINKI, 1080, G, GS_, face=-.4, laugh=True, arms=('hip', 'gesture'), talk=[sp('देखो देखो, राख वाली')]), X(TINKI, 1380, G, GS_, face=-.4, laugh=True, arms=('gesture', 'hip')),
  bubbles=[B('राख वाली गौरी!', 1200, 220, (0, 1), 'देखो देखो, राख वाली')])
S(T('पर गौरी कभी बुरा नहीं') - .2, ghar, cu(GAURI, face=.1, mouth='smile', eyes='closed', arms=('down', 'down')), push=(1.0, 1.05))
tdost = T('उसके दो छोटे दोस्त थे')
S(tdost - .2, rasoi, Fn(mice(1050, G, .8, move=(tdost, tdost + 1.4, 500), run=True)), Fn(bird(820, 480, 1.1)),
  after=many(pop(T('चिंटू और मिंटू, दो नन्हे'), 'चिंटू!', 1050, 640, 80, '#D94F4A', 1.2), pop(T('चिंटू और मिंटू, दो नन्हे') + .6, 'मिंटू!', 1200, 600, 80, '#8A6A4A', 1.2),
             pop(T('और एक चिड़िया'), 'चूँ चूँ!', 820, 330, 80, '#3A7EC8', 1.6)), push=(1.0, 1.1), focus=(1000, 760))
S(T('गौरी अपनी रोटी में से') - .2, rasoi, X(GAURI, 700, G, GS_, face=.4, mouth='smile', arms=('down', 'present')), Fn(mice(1000, G, .8)), Fn(bird(1300, 1000, 1.0)),
  after=many(lambda c, t: [circ(c, 930 + k * 40, 1000, 8, '#E8C27A', 2) for k in range(5)], hearts(1000, 520)))
S(T('चिंटू कहता, गौरी दीदी') - .2, rasoi, Fn(mice(820, 1180, 1.8, talk1=[sp('गौरी दीदी, तुम सबसे', 'सबसे अच्छी हो')])),
  bubbles=[B('गौरी दीदी, तुम सबसे अच्छी हो!', 1250, 260, (-.4, 1), 'गौरी दीदी, तुम सबसे', 'सबसे अच्छी हो')], push=(1.0, 1.05))
S(T('और चूँ चूँ, उसके कंधे') - .2, ghar, cu(GAURI, face=.2, mouth='smile', eyes='closed'),
  Fn(lambda c, t: chidiya(c, 1120, 900, 1.4, t, face=-1, talk=True)), after=lambda c, t: singing_notes(c, t, 1180, 640, n=4, col='#3A7EC8'))
S(T('ये कहानी, दुनिया भर में') - .2, lambda c, t: dadi_frame(c, t, talk=True, point=True), push=(1.0, 1.04))

# =================================================================== 2. the invitation
t2 = CH('राजमहल का न्योता') + 1.4
S(t2, shahar, X(SOLDIER, 960, G, .88, face=-.3, move=(t2, t2 + 3.0, 1700, 960)),
  after=many(lambda c, t: dhol(c, lerp(1700, 960, ease(K(t, t2, 3.0))) + 40, G - 190, .55, t), pop(T('ढम ढम ढम'), 'ढम ढम ढम!', 960, 220, 100, '#D94F4A', 1.6)))
S(T('राजा का सिपाही ज़ोर से') - .2, shahar, X(SOLDIER, 760, 1330, 1.35, face=.2, mouth=None, arms=('present', 'hat'), talk=[sp('सुनो, सुनो! पूनम')]),
  after=lambda c, t: nyota(c, 1350, 620, 1.3, t, open_k=ease(K(t, T('राजा का सिपाही ज़ोर से'), .8))),
  bubbles=[B('सुनो, सुनो!', 760, 140, (0, 1), 'सुनो, सुनो! पूनम')], push=(1.0, 1.05))
S(T('राजकुमार आदित्य के जन्मदिन') - .2, mahal, X(RAJKUMAR, 960, G, .9, face=0, mouth='smile', arms=('down', 'gesture')),
  after=pop(T('राजकुमार आदित्य के जन्मदिन') + .3, 'राजकुमार आदित्य', 960, 200, 80, '#FFE45A', 2.4), push=(1.0, 1.12), focus=(960, 600))
S(T('शहर की हर लड़की को') - .2, shahar, X(SOLDIER, 1500, G, .88, face=-.4, arms=('down', 'present'), mouth='open'),
  X(GIRL, 500, G, GS_, face=.4, eyes='wide', mouth='o', jump=30), X(WOMAN, 760, G, .86, face=.4, mouth='open'), X(dict(GIRL, **{'jama': '#9ADCFF'}), 1060, G, GS_, face=.3, eyes='wide', mouth='open', jump=30),
  after=lambda c, t: nyota(c, 1700, 620, .7, t))
S(T('पिंकी और टिंकी ख़ुशी से') - .2, rich, X(PINKI, 760, G, GS_, face=.3, mouth='open', eyes='closed', jump=80, arms=('hat', 'hat')),
  X(TINKI, 1160, G, GS_, face=-.3, mouth='open', eyes='closed', jump=80, arms=('hat', 'hat')), after=pop(T('पिंकी और टिंकी ख़ुशी से') + .5, 'हुर्रे!', 960, 200, 100, '#F2509A', 1.6))
S(T('पिंकी ने इतना तंग लहँगा') - .2, rich, cu(PINKI, face=0, eyes='wide', mouth='o', arms=('hip', 'hip'), shake=True, sweat=True),
  after=many(lambda c, t: red_face(c, 960, 1330, 1.4, min(1, K(t, T('कि साँस ही रुक गई'), .5))), pop(T('कि साँस ही रुक गई'), 'उफ़्!', 1400, 260, 110, '#D94F4A', 1.4)))
tdr = T('टिंकी ने इतना ऊँचा जूड़ा')
S(tdr - .2, door_room, X(TINKI, 1310, G, .8, face=.3, mouth='o', eyes='wide', move=(tdr, tdr + 2.4, 700, 1240)),
  after=pop(T('कि दरवाज़े में अटक गया'), 'ठक!', 1300, 300, 110, '#7A4A2A', 1.4), push=(1.0, 1.08), focus=(1150, 650))
S(T('सौतेली माँ चिल्लाईं, अरे') - .2, door_room, X(SAUTELI_MAA, 600, G, .92, face=.4, brow=-1, mouth=None, arms=('hip', 'gesture'), talk=[sp('अरे, झुक कर निकलो')]),
  X(TINKI, 1240, G, .8, face=-.2, mouth='o', eyes='wide'), bubbles=[B('झुक कर निकलो!', 600, 230, (0, 1), 'अरे, झुक कर निकलो')])
tjk = T('टिंकी झुकी, तो जूड़ा')
def tinki_bend(c, t):
    door_room(c, t)
    sw = math.sin((t - tjk) * 4) * min(1, K(t, tjk + .4, .5))
    c.save(); c.translate(1240, G); c.rotate(-22 * min(1, K(t, tjk, .5)) + 16 * sw); c.translate(-1240, -G)
    actor(c, 1240, G, .8, TINKI, t, face=-.2, eyes='wide', mouth='o'); joora(c, 1240, G, .8, -.2, t=t * 3); c.restore()
S(tjk - .2, tinki_bend, push=(1.0, 1.1), focus=(1240, 600), after=pop(tjk + 1.0, 'डोल डोल!', 900, 260, 90, '#F29A1A', 1.6))
S(T('गौरी ने धीरे से पूछा') - .2, rich, X(GAURI, 640, G, GS_, face=.4, mouth=None, arms=('present', 'present'), talk=[sp('माँ, क्या मैं भी', 'चल सकती हूँ')]),
  X(SAUTELI_MAA, 1300, G, .92, face=-.4, eyes='half', mouth='smirk', arms=('hip', 'hip')),
  bubbles=[B('क्या मैं भी चल सकती हूँ?', 660, 300, (0, 1), 'माँ, क्या मैं भी', 'चल सकती हूँ')])
tbori = T('सौतेली माँ ने चावल की')
def sack_drop(c, t):
    k = K(t, tbori + .6, .5)
    if k < 1: sack(c, 900, lerp(600, G, k * k), 1.4, 'चावल')
    else: rice_pile(c, t, 0.0, 1000)
S(tbori - .2, ghar, X(SAUTELI_MAA, 1500, G, .92, face=-.4, brow=-1, mouth=None, arms=('down', 'gesture'), talk=[sp('पहले इसमें से सारे', 'कंकड़ बीनो')]),
  X(GAURI, 330, G, GS_, face=.4, eyes='wide', mouth='o'), Fn(sack_drop),
  after=pop(tbori + 1.1, 'धप्प!', 960, 520, 110, '#8A6A3A', 1.2), bubbles=[B('पहले सारे कंकड़ बीनो!', 1450, 230, (0, 1), 'पहले इसमें से सारे', 'कंकड़ बीनो')])
S(T('गौरी बैठ गई, पर बोरी') - .2, ghar, Fn(lambda c, t: rice_pile(c, t, 0.0, 1000)), X(GAURI, 330, G, GS_, face=.4, eyes='half', mouth='flat', arms=('chin', 'chin'), tear=True),
  push=(1.0, 1.08), focus=(800, 800))
tcame = T('तभी चिंटू, मिंटू और')
def friends_come(c, t):
    rice_pile(c, t, 0.0, 1000)
    for k in range(6):
        x = lerp(-200 - k * 120, 600 + k * 120, ease(K(t, tcame + k * .2, 2.0))); y = 300 + 60 * (k % 3) + 20 * math.sin(t * 5 + k)
        chidiya(c, x, y, .9, t, fly=True, face=1)
    mice(1500, G, .8, move=(tcame, tcame + 1.6, 600), run=True)(c, t)
S(tcame - .2, ghar, Fn(friends_come), X(GAURI, 330, G, GS_, face=.4, eyes='wide', mouth='o', arms=('chin', 'chin')))
tchun = T('चुन चुन, चुन चुन')
def pecking(c, t):
    k = ease(K(t, tchun, 4.0)); rice_pile(c, t, k, 900)
    for j in range(5):
        x = 640 + j * 120; y = 900 - 40 * abs(math.sin(t * 10 + j))
        chidiya(c, x, y, .9, t, face=1 if j % 2 else -1)
    for j in range(3):
        ph = (t * 1.4 + j / 3) % 1
        kankad(c, lerp(900, 1440, ph), 880 - 260 * math.sin(math.pi * ph), .9, j)
S(tchun - .3, ghar, Fn(pecking), after=many(pop(tchun, 'चुन चुन!', 700, 420, 90, '#3A7EC8', 1.2), pop(tchun + 1.2, 'चुन चुन!', 1250, 380, 90, '#3A7EC8', 1.2)),
  push=(1.0, 1.08), focus=(1000, 820))
tpal = T('पल भर में, सारे कंकड़')
S(tpal - .2, ghar, Fn(lambda c, t: rice_pile(c, t, 1.0, 900)), X(GAURI, 300, G, GS_, face=.4, eyes='closed', mouth='open', arms=('hat', 'hat'), jump=40),
  Fn(mice(1500, G, .8)), after=many(lambda c, t: sparkles_around(c, t, 900, 860, 300, 120, n=10, col='#FFFFFF', size=20), pop(tpal + .6, 'वाह!', 960, 380, 110, '#2E9A4A', 1.4)))
S(T('पर सौतेली माँ हँसी, अरे') - .2, ghar, cu(SAUTELI_MAA, face=0, laugh=True, arms=('hip', 'gesture'), talk=[sp('तुम्हारे पास तो अच्छे', 'कपड़े ही नहीं हैं')]),
  bubbles=[B('तुम्हारे पास अच्छे कपड़े ही नहीं!', 960, 130, (0, 1), 'तुम्हारे पास तो अच्छे', 'कपड़े ही नहीं हैं')])
tbg = T('और तीनों बग्घी में बैठ')
S(tbg - .2, lambda c, t: sonpur_ghar(c, t, 'night', kaddu_big=True), X(GAURI, 300, G, GS_, face=.4, eyes='half', mouth='flat', tear=True), Fn(bagghi(tbg + .2, tbg + 6.0, 700, 2300)))

# =================================================================== 3. the fairy mother's magic
t3 = CH('परी माँ का जादू') + 1.4
S(t3, ghar_night, X(GAURI, 620, G, GS_, face=-.3, eyes='closed', mouth='flat', arms=('chin', 'chin'), tear=True), push=(1.0, 1.1), focus=(560, 760))
tdrop = T('उसका एक आँसू, ज़मीन पर')
def tear_drop(c, t):
    k = K(t, tdrop + .3, 1.0)
    if k < 1:
        x, y = 960, lerp(560, 1000, k * k)
        p = skia.Path(); p.moveTo(x, y - 40); p.quadTo(x + 26, y, x, y + 16); p.quadTo(x - 26, y, x, y - 40); shape(c, p, '#9ADCFF', 3)
S(tdrop - .2, ghar_glow(T('और चारों तरफ़ नीली'), 1.8), cu(GAURI, face=0, eyes='closed', mouth='flat', tear=True), Fn(tear_drop),
  after=burst(T('और चारों तरफ़ नीली'), 960, 900, 2.0, 900))
tpm = T('रोशनी में से, एक परी')
S(tpm - .2, GLOW, X(GAURI, 520, G, GS_, face=.4, eyes='wide', mouth='o'), P(1150, G, .85, path=(tpm, tpm + 2.0, (1150, 1300), (1150, G)), appear=tpm),
  after=burst(tpm, 1150, 700, 1.8, 600), push=(1.0, 1.06))
S(T('मैं हूँ तुम्हारी परी माँ') - .2, GLOW, P(960, 1300, 1.25, talk=[sp('मैं हूँ तुम्हारी परी माँ')], arms=('down', 'gesture'), mouth=None),
  bubbles=[B('मैं हूँ तुम्हारी परी माँ!', 960, 130, (0, 1), 'मैं हूँ तुम्हारी परी माँ')], push=(1.0, 1.04))
S(T('तुमने इन नन्हे दोस्तों को') - .2, GLOW, X(GAURI, 560, G, GS_, face=.4, mouth='smile'), Fn(mice(820, G, .7)), Fn(bird(980, G, .9)),
  P(1350, G, .85, talk=[sp('तुमने इन नन्हे दोस्तों', 'तुम्हारी बारी है')], arms=('down', 'present'), mouth=None),
  bubbles=[B('आज तुम्हारी बारी है!', 1300, 200, (.2, 1), 'आज तुम्हारी बारी है')])
S(T('गौरी ने आँसू पोंछे') - .2, GLOW, cu(GAURI, face=.2, mouth=None, arms=('chin', 'down'), talk=[sp('पर परी माँ, मेरे पास', 'ना सवारी')]),
  bubbles=[B('ना कपड़े हैं, ना सवारी!', 960, 130, (0, 1), 'पर परी माँ, मेरे पास', 'ना सवारी')], push=(1.0, 1.05))
S(T('परी माँ हँसीं, बस एक') - .2, GLOW, P(1300, G, .85, talk=[sp('बस एक बड़ा सा कद्दू', 'दोस्तों को बुलाओ')], arms=('down', 'gesture'), mouth=None),
  X(GAURI, 700, G, GS_, face=.4, eyes='wide', mouth='smile'),
  after=thought(500, 330, 200, lambda c, t: (sonpur_ghar(c, t, 'day', bel=False, kaddu_big=False), kaddu(c, 960, 1000, 2.2, t, face=True))),
  bubbles=[B('एक बड़ा सा कद्दू ले आओ!', 1300, 200, (.2, 1), 'बस एक बड़ा सा कद्दू', 'दोस्तों को बुलाओ')])
tkd = T('परी ने छड़ी घुमाई, और बड़ा')
trath = T('बन गया सोने का रथ')
def kaddu_to_rath(c, t):
    k = ease(K(t, trath - .3, .8))
    if k < .5: kaddu(c, 960, G, 1.0 * (1 + .2 * math.sin(t * 20) * K(t, tkd + 1.0, 1.0)), t)
    else: rath(c, 960, G, .3 + .6 * min(1, (k - .5) * 2), t)
S(tkd - .2, GLOW, Fn(kaddu_to_rath), P(1550, G, .8, arms=('down', 'hat'), face=-.3), X(GAURI, 380, G, GS_, face=.4, eyes='wide', mouth='o'),
  after=many(burst(trath - .3, 960, 700, 1.8, 800, '#FFE45A'), pop(trath + .5, 'वाह!', 960, 160, 110, '#FFE45A', 1.6)), push=(1.0, 1.06))
tgh = T('चिंटू और मिंटू बन गए')
def mice_to_horses(c, t):
    rath(c, 1250, G, .8, t)
    k = K(t, tgh + .6, .3)
    if k < 1: mice(560, G, .8)(c, t)
    else:
        ghoda(c, 420, G, .62, t); ghoda(c, 640, G, .62, t)
S(tgh - .2, GLOW, Fn(mice_to_horses), after=many(burst(tgh + .5, 620, 760, 1.6, 500), pop(tgh + 1.4, 'हिन हिन!', 560, 260, 90, '#FFFFFF', 1.4)), push=(1.0, 1.08), focus=(800, 700))
tsr = T('और चूँ चूँ बन गई, रथ')
S(tsr - .2, GLOW, Fn(lambda c, t: (ghoda(c, 420, G, .62, t), ghoda(c, 640, G, .62, t), rath(c, 1250, G, .8, t))),
  Fn(lambda c, t: chidiya(c, 950, 640, 1.1, t, cap=True, face=-1, glow=True)), after=burst(tsr + .4, 950, 600, 1.2, 300, '#FFE45A'),
  push=(1.0, 1.3), focus=(950, 640))
tchm = T('फिर परी ने गौरी को छुआ')
def gauri_transform(c, t):
    k = K(t, tchm + 1.3, .3)
    if k < 1: actor(c, 960, G, .8, GAURI, t, face=.2, eyes='wide', mouth='o'); raakh(c, 960, G, .8, .2)
    else:
        actor(c, 960, G, .8, GAURI_RANI, t, face=.2, eyes='closed', mouth='open', arms=('hat', 'hat'))
        sparkles_around(c, t, 960, 700, 220, 320, n=12, col='#FFFFFF', size=18)
S(tchm - .2, GLOW, Fn(gauri_transform), P(1450, G, .8, arms=('down', 'hat'), face=-.3),
  after=many(burst(tchm + 1.2, 960, 700, 2.0, 700, '#FFFFFF'), pop(tchm + 1.4, 'छम!', 960, 180, 120, '#FFE45A', 1.4)))
S(T('उसके फटे कपड़े, बन गए') - .2, GLOW, cu(GAURI_RANI, face=0, eyes='wide', mouth='o', arms=('present', 'present')),
  after=lambda c, t: sparkles_around(c, t, 960, 700, 420, 400, n=16, col='#FFF8C8', size=24), push=(1.0, 1.06))
S(T('और पैरों में आईं') - .2, lambda c, t: (GLOW(c, t), c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#1A1040', 120))),
  Fn(lambda c, t: (jooti(c, 620, 760, 2.6, t), jooti(c, 1300, 760, 2.6, t, face=-1))), push=(1.0, 1.1), focus=(960, 700))
S(T('परी बोली, पर याद रखना') - .2, GLOW, P(700, 1300, 1.2, talk=[sp('पर याद रखना गौरी', 'जादू ख़त्म हो जाएगा')], arms=('down', 'gesture'), mouth=None),
  after=thought(1450, 380, 230, lambda c, t: (mahal_bahar(c, t, 12), )), bubbles=[B('बारह बजे जादू ख़त्म!', 700, 140, (0, 1), 'पर याद रखना गौरी', 'जादू ख़त्म हो जाएगा')])

# =================================================================== 4. the festival at the palace
t4 = CH('महल में उत्सव') + 1.4
S(t4, bahar(9.0), Fn(lambda c, t: (ghoda(c, lerp(-300, 560, ease(K(t, t4, 3.0))), G, .55, t, run=K(t, t4, 3.0) < 1),
                                    ghoda(c, lerp(-100, 760, ease(K(t, t4, 3.0))), G, .55, t, run=K(t, t4, 3.0) < 1),
                                    rath(c, lerp(-640, 1180, ease(K(t, t4, 3.0))), G, .62, t, roll=t * 4 * (K(t, t4, 3.0) < 1)))))
twah = T('वाह! ये कौन राजकुमारी')
CROWD = lambda c, t, laugh=False: [actor(c, x, G, s_, sp_, t, face=f_, eyes='closed' if laugh else 'wide', mouth='open' if laugh else 'o', phase=x * .01,
                                         bob=(10 * abs(math.sin(t * 9 + x)) if laugh else None)) for x, s_, sp_, f_ in
                                   ((220, .86, WOMAN, .4), (430, .82, COURTIER, .4), (1500, .86, COURTIER2, -.4), (1720, .7, GIRL, -.4))]
S(T('सोने का रथ, जब महल') - .1 if T('सोने का रथ, जब महल') > t4 + 3 else t4 + 3.2, mahal, X(GAURI_RANI, 960, G, .8, face=0, mouth='smile', move=(twah - 2.5, twah, 960, 960)),
  Fn(CROWD), after=lambda c, t: sparkles_around(c, t, 960, 700, 200, 320, n=10, col='#FFFFFF', size=16)) if False else None
S(twah - .2, mahal, X(GAURI_RANI, 960, G, .8, face=0, mouth='smile', path=(twah - .2, twah + 2.5, (960, 860), (960, G), .55, .8)), Fn(CROWD),
  bubbles=[B('ये कौन राजकुमारी है?', 400, 300, (.2, 1), 'वाह! ये कौन राजकुमारी')])
S(T('पिंकी और टिंकी भी, अपनी') - .2, mahal, X(PINKI, 800, 1330, 1.3, face=.2, eyes='wide', mouth='o'), X(TINKI, 1200, 1330, 1.3, face=-.2, eyes='wide', mouth='o'),
  after=pop(T('पहचान ही नहीं पाईं'), '?', 1000, 260, 160, '#FFE45A', 2.0), push=(1.0, 1.05))
tbow = T('राजकुमार आदित्य ने, झुक')
S(tbow - .2, mahal, X(GAURI_RANI, 1150, G, .8, face=-.3, mouth='smile'),
  X(RAJKUMAR, 760, G, .9, face=.4, mouth=None, arms=('down', 'present'), talk=[sp('क्या आप मेरे साथ', 'झूला झूलेंगी')], move=(tbow, tbow + 1.6, 300, 760)),
  bubbles=[B('मेरे साथ झूला झूलेंगी?', 760, 230, (0, 1), 'क्या आप मेरे साथ', 'झूला झूलेंगी')])
S(T('गौरी शरमा गई') - .2, mahal, cu(GAURI_RANI, face=-.1, eyes='closed', mouth='smile', arms=('chin', 'chin')),
  after=lambda c, t: red_face(c, 960, 1330, 1.4, .5), push=(1.0, 1.05))
tjl = T('फूलों वाला झूला, ऊपर तक')
def on_swing(c, t):
    rang_mahal(c, t)
    sw = 220 * math.sin((t - tjl) * 1.7); lift = 60 * abs(math.sin((t - tjl) * 1.7))
    c.save(); c.translate(960, -100); c.rotate(-sw * .04); c.translate(-960, 100)
    for dx in (-220, 220): c.drawLine(960 + dx, -100, 960 + dx, 900, ink(6, '#C9A227'))
    for k in range(18): circ(c, 960 + (-220 if k % 2 else 220), -60 + k * 55, 14, ('#F28A1A', '#F2C21A', '#F25A9A')[k % 3], 2)
    rect(c, 700, 890, 1220, 930, '#F2C84A', 5, r=12)
    actor(c, 840, 900, .62, GAURI_RANI, t, face=.3, eyes='closed', mouth='open'); actor(c, 1080, 900, .68, RAJKUMAR, t, face=-.3, mouth='smile')
    c.restore()
    for k in range(8): diya(c, 160 + k * 230, 1050, .7, t, magic=bool(int(t * 3 + k) % 2))
S(tjl - .2, on_swing, push=(1.0, 1.06), focus=(960, 600))
S(T('दोनों ने ख़ूब बातें कीं') - .2, mahal, X(GAURI_RANI, 1100, G, .8, face=-.3, mouth=None, talk=[sp('गौरी ने बताया, कि उसे', 'फूल उगाना अच्छा लगता है')], arms=('down', 'gesture')),
  X(RAJKUMAR, 760, G, .9, face=.4, mouth='smile'),
  after=thought(1500, 360, 240, lambda c, t: (bagicha(c, t, house=False), chidiya(c, 960, 900, 2.6, t), chidiya(c, 1300, 900, 2.2, t, face=-1))))
S(T('गौरी ने बताया, कि उसे') - .1, mahal, cu(GAURI_RANI, face=.1, mouth=None, arms=('down', 'gesture'), talk=[sp('गौरी ने बताया, कि उसे', 'फूल उगाना अच्छा लगता है')]),
  after=many(lambda c, t: [chidiya(c, 480 + 160 * k, 420 + 40 * math.sin(t * 4 + k), 1.0, t, fly=True) for k in range(3)],
             lambda c, t: None), push=(1.0, 1.05))
S(T('राजकुमार मुस्कुराया, तुम्हारा') - .2, mahal, cu(RAJKUMAR, face=.1, mouth=None, arms=('down', 'gesture'), talk=[sp('तुम्हारा दिल, तुम्हारे', 'ज़्यादा चमकता है')]),
  after=hearts(1450, 500), bubbles=[B('तुम्हारा दिल ज़्यादा चमकता है!', 960, 130, (0, 1), 'तुम्हारा दिल, तुम्हारे', 'ज़्यादा चमकता है')])
tpush = T('उधर पिंकी और टिंकी, राजकुमार')
def mithai_table(c, t): rect(c, 1250, 860, 1800, 900, '#B8863E', 4, r=6); laddoo_plate(c, 1400, 860, 1.2); jalebi_tray(c, 1640, 860, 1.0)
S(tpush - .2, mahal, Fn(mithai_table), X(PINKI, 820, G, GS_ * 1.1, face=.3, brow=-1, mouth='open', shake=True, arms=('present', 'down')),
  X(TINKI, 1060, G, GS_ * 1.1, face=-.3, brow=-1, mouth='open', shake=True, arms=('down', 'present')), after=pop(tpush + 1.6, 'धक्का!', 940, 260, 90, '#D94F4A', 1.4))
tdk = T('एक दूसरे को धक्का देने')
S(tdk - .1, mahal, Fn(mithai_table), X(PINKI, 900, G, GS_ * 1.1, face=.3, brow=-1, mouth='open', arms=('present', 'down'), move=(tdk, tdk + 1.0, 820, 1000)),
  X(TINKI, 1120, G, GS_ * 1.1, face=-.3, brow=-1, mouth='open', shake=True, arms=('down', 'present'), move=(tdk, tdk + 1.0, 1060, 1180)),
  after=pop(tdk + .3, 'हटो!', 900, 300, 90, '#D94F4A', 1.2), push=(1.0, 1.12), focus=(1100, 700))
tdh = T('और धड़ाम! दोनों मिठाई')
def in_sweets(c, t):
    rect(c, 1100, 900, 1800, 940, '#B8863E', 4, r=6)
    for k, (sp_, x) in enumerate(((PINKI, 1300), (TINKI, 1560))):
        y = lerp(G - 200, G + 60, ease(K(t, tdh + .1, .4)))
        actor(c, x, y, .72, sp_, t, face=(.3, -.3)[k], eyes='wide', mouth='o', arms=('hat', 'hat'))
        if sp_ is TINKI: joora(c, x, y, .72, -.3, t=t)
        hx_, hy_ = _head_xy(x, y, .72)
        for j in range(3): circ(c, hx_ - 40 + j * 40, hy_ - 70 - 10 * (j % 2), 20, '#F2A33A', 3)
    for k in range(10): circ(c, 1130 + k * 66, 905 - 20 * (k % 2), 22, ('#F2A33A', '#F2D24A')[k % 2], 3)
    jalebi_tray(c, 1820, 900, .8)
S(tdh - .2, mahal, Fn(in_sweets), after=pop(tdh + .2, 'धड़ाम!', 1450, 300, 130, '#D94F4A', 1.6), push=(1.0, 1.12), focus=(1450, 760))
S(T('सारा महल हँस पड़ा') - .2, mahal, Fn(lambda c, t: CROWD(c, t, laugh=True)), X(RAJKUMAR, 820, G, .9, face=.2, laugh=True), X(GAURI_RANI, 1080, G, .8, face=-.2, laugh=True),
  after=pop(T('सारा महल हँस पड़ा') + .2, 'हा हा हा!', 960, 240, 110, '#2E9A4A', 1.8))

# =================================================================== 5. twelve o'clock
t5 = CH('बारह बज गए') + 1.4
S(t5, bahar(11.95, 12.0, t5 + .5, .6), push=(1.3, 1.4), focus=(960, 300), after=pop(T('तभी घड़ी बजी, टन') + .4, 'टन!', 1300, 300, 130, '#FFE45A', 1.4))
S(T('गौरी को परी माँ की बात') - .2, mahal, cu(GAURI_RANI, face=0, eyes='wide', mouth='o', arms=('hat', 'hat')),
  after=thought(1500, 360, 220, lambda c, t: (GLOW(c, t), pari(c, 960, 1000, 1.6, t, **PM))))
trun = T('वो बोली, माफ़ कीजिए')
S(trun - .2, mahal, X(RAJKUMAR, 760, G, .9, face=.4, eyes='wide', mouth='o'),
  X(GAURI_RANI, 1100, G, .8, face=-.3, mouth=None, talk=[sp('माफ़ कीजिए, मुझे जाना')], move=(E('मुझे जाना होगा') + .2, E('मुझे जाना होगा') + 1.6, 1100, 2200)),
  bubbles=[B('मुझे जाना होगा!', 1150, 260, (0, 1), 'माफ़ कीजिए, मुझे जाना')])
tsd = T('और सीढ़ियों से नीचे भागी')
S(tsd - .2, bahar(12.02), X(GAURI_RANI, 0, 0, .6, face=.3, eyes='wide', mouth='o', path=(tsd, tsd + 2.4, (960, seedhi_y(0)), (1300, seedhi_y(6)), .5, .68)), push=(1.0, 1.06))
tst = T('एक जूती, सीढ़ी पर छूट')
def shoe_on_step(c, t):
    k = K(t, tst + .4, .8)
    jooti(c, lerp(1200, 1080, k), lerp(seedhi_y(4) - 150, seedhi_y(5), k * k), 1.3, t, rot=(1 - k) * 2)
S(tst - .2, bahar(12.03), X(GAURI_RANI, 0, 0, .7, face=.3, eyes='wide', mouth='o', path=(tst, tst + 1.8, (1200, seedhi_y(4)), (1900, seedhi_y(8)), .66, .74)),
  Fn(shoe_on_step), push=(1.2, 1.35), focus=(1100, 820))
S(T('पीछे से राजकुमार दौड़ा') - .2, bahar(12.04), X(RAJKUMAR, 0, 0, .6, face=.3, mouth='o', eyes='wide', path=(T('पीछे से राजकुमार दौड़ा'), T('पीछे से राजकुमार दौड़ा') + 2.2, (960, seedhi_y(0)), (980, seedhi_y(3)), .55, .64)),
  Fn(lambda c, t: jooti(c, 1080, seedhi_y(5), 1.0, t)), push=(1.0, 1.05))
tbw = T('बारहवाँ टन बजा, और छम')
def rath_back(c, t):
    k = K(t, tbw + 1.2, .3)
    if k < 1: rath(c, 1150, G, .62, t); ghoda(c, 500, G, .5, t); ghoda(c, 700, G, .5, t)
    else: kaddu(c, 1150, G, .7, t, face=True); mice(560, G, .7)(c, t)
S(tbw - .2, lambda c, t: sonpur_ghar(c, t, 'night', bel=False, kaddu_big=False), Fn(rath_back),
  after=many(burst(tbw + 1.1, 1000, 760, 1.6, 800), pop(tbw + .2, 'टन!', 960, 200, 110, '#FFE45A', 1.0), pop(tbw + 1.3, 'छम!', 1150, 340, 110, '#FFFFFF', 1.2)))
S(T('घोड़े फिर से चूहे बन गए') - .2, lambda c, t: sonpur_ghar(c, t, 'night', bel=False, kaddu_big=False), Fn(lambda c, t: kaddu(c, 1350, G, .7, t, face=True)),
  Fn(mice(760, 1150, 1.6, eyes='wide', talk1=[sp('घोड़े फिर से चूहे बन गए')], talk2=[sp('घोड़े फिर से चूहे बन गए')])),
  after=pop(E('घोड़े फिर से चूहे बन गए'), 'चूँ चूँ!', 960, 260, 100, '#FFFFFF', 1.4))
tcl = T('और गौरी के कपड़े, फिर से')
def clothes_back(c, t):
    k = K(t, tcl + .6, .3)
    sp_ = GAURI_RANI if k < 1 else GAURI
    actor(c, 960, G, .8, sp_, t, face=0, eyes='wide', mouth='o', arms=('down', 'down'))
    if k >= 1: raakh(c, 960, G, .8, 0)
S(tcl - .2, ghar_night, Fn(clothes_back), after=burst(tcl + .5, 960, 700, 1.2, 500), push=(1.0, 1.08), focus=(960, 650))
S(T('बस उसके हाथ में, दूसरी') - .2, ghar_night, cu(GAURI, face=.1, eyes='closed', mouth='smile', arms=('down', 'present')),
  Fn(lambda c, t: jooti(c, *hand_xy(960, 1330, 1.4, 'present', 1), 1.6, t)), push=(1.0, 1.05))
tpick = T('उधर राजकुमार ने, सीढ़ी से')
S(tpick - .2, bahar(12.2), X(RAJKUMAR, 1060, seedhi_y(5), seedhi_s(5), face=-.2, eyes='wide', mouth='o', arms=('down', 'present')),
  Fn(lambda c, t: jooti(c, *hand_xy(1060, seedhi_y(5), seedhi_s(5), 'present', 1), .9, t) if t > tpick + 1.0 else jooti(c, 1080, seedhi_y(5), 1.0, t)),
  push=(1.0, 1.3), focus=(1060, 700))
S(T('और बोला, जिसके पैर में') - .2, bahar(12.3), cu(RAJKUMAR, face=0, mouth=None, arms=('down', 'present'), talk=[sp('जिसके पैर में ये जूती', 'ढूँढ कर रहूँगा')]),
  Fn(lambda c, t: jooti(c, hand_xy(960, 1330, 1.4, 'present', 1)[0] + 150, hand_xy(960, 1330, 1.4, 'present', 1)[1], 1.5, t)),
  bubbles=[B('मैं उसे ढूँढ कर रहूँगा!', 960, 120, (0, 1), 'जिसके पैर में ये जूती', 'ढूँढ कर रहूँगा')])

# =================================================================== 6. whose slipper?
t6 = CH('जूती किसकी?') + 1.4
def cushion(x, y, s=1.0): return lambda c, t: (oval(c, x - 110 * s, y - 30 * s, x + 110 * s, y + 30 * s, '#C8283A', 4), jooti(c, x, y - 20 * s, .9 * s, t))
S(t6, shahar, X(RAJKUMAR, 900, G, .9, face=-.3, move=(t6, t6 + 3.0, 1600, 900)), X(SOLDIER, 1250, G, .88, face=-.3, arms=('present', 'present'), move=(t6, t6 + 3.0, 1950, 1250)),
  Fn(lambda c, t: cushion(*hand_xy(lerp(1950, 1250, ease(K(t, t6, 3.0))), G, .88, 'present', 1), .9)(c, t)))
tar = T('आख़िर में वो गौरी के घर')
S(tar - .2, ghar, X(RAJKUMAR, 760, G, .9, face=.3, move=(tar, tar + 2.4, -200, 760)), X(SOLDIER, 480, G, .88, face=.3, arms=('present', 'present'), move=(tar, tar + 2.4, -480, 480)),
  X(SAUTELI_MAA, 1500, G, .92, face=-.4, eyes='wide', mouth='o', arms=('hat', 'hat')))
S(T('सौतेली माँ ने गौरी को, छत') - .2, chhat_, X(GAURI, 960, 960, .62, face=.2, mouth='smile', arms=('present', 'present')),
  after=lambda c, t: [mirchi(c, 960 + 80 + 20 * k, 760 + 40 * k, .6, '#D93A2A', t + k) for k in range(2)], push=(1.0, 1.08), focus=(960, 700))
tpk = T('पिंकी ने पैर ठूँसा')
S(tpk - .2, rich, X(PINKI, 900, G, .8, face=.2, brow=-1, eyes='half', mouth='o', shake=True, sweat=True), X(RAJKUMAR, 1500, G, .9, face=-.4, mouth='flat', eyes='half'),
  Fn(lambda c, t: jooti(c, 1060, G - 10, 1.0, t, rot=.2 * math.sin(t * 20))), after=pop(T('पर जूती आधी भी नहीं'), 'उफ़्!', 900, 300, 100, '#D94F4A', 1.4))
S(T('वो बोली, जूती छोटी है') - .2, rich, cu(PINKI, face=0, brow=-1, brow_tilt=1, mouth=None, arms=('hip', 'gesture'), talk=[sp('जूती छोटी है, मेरा पैर')]),
  bubbles=[B('जूती छोटी है, मेरा पैर नहीं!', 960, 130, (0, 1), 'जूती छोटी है, मेरा पैर')])
tgh2 = T('टिंकी ने पैर पर घी')
def shoe_flies(c, t):
    k = K(t, T('जूती उछल कर, सीधी') - .6, 1.2)
    sx, sy = hand_xy(1500, G, .88, 'down', 1)
    x = lerp(1000, 1500, k); y = lerp(G - 20, 560, k) - 400 * math.sin(math.pi * k)
    jooti(c, x, y, 1.0, t, rot=k * 6)
S(tgh2 - .2, rich, X(TINKI, 900, G, .8, face=.3, eyes='wide', mouth='o'), X(SOLDIER, 1500, G, .88, face=-.4, mouth='o', eyes='wide'), Fn(shoe_flies),
  after=many(pop(T('फिसल्ल') if True else 0, 'फिसल्ल!', 900, 300, 100, '#F29A1A', 1.4), lambda c, t: rect(c, 820, 990, 1100, 1010, '#F2D27A', 0.1)))
S(T('जूती उछल कर, सीधी') + 1.0, rich, cu(SOLDIER, face=0, eyes='wide', mouth='o', arms=('hat', 'down')),
  Fn(lambda c, t: jooti(c, 960, _head_xy(960, 1330, 1.4)[1] - 190, 1.6, t)),
  after=pop(T('जूती उछल कर, सीधी') + 1.6, 'हा हा!', 1450, 300, 100, '#2E9A4A', 1.4), push=(1.0, 1.05))
S(T('तभी चूँ चूँ, उड़ कर छत') - .2, chhat_, X(GAURI, 760, 960, .62, face=.4, eyes='wide', mouth='o'),
  Fn(lambda c, t: chidiya(c, lerp(1700, 1000, ease(K(t, T('तभी चूँ चूँ, उड़ कर छत'), 1.6))), 620, 1.2, t, fly=True, face=-1, talk=True)), push=(1.0, 1.06))
tdown = T('और गौरी को नीचे ले आई')
S(tdown - .2, rich, X(GAURI, 760, G, GS_, face=.3, mouth='smile', move=(tdown, tdown + 1.8, 200, 760)), Fn(bird(840, 380, 1.0, fly=True)),
  X(RAJKUMAR, 1400, G, .9, face=-.4, eyes='wide', mouth='smile'), X(PINKI, 1700, G, GS_, face=-.4, mouth='flat', eyes='half'))
S(T('राजकुमार बोला, अब आप') - .2, rich, X(GAURI, 760, G, GS_, face=.4, mouth='o', eyes='wide'),
  X(RAJKUMAR, 1200, G, .9, face=-.4, mouth=None, arms=('present', 'present'), talk=[sp('अब आप पहनिए')]),
  Fn(lambda c, t: cushion(*hand_xy(1200, G, .9, 'present', 1), .9)(c, t)),
  bubbles=[B('अब आप पहनिए.', 1200, 260, (0, 1), 'अब आप पहनिए')])
tfit = T('गौरी ने पैर डाला')
S(tfit - .2, lambda c, t: feet_jooti(c, t, K(t, tfit + .4, 1.4)), after=many(burst(T('जैसे उसी के लिए बनी') , 960, 760, 1.4, 500, '#FFE45A'),
  pop(T('जैसे उसी के लिए बनी') + .3, 'एकदम सही!', 960, 260, 100, '#FFE45A', 1.6)), push=(1.0, 1.08), focus=(960, 760))
tdu = T('फिर गौरी ने दुपट्टे में से')
S(tdu - .2, rich, X(GAURI, 960, G, .8, face=0, mouth='smile', arms=('down', 'hat')),
  Fn(lambda c, t: jooti(c, *hand_xy(960, G, .8, 'hat', 1), 1.0, t) if t > tdu + 1.0 else None),
  X(SAUTELI_MAA, 1500, G, .92, face=-.4, eyes='wide', mouth='o'), X(RAJKUMAR, 420, G, .9, face=.4, eyes='wide', mouth='o'), push=(1.0, 1.06))
S(T('पिंकी का मुँह खुला रह गया') - .2, rich, X(PINKI, 760, 1330, 1.3, face=.2, eyes='wide', mouth='o'),
  Fn(lambda c, t: (actor(c, 1220, 1330, 1.3, TINKI, t, face=-.2, eyes='wide', mouth='o'),
                   joora(c, 1220, 1330 + 380 * ease(K(t, T('धप्प से नीचे गिर पड़ा') - .2, .5)), 1.3, -.2, t=t) if t < T('धप्प से नीचे गिर पड़ा') + .3 else None)),
  after=pop(T('धप्प से नीचे गिर पड़ा') + .2, 'धप्प!', 1250, 250, 110, '#D94F4A', 1.4), push=(1.0, 1.04))
tpm2 = T('उसी पल, परी माँ फिर आईं')
def gauri_glow_again(c, t):
    k = K(t, T('और गौरी फिर से चमकने') - .2, .3)
    actor(c, 760, G, .8, GAURI if k < 1 else GAURI_RANI, t, face=.3, eyes='closed' if k >= 1 else 'wide', mouth='open' if k >= 1 else 'o', arms=('hat', 'hat') if k >= 1 else ('down', 'down'))
    if k < 1: raakh(c, 760, G, .8, .3)
    else: sparkles_around(c, t, 760, 700, 220, 320, n=12, col='#FFFFFF', size=18)
S(tpm2 - .2, lambda c, t: (rich(c, t), c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#8AC8FF', 70))), Fn(gauri_glow_again),
  P(1300, G, .85, appear=tpm2 + .2, arms=('down', 'hat'), face=-.3), after=many(burst(tpm2 + .2, 1300, 700, 1.4, 500), burst(T('और गौरी फिर से चमकने') - .2, 760, 700, 1.6, 700, '#FFE45A')))
S(T('सौतेली माँ और बहनों ने सिर') - .2, rich, X(PINKI, 700, G, GS_, face=.3, eyes='closed', mouth='flat'), X(SAUTELI_MAA, 1000, G, .92, face=.3, eyes='closed', mouth=None, talk=[sp('गौरी, हमें माफ़ कर दो')]),
  X(TINKI, 1300, G, GS_, face=-.3, eyes='closed', mouth='flat'), X(GAURI_RANI, 1650, G, .8, face=-.4, mouth='smile'),
  bubbles=[B('गौरी, हमें माफ़ कर दो.', 1000, 220, (0, 1), 'गौरी, हमें माफ़ कर दो')])
S(T('गौरी ने तीनों को गले लगा') - .2, rich, X(PINKI, 760, G, GS_, face=.3, eyes='closed', mouth='smile', arms=('hold', 'hold')),
  X(GAURI_RANI, 940, G, .8, face=0, eyes='closed', mouth='smile', arms=('hold', 'hold')), X(SAUTELI_MAA, 1140, G, .92, face=-.3, eyes='closed', mouth='smile', arms=('hold', 'hold'), tear=True),
  X(TINKI, 1340, G, GS_, face=-.3, eyes='closed', mouth='smile', arms=('hold', 'hold')), after=many(hearts(960, 360), hearts(700, 440), hearts(1260, 440)), push=(1.0, 1.08), focus=(1050, 700))
tbg2 = T('फिर गौरी, चिंटू, मिंटू')
def royal_garden(c, t):
    bagicha(c, t, house=False)
S(tbg2 - .2, royal_garden, X(GAURI_RANI, 760, G, .8, face=.3, mouth='open', eyes='closed', arms=('hat', 'present')), X(RAJKUMAR, 1060, G, .9, face=-.3, mouth='smile'),
  Fn(mice(1300, G, .75)), Fn(bird(1550, 700, 1.0, fly=True)), after=lambda c, t: phool_barsat(c, t, tbg2, n=50))
S(T('जहाँ सबने मिल कर') - .2, royal_garden, Fn(lambda c, t: (mahal_bahar(c, t, 9, lamps=False) if False else None)),
  X(SAUTELI_MAA, 500, G, .9, face=.3, mouth='smile'), X(PINKI, 720, G, GS_, face=.3, mouth='open', eyes='closed'), X(TINKI, 1200, G, GS_, face=-.3, mouth='open', eyes='closed'),
  X(GAURI_RANI, 960, G, .8, face=0, mouth='smile', arms=('present', 'present')), before=lambda c, t: rainbow(c, 960, 700, 700, a=160), after=lambda c, t: phool_barsat(c, t, tbg2, n=50), push=(1.0, 1.08))

# =================================================================== दादी closes the frame: सीख, question, outro
S(T('कहानी ख़त्म करके दादी') - .2, lambda c, t: dadi_frame(c, t, talk=T('तो बच्चो, इस कहानी') <= t <= E('कभी बेकार नहीं जाती')), push=(1.0, 1.04))
S(T('और असली सुंदरता, कपड़ों') - .2, lambda c, t: dadi_frame(c, t, talk=True, point=True), push=(1.04, 1.0))
S(T('अब तुम बताओ') - .2, lambda c, t: sonpur_ghar(c, t, 'night', kaddu_big=False), P(1450, G, .8, arms=('down', 'hat'), face=-.3), Fn(lambda c, t: kaddu(c, 800, G, 1.1, t, face=True)),
  after=pop(T('तो तुम कद्दू को क्या बनाओगे'), '?', 800, 420, 200, '#FFE45A', 3.0), push=(1.0, 1.06))
S(T('कमेंट में ज़रूर बताना') - .1, lambda c, t: dadi_frame(c, t, kids_talk=True), push=(1.0, 1.06), focus=(700, 700))
S(T('ऐसी ही और कहानियों') - .2, lambda c, t: (dadi_frame(c, t, sleepy=True), pari(c, 1550, 600, .45, t, **PM)), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('आओ बच्चो, आज सुनो') + 1.2, CH('राख वाली गौरी') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#140C48', 150 * a, blur=80))
        dtext(c, 'दादी की परी कथा', 960, 360, 56, SERIF, '#BFE6FF', 'center', 255 * a, wght=700)
        dtext(c, 'गौरी और', 960, 545, 150, SERIF, '#FFFFFF', 'center', 255 * a, wght=700)
        dtext(c, 'जादुई जूती', 960, 735, 190, SERIF, '#FFD23A', 'center', 255 * a, wght=700)
    statement(c, t, T('ये कहानी, दुनिया भर में') + .3, CH('राजमहल का न्योता') - .3, 'सिंड्रेला की देसी कहानी', sub='किस्सा-कोठरी', y=200, size=64)
    statement(c, t, T('तो बच्चो, इस कहानी की सीख') + .2, T('और असली सुंदरता, कपड़ों') - .3, 'दया और मेहनत कभी बेकार नहीं जाती', y=200, size=56)
    statement(c, t, T('और असली सुंदरता, कपड़ों') + .2, T('अब तुम बताओ') - .3, 'सुंदरता दिल में होती है', y=200, size=64)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'कद्दू को क्या बनाओगे?', sub='कमेंट में बताना', y=200, size=64)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(T('दादी की रज़ाई में घुसे'), T('बहुत पुरानी बात है'))],
                  pulse=[(T('और सीढ़ियों से नीचे भागी'), T('घोड़े फिर से चूहे बन गए'))],
                  hits=[T('बन गया सोने का रथ') + .1, T('फिर परी ने गौरी को छुआ') + 1.3, T('और धड़ाम! दोनों मिठाई') + .2, T('जैसे उसी के लिए बनी') + .1],
                  drops=[(T('बारहवाँ टन बजा, और छम') + 1.0, T('बारहवाँ टन बजा, और छम') + 2.2)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
