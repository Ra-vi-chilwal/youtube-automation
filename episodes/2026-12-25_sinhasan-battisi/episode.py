"""सिंहासन बत्तीसी | कहानी 1: बोलने वाली पुतली — the cowherd boy's wise mound, king Bhoj digs up Vikramaditya's golden throne,
the first putli (रत्नमंजरी) comes alive and tells how Indra gave Vikram the throne (Rambha vs Urvashi, the bee in the garland).
Narration: a storyteller who talks to the kids and asks them questions. 100% cartoon (tools/cartoon.py)."""
import sys, os, math, random
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _grad, _stars
from doc import text as dtext, SERIF

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'चरवाहे का टीला': 'जादुई टीला', 'राजा भोज टीले पर': 'टीले के नीचे क्या?', 'ज़मीन के नीचे सिंहासन': 'सोने का सिंहासन',
    'पहली पुतली बोली': 'रुको राजा!', 'इंद्र की सभा का फ़ैसला': 'कौन सबसे अच्छा नाचे?', 'बड़ा दिल': 'सच्चा राजा कौन?'})
def sp(a, b=None, n=1): return (T(a), E(b or a, n))
G = 1010
CU = 1330          # close-up feet (below the frame)

# ---------------------------------------------------------------- scene builder
class X:
    """one actor: talk=[(a,b)], move=(t0,t1,x0,x1), laugh, tear, smoke; hold(c,hx,hy,s,t) prop in the right hand; jump=(t0) hop"""
    def __init__(self, spec, x, y, s, talk=(), move=None, laugh=False, tear=False, smoke=False, hold=None, arm='hold', ymove=None, clap=False, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.laugh, self.tear, self.smoke = spec, x, y, s, talk, move, laugh, tear, smoke
        self.hold, self.arm, self.ymove, self.clap, self.kw = hold, arm, ymove, clap, kw
    def draw(self, c, t):
        x = self.x; y = self.y; walking = False; kw = dict(self.kw)
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.ymove:
            t0, t1, y0, y1 = self.ymove; k = K(t, t0, t1 - t0); y = lerp(y0, y1, ease(k))
        if self.laugh:
            kw.setdefault('eyes', 'closed'); kw.setdefault('mouth', 'open'); y -= 8 * self.s * abs(math.sin(t * 9))
        if self.clap:
            k = .5 + .5 * math.sin(t * 14); kw['arms'] = (('down', 'gesture', k), ('down', 'gesture', k))
        talking = any(a <= t <= b for a, b in self.talk)
        kw.setdefault('phase', self.x * .01)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking, **kw)
        f = kw.get('face', 0)
        if self.tear: tears(c, x, y, self.s, t, f)
        if self.smoke: smoke_ears(c, x, y, self.s, t, f)
        if self.hold:
            hx_, hy_ = {'present': (208, -338), 'hold': (44, -214), 'chin': (62, -322), 'gesture': (152, -352), 'hat': (104, -482)}[self.arm]
            self.hold(c, x + hx_ * self.s, y + hy_ * self.s, self.s, t)

class F:
    def __init__(self, fn): self.fn = fn
    def draw(self, c, t): self.fn(c, t)

class P:
    """the living putli: path=(t0,t1,(x0,y0,s0),(x1,y1,s1)) flies along an arc"""
    def __init__(self, x, y, s, talk=(), path=None, **kw): self.x, self.y, self.s, self.talk, self.path, self.kw = x, y, s, talk, path, kw
    def draw(self, c, t):
        x, y, s = self.x, self.y, self.s
        if self.path:
            t0, t1, a, b = self.path; k = K(t, t0, t1 - t0); e = ease(k)
            x, y, s = lerp(a[0], b[0], e), lerp(a[1], b[1], e) - 200 * math.sin(math.pi * k), lerp(a[2], b[2], e)
            if k <= 0 and a[2] < .2: return
        putli(c, x, y, s, t, talk=any(a_ <= t <= b_ for a_, b_ in self.talk), **self.kw)

class Th:
    """the throne: rise=(t0,t1,dy) comes up out of the ground; gone=(t0) first putli leaves at t0, back=(t1) comes back"""
    def __init__(self, x, y, s, glow=0.0, gone=None, back=None, lit=None, rise=None, mud=0.0):
        self.x, self.y, self.s, self.glow, self.gone, self.back, self.lit, self.rise, self.mud = x, y, s, glow, gone, back, lit, rise, mud
    def draw(self, c, t):
        y = self.y; mud = self.mud
        if self.rise:
            t0, t1, dy = self.rise; k = K(t, t0, t1 - t0); y = self.y + dy * (1 - ease(k))
        gone = self.gone is not None and t >= self.gone and not (self.back is not None and t >= self.back)
        lit = 0.0
        if self.lit is not None: lit = max(0.0, min(1.0, (t - self.lit) / .5))
        if self.back is not None and t >= self.back: lit = max(0.0, 1 - (t - self.back) / 1.5)
        simhasan(c, self.x, y, self.s, t, glow=self.glow, first_gone=gone, first_lit=lit, mud=mud)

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

# ---------------------------------------------------------------- effects
def pop(t0, txt, x, y, size=90, col='#D94F4A', dur=1.0):
    def f(c, t):
        if t0 <= t <= t0 + dur:
            k = min(1, (t - t0) / .18); dtext(c, txt, x, y, size * (.6 + .4 * k), SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
    return f
def many(*fs):
    def f(c, t):
        for g in fs: g(c, t)
    return f
def bulb(x, y):
    def f(c, t):
        c.drawCircle(x, y, 60, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=26)); circ(c, x, y, 34, '#FFF2A0', 3); rect(c, x - 14, y + 32, x + 14, y + 52, '#9A9AA8', 2.5, r=3)
    return f
def qmarks(x, y, r=150, col='#F2C84A'):
    def f(c, t):
        for k in range(3):
            a = t * 1.6 + k * 2.1; dtext(c, '?', x + r * math.cos(a), y + r * .45 * math.sin(a), 140, SERIF, col, 'center', 230, wght=700)
    return f
