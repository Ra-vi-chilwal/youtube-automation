"""चतुर खरगोश और घमंडी शेर — Panchatantra classic, narrated by the old magic well, kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
import sys, os, math, random
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _grad, _c
from doc import text as dtext, SERIF

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'घमंडी शेर भासुरक': 'जंगल में डर', 'जानवरों की सभा': 'बूढ़े बरगद के नीचे', 'चिंटू की बारी': 'ताक़त नहीं, दिमाग़!',
    'देर से पहुँचा खरगोश': 'दूसरा शेर?', 'कुएँ में दूसरा शेर': 'छपाक!', 'घमंड टूट गया': 'हाथी दादा की शर्त', 'जंगल में जश्न': 'चिंटू ज़िंदाबाद'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))

# ---------------------------------------------------------------- generic actor + scene builder
class Ac:
    """fn(c, x, y, s, t, talk=, walk=, **kw). talk=[(a,b)], move=(t0,t1,x0,x1[,y0,y1]), hop=True"""
    def __init__(self, fn, x, y, s, talk=(), move=None, hop=False, walkable=True, **kw):
        self.fn, self.x, self.y, self.s, self.talk, self.move, self.hop, self.wk, self.kw = fn, x, y, s, talk, move, hop, walkable, kw
    def draw(self, c, t):
        x, y = self.x, self.y; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move[:4]; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
            if len(self.move) > 4: y = lerp(self.move[4], self.move[5], ease(k))
        if self.hop: y -= 30 * self.s * abs(math.sin(t * 6))
        kw = dict(self.kw)
        if callable(kw.get('kwf')): kw.update(kw.pop('kwf')(t))
        else: kw.pop('kwf', None)
        talking = any(a <= t <= b for a, b in self.talk)
        if self.wk: kw.setdefault('walk', walking)
        self.fn(c, x, y, self.s, t, talk=talking, phase=self.x * .01, **kw)

#def KAM(x=430, y=1000, s=.9, **kw): return Ac(kachhua, x, y, s, **{**dict(face=1), **kw})
#def SAN(x=1380, y=1000, s=.8, **kw): return Ac(hans, x, y, s, **{**dict(face=-1), **kw})
#def VIK(x=1640, y=1000, s=.8, **kw): return Ac(hans, x, y, s, **{**dict(face=-1), **kw})
def KID(spec, x, y=1000, s=.62, **kw):
    return Ac(lambda c, x, y, s, t, talk=False, walk=False, phase=0, **k: actor(c, x, y, s, spec, t, talk=talk, walk=walk, phase=phase, **k), x, y, s, **kw)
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
WIDE = None
def S(t, *a, **k):
    if a and a[0] in WIDE and 'push' not in k and 'focus' not in k: k.update(push=(1.1, 1.16), focus=(960, 760))
    SCENE_T.append(t); doc.scene(t, scene(*a, **k), paper_bg=False)
def B(txt, x, y, a, b, tail=(0, 1)): return (txt, x, y, tail, a, b)
def many(*fs):
    def f(c, t):
        for g in fs:
            if g: g(c, t)
    return f
def pop(t0, txt, x, y, size=90, col='#D94F4A', dur=1.0):
    def f(c, t):
        if t0 <= t <= t0 + dur:
            dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
    return f
def sparkles(x, y, r=150, col='#FFF2A0'):
    def f(c, t):
        for k in range(7):
            a = t * 1.4 + k * .9; sx_, sy_ = x + r * math.cos(a), y + r * .6 * math.sin(a * 1.3)
            c.drawLine(sx_ - 12, sy_, sx_ + 12, sy_, ink(3.5, col)); c.drawLine(sx_, sy_ - 12, sx_, sy_ + 12, ink(3.5, col))
    return f
def thought(fn, x=1450, y=300, r=190, tx=-1, ty=1):
    def f(c, t):
        circ(c, x, y, r, '#FFFDF6', 5); circ(c, x + tx * (r + 30), y + ty * (r - 20), 26, '#FFFDF6', 3); circ(c, x + tx * (r + 80), y + ty * (r + 50), 16, '#FFFDF6', 3)
        c.save(); c.clipPath(skia.Path().addCircle(x, y, r - 4)); fn(c, t); c.restore()
    return f
def hearts(x, y, r=160):
    return lambda c, t: [heart_icon(c, x + r * math.cos(t * 1.2 + k * 2.1), y + 40 * math.sin(t * 1.5 + k * 2.1), 1.0) for k in range(3)]
def big_q(c, t):
    c.drawCircle(960, 560, 260, fp('#FFE08A', 70, blur=40))
    dtext(c, '?', 960, 700 + 10 * math.sin(t * 5), 420, SERIF, '#3A7EC8', 'center', 255, wght=700)
def bulb(x, y):
    def f(c, t):
        c.drawCircle(x, y, 70, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=30))
        circ(c, x, y, 40, '#FFF2A0', 4); rect(c, x - 18, y + 36, x + 18, y + 62, '#9A9AA8', 3, r=4)
    return f
def tint(col, a): return lambda c, t: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp(col, a))
def dim(a=90, col='#101830'): return tint(col, a)
def heat(c, t):
    for k in range(6):
        x = 200 + k * 300; p = skia.Path(); p.moveTo(x, 700)
        for j in range(6): p.quadTo(x + 20 * math.sin(t * 3 + j), 700 - j * 40 - 20, x, 700 - (j + 1) * 40)
        c.drawPath(p, ink(3, '#FFFFFF', 90))

# ---------------------------------------------------------------- cast
def CHN(x=700, y=1000, s=.7, **kw): return Ac(khargosh, x, y, s, walkable=False, **{**dict(face=1), **kw})          # चिंटू
def MAA(x=450, y=1000, s=.72, **kw): return Ac(khargosh_maa, x, y, s, walkable=False, **{**dict(face=1), **kw})
def SHR(x=1300, y=1000, s=.8, **kw): return Ac(sher, x, y, s, **{**dict(face=-1), **kw})                           # भासुरक
def HAT(x=500, y=1000, s=.75, **kw): return Ac(hathi, x, y, s, **{**dict(face=1), **kw})                           # हाथी दादा
def HIR(x=1500, y=1000, s=.7, **kw): return Ac(hiran, x, y, s, walkable=False, **{**dict(face=-1), **kw})          # हिरनी
def BAN(x=1150, y=1000, s=.7, **kw): return Ac(monkey, x, y, s, **{**dict(face=-1), **kw})                         # बंदर
def KAC(x=900, y=1000, s=.55, **kw): return Ac(kachhua, x, y, s, **{**dict(face=1), **kw})
def birds(n=3, y=260, col=None):
    return Fn(lambda c, t: [chidiya(c, (300 + k * 520 + t * 90) % 2100 - 90, y + 50 * math.sin(t * 2 + k), .7, t, fly=True, face=1) for k in range(n)])
def roars(x, y, d=1, t0=None, dur=99):
    return lambda c, t: roar_lines(c, x, y, t, d) if (t0 is None or t0 <= t <= t0 + dur) else None
def butterflies(x, y): return lambda c, t: [titli(c, x + 120 * math.sin(t * 1.3 + k * 2), y + 60 * math.sin(t * 2.1 + k), t, ('#F28AC8', '#F2C84A', '#7AC8F2')[k], k) for k in range(3)]
def burst(t0, x, y, dur=1.6, r=600): return lambda c, t: magic_burst(c, t, t0, x, y, dur, r)
def petals(t0): return lambda c, t: phool_barsat(c, t, t0, 40, 4)
def big_splash(t0, x, y):
    def f(c, t):
        k = (t - t0) / 1.4
        if not 0 <= k <= 1: return
        a = int(255 * (1 - k))
        c.drawCircle(x, y, 120 + 300 * k, fp('#BFEFFF', 120 * (1 - k), blur=40))
        for j in range(16):
            ang = math.pi + j * math.pi / 15; r = 80 + 420 * k
            dx, dy = x + r * math.cos(ang), y + r * .9 * math.sin(ang) + 500 * k * k
            oval(c, dx - 16, dy - 26, dx + 16, dy + 26, '#7AC8F2', 2.5)
        for j in range(3): c.drawCircle(x, y + 10, 60 + 260 * k + j * 40, ink(5, '#E8FAFF', a))
    return f
def dhol_(x, y): return lambda c, t: dhol(c, x, y, .8, t)

# ---------------------------------------------------------------- sets (WT = the well's talk ranges, filled per scene)
def KJ(mode='day', talk=(), well=True, **kw):
    def f(c, t): kuan_jungle(c, t, mode, well_x=1220 if well else None, talk=any(a <= t <= b for a, b in talk), **kw)
    return f
WELL = KJ('day'); WELL_N = KJ('night'); WELL_E = KJ('eve'); WELL_NOON = KJ('noon')
def GUFA(c, t): sher_gufa(c, t)
def GUFA_N(c, t): sher_gufa(c, t, 'noon'); heat(c, t)
def SABHA(c, t):
    jungle_path(c, t); tint('#F29A5A', 60)(c, t); bargad(c, 960, 900, 1.0, t)
def JUNGLE(c, t): jungle_ped(c, t)
def JUNGLE_D(c, t): jungle_ped(c, t); tint('#3A2A50', 70)(c, t)
def GHAR(c, t): jungle_kinara(c, t)
def RAASTA(c, t): daud_path(c, t)
def PAHAD(c, t): pahad(c, t, hut=False)
def SKY_M(c, t): aasmaan(c, t, 'mountains', mode='eve')
def JHK(**kw): return lambda c, t: kuan_jhaank(c, t, **kw)
def ANDAR(**kw): return lambda c, t: kuan_andar(c, t, **kw)
WIDE = (WELL, WELL_N, WELL_E, WELL_NOON, GUFA, GUFA_N, SABHA, JUNGLE, JUNGLE_D, GHAR, RAASTA)
def wtalk(a, b): return [(T(a), E(b))]
def W(mode, a, b, **kw): return KJ(mode, wtalk(a, b), **kw)          # the well talking during phrase a..b
WF = (1220, 640)           # focus on the well's face for close-ups

# =================================================================== cold open
S(0, WELL_NOON, SHR(1560, 960, .8, face=-1, eyes='wide', brow=1), CHN(560, 1000, .55, eyes='dot', mouth='grin'), push=(1.0, 1.06))
t0r = T('उसने नीचे झाँका')
S(t0r - .2, JHK(who='sher', angry=True, roar=False), after=None, push=(1.0, 1.08), focus=(960, 560))
S(T('और ज़ोर से दहाड़ा') - .2, JHK(who='sher', angry=True, roar=True, ripple=1), after=roars(960, 560), push=(1.05, 1.15), focus=(960, 560),
  bubbles=[B('कौन है तू?', 960, 130, T('कौन है तू'), E('मेरे जंगल में दूसरा शेर') + .5, (0, 1))])
tne = T('नीचे पानी में से भी')
S(tne - .2, JHK(who='sher', angry=True, roar=True, echo=1, ripple=1), push=(1.15, 1.25), focus=(960, 560), after=pop(tne + .6, 'दहाड़!', 1250, 330, 110, '#D94F4A', 1.6))
tsk = T('और उसके पीछे खड़ा था')
S(tsk - .2, WELL_NOON, SHR(1560, 960, .8, face=-1, roar=True), CHN(560, 1000, .7, eyes='happy', mouth='grin', arms='hip'), push=(1.3, 1.45), focus=(560, 760))
tpr = T('अरे रुको रुको')
S(tpr - .2, W('day', 'अरे रुको रुको', 'परिचय दे दूँ', glow=.6), push=(1.0, 1.1), focus=WF, after=pop(tpr + .2, 'रुको!', 700, 300, 110, '#3A7EC8', 1.2))
S(T('मैं हूँ, जंगल का सबसे') - .2, W('day', 'मैं हूँ, जंगल का सबसे', 'सबसे पुराना कुआँ', glow=.3), push=(1.5, 1.65), focus=WF)
tmj = T('मेरा पानी जादुई है')
S(tmj - .2, W('day', 'मेरा पानी जादुई है', 'साफ़ दिखाता है', glow=1.0), push=(1.3, 1.4), focus=(1220, 600), after=burst(tmj + .3, 1220, 680, 2.0, 500))
S(T('मैंने सौ साल से') - .2, W('eve', 'मैंने सौ साल से', 'जंगल देखा है'), birds(3, 300), push=(1.0, 1.06))
S(T('पर उस दिन जो देखा') - .2, W('day', 'पर उस दिन जो देखा', 'कभी नहीं भूलूँगा', eyes='wide'), push=(1.6, 1.75), focus=WF)
tsh = T('चलो, शुरू से सुनाता हूँ')
S(tsh - .2, WELL, CHN(600, 1000, .75, eyes='happy', mouth='grin', arms='wave'), SHR(1650, 1000, .75, face=-1, brow=1), push=(1.0, 1.04))

# =================================================================== 1. the proud lion
c1 = CH('घमंडी शेर भासुरक') + 1.4
S(c1, JUNGLE, birds(4, 220), HIR(1400, 1000, .65, jump=True, move=(c1, c1 + 4, 2100, 1300)), push=(1.0, 1.08))
thk = T('हिरन कुलाँचे भरते')
S(thk - .2, JUNGLE, HIR(1200, 1000, .7, jump=True, move=(thk, thk + 2.5, 1800, 1100), eyes='happy'),
  Ac(monkey, 840, 445, .5, walkable=False, face=1, pose='hang', eyes='happy', mouth='grin'), birds(3, 200))
tcg = T('चिड़ियाँ गाना गातीं')
S(tcg - .2, JUNGLE, Fn(lambda c, t: [chidiya(c, 760 + k * 120, 430 - (k % 2) * 30, .8, t, talk=True, face=1 if k < 2 else -1) for k in range(3)]),
  after=lambda c, t: singing_notes(c, t, 900, 280, 4), push=(1.5, 1.6), focus=(860, 420))
tpg = T('पहाड़ी गुफा में')
S(tpg - .2, GUFA, SHR(1400, 820, .8, face=-1, walk=True, move=(tpg, tpg + 3.5, 1500, 1050)), push=(1.0, 1.06))
S(T('उसका नाम था, भासुरक') - .2, GUFA, SHR(960, 1060, 1.3, face=-1, eyes='dot', brow=.5), push=(1.0, 1.05), focus=(900, 600),
  after=sparkles(800, 300, 200, '#FFE08A'))
S(T('भासुरक बहुत ताक़तवर था') - .2, GUFA, SHR(1050, 820, .85, face=-1, brow=1), push=(1.0, 1.08))
tvr = T('वो रोज़ दहाड़ता')
S(tvr - .2, GUFA, SHR(960, 1080, 1.35, face=-1, roar=True, eyes='wide', brow=1), after=roars(560, 520, -1), push=(1.0, 1.04), focus=(800, 600),
  bubbles=[B('मैं जंगल का राजा हूँ!', 1400, 220, T('मैं जंगल का राजा'), E('सब मुझसे डरो') + .6, (-.5, 1))])
tbn = T('और वो भूख न होने')
S(tbn - .2, JUNGLE, SHR(1000, 1000, .8, face=1, walk=True, move=(tbn, tbn + 5, -300, 1100), brow=1))
thc = T('हिरन छिप गए')
S(thc - .2, JUNGLE_D, HIR(1500, 1000, .65, face=1, scared=True, jump=True, move=(thc, thc + 1.5, 1300, 2200)),
  Ac(monkey, 840, 445, .5, walkable=False, face=-1, eyes='wide', mouth='o', shiver=True), after=pop(thc + .3, 'भागो!', 1300, 320, 100, '#D94F4A', 1.4))
S(T('चिड़ियों ने गाना बंद') - .2, JUNGLE_D, Fn(lambda c, t: [chidiya(c, 760 + k * 120, 430 - (k % 2) * 30, .8, t, shiver=True, face=1) for k in range(3)]),
  push=(1.5, 1.6), focus=(860, 420))
S(T('पूरे जंगल में डर') - .2, JUNGLE_D, SHR(1100, 1000, .85, face=-1, brow=1), after=roars(1450, 640, 1), push=(1.0, 1.06))
S(T('मेरे पास पानी पीने') - .2, W('eve', 'मेरे पास पानी पीने', 'बुरा लगता था', mouth='sad'), push=(1.0, 1.08), focus=(1100, 650))
S(T('मुझे बहुत बुरा') - .2, W('eve', 'मुझे बहुत बुरा', 'बुरा लगता था', mouth='sad', eyes='half'), push=(1.6, 1.7), focus=WF)

# =================================================================== 2. the meeting
c2 = CH('जानवरों की सभा') + 1.4
S(c2, SABHA, HAT(420, 1000, .7), HIR(1550, 1000, .6), BAN(1200, 1000, .6), CHN(800, 1000, .55), KAC(1000, 1000, .5), push=(1.0, 1.05))
thd = T('हाथी दादा ने अपनी सूँड़')
S(thd - .2, SABHA, HAT(700, 1060, 1.1, trunk='up', talk=[sp('ऐसे तो जंगल', 'कोई रास्ता निकालना होगा')]), push=(1.0, 1.05), focus=(800, 600),
  after=pop(thd + .3, 'पों पों!', 1250, 260, 100, '#7A3AA8', 1.4),
  bubbles=[B('जंगल ख़ाली हो जाएगा!', 1500, 520, T('ऐसे तो जंगल'), E('ख़ाली हो जाएगा') + .5, (-.6, 1))])
S(T('हमें कोई रास्ता') - .2, SABHA, HAT(420, 1000, .7, talk=[sp('हमें कोई रास्ता', 'निकालना होगा')]), HIR(1550, 1000, .6, eyes='half'), BAN(1200, 1000, .6), CHN(800, 1000, .55), KAC(1000, 1000, .5))
tbb = T('बंदर बोला, शेर से')
S(tbb - .2, SABHA, BAN(960, 1040, 1.1, face=-1, eyes='wide', mouth=None, talk=[sp('बंदर बोला, शेर से', 'पंजे देखे हैं')], shiver=True), push=(1.0, 1.05), focus=(960, 600),
  bubbles=[B('उसके पंजे देखे हैं?', 1450, 300, T('उसके पंजे'), E('पंजे देखे हैं') + .6, (-.5, 1))])
thr = T('हिरनी ने धीरे से')
S(thr - .2, SABHA, HIR(1100, 1060, 1.0, face=-1, talk=[sp('क्यों न हम', 'बात करें')]), push=(1.0, 1.05), focus=(1000, 600),
  bubbles=[B('शेर से बात करें?', 600, 300, T('क्यों न हम'), E('बात करें') + .6, (.5, 1))])
tsm = T('सब मान गए')
S(tsm - .2, GUFA, HAT(700, 1000, .65, walk=True, move=(tsm, tsm + 4, -200, 700)), HIR(460, 1000, .55, face=1, move=(tsm, tsm + 4, -500, 460), scared=True),
  BAN(950, 1000, .55, face=1, walk=True, move=(tsm, tsm + 4, -100, 950), shiver=True), push=(1.0, 1.05))
thm = T('हाथी दादा बोले, महाराज')
thk2 = T('हम ख़ुद, रोज़')
S(thk2 - .2, GUFA, HAT(700, 1060, 1.1, talk=[sp('हम ख़ुद, रोज़', 'नहीं करनी पड़ेगी')], eyes='dot'), push=(1.0, 1.05), focus=(800, 600),
  bubbles=[B('रोज़ एक जानवर आपके पास!', 1350, 300, thk2, E('पास भेज देंगे') + .6, (-.6, 1))])
S(T('आपको मेहनत भी') - .2, GUFA, SHR(1300, 830, .85, face=-1, eyes='happy', mouth='smile'), HAT(480, 1000, .7, talk=[sp('आपको मेहनत भी', 'नहीं करनी पड़ेगी')]), push=(1.1, 1.2), focus=(1150, 600))
S(thm - .2, GUFA, HAT(480, 1000, .7, talk=[sp('हाथी दादा बोले, महाराज', 'नहीं करनी पड़ेगी')]), SHR(1350, 830, .8, face=-1, brow=.6), push=(1.0, 1.05),
  bubbles=[B('रोज़ एक जानवर आपके पास!', 700, 260, T('हम ख़ुद, रोज़'), E('पास भेज देंगे') + .6, (-.2, 1))])
tmt = T('शेर ने मूँछों पर ताव')
S(tmt - .2, GUFA, SHR(1300, 1060, 1.3, face=-1, eyes='happy', mouth='smile'), push=(1.0, 1.05), focus=(1150, 600), after=sparkles(1120, 600, 130))
tyr = T('ठीक है, पर याद रखना')
S(T('अगर किसी दिन कोई') - .2, GUFA, SHR(1300, 830, .85, face=-1, roar=True, eyes='wide', brow=1), HAT(480, 1000, .7, eyes='wide'), HIR(250, 1000, .55, face=1, scared=True),
  after=roars(1000, 560, -1), push=(1.0, 1.05))
S(tyr - .2, GUFA, SHR(1300, 1060, 1.3, face=-1, eyes='wide', brow=1, talk=[sp('ठीक है, पर याद रखना', 'उलट पलट कर दूँगा')]), push=(1.05, 1.15), focus=(1150, 560),
  after=roars(760, 540, -1, T('पूरा जंगल उलट'), 2.5),
  bubbles=[B('कोई नहीं आया, तो...!', 600, 260, T('अगर किसी दिन'), E('उलट पलट कर दूँगा') + .6, (.6, 1))])
tud = T('उस दिन से हर रोज़')
S(T('एक जानवर डरते डरते') - .2, GUFA, Fn(lambda c, t: kachhua(c, lerp(400, 1150, K(t, T('एक जानवर डरते डरते'), 5)), 1000, .5, t, face=1, walk=True, eyes='wide', mouth='sad')),
  push=(1.0, 1.06))
S(tud - .2, RAASTA, Fn(lambda c, t: [ (hiran if k == 0 else kachhua)(c, lerp(-200, 1400, ((t - tud) / 6 + k * .45) % 1.0), 960, .45, t, face=1) for k in range(2)]),
  after=lambda c, t: dtext(c, 'हर रोज़...', 960, 260, 80, SERIF, '#7A3AA8', 'center', 230, wght=700), push=(1.0, 1.05))

# =================================================================== 3. Chintu's turn
c3 = CH('चिंटू की बारी') + 1.4
S(c3, GHAR, MAA(780, 1000, .9, eyes='half', mouth='sad'), CHN(1080, 1000, .8, eyes='dot', face=-1), push=(1.0, 1.06))
S(T('उसका नाम था, चिंटू') - .2, GHAR, CHN(900, 1060, 1.3, eyes='happy', mouth='grin', arms='wave'), push=(1.0, 1.05), focus=(900, 600))
S(T('चिंटू की माँ की आँखों') - .2, GHAR, MAA(900, 1060, 1.3, eyes='half', mouth='sad'), after=lambda c, t: tears(c, 920, 1060 - 262 * 1.3 + 20, 1.3, t), push=(1.0, 1.05), focus=(900, 600))
tmh = T('चिंटू ने माँ का हाथ')
S(tmh - .2, GHAR, MAA(600, 1000, .8, eyes='half', mouth='sad'), CHN(880, 1000, .72, face=-1, arms='hip', talk=[sp('माँ, चिंता मत करो', 'ज़रूर निकालूँगा')]), push=(1.05, 1.12), focus=(760, 700),
  bubbles=[B('माँ, चिंता मत करो!', 1150, 320, T('माँ, चिंता मत करो'), E('माँ, चिंता मत करो') + .6, (-.5, 1))])
ttk = T('ताक़त मेरे पास नहीं है')
S(ttk - .2, GHAR, CHN(900, 1060, 1.35, face=-1, arms='point', eyes='dot', brow=.5, talk=[sp('ताक़त मेरे पास नहीं है', 'ज़रूर निकालूँगा')]), push=(1.0, 1.05), focus=(900, 600),
  after=bulb(1350, 300), bubbles=[B('पर दिमाग़ तो है!', 500, 280, T('पर दिमाग़ तो है'), E('पर दिमाग़ तो है') + .8, (.5, 1))])
tdc = T('चिंटू धीरे धीरे चल पड़ा')
S(tdc - .2, RAASTA, CHN(600, 950, .6, move=(tdc, tdc + 6, 200, 900), hop=True))
S(T('बहुत धीरे') - .2, RAASTA, CHN(900, 950, .6, eyes='half', mouth='smile'), after=pop(T('बहुत धीरे') + .1, 'धीरे... धीरे...', 900, 480, 80, '#2E8A3E', 2.0), push=(1.2, 1.3), focus=(900, 760))
tgj = T('रास्ते में उसने गाजर')
S(tgj - .2, RAASTA, CHN(900, 980, 1.0, eyes='happy', mouth='grin', arms='up'), Fn(lambda c, t: gajar(c, 900 + 70, 980 - 300, 1.0, 20)),
  after=many(butterflies(1300, 500), pop(T('तितलियों के पीछे'), 'हा हा!', 1300, 300, 90, '#E8457A', 1.2)), push=(1.0, 1.06), focus=(960, 650))
tss = T('और सोचता रहा')
S(tss - .2, RAASTA, CHN(900, 980, 1.2, eyes='dot', arms='point', brow=.6), after=many(pop(tss + .2, '?', 1250, 400, 140, '#3A7EC8', 1.2), pop(tss + 1.2, '?', 1400, 300, 120, '#3A7EC8', 1.4)),
  push=(1.0, 1.05), focus=(960, 600))
tcc = T('चलते चलते वो मेरे पास')
S(tcc - .2, W('day', 'चलते चलते वो मेरे पास', 'मेरे पास आ पहुँचा'), CHN(700, 1000, .65, move=(tcc, tcc + 3, 100, 820), hop=True))
S(T('उसे प्यास लगी थी') - .2, WELL, CHN(880, 1000, .7, eyes='half', mouth='o', sweat=True), after=heat, push=(1.2, 1.3), focus=(1000, 700))
tmc = T('उसने मेरी मुंडेर पर चढ़')
S(tmc - .2, WELL, CHN(1220, KUAN_RIM, .6, move=(tmc, tmc + 1.6, 900, 1220, 1000, KUAN_RIM)), push=(1.1, 1.2), focus=(1150, 650))
tjp = T('और मेरे जादुई पानी में, उसे')
S(tjp - .2, JHK(who='khargosh', magic=0), push=(1.0, 1.08), focus=(960, 560))
tbs = T('बिलकुल साफ़, बिलकुल')
S(tbs - .2, JHK(who='khargosh', magic=1.0), after=burst(tbs + .2, 960, 560, 2.0, 500), push=(1.08, 1.18), focus=(960, 560))
tac = T('चिंटू की आँखें चमक')
S(tac - .2, WELL, CHN(1220, KUAN_RIM, .9, eyes='wide', mouth='o'), after=sparkles(1230, KUAN_RIM - 250, 120), push=(1.6, 1.75), focus=(1220, 450))
tmg = T('वो उछल कर बोला')
S(tmg - .2, KJ('day', [(tmg, E('तरकीब मिल गई') + 2)], glow=.6, eyes='happy'), CHN(1220, KUAN_RIM, .7, hop=True, eyes='happy', mouth=None, arms='up',
  talk=[sp('मिल गई, मिल गई', 'धन्यवाद कुएँ दादा')]), after=bulb(1500, 250),
  bubbles=[B('मिल गई तरकीब!', 700, 260, T('मिल गई, मिल गई'), E('तरकीब मिल गई') + .5, (.6, 1)),
           B('धन्यवाद कुएँ दादा!', 700, 260, T('धन्यवाद कुएँ दादा'), E('धन्यवाद कुएँ दादा') + .7, (.6, 1))])
S(T('मैं हैरान था') - .2, W('day', 'मैं हैरान था', 'कुछ किया ही नहीं', eyes='wide', mouth=None), push=(1.6, 1.7), focus=WF,
  after=many(pop(T('मैं हैरान था') + .2, '?', 1000, 380, 120, '#3A7EC8', 1.4), pop(T('मैं हैरान था') + .6, '?', 1450, 380, 120, '#3A7EC8', 1.2)))

# =================================================================== 4. late
c4 = CH('देर से पहुँचा खरगोश') + 1.4
S(c4, GUFA_N, SHR(1300, 830, .85, face=-1, eyes='half', mouth='sad'), push=(1.0, 1.06))
S(T('सूरज सिर पर आ गया') - .2, GUFA_N, push=(1.4, 1.5), focus=(400, 200))
tpp = T('वो पूँछ पटक पटक')
S(tpp - .2, GUFA_N, SHR(1200, 1060, 1.3, face=-1, roar=True, eyes='wide', brow=1), after=many(roars(700, 560, -1), lambda c, t: wind_lines(c, t, 1000, 700, 4, 1)),
  push=(1.0, 1.05), focus=(1000, 600))
tdd = T('तभी, धीरे धीरे')
S(tdd - .2, GUFA_N, CHN(500, 1000, .6, move=(tdd, tdd + 3.5, -100, 500), hop=True, eyes='happy'), SHR(1300, 830, .8, face=-1, eyes='wide'), push=(1.0, 1.05))
tsg = T('शेर गरजा, एक तो')
S(tsg - .2, GUFA_N, SHR(1250, 1060, 1.35, face=-1, eyes='wide', brow=1, talk=[sp('शेर गरजा, एक तो', 'इतनी देर')]), push=(1.05, 1.12), focus=(1100, 560),
  bubbles=[B('इतनी देर?!', 600, 260, T('ऊपर से इतनी देर'), E('ऊपर से इतनी देर') + .8, (.6, 1))])
thj = T('चिंटू ने हाथ जोड़े')
S(T('मैं तो सुबह ही चल') - .2, GUFA_N, CHN(900, 1060, 1.35, eyes='dot', mouth=None, arms='up', talk=[sp('मैं तो सुबह ही चल', 'सुबह ही चल पड़ा था')]), push=(1.0, 1.05), focus=(900, 600))
S(thj - .2, GUFA_N, CHN(700, 1000, .75, eyes='dot', mouth=None, arms='up', talk=[sp('महाराज, ग़ुस्सा मत होइए', 'सुबह ही चल पड़ा था')]), SHR(1350, 830, .8, face=-1, brow=1),
  bubbles=[B('ग़ुस्सा मत होइए!', 700, 380, T('महाराज, ग़ुस्सा'), E('मत होइए') + .5, (0, 1))])
tpk = T('हम पाँच खरगोश')
S(tpk - .2, RAASTA, Fn(lambda c, t: [khargosh(c, 500 + k * 230, 960, .5, t, face=1, phase=k, eyes='happy') for k in range(5)]),
  after=lambda c, t: (circ(c, 960, 540, 2000, '#000000', 0) if False else None, dtext(c, '५ खरगोश', 960, 300, 80, SERIF, '#2E8A3E', 'center', 230, wght=700)), push=(1.0, 1.05))
tdsr = T('एक दूसरा शेर मिल गया')
S(tdsr - .2, RAASTA, Fn(lambda c, t: sher(c, 960, 990, .9, t, face=-1, brow=1, eyes='wide', roar=True)), Fn(lambda c, t: None),
  after=many(roars(1100, 580, 1), pop(tdsr + .3, 'दूसरा शेर!', 960, 220, 100, '#D94F4A', 1.6)), push=(1.0, 1.06))
tsaf = T('शेर की आँखें फैल')
S(tsaf - .2, GUFA_N, SHR(1200, 1080, 1.5, face=-1, eyes='wide', mouth='o', talk=[sp('दूसरा शेर? मेरे जंगल', 'मेरे जंगल में')]), push=(1.05, 1.15), focus=(1050, 520),
  bubbles=[B('दूसरा शेर?!', 560, 260, T('दूसरा शेर? मेरे'), E('मेरे जंगल में', 2) + .6, (.6, 1))])
tchb = T('चिंटू बोला, हाँ महाराज')
S(T('और आप तो, उसके') - .2, GUFA_N, SHR(1200, 1080, 1.5, face=-1, eyes='wide', mouth='o', brow=1), push=(1.1, 1.2), focus=(1050, 520),
  after=pop(T('कुछ भी नहीं'), 'क्या?!', 600, 300, 110, '#D94F4A', 1.4))
S(tchb - .2, GUFA_N, CHN(700, 1000, .75, eyes='dot', arms='point', talk=[sp('चिंटू बोला, हाँ महाराज', 'कुछ भी नहीं')]), SHR(1350, 830, .8, face=-1, eyes='wide', brow=1),
  bubbles=[B('असली राजा वही है!', 760, 360, T('जंगल का असली राजा'), E('असली राजा वही है') + .5, (0, 1))])
tmtn = T('ये सुन कर भासुरक')
S(tmtn - .2, GUFA_N, SHR(1200, 1080, 1.5, face=-1, roar=True, eyes='wide', brow=1), after=many(roars(700, 520, -1), lambda c, t: red_face(c, 1200 - 250 * 1.5, 1080 - 340 * 1.5, 1.2, .5) if False else None),
  push=(1.08, 1.18), focus=(1000, 520))
tdkh = T('चलो, दिखाओ मुझे')
S(T('आज मैं उसे बताऊँगा') - .2, GUFA_N, SHR(1200, 1080, 1.5, face=-1, roar=True, eyes='wide', brow=1, talk=[sp('आज मैं उसे बताऊँगा', 'असली राजा कौन है')]), after=roars(700, 520, -1),
  push=(1.05, 1.15), focus=(1000, 520), bubbles=[B('असली राजा कौन है!', 560, 240, T('आज मैं उसे बताऊँगा'), E('असली राजा कौन है') + .6, (.6, 1))])
S(tdkh - .2, GUFA_N, SHR(1300, 830, .85, face=-1, brow=1, talk=[sp('चलो, दिखाओ मुझे', 'असली राजा कौन है')]), CHN(700, 1000, .7, eyes='happy', mouth='grin', face=1),
  bubbles=[B('दिखाओ, कहाँ है वो!', 1100, 260, T('चलो, दिखाओ मुझे'), E('वो कहाँ है') + .6, (.3, 1))])

# =================================================================== 5. the well
c5 = CH('कुएँ में दूसरा शेर') + 1.4
S(c5, RAASTA, CHN(900, 960, .55, hop=True, move=(c5, c5 + 5, 600, 1500)), SHR(500, 960, .6, face=1, walk=True, move=(c5, c5 + 5, 0, 900)), push=(1.0, 1.05))
S(T('दोनों मेरे पास आ पहुँचे') - .2, W('day', 'दोनों मेरे पास आ पहुँचे', 'मेरे पास आ पहुँचे', eyes='wide'), CHN(760, 1000, .6, hop=True), SHR(420, 1000, .7, face=1, walk=True,
  move=(T('दोनों मेरे पास आ पहुँचे'), T('दोनों मेरे पास आ पहुँचे') + 2.5, -200, 420)))
tcb = T('चिंटू बोला, महाराज, वो')
S(tcb - .2, WELL, CHN(880, 1000, .7, arms='point', talk=[sp('चिंटू बोला, महाराज, वो', 'देखिए, नीचे')]), SHR(450, 1000, .75, face=1, brow=1),
  bubbles=[B('वो इसी कुएँ में छिपा है!', 700, 300, T('वो इसी कुएँ'), E('कुएँ में छिपा है') + .6, (.2, 1))])
tpj = T('शेर ने मेरी मुंडेर पर पंजे')
S(tpj - .2, WELL, SHR(1000, 960, .8, face=1, brow=1, walk=True, move=(tpj, tpj + 2, 500, 900)), CHN(560, 1000, .6, eyes='happy'), push=(1.1, 1.2), focus=(1050, 650))
tpc = T('उसे अपनी ही परछाईं')
S(T('मेरे जादुई पानी में, उसे', 2) - .2, JHK(who='sher', angry=True), push=(1.0, 1.08), focus=(960, 560))
S(T('एक ग़ुस्से वाला शेर') - .2, JHK(who='sher', angry=True, ripple=.5), push=(1.15, 1.25), focus=(960, 520))
tzd = T('भासुरक ज़ोर से दहाड़ा')
S(tzd - .2, WELL, SHR(1000, 960, .8, face=1, roar=True, eyes='wide', brow=1), after=roars(1300, 560, 1), push=(1.2, 1.3), focus=(1100, 600))
tgn = T('और मैंने भी, अपनी गूँज')
S(tgn - .2, KJ('day', [(tgn, E('जवाब दे दिया'))], glow=1.0, eyes='wide'), push=(1.5, 1.6), focus=WF,
  after=many(roars(1220, 680, 1), roars(1220, 680, -1), pop(tgn + 1.0, 'गूँज!', 1220, 330, 120, '#3A7EC8', 1.6)))
S(T('शेर को लगा, नीचे') - .2, JHK(who='sher', angry=True, roar=True, echo=1, ripple=1), push=(1.1, 1.2), focus=(960, 560))
tch = T('उसने आव देखा न ताव')
S(tch - .2, WELL, Fn(lambda c, t: sher(c, lerp(900, 1220, ease(K(t, tch + .8, .9))), lerp(960, 560, math.sin(math.pi * min(1, K(t, tch + .8, 1.2)))) if t < tch + 2.0 else -999,
                                       .8, t, face=1, roar=True, eyes='wide', brow=1)), CHN(560, 1000, .6, eyes='wide', mouth='o'), push=(1.0, 1.05))
tcp = T('छपाक')
S(tcp - .3, WELL, CHN(560, 1000, .6, eyes='wide', mouth='o'), after=many(big_splash(tcp, 1220, 660), pop(tcp, 'छपाक!', 1100, 380, 160, '#3A7EC8', 1.6)),
  push=(1.0, 1.06), focus=(1100, 650))
S(T('मेरा ठंडा पानी चारों') - .2, ANDAR(peek=False, splash_t=T('मेरा ठंडा पानी चारों') - .2, shiver=False), push=(1.0, 1.06))
tpk2 = T('पंचतंत्र की पुरानी कहानी में')
S(tpk2 - .2, W('eve', 'पंचतंत्र की पुरानी कहानी में', 'मुझे दया आ गई', mouth=None), push=(1.4, 1.5), focus=WF,
  after=lambda c, t: dtext(c, 'पुरानी कहानी', 1220, 430, 64, SERIF, '#7A3AA8', 'center', 230, wght=700))
tdy = T('पर मुझे दया आ गई')
S(T('मैंने अपने पानी को') - .2, ANDAR(peek=False, shiver=False), after=sparkles(960, 860, 300, '#E8FAFF'), push=(1.0, 1.06), focus=(900, 760))
S(tdy - .2, W('day', 'पर मुझे दया आ गई', 'कमर तक रहने दिया', glow=.8, eyes='happy'), push=(1.5, 1.6), focus=WF, after=hearts(1220, 380, 200))
S(T('शेर भीगा हुआ') - .2, ANDAR(peek=False), push=(1.0, 1.06), focus=(900, 700))
tuc = T('ऊपर से चिंटू ने झाँका')
S(tuc - .2, ANDAR(peek=True), push=(1.0, 1.06), focus=(960, 400),
  bubbles=[B('मिल गया दूसरा शेर?', 1400, 330, T('महाराज, मिल गया'), E('मिल गया दूसरा शेर') + 1.0, (-.6, -1))])

# =================================================================== 6. pride broken
c6 = CH('घमंड टूट गया') + 1.4
S(c6, ANDAR(peek=True), push=(1.4, 1.5), focus=(900, 760), after=pop(c6 + 1.2, 'म्याऊँ...', 1300, 520, 90, '#7A3AA8', 2.0))
tbn2 = T('मुझे बाहर निकालो, प्लीज़')
S(tbn2 - .2, ANDAR(peek=True), push=(1.4, 1.5), focus=(900, 760),
  bubbles=[B('बाहर निकालो, प्लीज़!', 1350, 520, tbn2, E('मुझे बाहर निकालो, प्लीज़') + .8, (-.6, 1))])
tbl = T('चिंटू ने सब जानवरों को')
S(tbl - .2, WELL, CHN(1220, KUAN_RIM, .55, arms='wave', talk=[(tbl, tbl + 2)]), HAT(420, 1000, .7, walk=True, move=(tbl + .5, tbl + 4, -400, 420)),
  BAN(860, 1000, .55, face=1, walk=True, move=(tbl + 1, tbl + 4.5, -200, 860)), HIR(1650, 1000, .6, face=-1, move=(tbl + 1.5, tbl + 5, 2200, 1650)))
thd2 = T('हाथी दादा बोले, भासुरक')
S(thd2 - .2, WELL, HAT(700, 1060, 1.05, talk=[sp('हाथी दादा बोले, भासुरक', 'शर्त पर')]), CHN(1220, KUAN_RIM, .55), push=(1.0, 1.05), focus=(900, 600),
  bubbles=[B('एक शर्त पर!', 400, 260, T('पर एक शर्त पर'), E('पर एक शर्त पर') + .8, (.5, 1))])
tab = T('आज के बाद, बेवजह')
S(tab - .2, WELL, HAT(700, 1060, 1.05, trunk='up', talk=[sp('आज के बाद, बेवजह', 'चले जाओगे')]), push=(1.0, 1.05), focus=(900, 600))
S(T('और ये जंगल छोड़') - .2, WELL, HAT(500, 1000, .75, talk=[sp('और ये जंगल छोड़', 'चले जाओगे')]), CHN(1220, KUAN_RIM, .55, eyes='wide'),
  after=thought(lambda c, t: (pahad(c, t, hut=False)), 1450, 330, 220, -1, 1))
S(T('शेर ने सिर झुका लिया') - .2, ANDAR(peek=False), push=(1.6, 1.7), focus=(860, 700))
tmg2 = T('मान गया, मान गया')
S(tmg2 - .2, ANDAR(peek=True), push=(1.3, 1.4), focus=(900, 700),
  bubbles=[B('मान गया! मान गया!', 1350, 540, tmg2, E('बस बाहर निकालो') + .6, (-.6, 1))])
tsd = T('हाथी दादा ने अपनी लंबी')
S(tsd - .2, WELL, HAT(800, 1000, .8, trunk='reach', kwf=lambda t: dict(reach=lerp(0, 120, K(t, tsd, 2)))), CHN(1500, 1000, .55, eyes='wide'), push=(1.0, 1.06), focus=(1000, 650))
S(T('और भीगे हुए शेर को') - .2, ANDAR(peek=False, kwf=None) if False else (lambda c, t: kuan_andar(c, t, peek=False, trunk=min(1, K(t, T('और भीगे हुए शेर को') - .2, 1.5)))),
  push=(1.0, 1.05))
tbk = T('बाहर खींच लिया')
S(tbk - .2, WELL, HAT(560, 1000, .75, trunk='up', eyes='happy'), SHR(1500, 1000, .75, face=-1, eyes='half', mouth='sad', move=(tbk, tbk + 1.2, 1220, 1500, 600, 1000)),
  after=many(burst(tbk, 1220, 650, 1.4, 400), pop(tbk + .3, 'उफ़्फ़!', 1500, 380, 100, '#3A7EC8', 1.4)))
tpm = T('शेर ने एक बार पीछे')
S(tpm - .2, WELL_E, SHR(1200, 1060, 1.3, face=1, eyes='half', mouth='sad'), push=(1.0, 1.05), focus=(1250, 600))
tdp = T('और फिर चुपचाप दूर')
S(tdp - .2, PAHAD, SHR(900, 1000, .5, face=1, walk=True, move=(tdp, tdp + 6, 500, 1500), eyes='half', mouth='sad'), push=(1.0, 1.06))
S(T('कभी वापस नहीं आया') - .2, PAHAD, SHR(1500, 900, .3, face=1, walk=True, move=(T('कभी वापस नहीं आया'), T('कभी वापस नहीं आया') + 4, 1400, 1800), eyes='half'), after=pop(T('कभी वापस नहीं आया'), 'टाटा!', 960, 380, 110, '#2E8A3E', 2.0), push=(1.3, 1.4), focus=(1400, 700))

# =================================================================== 7. celebration
c7 = CH('जंगल में जश्न') + 1.4
S(c7, WELL_N, HAT(450, 1000, .7, trunk='up', eyes='happy'), BAN(800, 1000, .6, face=1, hop=True, eyes='happy', mouth='grin'), HIR(1600, 1000, .6, face=-1, hop=True, eyes='happy'), after=many(petals(c7), sparkles(1220, 600, 260)), push=(1.0, 1.06))
tdh = T('बंदरों ने ढोल बजाया')
S(tdh - .2, WELL_N, BAN(700, 1000, .7, face=1, hop=True, eyes='happy', mouth='grin'), Fn(lambda c, t: dhol(c, 880, 980, .9, t)),
  Fn(lambda c, t: [chidiya(c, 1350 + k * 140, 300 + 30 * math.sin(t * 3 + k), .7, t, talk=True, fly=True, face=-1) for k in range(3)]),
  after=many(lambda c, t: singing_notes(c, t, 1400, 260, 4), pop(tdh + .2, 'धिन धिन धा!', 700, 300, 90, '#E8602A', 1.6)))
S(T('हिरन नाचे') - .2, WELL_N, HIR(800, 1000, .7, face=1, jump=True, eyes='happy', hop=True), HIR(1600, 1000, .65, face=-1, eyes='happy', hop=True, horns=True), after=petals(T('हिरन नाचे')))
tkd = T('और सबने चिंटू को कंधे')
S(tkd - .2, WELL_N, HAT(800, 1000, .85, eyes='happy', trunk='up'), CHN(800 + 250 * .85 * 0 + 60, 1000 - 460 * .85, .55, eyes='happy', mouth='grin', arms='up', hop=True),
  BAN(1500, 1000, .6, face=-1, eyes='happy', mouth='grin', hop=True), after=many(sparkles(870, 500, 220), petals(tkd)))
tgl = T('चिंटू की माँ ने उसे गले')
S(tgl - .2, WELL_N, MAA(860, 1060, 1.2, face=1, eyes='happy'), CHN(1120, 1060, 1.1, face=-1, eyes='happy', mouth='grin'), after=hearts(1000, 450, 200), push=(1.0, 1.05), focus=(1000, 600))
tcm = T('मेरे पानी पर चाँद')
S(tcm - .2, W('night', 'मेरे पानी पर चाँद', 'मुस्कुरा रहा था', glow=.8, eyes='happy'), push=(1.3, 1.45), focus=(1220, 600))
S(T('ये कहानी पंचतंत्र से') - .2, WELL, CHN(700, 1000, .7, eyes='happy'), MAA(450, 1000, .7, eyes='happy'), HAT(1650, 1000, .6, face=-1), push=(1.0, 1.04))
S(T('इस कहानी की पहली सीख') - .2, WELL, CHN(900, 1060, 1.35, eyes='happy', mouth='smile', arms='point'), after=bulb(1400, 330), push=(1.0, 1.05), focus=(900, 600))
S(T('दूसरी सीख') - .2, ANDAR(peek=False), push=(1.3, 1.4), focus=(900, 720))
S(T('और तीसरी सीख') - .2, WELL, CHN(900, 1060, 1.35, eyes='dot', arms='hip', brow=.5), after=sparkles(900, 400, 220), push=(1.0, 1.05), focus=(900, 600))
S(T('अब तुम बताओ') - .2, W('day', 'अब तुम बताओ', 'ज़रूर बताना', glow=.4), push=(1.5, 1.6), focus=WF)
S(T('ऐसी ही और कहानियों') - .2, WELL, CHN(650, 1000, .7, eyes='happy', mouth='grin', arms='wave'), MAA(420, 1000, .7, eyes='happy'), HAT(1650, 1000, .6, face=-1, eyes='happy'), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('चतुर खरगोश और घमंडी शेर की') + .2, CH('घमंडी शेर भासुरक') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#F4E6C8', 170 * a, blur=80))
        dtext(c, 'कुएँ दादा सुनाते हैं', 960, 360, 50, SERIF, '#9A6A10', 'center', 255 * a, wght=700)
        dtext(c, 'चतुर खरगोश', 960, 540, 150, SERIF, '#2E8A3E', 'center', 255 * a, wght=700)
        dtext(c, 'और घमंडी शेर', 960, 730, 150, SERIF, '#B3262A', 'center', 255 * a, wght=700)
    statement(c, t, T('उसका नाम था, भासुरक') + .2, T('भासुरक बहुत ताक़तवर था') - .3, 'भासुरक शेर', y=200, size=70)
    statement(c, t, T('उसका नाम था, चिंटू') + .2, T('चिंटू की माँ की आँखों') - .3, 'चिंटू खरगोश', y=200, size=70)
    statement(c, t, T('ये कहानी पंचतंत्र से') + .2, T('इस कहानी की पहली सीख') - .3, 'पंचतंत्र की कहानी', sub='श्रेय: विष्णु शर्मा', y=200, size=70)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'बुद्धि, ताक़त से बड़ी', y=200, size=66)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'घमंड ख़ुद को धोखा देता है', y=200, size=60)
    statement(c, t, T('और तीसरी सीख') + .2, T('अब तुम बताओ') - .3, 'डरो नहीं, ठंडे दिमाग़ से सोचो', y=200, size=58)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'तुम कौन सी तरकीब लगाते?', sub='मम्मी पापा को बताइए', y=200, size=60)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('अरे रुको रुको'))],
                  pulse=[(T('उसने आव देखा न ताव'), T('मेरा ठंडा पानी चारों'))],
                  hits=[T('और ज़ोर से दहाड़ा'), T('छपाक'), T('ठीक है, पर याद रखना')],
                  drops=[(T('अरे रुको रुको') - .2, T('अरे रुको रुको') + 1.2)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