def thought(x, y, r, inner, tail=(-1, 1), bg='#FFF2D0'):
    def f(c, t):
        circ(c, x, y, r, '#FFFDF6', 6); circ(c, x + tail[0] * (r + 40), y + tail[1] * (r + 30), 26, '#FFFDF6', 4); circ(c, x + tail[0] * (r + 80), y + tail[1] * (r + 70), 15, '#FFFDF6', 3)
        c.save(); c.clipPath(skia.Path().addCircle(x, y, r - 6), doAntiAlias=True); c.drawRect(skia.Rect(x - r, y - r, x + r, y + r), fp(bg)); inner(c, t); c.restore()
    return f
def sparkle(x, y, r=170, col='#FFF6C8'):
    return lambda c, t: sparkles_around(c, t, x, y, r, r * .7, 8, col, 16)
def burst(t0, x, y, r=600, dur=1.8): return lambda c, t: magic_burst(c, t, t0, x, y, dur=dur, r=r, col='#FFF2A0')
def glow(x, y, r=300, col='#FFE070', a=150): return lambda c, t: c.drawCircle(x, y, r, fp(col, a + 40 * math.sin(t * 3), blur=r * .3))
def notes(x, y, col='#E8602A'):
    def f(c, t):
        for k in range(4):
            ph = (t * .6 + k / 4) % 1; dtext(c, '♪', x + 160 * math.sin(k * 2 + ph * 3), y - 200 * ph, 70, SERIF, col, 'center', 255 * (1 - ph), wght=700)
    return f
def petals(t0=0.0): return lambda c, t: phool_barsat(c, t, t0, 46, 5, 1080)
def bees(x, y, s=1.0, k=0): return lambda c, t: bhanwra(c, x, y, s, t, k)
def swirl(c, t):
    for k in range(6):
        r = 60 + ((t * 220 + k * 90) % 540); c.drawCircle(960, 540, r, ink(14, '#F2C84A', max(0, 200 - r / 3)))

# ---------------------------------------------------------------- sets
def khet(c, t): tila_khet(c, t)
def khet_glow(c, t): tila_khet(c, t, glow=.35 + .15 * math.sin(t * 3))
def khet_dug(c, t): tila_khet(c, t, dug=1.0)
def khet_shine(c, t): tila_khet(c, t, dug=1.0, glow=1.0)
def khet_empty(c, t): tila_khet(c, t, dug=1.0, mound=False, cows=False)
def gaon(c, t): village(c, t)
def court(c, t): darbar(c, t)
def aangan(c, t): mahal_aangan(c, t)
def aangan_fest(c, t): mahal_aangan(c, t); toran(c, 130); toran(c, 180, '#E8457A')
def terrace(c, t): palace_terrace(c, t)
def sabha(c, t): indra_sabha(c, t)
def sky(c, t):
    _grad(c, '#7AB8F0', '#FCE8F4', 0, 1080)
    for k in range(7): cloud(c, (k * 330 - t * 120) % 2300 - 200, 300 + 120 * (k % 3) * 1.6, 1.2 + .3 * (k % 2), '#FFFFFF', 230)
def hut(c, t): jhopdi(c, t)
def hut_rain(c, t): jhopdi(c, t); rain(c, t)
def dark_q(c, t): _grad(c, '#2A1A40', '#5A3A6A', 0, 1080); _stars(c, t, n=50, y1=1000)
def mound_pos(): return (960, 700)          # Chandu sits on top of the mound
CH_MOUND = (960, 712)

TH = (620, 1010, .85)                       # throne position in the palace scenes
SLOT = (TH[0] - 360 * TH[2], TH[1] - 4 * TH[2])
def throne(**k): return Th(*TH, **k)
def cows_row(c, t):
    for k in range(5): cow(c, 980 + k * 170, 1000 - 20 * (k % 2), .38, t + k, col=('#F2F0E8', '#D8A878')[k % 2])
def court_people(c, t, scared=0.0):
    for k, (sp_, x) in enumerate(((COURTIER, 1240), (COURTIER2, 1420), (MANTRI, 1600), (SOLDIER, 1780))):
        actor(c, x + 60 * scared, G - 10, .52, sp_, t, face=-.4, eyes='wide' if scared else 'dot', mouth='o' if scared else 'smile', phase=k,
              arms=('hat', 'hat') if scared else ('down', 'down'))
def dancers(c, t, r_stop=None, u_calm=False):
    for k, (sp_, x) in enumerate(((RAMBHA, 760), (URVASHI, 1120))):
        stop = (k == 0 and r_stop is not None and t >= r_stop)
        ph = t * 4 + k * 1.6; a1 = .5 + .5 * math.sin(ph)
        arms = (('hat', 'gesture', a1), ('gesture', 'hat', a1)) if not stop else ('hat', 'hat')
        yb = -12 * abs(math.sin(ph)) if not stop else 0
        dx = 30 * math.sin(ph * .5) if not stop else 0
        eyes = 'closed' if (k == 1 and u_calm) else ('wide' if stop else 'dot')
        actor(c, x + dx, G + yb, .6, sp_, t, face=.3 * (1 if k == 0 else -1), arms=arms, eyes=eyes, mouth='o' if stop else 'smile', phase=k)
def vikram_jhopdi(c, t): pass

# =================================================================== cold open
t0 = 0.0
S(0.0, aangan_fest, throne(glow=.5), X(BHOJ, 1500, G, .62, face=-.4, move=(.2, 3.0, 1650, 1150)), push=(1.0, 1.08), focus=(900, 600))
tl = T('एक सुनहरी पुतली खिलखिलाकर')
S(tl - .2, aangan_fest, throne(glow=.5, lit=tl), push=(1.5, 1.7), focus=(SLOT[0] + 60, SLOT[1] - 60), after=pop(tl + .3, 'हा हा हा!', 400, 650, 90, '#FFD600', 2.4))
tr = T('रुको राजा! इस सिंहासन')
S(tr - .2, aangan_fest, throne(glow=.6, gone=tr - .2), P(0, 0, .5, talk=[sp('रुको राजा! इस सिंहासन', 'नहीं बैठ सकते')], path=(tr - .2, tr + 1.0, (SLOT[0], SLOT[1], .15), (1000, G, .5))),
  X(BHOJ, 1350, G, .62, face=-.4, eyes='wide', mouth='o', arms=('hat', 'down')), after=burst(tr - .2, SLOT[0], SLOT[1] - 50, 400),
  bubbles=[B('रुको राजा!', 1000, 160, (0, 1), 'रुको राजा! इस सिंहासन', 'नहीं बैठ सकते')])
S(T('अरे बच्चों, पुतली बोल') - .2, dark_q, P(960, 900, .6, eyes='wide', mouth='smile'), after=qmarks(960, 380, 380))
S(T('चलो, शुरू से सुनते हैं') - .2, khet, push=(1.0, 1.1), focus=(960, 650))

# =================================================================== 1. the cowherd's mound
t1 = CH('चरवाहे का टीला') + 1.4
S(t1 - .2, terrace, X(BHOJ, 960, G, .66, face=0, mouth='smile', arms=('down', 'gesture')), X(SOLDIER, 1500, G, .58, face=-.3), X(MANTRI, 520, G, .6, face=.3))
S(T('नगर के बाहर हरे भरे') - .2, khet, push=(1.0, 1.1), focus=(960, 700))
tc = T('वहाँ रोज़ एक चरवाहा')
S(tc - .2, khet, X(CHANDU, 0, G, .42, face=.4, move=(tc, tc + 4.0, 200, 640), hold=lambda c, x, y, s, t: lathi(c, x, y, s)), F(lambda c, t: bachhda(c, 380 + 300 * K(t, tc, 4.0), 1000, 1, t, walk=True)))
S(T('उसका नाम था चंदू') - .2, khet, X(CHANDU, 960, CU, 1.3, face=.1, arms=('down', 'hat'), mouth='open'), bubbles=[B('मैं चंदू!', 1450, 420, (-1, .6), 'उसका नाम था चंदू')])
tb = T('चंदू बहुत भोला था')
S(tb - .2, khet, X(CHANDU, 0, G, .42, face=.5, move=(tb, tb + 3.5, 400, 1300), laugh=True, arms=('hat', 'down')), F(lambda c, t: titli(c, 500 + 900 * K(t, tb, 3.5) + 120, 680, t)))
S(T('पर एक अजीब बात थी') - .2, khet, X(CHANDU, 600, G, .42, face=.4, eyes='wide'), after=qmarks(960, 520, 200), push=(1.0, 1.12), focus=(960, 700))
tm = T('जैसे ही चंदू उस टीले पर बैठता')
S(tm - .2, khet_glow, X(CHANDU, CH_MOUND[0], CH_MOUND[1], .42, face=0, ymove=(tm, tm + .8, G, CH_MOUND[1]), eyes='closed'), after=many(burst(tm + 1.0, 960, 540, 500), sparkle(960, 560, 200)))
S(T('और वो किसी बड़े न्यायाधीश') - .2, khet_glow, X(CHANDU, 960, 1390, 1.4, face=0, arms=('chin', 'down'), brow=.4, mouth='smile'),
  before=glow(960, 500, 420), after=sparkle(960, 420, 360))
tk = T('एक दिन दो किसान लड़ते')
S(tk - .2, khet, X(CHANDU, *CH_MOUND, .42, face=0), X(RAMU_K, 0, G, .62, face=.4, smoke=True, move=(tk, tk + 2.5, -100, 520)),
  X(SHYAMU_K, 0, G, .62, face=-.4, smoke=True, move=(tk, tk + 2.5, 2000, 1400)), F(lambda c, t: bachhda(c, 960, 1040, 1, t)))
S(T('रामू बोला, ये बछड़ा मेरा') - .2, khet, X(RAMU_K, 960, CU, 1.4, face=.1, brow=-.5, arms=('down', 'gesture'), talk=[sp('रामू बोला, ये बछड़ा मेरा')]),
  bubbles=[B('बछड़ा मेरा है!', 960, 150, (0, 1), 'रामू बोला, ये बछड़ा मेरा')])
S(T('श्यामू बोला, नहीं') - .2, khet, X(SHYAMU_K, 960, CU, 1.4, face=-.1, brow=-.5, arms=('gesture', 'down'), talk=[sp('श्यामू बोला, नहीं', 'बछड़ा मेरा है', 2)]),
  bubbles=[B('नहीं, मेरा है!', 960, 150, (0, 1), 'श्यामू बोला, नहीं')])
S(T('चंदू टीले पर बैठा और बोला') - .2, khet_glow, X(CHANDU, *CH_MOUND, .42, face=0, arms=('down', 'gesture'), talk=[sp('चंदू टीले पर बैठा और बोला', 'बछड़े को छोड़ दो')]),
  X(RAMU_K, 520, G, .62, face=.4), X(SHYAMU_K, 1400, G, .62, face=-.4), F(lambda c, t: (cow(c, 260, 1000, .45, t), cow(c, 1700, 1000, .45, t + 1, col='#D8A878'))),
  bubbles=[B('बछड़े को छोड़ दो!', 960, 170, (0, 1), 'और बछड़े को छोड़ दो')])
tbd = T('बछड़ा दौड़ा')
S(tbd - .2, khet, F(lambda c, t: (cow(c, 260, 1000, .45, t), cow(c, 1700, 1000, .45, t + 1, col='#D8A878'),
                                   bachhda(c, lerp(960, 560, ease(K(t, tbd, 2.0))), 1040, -1 if False else 1, t, walk=K(t, tbd, 2.0) < 1))),
  X(RAMU_K, 760, G, .62, face=.4, eyes='wide', mouth='o'), X(SHYAMU_K, 1400, G, .62, face=-.4, eyes='wide', mouth='o'), after=(lambda c, t: heart_icon(c, 420, 760, 1.4) if t > tbd + 2.2 else None))
S(T('चंदू बोला, बछड़ा अपनी माँ') - .2, khet_glow, X(CHANDU, 960, 1390, 1.4, face=0, arms=('down', 'gesture'), talk=[sp('चंदू बोला, बछड़ा अपनी माँ', 'बछड़ा रामू का है')]),
  before=glow(960, 500, 420), bubbles=[B('बछड़ा रामू का!', 960, 150, (0, 1), 'बछड़ा रामू का है')])
S(T('श्यामू शरमा गया') - .2, khet, X(SHYAMU_K, 1150, G, .7, face=-.6, eyes='closed', mouth='flat', arms=('chin', 'chin')), X(RAMU_K, 760, G, .7, face=.4, mouth='smile'),
  F(lambda c, t: bachhda(c, 420, 1000, 1, t)), push=(1.0, 1.1), focus=(960, 700))
S(T('सब लोग ताली बजाने') - .2, khet, X(CHANDU, *CH_MOUND, .42, laugh=True), *[X(sp_, x, G, .58, face=.2 * (1 if x < 960 else -1), clap=True, laugh=True)
  for sp_, x in ((FARMER, 300), (WOMAN, 560), (RAMU_K, 760), (KISAN, 1200), (DADI, 1420), (SHYAMU_K, 1650))], after=notes(960, 400))
tu = T('पर टीले से उतरते ही')
S(tu - .2, khet, X(CHANDU, 0, G, .42, face=.5, move=(tu + .5, tu + 5.0, 960, 1500), ymove=(tu, tu + .6, CH_MOUND[1], G), laugh=True, arms=('hat', 'hat')),
  F(lambda c, t: titli(c, 1100 + 500 * K(t, tu + .5, 4.5), 700, t, '#5AB4E8')))

# =================================================================== 2. king Bhoj on the mound
t2 = CH('राजा भोज टीले पर') + 1.4
S(t2 - .2, gaon, X(WOMAN, 700, G, .6, face=.4, talk=[(t2, t2 + 2)]), X(FARMER, 1000, G, .62, face=-.3, eyes='wide', mouth='o'), X(DADI, 1250, G, .58, face=-.4, laugh=True),
  bubbles=[('चंदू का न्याय!', 760, 230, (0, 1), t2, t2 + 3)])
S(T('ये बात राजा भोज तक') - .2, court, X(BHOJ, 1510, 760, .62, face=-.4), X(MANTRI, 760, G, .66, face=.4, arms=('down', 'gesture'), talk=[sp('ये बात राजा भोज तक', 'तक पहुँची')]))
def th_chandu(c, t): actor(c, 1350, 620, .45, CHANDU, t, face=0, mouth='smile')
S(T('राजा ने सोचा') - .2, court, X(BHOJ, 700, CU, 1.4, face=.2, arms=('down', 'chin'), brow=.3, talk=[sp('एक छोटा सा चरवाहा', 'ख़ुद देखूँगा')]),
  after=thought(1350, 420, 240, th_chandu))
tw = T('राजा भोज अपने मंत्री के साथ')
S(tw - .2, khet, X(BHOJ, 0, G, .62, face=.4, move=(tw, tw + 4, 100, 700)), X(MANTRI, 0, G, .6, face=.4, move=(tw, tw + 4, -150, 450)), X(CHANDU, *CH_MOUND, .42, face=-.3))
S(T('उन्होंने चंदू से कुछ मुश्किल') - .2, khet, X(BHOJ, 560, G, .64, face=.4, arms=('down', 'gesture'), talk=[sp('उन्होंने चंदू से कुछ मुश्किल', 'सवाल पूछे')]),
  X(MANTRI, 320, G, .6, face=.4), X(CHANDU, *CH_MOUND, .42, face=-.3), after=qmarks(960, 450, 140))
S(T('चंदू टीले पर बैठा था, और उसने') - .2, khet_glow, X(CHANDU, *CH_MOUND, .42, face=-.3, arms=('chin', 'gesture'), talk=[sp('चंदू टीले पर बैठा था, और उसने', 'बोल रहा हो')]),
  X(BHOJ, 560, G, .64, face=.4, eyes='wide'), after=bulb(960, 420))
S(T('राजा हैरान रह गए') - .2, khet, X(BHOJ, 960, CU, 1.4, face=0, eyes='wide', mouth='o', brow=1, arms=('hat', 'down')), after=pop(T('राजा हैरान रह गए') + .3, 'वाह!', 1400, 260, 120, '#FFD600', 1.6))
S(T('फिर राजा बोले, ज़रा मैं भी') - .2, khet, X(BHOJ, 760, G, .66, face=.4, arms=('down', 'gesture'), talk=[sp('फिर राजा बोले, ज़रा मैं भी', 'बैठकर देखूँ')]), X(CHANDU, *CH_MOUND, .42, face=-.3, laugh=True),
  bubbles=[B('मैं भी बैठूँ?', 700, 200, (0, 1), 'ज़रा मैं भी इस टीले पर')])
tbs = T('जैसे ही राजा टीले पर बैठे')
S(tbs - .2, khet_glow, X(BHOJ, 960, 712, .55, face=0, ymove=(tbs, tbs + .8, G, 712), eyes='closed', mouth='smile'), X(CHANDU, 1350, G, .42, face=-.4, eyes='wide', mouth='o'),
  after=many(burst(tbs + 1.0, 960, 450, 500), sparkle(960, 420, 220), bulb(1080, 250)))
S(T('राजा मुस्कुराए और बोले, मंत्री') - .2, khet_glow, X(BHOJ, 960, 712, .55, face=-.3, talk=[sp('राजा मुस्कुराए और बोले, मंत्री', 'नीचे कुछ है')], arms=('down', 'gesture')),
  X(MANTRI, 1400, G, .62, face=-.4, eyes='wide'))
S(T('ज़रूर इस टीले के नीचे') - .2, khet_glow, push=(1.4, 1.6), focus=(960, 760), after=qmarks(960, 600, 180))
S(T('खुदाई शुरू करो') - .2, khet, X(BHOJ, 960, CU, 1.4, face=0, arms=('down', 'present'), talk=[sp('खुदाई शुरू करो')], brow=-.3),
  bubbles=[B('खुदाई शुरू करो!', 960, 150, (0, 1), 'खुदाई शुरू करो')])
S(T('बताओ बच्चों, टीले के नीचे') - .2, dark_q, F(lambda c, t: tila_khet(c, t) if False else None),
  after=many(thought(560, 520, 220, lambda c, t: treasure_box(c, 560, 640, .8)), thought(1360, 520, 220, lambda c, t: glow_pot(c, 1360, 640, 1.0, t)), qmarks(960, 300, 200)))

# =================================================================== 3. the throne under the ground
t3 = CH('ज़मीन के नीचे सिंहासन') + 1.4
S(t3 - .2, khet, *[X(MAZDOOR, 0, G, .6, face=.4, move=(t3 + k * .4, t3 + 3 + k * .4, -200 - k * 200, 560 + k * 200), hold=kudal, arm='hold') for k in range(3)])
tkh = T('खट, खट, खट')
def digger(x, k): return X(MAZDOOR, x, G, .62, face=.4 if x < 960 else -.4, hold=lambda c, hx, hy, s, t: kudal(c, hx, hy, s, t, swing=True), arm='gesture', phase=k)
S(tkh - .2, khet, digger(560, 0), digger(1360, 1), digger(1600, 2),
  after=many(pop(tkh, 'खट!', 760, 420, 100), pop(tkh + .6, 'खट!', 1100, 360, 110), pop(tkh + 1.2, 'खट!', 960, 280, 130)))
S(T('मिट्टी हटती गई') - .2, khet_dug, digger(500, 0), digger(1420, 1), X(BHOJ, 1700, G, .62, face=-.4), push=(1.0, 1.1), focus=(960, 750))
ta = T('अचानक नीचे से सुनहरी')
S(ta - .2, khet_shine, X(MAZDOOR, 500, G, .62, face=.4, eyes='wide', mouth='o', arms=('hat', 'hat')), X(MAZDOOR, 1420, G, .62, face=-.4, eyes='wide', mouth='o', arms=('hat', 'hat')),
  after=burst(ta, 960, 800, 700))
S(T('सबकी आँखें चौंधिया') - .2, khet_shine, X(BHOJ, 1250, G, .66, face=-.4, eyes='closed', arms=('hat', 'down')), X(MANTRI, 1500, G, .62, face=-.4, eyes='closed', arms=('hat', 'hat')),
  X(CHANDU, 700, G, .42, face=.4, eyes='closed', arms=('hat', 'hat')))
tn = T('और ज़मीन के नीचे से निकला')
S(tn - .2, khet_empty, Th(960, 860, .62, glow=1.0, rise=(tn, tn + 3.0, 420), mud=.4), F(lambda c, t: (oval(c, 640, 830, 1280, 900, '#4A2E18', 5))),
  X(BHOJ, 1580, G, .62, face=-.4, eyes='wide', mouth='o'), X(CHANDU, 330, G, .42, face=.4, eyes='wide', mouth='o'), after=burst(tn + 2.6, 960, 560, 700))
S(T('उस पर हीरे, मोती') - .2, khet_empty, Th(960, 1010, .95, glow=.8), push=(1.3, 1.5), focus=(960, 700), after=sparkle(960, 700, 300, '#FFFFFF'))
S(T('और उसके चारों ओर खड़ी थीं') - .2, khet_empty, Th(960, 1010, .95, glow=.8), push=(1.0, 1.05), focus=(960, 650),
  after=lambda c, t: [twinkle(c, 960 + 400 * math.cos(k * .7 + t), 600 + 350 * math.sin(k * .7 + t), 20, '#FFFFFF', 200) for k in range(9)])
S(T('हर पुतली के हाथ में') - .2, khet_empty, Th(960, 1010, .95, glow=.6), push=(1.7, 1.9), focus=(960 - 270 * .95, 1010 - 260 * .95))
S(T('चंदू ताली बजाकर बोला') - .2, khet_empty, Th(560, 1010, .7, glow=.5), X(CHANDU, 1300, G + 100, .9, face=-.3, clap=True, laugh=True, talk=[sp('अरे वाह! इतनी सारी गुड़िया')]),
  bubbles=[B('इतनी सारी गुड़िया!', 1300, 200, (0, 1), 'अरे वाह! इतनी सारी गुड़िया')])
S(T('राजा भोज बहुत ख़ुश हुए') - .2, khet_empty, Th(560, 1010, .7, glow=.5), X(BHOJ, 1300, G, .7, face=-.3, laugh=True, arms=('hat', 'gesture')))
S(T('उन्होंने चंदू को इनाम में') - .2, khet_dug, X(CHANDU, 700, G, .45, face=.3, laugh=True, arms=('hat', 'hat'), ymove=None), X(BHOJ, 420, G, .64, face=.4, arms=('down', 'present')),
  F(cows_row), after=pop(T('दस नई गायें') + .2, '10 गायें!', 1300, 300, 110, '#FFD600', 1.8))
tp = T('और सिंहासन को धूमधाम से')
S(tp - .2, terrace, F(lambda c, t: simhasan(c, lerp(-300, 1300, ease(K(t, tp, 6.0))), 1010, .55, t, glow=.4)),
  X(SOLDIER, 0, G, .58, face=.4, move=(tp, tp + 4.5, 200, 900)), X(SERVANT, 0, G, .58, face=.4, move=(tp, tp + 4.5, -100, 600), hold=lambda c, x, y, s, t: dhol(c, x, y, s, t), arm='hold'),
  after=petals(tp))
S(T('पंडित जी बोले, महाराज') - .2, court, throne(glow=.3), X(PANDIT, 1200, G, .62, face=-.4, talk=[sp('पंडित जी बोले, महाराज', 'सिंहासन पर बैठिए')], arms=('down', 'gesture')),
  X(BHOJ, 1550, G, .64, face=-.4, mouth='smile'), bubbles=[B('शुभ घड़ी कल!', 1200, 200, (0, 1), 'कल सुबह शुभ घड़ी है')])

# =================================================================== 4. the first putli speaks
t4 = CH('पहली पुतली बोली') + 1.4
S(t4 - .2, aangan_fest, throne(glow=.5), F(lambda c, t: court_people(c, t)), push=(1.0, 1.06))
S(T('ढोल बजे, फूल बरसे') - .2, aangan_fest, X(SERVANT, 760, G, .64, face=.3, hold=lambda c, x, y, s, t: dhol(c, x, y, s, t), arm='hold', laugh=True),
  X(COURTIER2, 1150, G, .62, face=-.3, clap=True), after=many(petals(T('ढोल बजे, फूल बरसे')), notes(960, 380)))
tmk = T('राजा भोज मुकुट पहनकर')
S(tmk - .2, aangan_fest, throne(glow=.5), X(BHOJ, 0, G, .62, face=-.4, move=(tmk, tmk + 3.5, 1700, 1150)))
tps = T('जैसे ही उन्होंने पहली सीढ़ी')
S(tps - .2, aangan_fest, throne(glow=.6, lit=tps + 1.2), X(BHOJ, 1000, G, .7, face=-.5, arms=('down', 'down')), push=(1.25, 1.4), focus=(700, 760),
  after=pop(tps + 1.6, 'हा हा!', 420, 560, 100, '#FFD600', 1.6))
tf = T('फिर वो चमकी, और सिंहासन से')
S(tf - .2, aangan_fest, throne(glow=.8, gone=tf + .4, lit=tf - .4), P(0, 0, .5, path=(tf + .4, tf + 2.2, (SLOT[0], SLOT[1], .15), (1000, G, .55))),
  X(BHOJ, 1450, G, .64, face=-.4, eyes='wide', mouth='o', arms=('hat', 'hat')), after=burst(tf + .4, SLOT[0], SLOT[1] - 60, 500))
S(T('सारा दरबार डर के मारे') - .2, aangan_fest, throne(glow=.6, gone=0), P(860, G, .55), F(lambda c, t: court_people(c, t, scared=1.0)))
S(T('पुतली बोली, डरो मत') - .2, aangan_fest, P(960, CU, 1.3, talk=[sp('पुतली बोली, डरो मत', 'रत्नमंजरी')], arms=('down', 'gesture')),
  bubbles=[B('डरो मत!', 960, 150, (0, 1), 'पुतली बोली, डरो मत')])
def th_vikram(c, t): actor(c, 1350, 660, .5, VIKRAM, t, face=0, mouth='smile')
S(T('राजा भोज, ये सिंहासन राजा') - .2, aangan_fest, P(700, CU, 1.3, talk=[sp('राजा भोज, ये सिंहासन राजा', 'विक्रमादित्य का है')], arms=('down', 'gesture')),
  after=many(thought(1350, 440, 250, th_vikram), lambda c, t: dtext(c, 'विक्रमादित्य', 1350, 820, 64, SERIF, '#B3262A', 'center', 255, wght=700)))
S(T('इस पर वही बैठ सकता है') - .2, aangan_fest, P(960, CU, 1.3, talk=[sp('इस पर वही बैठ सकता है', 'बड़े दिल वाला हो')], arms=('gesture', 'gesture')),
  after=many(pop(T('जैसा बहादुर') , 'बहादुर', 380, 300, 80, '#E8602A', 9), pop(T('बुद्धिमान'), 'बुद्धिमान', 1540, 300, 80, '#2A7EC8', 8), pop(T('बड़े दिल वाला'), 'बड़ा दिल', 960, 1000, 80, '#E8457A', 6)))
S(T('क्या तुम उनके जैसे हो') - .2, aangan_fest, X(BHOJ, 960, CU, 1.4, face=0, eyes='wide', mouth='o', brow=1), after=qmarks(960, 300, 300))
S(T('राजा भोज ने सिर झुकाया') - .2, aangan_fest, throne(glow=.5, gone=0), P(900, G, .55), X(BHOJ, 1300, G, .66, face=-.5, arms=('down', 'chin'), eyes='closed',
  talk=[sp('देवी, पहले मुझे बताओ', 'कैसे थे')]), bubbles=[B('विक्रमादित्य कैसे थे?', 1300, 230, (0, 1), 'देवी, पहले मुझे बताओ', 'कैसे थे')])
S(T('पुतली मुस्कुराई और बोली, तो सुनो') - .2, dark_q, P(960, 920, .6, talk=[sp('पुतली मुस्कुराई और बोली, तो सुनो', 'कैसे मिला')]), before=swirl)

# =================================================================== 5. Indra's court
t5 = CH('इंद्र की सभा का फ़ैसला') + 1.4
S(t5 - .2, sabha, X(INDRA, 1600, 850, .58, face=-.3), push=(1.0, 1.1), focus=(960, 560))
S(T('वहाँ दो अप्सराएँ थीं') - .2, sabha, X(INDRA, 1600, 850, .58, face=-.3, mouth='smile'), F(lambda c, t: dancers(c, t)))
S(T('रंभा बोली, मैं सबसे') - .2, sabha, X(RAMBHA, 960, CU, 1.35, face=.1, arms=('hip', 'gesture'), talk=[sp('रंभा बोली, मैं सबसे', 'नाचती हूँ')]),
  bubbles=[B('मैं सबसे अच्छी!', 960, 150, (0, 1), 'रंभा बोली, मैं सबसे')])
S(T('उर्वशी बोली, नहीं') - .2, sabha, X(URVASHI, 960, CU, 1.35, face=-.1, arms=('gesture', 'hip'), talk=[sp('उर्वशी बोली, नहीं', 'नाचती हूँ', 2)]),
  bubbles=[B('नहीं, मैं!', 960, 150, (0, 1), 'उर्वशी बोली, नहीं')])
S(T('इंद्र भी तय नहीं कर पाए') - .2, sabha, X(INDRA, 960, CU, 1.35, face=0, arms=('chin', 'down'), brow=.6, mouth='flat'), after=qmarks(960, 320, 340))
S(T('तब इंद्र ने कहा, धरती पर') - .2, sabha, X(INDRA, 700, CU, 1.35, face=.2, arms=('down', 'gesture'), talk=[sp('तब इंद्र ने कहा, धरती पर', 'उसे बुलाओ')]),
  after=many(thought(1350, 440, 250, th_vikram), lambda c, t: dtext(c, 'विक्रमादित्य', 1350, 820, 64, SERIF, '#B3262A', 'center', 255, wght=700)))
tra = T('एक जादुई उड़ने वाला रथ')
def ratha(c, t):
    k = K(t, tra, 5.0); x = lerp(-200, 2100, k); y = 760 - 260 * math.sin(math.pi * k)
    udti_palki(c, x, y, .55, t, 'back'); actor(c, x, y, .5, VIKRAM, t, face=.4, mouth='smile'); udti_palki(c, x, y, .55, t, 'front')
S(tra - .2, sky, F(ratha), after=sparkle(960, 300, 600))
tml = T('विक्रम ने दोनों अप्सराओं को')
S(tml - .2, sabha, X(VIKRAM, 960, G, .64, face=0, arms=('present', 'present')), X(RAMBHA, 620, G, .6, face=.4, hold=phool_mala, arm='present'),
  X(URVASHI, 1300, G, .6, face=-.4, hold=phool_mala, arm='present'), X(INDRA, 1650, 850, .52, face=-.3))
S(T('पर हर माला के फूल में') - .2, sabha, F(lambda c, t: phool_mala(c, 960, 380, 4.5, t)), F(lambda c, t: bhanwra(c, 960, 640, 1.6, t, path=False)), push=(1.0, 1.1),
  after=pop(T('छोटा सा भँवरा') + .2, 'शशश!', 960, 180, 110, '#2A2A30', 2.0))
S(T('नाच शुरू हुआ') - .2, sabha, F(lambda c, t: dancers(c, t)), X(VIKRAM, 1550, G, .6, face=-.4), after=notes(960, 300, '#9A5AC8'))
tg = T('भँवरा गुन गुन करता')
S(tg - .2, sabha, F(lambda c, t: dancers(c, t)), after=many(bees(760, 560, 1.0, 0), bees(1120, 560, 1.0, 2), pop(tg + .2, 'गुन गुन!', 960, 220, 100, '#2A2A30', 2.4)))
trg = T('रंभा घबरा गई')
S(trg - .2, sabha, X(RAMBHA, 960, CU, 1.35, face=.1, eyes='wide', mouth='o', arms=('hat', 'hat'), brow=1), after=many(bees(1200, 400, 2.0, 1), pop(trg + .4, 'उई!', 600, 260, 120, '#D94F4A', 1.6)))
S(T('पर उर्वशी मुस्कुराती रही') - .2, sabha, F(lambda c, t: dancers(c, t, r_stop=0, u_calm=True)), after=many(bees(1120, 520, 1.0, 3), notes(1120, 340, '#9A5AC8')))
S(T('बताओ बच्चों, कौन जीता') - .2, sabha, X(RAMBHA, 700, G, .62, face=.3), X(URVASHI, 1220, G, .62, face=-.3), after=qmarks(960, 380, 300))
S(T('विक्रम बोले, देवराज') - .2, sabha, X(VIKRAM, 960, CU, 1.4, face=0, arms=('down', 'gesture'), talk=[sp('विक्रम बोले, देवराज', 'उर्वशी है')]),
  bubbles=[B('उर्वशी!', 960, 150, (0, 1), 'सबसे अच्छी नर्तकी उर्वशी')])
S(T('अच्छा कलाकार वही') - .2, sabha, X(VIKRAM, 700, CU, 1.4, face=.2, arms=('chin', 'gesture'), talk=[sp('अच्छा कलाकार वही', 'ध्यान न छोड़े')]),
  X(URVASHI, 1450, G, .62, face=-.3, laugh=True), after=bulb(1150, 260))
S(T('इंद्र बहुत ख़ुश हुए') - .2, sabha, X(INDRA, 960, CU, 1.35, laugh=True, arms=('hat', 'gesture')), after=petals(T('इंद्र बहुत ख़ुश हुए')))
tgf = T('उन्होंने विक्रम को यही बत्तीस')
S(tgf - .2, sabha, Th(760, 1000, .62, glow=1.0, rise=(tgf, tgf + 1.6, 0)), X(VIKRAM, 1300, G, .64, face=-.4, eyes='wide', mouth='o', arms=('hat', 'down')),
  before=lambda c, t: None, after=burst(tgf, 760, 700, 600))

# =================================================================== 6. a big heart
t6 = CH('बड़ा दिल') + 1.4
S(t6 - .2, court, throne(glow=.4), X(VIKRAM, 1050, G, .64, face=-.2, arms=('down', 'gesture')), X(POOR_MAN, 1500, G, .6, face=-.4), X(WOMAN, 1720, G, .58, face=-.4))
S(T('कोई भूखा आता') - .2, court, X(VIKRAM, 800, G, .64, face=.4, arms=('down', 'present'), hold=lambda c, x, y, s, t: roti(c, x, y, s * .8), arm='present'),
  X(POOR_MAN, 1200, G, .62, face=-.4, mouth='smile', arms=('down', 'present')))
S(T('कोई दुखी आता') - .2, court, X(VIKRAM, 800, G, .64, face=.4, arms=('down', 'gesture')), X(WOMAN, 1200, G, .6, face=-.4, mouth='smile'))
S(T('एक बार एक गरीब बुढ़िया') - .2, hut_rain, X(BUDHIYA, 1250, G, .6, face=-.3, tear=True, mouth='flat', arms=('chin', 'chin')))
S(T('विक्रम ने अपने सोने के कंगन') - .2, court, X(VIKRAM, 760, CU, 1.3, face=.3, arms=('down', 'present'), hold=kangan, arm='present'),
  X(BUDHIYA, 1500, G + 80, .8, face=-.4, eyes='wide', mouth='o'))
tjh = T('और ख़ुद जाकर उसकी झोपड़ी')
S(tjh - .2, hut, X(VIKRAM, 760, G, .64, face=.4, hold=lambda c, x, y, s, t: kudal(c, x, y, s, t, swing=True), arm='gesture'), X(BUDHIYA, 1250, G, .6, face=-.4, laugh=True),
  after=many(sparkle(1100, 600, 300), lambda c, t: sooraj(c, 1700, 160, 90, t)))
S(T('राजा भोज, क्या तुमने कभी') - .2, aangan_fest, P(960, CU, 1.3, talk=[sp('राजा भोज, क्या तुमने कभी', 'ख़ुशी से दिया है')], arms=('down', 'gesture')))
S(T('राजा भोज चुप हो गए') - .2, aangan_fest, X(BHOJ, 960, CU, 1.4, face=0, eyes='closed', mouth='flat', arms=('chin', 'down'), brow=.6))
tst = T('फिर सिंहासन से एक क़दम पीछे')
S(tst - .2, aangan_fest, throne(glow=.5, gone=0), P(860, G, .5), X(BHOJ, 0, G, .64, face=-.4, move=(tst, tst + 1.5, 1200, 1450)))
S(T('देवी, आज मैं इस पर नहीं') - .2, aangan_fest, X(BHOJ, 960, CU, 1.4, face=0, arms=('down', 'gesture'), talk=[sp('देवी, आज मैं इस पर नहीं', 'कोशिश करूँगा')]),
  bubbles=[B('पहले वैसा बनूँगा!', 960, 150, (0, 1), 'पहले मैं विक्रमादित्य जैसा')])
tbk = T('पुतली ख़ुश होकर चमकी')
S(tbk - .2, aangan_fest, throne(glow=.8, gone=0, back=tbk + 2.2), P(0, 0, .55, path=(tbk + .4, tbk + 2.2, (900, G, .55), (SLOT[0], SLOT[1], .12)), mouth='smile'),
  X(BHOJ, 1450, G, .64, face=-.4, mouth='smile', arms=('down', 'chin')), after=burst(tbk + 2.2, SLOT[0], SLOT[1] - 60, 500))
S(T('पर बच्चों, सिंहासन पर अभी') - .2, aangan_fest, throne(glow=.7), push=(1.0, 1.2), focus=(620, 700),
  after=lambda c, t: [twinkle(c, 620 + 380 * math.cos(k * .7 + t), 650 + 320 * math.sin(k * .7 + t), 22, '#FFFFFF', 220) for k in range(9)])
S(T('वो कहानियाँ अगली बार') - .2, aangan_fest, throne(glow=.6), X(BHOJ, 1250, G, .64, face=-.4, mouth='smile'), X(CHANDU, 1500, G, .42, face=-.4, laugh=True, arms=('hat', 'down')),
  after=sparkle(620, 600, 350))
S(T('ये कहानी सिंहासन बत्तीसी की पुरानी') - .2, aangan, throne(glow=.4), X(CHANDU, 1150, G, .42, face=-.3), X(BHOJ, 1450, G, .64, face=-.4, mouth='smile'), push=(1.0, 1.05))
S(T('और इस कहानी की सीख है') - .2, aangan, X(BHOJ, 960, CU, 1.4, face=0, mouth='smile', arms=('down', 'gesture')), after=many(bulb(1400, 300), lambda c, t: heart_icon(c, 520, 320, 2.0 + .2 * math.sin(t * 6))))
S(T('अब तुम बताओ, क्या राजा') - .2, aangan, throne(glow=.5), X(BHOJ, 1350, G, .64, face=-.5, arms=('down', 'chin')), after=qmarks(960, 380, 300))
S(T('ऐसी ही और कहानियों') - .2, aangan, throne(glow=.6), P(1150, G, .5, mouth='smile', arms=('down', 'hat')), push=(1.0, 1.05), focus=(900, 600))


@doc.screen
def words(c, t):
    ta_, tb_ = T('चलो, शुरू से सुनते हैं') + 1.0, CH('चरवाहे का टीला') - .2
    a = max(0.0, min(1.0, (t - ta_) / .8, (tb_ - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#2A1030', 170 * a, blur=80))
        dtext(c, 'सिंहासन बत्तीसी · कहानी 1', 960, 360, 60, SERIF, '#FFE070', 'center', 255 * a, wght=700)
        dtext(c, 'बोलने वाली', 960, 545, 140, SERIF, '#FFFFFF', 'center', 255 * a, wght=700)
        dtext(c, 'पुतली', 960, 735, 170, SERIF, '#F2C84A', 'center', 255 * a, wght=700)
    statement(c, t, T('धारा नगरी में राजा भोज') + .2, T('नगर के बाहर हरे भरे') - .3, 'राजा भोज', sub='धारा नगरी', y=200, size=80)
    statement(c, t, T('उसका नाम था चंदू') + .4, T('चंदू बहुत भोला था') - .2, 'चंदू', sub='चरवाहा', y=200, size=70)
    statement(c, t, T('बताओ बच्चों, टीले के नीचे') + .2, CH('ज़मीन के नीचे सिंहासन') - .3, 'टीले के नीचे क्या है?', sub='सोचो सोचो', y=900, size=72)
    statement(c, t, T('और उसके चारों ओर खड़ी थीं') + .4, T('हर पुतली के हाथ में') - .2, 'बत्तीस पुतलियाँ', y=200, size=80)
    statement(c, t, T('मेरा नाम है रत्नमंजरी') - .1, T('राजा भोज, ये सिंहासन राजा') - .2, 'रत्नमंजरी', sub='पहली पुतली', y=200, size=70)
    statement(c, t, T('वहाँ दो अप्सराएँ थीं') + .4, T('रंभा बोली, मैं सबसे') - .2, 'रंभा  और  उर्वशी', y=200, size=72)
    statement(c, t, T('बताओ बच्चों, कौन जीता') + .2, T('विक्रम बोले, देवराज') - .2, 'कौन जीता?', sub='रंभा या उर्वशी', y=200, size=80)
    statement(c, t, T('पर बच्चों, सिंहासन पर अभी') + 1.0, T('ये कहानी सिंहासन बत्तीसी की पुरानी') - .2, 'अभी इकत्तीस पुतलियाँ और!', y=200, size=64)
    statement(c, t, T('ये कहानी सिंहासन बत्तीसी की पुरानी') + .2, T('और इस कहानी की सीख है') - .3, 'सिंहासन बत्तीसी', sub='पुरानी लोककथाएँ', y=200, size=80)
    statement(c, t, T('बड़ा पद नहीं, बड़ा दिल') - .1, T('अब तुम बताओ, क्या राजा') - .3, 'बड़ा पद नहीं, बड़ा दिल', y=200, size=72)
    statement(c, t, T('अब तुम बताओ, क्या राजा') + .3, T('ऐसी ही और कहानियों') - .3, 'राजा भोज बैठ पाएँगे?', sub='कमेंट में बताओ', y=200, size=72)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('चलो, शुरू से सुनते हैं'))],
                  pulse=[(T('मज़दूर कुदाल लेकर'), T('उस पर हीरे, मोती')), (T('नाच शुरू हुआ'), T('बताओ बच्चों, कौन जीता'))],
                  hits=[T('एक सुनहरी पुतली खिलखिलाकर') + .3, T('अचानक नीचे से सुनहरी') + .3, T('फिर वो चमकी, और सिंहासन से') + .3, T('उन्होंने विक्रम को यही बत्तीस') + .3],
                  drops=[(T('रुको राजा! इस सिंहासन') - .2, T('रुको राजा! इस सिंहासन') + 1.2)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
