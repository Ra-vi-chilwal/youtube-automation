"""सिंहासन बत्तीसी | कहानी 2: जादुई कलश — the second putli (चित्रलेखा) stops king Bhoj and tells how Vikramaditya, in disguise,
saw a drought village, passed 3 tests (golden swan, thirsty old man, talking cave door), won the endless अक्षय कलश and gave it away.
Narration: a warm storyteller (classic way). 100% cartoon (tools/cartoon.py)."""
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
    'दूसरी पुतली जागी': 'रुको राजा भोज!', 'सूखा गाँव': 'आधी रोटी', 'तीन परीक्षाएँ': 'हंस, बूढ़ा और गुफा',
    'सोने का कलश': 'कभी ख़त्म न हो', 'गाँव की हँसी': 'पहली बारिश', 'राजा भोज का जवाब': 'क्या तुम ऐसा कर सकते हो?'})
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

# ---------------------------------------------------------------- today's sets / helpers
VV = VIKRAM_VESH
def kal(s_=.32, **k):                      # kalash held in a hand
    return lambda c, x, y, s, t: akshay_kalash(c, x, y + 60 * s, s_ * s / .64, t, glow=.6, **k)
def roti_h(c, x, y, s, t): roti(c, x, y, s * .9)
def surahi_h(c, x, y, s, t): surahi(c, x, y + 120 * s, .55 * s / .64)
def dry(c, t): haripur_khet(c, t, 'day', crop='dry', tree=False, well_x=-600)
def dry_night(c, t): haripur_khet(c, t, 'night', crop='dry', tree=False, well_x=-600)
def dry_eve(c, t): haripur_khet(c, t, 'eve', crop='dry', tree=False, well_x=-600)
def dry_dawn(c, t): haripur_khet(c, t, 'dawn', crop='dry', tree=False, well_x=-600)
def green_rain(c, t): haripur_khet(c, t, 'eve', crop='green', tree=True, well_x=-600); hari_barsat(c, t)
def green_night(c, t): haripur_khet(c, t, 'night', crop='green', tree=True, well_x=-600)
def cracks(c, t):
    dry(c, t); r = random.Random(3)
    for k in range(14):
        x0, y0 = r.uniform(80, 1840), r.uniform(800, 1060); p = skia.Path(); p.moveTo(x0, y0)
        for j in range(4): x0 += r.uniform(-70, 70); y0 += r.uniform(-20, 30); p.lineTo(x0, y0)
        c.drawPath(p, ink(5, '#6A4A22'))
def pond_dry(c, t): sarovar(c, t, 'dry')
def hut_n(c, t): jhopdi(c, t, night=True)
def lake(c, t): jheel(c, t, 'day')
def desert(c, t): registan(c, t)
def rishi_hill(c, t): pahad(c, t, hut=True, tree=True)
def path_(c, t): jungle_path(c, t, 'day')
def mount7(c, t): pahad_saat(c, t, 'day', rakshas_cave=False)
def mount7_eve(c, t): pahad_saat(c, t, 'eve', rakshas_cave=False)
def door(open_k=0.0, talk=(), glow=0.0, opening=None, eyes='dot'):
    def f(c, t):
        k = open_k
        if opening: k = ease(K(t, opening[0], opening[1]))
        gufa_dwar(c, t, open_k=k, glow=glow, talk=any(a <= t <= b for a, b in talk), eyes=eyes)
    return f
def cave(c, t): gufa_andar(c, t)
def cave_gold(c, t):
    gufa_andar(c, t, gold=1.6)
    for k in range(14):
        a_ = k * math.pi / 7 + t * .25; c.drawLine(700, 560, 700 + 1600 * math.cos(a_), 560 + 1600 * math.sin(a_), ink(40, '#FFE89A', 45))
def door_out(c, t): gufa_dwar(c, t, open_k=1.0)
class Kal:
    """the kalash on its pedestal (or anywhere): talk ranges, eyes, pour=(kind or callable t->kind), glow"""
    def __init__(self, x=960, y=820, s=.9, talk=(), eyes='dot', pour=None, dx=420, drop=None, glow=1.0, eyes_at=None, wink=None):
        self.x, self.y, self.s, self.talk, self.eyes, self.pour, self.dx, self.drop, self.glow, self.eyes_at, self.wink = x, y, s, talk, eyes, pour, dx, drop, glow, eyes_at, wink
    def draw(self, c, t):
        eyes = self.eyes
        if self.eyes_at is not None: eyes = 'closed' if t < self.eyes_at else 'wide'
        if self.wink and self.wink[0] <= t <= self.wink[1]: eyes = 'closed'
        talk = any(a <= t <= b for a, b in self.talk)
        if self.pour:
            kind = self.pour(t) if callable(self.pour) else self.pour
            if kind:
                anaj_dhara(c, self.x + 90 * self.s, self.y - 380 * self.s, self.s / .9, t, kind, dx=self.dx, drop=self.drop if self.drop is not None else 380 * self.s / .9 + 120)
        akshay_kalash(c, self.x, self.y, self.s, t, talk=talk, eyes=eyes, glow=self.glow)
class Pr:
    """the kalash fairy"""
    def __init__(self, x, y, s, talk=(), appear=None, **kw): self.x, self.y, self.s, self.talk, self.appear, self.kw = x, y, s, talk, appear, kw
    def draw(self, c, t):
        a = 1.0
        if self.appear is not None:
            a = K(t, self.appear, .8)
            if a <= 0: return
        pari(c, self.x, self.y, self.s, t, spec=KALASH_DEVI, tiara='star', glow_col='#FFF0A0', wing_col='#FFF2C8', a=a,
             talk=any(p <= t <= q for p, q in self.talk), **self.kw)
class Hs:
    """golden swan: pose swim/stand/fly, rise=(t0) comes up out of the water, path=(t0,t1,x0,x1,y0,y1), rider=True (Vikram on its back)"""
    def __init__(self, x, y, s, talk=(), pose='swim', face=1, rise=None, path=None, rider=False, **kw):
        self.x, self.y, self.s, self.talk, self.pose, self.face, self.rise, self.path, self.rider, self.kw = x, y, s, talk, pose, face, rise, path, rider, kw
    def draw(self, c, t):
        x, y = self.x, self.y
        if self.rise is not None:
            k = K(t, self.rise, 1.2)
            if k <= 0: return
            y = self.y + 120 * (1 - ease(k))
        if self.path:
            t0, t1, x0, x1, y0, y1 = self.path; k = ease(K(t, t0, t1 - t0)); x, y = lerp(x0, x1, k), lerp(y0, y1, k) - 120 * math.sin(math.pi * k)
        if self.rider: actor(c, x - 20 * self.s, y - 40 * self.s, .5 * self.s, VV, t, face=.4 * self.face, arms=('down', 'hat'), mouth='open', eyes='closed')
        sona_hans(c, x, y, self.s, t, talk=any(a <= t <= b for a, b in self.talk), pose=self.pose, face=self.face, **self.kw)
class Rath:
    def __init__(self, path, s=.9, rider=True, kalash=True): self.path, self.s, self.rider, self.kalash = path, s, rider, kalash
    def draw(self, c, t):
        t0, t1, x0, x1, y0, y1 = self.path; k = ease(K(t, t0, t1 - t0)); x, y = lerp(x0, x1, k), lerp(y0, y1, k) + 18 * math.sin(t * 3)
        if self.rider:
            actor(c, x - 40 * self.s, y - 120 * self.s, .55 * self.s, VV, t, face=.4, arms=('down', 'present'), mouth='open')
            if self.kalash: akshay_kalash(c, x + 110 * self.s, y - 300 * self.s, .22 * self.s, t, glow=.6)
        udta_rath(c, x, y, self.s, t)
def sky_fast(c, t):
    _grad(c, '#7AB8F0', '#FCE8F4', 0, 1080)
    for k in range(8): cloud(c, (k * 300 - t * 520) % 2400 - 250, 200 + 130 * (k % 4), 1.0 + .3 * (k % 2), '#FFFFFF', 230)
    for k in range(6): c.drawLine((k * 400 - t * 900) % 2200 - 140, 300 + k * 110, (k * 400 - t * 900) % 2200 + 60, 300 + k * 110, ink(6, '#FFFFFF', 160))
def montage(t0):
    def f(c, t):
        k = (t - t0)
        (mount7 if k < 1.4 else lake if k < 2.8 else desert)(c, t)
        for j in range(6): c.drawLine((j * 400 - t * 1400) % 2200 - 140, 250 + j * 120, (j * 400 - t * 1400) % 2200 + 100, 250 + j * 120, ink(8, '#FFFFFF', 170))
    return f
def villagers(c, t, dance=False, x0=1150, n=4, plates=False):
    for k, sp_ in enumerate((GAON1, GAON2, FARMER, WOMAN)[:n]):
        yb = -16 * abs(math.sin(t * 6 + k)) if dance else 0
        arms = (('hat', 'gesture', .5 + .5 * math.sin(t * 6 + k)), ('gesture', 'hat', .5 + .5 * math.sin(t * 6 + k))) if dance else ('down', 'present')
        actor(c, x0 + k * 190, G + yb, .52, sp_, t, face=-.3, arms=arms, eyes='closed' if dance else 'dot', mouth='open' if dance else 'smile', phase=k)
def vanish(t0, x, y):
    return lambda c, t: magic_burst(c, t, t0, x, y, dur=1.4, r=420, col='#FFF2A0')
class Gone:
    """draw an actor only until t_end"""
    def __init__(self, a, t_end): self.a, self.t_end = a, t_end
    def draw(self, c, t):
        if t < self.t_end: self.a.draw(c, t)
def two_roti(c, t):
    for dx, ang in ((-40, -12), (40, 12)):
        c.save(); c.translate(960 + dx * 6, 300); c.rotate(ang); c.clipRect(skia.Rect(0 if dx > 0 else -200, -200, 200 if dx > 0 else 0, 200)); roti(c, 0, 0, 2.6); c.restore()

# =================================================================== cold open
S(0.0, mount7, push=(1.0, 1.15), focus=(1000, 450), after=many(glow(1000, 420, 260, '#FFE070', 170), lambda c, t: akshay_kalash(c, 1000, 520, .3, t, glow=.8), sparkle(1000, 400, 200)))
S(T('उसके सामने खड़े हैं') - .2, cave, Kal(), X(VV, 0, 990, .6, face=.4, move=(T('उसके सामने खड़े हैं'), T('उसके सामने खड़े हैं') + 2.5, 200, 480)))
tk = T('कलश की आँखें खुलती हैं')
S(tk - .2, cave, Kal(960, 1240, 1.8, eyes_at=tk + 1.0), push=(1.0, 1.06), focus=(960, 600), after=burst(tk + 1.0, 960, 820, 400))
S(T('वो बोलता है, राजा') - .2, cave, Kal(960, 1240, 1.8, talk=[sp('वो बोलता है, राजा', 'वही मिलेगा')]),
  bubbles=[B('जो माँगोगे, मिलेगा!', 960, 130, (0, 1), 'मुझसे जो माँगोगे', 'वही मिलेगा')])
tsh = T('सोना, हीरे, या अमर')
S(tsh - .2, cave, Kal(1300, 900, .7, talk=[sp('सोना, हीरे, या अमर', 'अमर जवानी')]), X(VV, 560, 990, .62, face=.4, eyes='wide', mouth='o'),
  after=many(lambda c, t: coin_pile(c, 900, 960, 1.0) if t > tsh else None, lambda c, t: manik_pile(c, 1060, 980, 1.0, t) if t > tsh + .8 else None,
             pop(tsh, 'सोना!', 700, 300, 90, '#FFD600', 1.0), pop(tsh + .8, 'हीरे!', 1000, 260, 90, '#7AD0F0', 1.0), pop(tsh + 1.6, 'अमर जवानी!', 1300, 300, 80, '#F28AB4', 1.6)))
S(T('पर विक्रम… बस मुस्कुराते') - .2, cave, X(VV, 960, CU, 1.4, face=0, eyes='closed', mouth='smile', arms=('down', 'chin')), after=sparkle(960, 400, 400))
tg = T('और ये जादुई कलश, किसी')
S(tg - .2, dry_eve, X(VV, 0, G, .62, face=.4, move=(tg, tg + 3.5, 400, 900), hold=kal(), arm='present'),
  after=lambda c, t: (c.drawRect(skia.Rect(1300, 500, 1920, 1080), fp('#1A1020', 200, blur=60)), dtext(c, '?', 1600, 820, 260, SERIF, '#FFE070', 'center', 230, wght=700)))
S(T('पर किसके? और क्यों') - .2, dark_q, Kal(960, 900, .7, eyes='wide'), after=qmarks(960, 420, 420))
S(T('इसका जवाब, कहानी के आख़िर') - .2, aangan_fest, throne(glow=.6), push=(1.0, 1.15), focus=(620, 700), after=sparkle(620, 600, 350))
S(T('ये है सिंहासन बत्तीसी की दूसरी') - .2, aangan_fest, throne(glow=.8), push=(1.05, 1.15), focus=(700, 600))

# =================================================================== 1. the second putli wakes
t1 = CH('दूसरी पुतली जागी') + 1.4
S(t1 - .2, aangan_fest, X(COURTIER, 1300, G, .56, face=-.3, mouth='open'), X(SOLDIER, 1700, G, .56, face=-.3),
  F(lambda c, t: (actor(c, 1500, G, .56, SERVANT, t, face=-.3, arms=('gesture', 'gesture', .5 + .5 * math.sin(t * 12))), dhol(c, 1500, G - 190 * .56 / .6, .56, t))),
  throne(glow=.4), after=notes(1500, 500))
S(T('आँगन के बीच, राजा विक्रमादित्य') - .2, aangan_fest, throne(glow=.7), push=(1.0, 1.25), focus=(620, 760))
S(T('उसके चारों तरफ़, बत्तीस') - .2, aangan_fest, throne(glow=.9), push=(1.6, 1.75), focus=(620, 760),
  after=lambda c, t: [twinkle(c, 620 + 330 * math.cos(k * .7 + t), 700 + 250 * math.sin(k * .7 + t), 22, '#FFFFFF', 220) for k in range(9)])
S(T('पहली पुतली की कहानी सुनकर') - .2, aangan, X(BHOJ, 960, CU, 1.4, face=0, arms=('chin', 'down'), brow=.6, mouth='flat'), after=thought(1500, 330, 170, lambda c, t: putli(c, 1500, 470, .32, t), tail=(-1, 1)))
S(T('पर आज, उन्होंने फिर मुकुट') - .2, aangan_fest, X(BHOJ, 1300, G, .64, face=-.3, arms=('hat', 'hat'), mouth='smile'), throne(glow=.5), after=sparkle(1300, 330, 120))
S(T('बोले, आज तो मैं') - .2, aangan_fest, X(BHOJ, 960, CU, 1.4, face=0, talk=[sp('बोले, आज तो मैं', 'ज़रूर बैठूँगा')], arms=('down', 'gesture')),
  bubbles=[B('आज तो बैठूँगा!', 1450, 200, (-1, 1), 'आज तो मैं, इस सिंहासन', 'ज़रूर बैठूँगा')])
tst = T('राजा भोज ने पहली सीढ़ी')
S(tst - .2, aangan_fest, throne(glow=.5), X(BHOJ, 0, G, .64, face=-.4, move=(tst, tst + 2.6, 1500, 1000)))
tey = T('तभी, एक और पुतली की आँखें')
S(tey - .2, aangan_fest, throne(glow=.6, lit=tey + .5), push=(1.5, 1.7), focus=(SLOT[0] + 60, SLOT[1] - 60), after=sparkle(SLOT[0], SLOT[1] - 120, 120))
tfl = T('वो हवा में उड़ कर, राजा')
S(tfl - .2, aangan_fest, throne(glow=.7, gone=tfl - .2), P(0, 0, .5, spec=CHITRALEKHA, path=(tfl - .2, tfl + 1.3, (SLOT[0], SLOT[1], .15), (1050, G, .5))),
  X(BHOJ, 1400, G, .64, face=-.4, eyes='wide', mouth='o', arms=('hat', 'down')), after=burst(tfl - .2, SLOT[0], SLOT[1] - 50, 450))
S(T('बोली, रुको राजा भोज') - .2, aangan_fest, P(960, CU, 1.3, spec=CHITRALEKHA, talk=[sp('बोली, रुको राजा भोज', 'कहानी सुनो')], arms=('down', 'gesture')),
  bubbles=[B('रुको राजा भोज!', 960, 140, (0, 1), 'बोली, रुको राजा भोज')])
S(T('मैं हूँ चित्रलेखा') - .2, aangan_fest, throne(glow=.7, gone=0, lit=0), P(1100, G, .55, spec=CHITRALEKHA, face=-.2, talk=[sp('मैं हूँ चित्रलेखा', 'कहानी सुनो')], arms=('down', 'present')),
  X(BHOJ, 1550, G, .64, face=-.4, eyes='wide'), push=(1.0, 1.1), focus=(900, 650))
S(T('फिर सोचना, क्या तुम') - .2, aangan_fest, X(BHOJ, 960, CU, 1.4, face=0, eyes='wide', mouth='o', arms=('hat', 'down')), after=qmarks(960, 300, 380))
S(T('राजा भोज रुक गए') - .2, aangan_fest, throne(glow=.5, gone=0), P(1000, G, .5, spec=CHITRALEKHA, face=.3), X(BHOJ, 1450, G, .64, face=-.4, arms=('chin', 'down')), X(MANTRI, 1720, G, .58, face=-.4, eyes='wide'))
S(T('और चित्रलेखा ने, कहानी') - .2, dark_q, P(960, 960, .55, spec=CHITRALEKHA, mouth='smile', arms=('gesture', 'gesture')), before=swirl)

# =================================================================== 2. the dry village
t2 = CH('सूखा गाँव') + 1.4
tvs = t2 + 1.6
S(t2 - .2, lambda c, t: palace_terrace(c, t), F(lambda c, t: actor(c, 960, G, .66, VIKRAM if t < tvs else VV, t, face=.2, arms=('hat', 'down') if t < tvs else ('down', 'gesture'))),
  after=many(burst(tvs - .3, 960, 650, 400), lambda c, t: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', 110))))
tvg = T('एक रात, वो एक छोटे')
S(tvg - .2, dry_night, X(VV, 0, G, .58, face=.4, move=(tvg, tvg + 4, 120, 820)))
S(T('वहाँ, तीन साल से बारिश') - .2, dry, push=(1.0, 1.12), focus=(960, 500), after=lambda c, t: sooraj(c, 1650, 150, 110, t))
S(T('खेत सूख कर, फट गए') - .2, cracks, push=(1.3, 1.45), focus=(960, 900))
S(T('तालाब में, पानी की एक') - .2, pond_dry, X(VV, 1500, G, .6, face=-.4, eyes='wide', mouth='o', arms=('chin', 'down')))
S(T('एक झोपड़ी से, धीमी सी') - .2, dry_night, X(VV, 900, G, .6, face=-.5, arms=('hat', 'down'), eyes='wide'), push=(1.0, 1.2), focus=(700, 750))
S(T('विक्रम ने झाँक कर देखा') - .2, hut_n, X(BUDHIYA, 800, G, .6, face=.3, mouth='flat'), X(GUNGUN, 1060, G, .46, face=-.3, mouth='flat'),
  F(lambda c, t: actor(c, 1880, 1400, 1.4, VV, t, face=-.6, eyes='wide')))
S(T('एक बूढ़ी अम्मा, और उनकी') - .2, hut_n, X(BUDHIYA, 760, G, .64, face=.3, mouth='flat', arms=('down', 'chin')), X(GUNGUN, 1120, G, .5, face=-.3, mouth='flat'))
S(T('दोनों के बीच, बस एक सूखी') - .2, hut_n, push=(1.0, 1.08), focus=(960, 560), before=glow(960, 560, 260, '#FFD08A', 120), after=lambda c, t: roti(c, 960, 560, 3.0))
tap = T('अम्मा ने पूरी रोटी')
S(tap - .2, hut_n, X(BUDHIYA, 760, G, .64, face=.4, arms=('down', 'present'), hold=roti_h, arm='present'), X(GUNGUN, 1150, G, .5, face=-.3, eyes='wide'))
S(T('बोलीं, तू खा ले बेटी') - .2, hut_n, X(BUDHIYA, 960, CU, 1.4, face=.1, talk=[sp('बोलीं, तू खा ले बेटी', 'भूख नहीं है')], arms=('down', 'present')),
  bubbles=[B('तू खा ले बेटी', 1450, 200, (-1, 1), 'तू खा ले बेटी')])
S(T('पर गुड़िया ने रोटी के दो') - .2, hut_n, X(GUNGUN, 960, CU + 60, 1.5, face=0, eyes='wide', arms=('down', 'down')), after=two_roti)
S(T('बोली, अम्मा, आधी आप') - .2, hut_n, X(GUNGUN, 1100, G, .5, face=-.3, talk=[sp('बोली, अम्मा, आधी आप', 'आधी मैं')], arms=('down', 'present'), hold=roti_h, arm='present'),
  X(BUDHIYA, 760, G, .64, face=.3, tear=True, mouth='smile'), after=lambda c, t: heart_icon(c, 930, 420, 2.4 + .3 * math.sin(t * 6)),
  bubbles=[B('आधी आप, आधी मैं!', 1200, 220, (-.3, 1), 'आधी आप, आधी मैं')])
S(T('विक्रम की आँखें भर आईं') - .2, dry_night, X(VV, 960, CU, 1.4, face=-.1, tear=True, mouth='flat', eyes='dot', brow=.5))
S(T('सोचिए, आप वहाँ होते') - .2, dark_q, F(lambda c, t: roti(c, 960, 700, 2.4)), after=qmarks(960, 420, 380))
S(T('विक्रम ने ठान लिया') - .2, dry_night, X(VV, 960, CU, 1.4, face=0, brow=-.5, mouth='flat', arms=('down', 'gesture'), talk=[sp('इस गाँव की भूख', 'मिटा कर रहूँगा')]),
  bubbles=[B('भूख मिटा कर रहूँगा!', 1450, 200, (-1, 1), 'इस गाँव की भूख', 'मिटा कर रहूँगा')])
S(T('पर कैसे? तीन साल का') - .2, dry_dawn, X(VV, 960, G, .62, face=0, arms=('chin', 'down'), brow=.5), after=qmarks(960, 330, 220))

# =================================================================== 3. three tests
t3 = CH('तीन परीक्षाएँ') + 1.4
S(t3 - .2, rishi_hill, X(RISHI, 1250, G, .6, face=-.4), X(VV, 0, G, .62, face=.4, move=(t3, t3 + 2.5, 300, 820)))
S(T('ऋषि बोले, राजा, सातवें') - .2, rishi_hill, X(RISHI, 960, CU, 1.4, face=0, talk=[sp('ऋषि बोले, राजा, सातवें', 'जादुई कलश है')], arms=('down', 'gesture')))
ta = T('अक्षय कलश. उसका अनाज')
S(ta - .2, rishi_hill, X(RISHI, 640, G, .6, face=.3, talk=[sp('अक्षय कलश. उसका अनाज', 'ख़त्म नहीं होता')], arms=('down', 'gesture')), X(VV, 1550, G, .62, face=-.4, eyes='wide'),
  after=thought(1100, 340, 220, lambda c, t: (gufa_andar(c, t), akshay_kalash(c, 1100, 470, .5, t, glow=.6), anaj_dhara(c, 1150, 300, .5, t, 'chawal', dx=150, drop=170, n=20)), tail=(-1, 1)))
S(T('पर वहाँ तक, सिर्फ़ वही') - .2, rishi_hill, X(RISHI, 960, CU, 1.4, face=0, arms=('down', 'hat'), brow=.4),
  after=many(pop(T('जो तीन परीक्षाएँ पार') - .2, '३ परीक्षाएँ!', 1450, 300, 100, '#E8402A', 2.4)))
tw = T('विक्रम उसी पल चल पड़े')
S(tw - .2, path_, X(VV, 0, G, .58, face=.4, move=(tw, tw + 3, 200, 1300)))
S(T('पहली परीक्षा, एक गहरी') - .2, lake, X(VV, 380, G, .62, face=.4), push=(1.0, 1.12), focus=(1000, 700))
S(T('न पुल, न नाव') - .2, lake, X(VV, 960, CU, 1.4, face=.3, arms=('chin', 'down'), brow=.5), after=qmarks(1400, 300, 160))
thr = T('तभी पानी से, एक सुनहरा')
S(thr - .2, lake, X(VV, 380, G, .62, face=.4, eyes='wide', mouth='o', arms=('hat', 'down')), Hs(1250, 860, .9, face=-1, rise=thr + .2), after=burst(thr + .3, 1250, 760, 500))
S(T('बोला, किसके लिए जा रहे') - .2, lake, Hs(1050, 1200, 2.1, face=-1, talk=[sp('बोला, किसके लिए जा रहे', 'मुसाफ़िर')]),
  bubbles=[B('किसके लिए?', 600, 220, (1, 1), 'बोला, किसके लिए जा रहे')])
S(T('विक्रम बोले, एक भूखे गाँव') - .2, lake, X(VV, 960, CU, 1.4, face=.3, talk=[sp('विक्रम बोले, एक भूखे गाँव', 'गाँव के लिए')], arms=('down', 'gesture')),
  bubbles=[B('एक भूखे गाँव के लिए', 1450, 200, (-1, 1), 'विक्रम बोले, एक भूखे गाँव')])
S(T('हंस ख़ुश हो गया') - .2, lake, Hs(1250, 860, .9, face=-1, talk=[sp('बैठो मेरी पीठ पर')]), X(VV, 380, G, .62, face=.4, laugh=True, arms=('hat', 'down')),
  bubbles=[B('बैठो मेरी पीठ पर!', 1250, 300, (0, 1), 'बैठो मेरी पीठ पर')])
tfy = T('और वो विक्रम को, उड़ा कर')
S(tfy - .2, sky_fast, Hs(0, 0, .9, pose='fly', path=(tfy, tfy + 4.5, 300, 1600, 600, 560), rider=True))
tds = T('दूसरी परीक्षा, तपता हुआ')
S(tds - .2, desert, X(VV, 0, G, .6, face=.4, move=(tds, tds + 3.5, 150, 800), arms=('hat', 'down'), mouth='open'))
S(T('वहाँ एक प्यासा बूढ़ा') - .2, desert, X(PYASA_BUDHA, 1250, G, .58, face=-.4, mouth='o', arms=('chin', 'down'), eyes='closed'), X(VV, 700, G, .6, face=.4, eyes='wide'))
S(T('विक्रम के पास, पानी की बस') - .2, desert, X(VV, 960, CU, 1.4, face=.2, arms=('down', 'present'), hold=surahi_h, arm='present', brow=.4))
tgv = T('उन्होंने पूरी सुराही')
S(tgv - .2, desert, X(VV, 760, G, .6, face=.4, arms=('down', 'present'), mouth='smile'),
  X(PYASA_BUDHA, 1150, G, .58, face=-.4, arms=('down', 'present'), hold=lambda c, x, y, s, t: lota(c, x - 30 * s, y - 40 * s, s * 1.2, t, pour=True), arm='present', eyes='closed', mouth='open'))
tvn = T('बूढ़ा मुस्कुराया, और चमक')
S(tvn - .2, desert, X(VV, 760, G, .6, face=.4, eyes='wide', mouth='o', arms=('hat', 'down')), Gone(X(PYASA_BUDHA, 1150, G, .58, face=-.4, laugh=True), tvn + 1.6),
  after=many(vanish(tvn + 1.3, 1150, 800), pop(tvn + 1.7, 'ग़ायब!', 1150, 360, 100, '#E8402A', 1.6)))
tcv = T('तीसरी परीक्षा, एक अँधेरी')
S(tcv - .2, door(), X(VV, 0, 900, .58, face=.4, move=(tcv, tcv + 2.8, 120, 480)))
S(T('दरवाज़ा बोला, सच बोलो') - .2, door(talk=[sp('दरवाज़ा बोला, सच बोलो', 'क्या चाहिए')]), push=(1.5, 1.6), focus=(960, 640),
  bubbles=[B('सच बोलो!', 960, 120, (0, 1), 'दरवाज़ा बोला, सच बोलो')])
S(T('विक्रम बोले, उस गाँव की') - .2, door(), X(VV, 960, CU, 1.4, face=.3, talk=[sp('विक्रम बोले, उस गाँव की', 'हँसी')], arms=('down', 'gesture'), mouth=None),
  after=thought(1500, 330, 170, lambda c, t: (dry(c, t), actor(c, 1500, 520, .3, GUNGUN, t, eyes='closed', mouth='open')), tail=(-1, 1)))
tdd = T('धड़ धड़ धड़')
S(tdd - .2, door(opening=(tdd, 2.4), eyes='closed'), X(VV, 300, 900, .58, face=.4, eyes='wide', mouth='o', arms=('hat', 'down')),
  after=many(pop(tdd, 'धड़!', 1400, 300, 110, '#E8402A', .8), pop(tdd + .8, 'धड़!', 1500, 380, 110, '#E8402A', .8), pop(tdd + 1.6, 'धड़!', 1600, 300, 110, '#E8402A', .8)))
S(T('और अंदर से… सुनहरी रोशनी') - .2, door(open_k=1.0), X(VV, 760, 900, .58, face=.4, arms=('hat', 'down'), eyes='closed'), push=(1.0, 1.2), focus=(960, 640))

# =================================================================== 4. the golden kalash
t4 = CH('सोने का कलश') + 1.4
S(t4 - .2, cave, Kal(eyes='closed', glow=.6), X(VV, 0, 990, .58, face=.4, move=(t4, t4 + 2.6, 120, 470)))
tpa = T('उसके पास, एक परी खड़ी')
S(tpa - .2, cave, Kal(eyes='closed', glow=.6), Pr(1480, 990, .62, appear=tpa + .2), X(VV, 470, 990, .58, face=.4, eyes='wide', mouth='o'), after=burst(tpa + .2, 1480, 640, 450))
tko = T('कलश ने आँखें खोलीं')
S(tko - .2, cave, Kal(960, 1240, 1.8, eyes_at=tko + .6), after=burst(tko + .6, 960, 800, 380))
S(T('बोला, वाह राजा! तुमने') - .2, cave, Kal(1250, 830, .9, talk=[sp('बोला, वाह राजा! तुमने', 'पार कर लीं')]), X(VV, 560, 990, .62, face=.4, mouth='smile'),
  bubbles=[B('वाह राजा!', 1250, 160, (0, 1), 'बोला, वाह राजा! तुमने')])
S(T('नदी का हंस, मैं ही था') - .2, cave, Kal(700, 1100, 1.2, talk=[sp('नदी का हंस, मैं ही था')]),
  after=thought(1400, 380, 230, lambda c, t: (jheel(c, t), sona_hans(c, 1400, 500, .7, t, pose='swim', face=-1)), tail=(-1, 1)))
S(T('प्यासा बूढ़ा भी, मैं ही') - .2, cave, Kal(700, 1100, 1.2, talk=[sp('प्यासा बूढ़ा भी, मैं ही')]), X(VV, 1550, 990, .62, face=-.4, eyes='wide', mouth='o', arms=('hat', 'down')),
  after=thought(1150, 330, 170, lambda c, t: (registan(c, t), actor(c, 1150, 520, .3, PYASA_BUDHA, t, mouth='smile')), tail=(-1, 1)))
S(T('देखो, मैं क्या कर सकता') - .2, cave, Kal(960, 1240, 1.8, talk=[sp('देखो, मैं क्या कर सकता')], wink=(E('देखो, मैं क्या कर सकता'), E('देखो, मैं क्या कर सकता') + 1.2)), after=sparkle(960, 500, 450))
tcw = T('और कलश से, चावल की धारा')
S(tcw - .2, cave_gold, Kal(700, 820, .8, pour='chawal', dx=520, drop=330), X(VV, 1650, 990, .58, face=-.4, eyes='wide', mouth='o', arms=('hat', 'hat')),
  after=many(burst(tcw, 760, 500, 500), pop(tcw + .4, 'चावल!', 1240, 300, 100, '#FFFFFF', 1.6)))
tgh = T('फिर गेहूँ. फिर मीठे')
tld = T('फिर मीठे लड्डू')
S(tgh - .2, cave_gold, Kal(700, 820, .8, pour=lambda t: 'gehun' if t < tld else 'laddoo', dx=520, drop=330), X(VV, 1650, 990, .58, face=-.4, laugh=True, arms=('hat', 'hat')),
  after=many(pop(tgh, 'गेहूँ!', 1240, 300, 100, '#F2C84A', 1.2), pop(tld, 'लड्डू!', 1240, 300, 100, '#F0A040', 1.6)))
tpn = T('फिर ठंडा पानी')
S(tpn - .2, cave_gold, Kal(760, 1100, 1.2, pour='paani', dx=600, drop=420), push=(1.0, 1.08), after=pop(tpn + .2, 'पानी!', 600, 260, 100, '#8ED0F4', 1.6))
S(T('ख़त्म ही नहीं हो रहा था') - .2, cave_gold, Kal(600, 820, .75, pour='laddoo', dx=560, drop=330), X(VV, 1450, CU - 100, 1.1, face=-.3, laugh=True, arms=('hat', 'hat')))
S(T('परी बोली, राजा, अब ये') - .2, door_out, Pr(960, CU, 1.35, talk=[sp('परी बोली, राजा, अब ये', 'कलश तुम्हारा है')], arms=('down', 'gesture')))
tsm = T('चाहो, तो इससे अपने लिए')
S(tsm - .2, door_out, Pr(640, 900, .62, talk=[sp('चाहो, तो इससे अपने लिए', 'महल माँग लो')]), X(VV, 1550, 900, .62, face=-.4),
  after=thought(1150, 330, 200, lambda c, t: (_grad(c, '#FFE8A0', '#FFF8E0', 100, 560), haveli(c, 1150, 520, .45, t, lit=True), c.drawRect(skia.Rect(950, 130, 1350, 540), fp('#F2C84A', 90))), tail=(-1, 1)))
S(T('चाहो, तो अमर जवानी') - .2, door_out, Pr(640, 900, .62, talk=[sp('चाहो, तो अमर जवानी')]), X(VV, 1550, 900, .62, face=-.4, eyes='wide'),
  after=many(sparkle(1550, 600, 250, '#FFE8F8'), pop(T('चाहो, तो अमर जवानी') + .3, 'अमर जवानी!', 1150, 300, 84, '#F28AB4', 1.8)))
S(T('विक्रम ने हाथ जोड़े') - .2, door_out, X(VV, 960, CU, 1.4, face=0, arms=('chin', 'chin'), eyes='closed', mouth='smile'))
S(T('बोले, देवी, मेरे पास') - .2, door_out, X(VV, 760, CU, 1.3, face=.3, talk=[sp('बोले, देवी, मेरे पास', 'गाँव भूखा है')], arms=('down', 'gesture')),
  Pr(1600, 900, .6, mouth='smile'), bubbles=[B('बस वो गाँव भूखा है', 1200, 180, (-.6, 1), 'बस वो गाँव भूखा है')])
S(T('परी मुस्कुराई') - .2, door_out, Pr(960, CU, 1.35, mouth='smile', eyes='closed'), after=sparkle(960, 420, 420))
S(T('पर बोली, जल्दी करो राजा') - .2, door_out, Pr(960, CU, 1.35, talk=[sp('पर बोली, जल्दी करो राजा', 'खाना बचा है')], eyes='wide', brow=.4),
  after=pop(T('बस एक दिन का खाना') - .1, 'बस एक दिन!', 1500, 300, 96, '#E8402A', 2.4))
S(T('और गाँव, यहाँ से सात') - .2, mount7, push=(1.0, 1.12), focus=(960, 500), after=pop(T('और गाँव, यहाँ से सात') + .6, 'सात पहाड़ दूर!', 960, 200, 100, '#FFFFFF', 2.4))

# =================================================================== 5. the village laughs
t5 = CH('गाँव की हँसी') + 1.4
S(t5 - .2, door(open_k=1.0), Pr(760, 900, .62, arms=('down', 'hat')), X(VV, 1350, 900, .58, face=-.4, hold=kal(), arm='present'), after=burst(t5 + .6, 760, 520, 500))
trd = T('और बादलों से, एक उड़ता')
S(trd - .2, sky_fast, Rath((trd, trd + 3.2, 960, 960, 200, 760), rider=False), after=sparkle(960, 600, 300))
S(T('विक्रम कलश लेकर, रथ पर') - .2, sky_fast, Rath((T('विक्रम कलश लेकर, रथ पर'), T('विक्रम कलश लेकर, रथ पर') + 4, 700, 1100, 700, 640)))
thb = T('और रथ, हवा से बातें')
S(thb - .2, sky_fast, Rath((thb, thb + 3, 300, 1700, 700, 500), s=1.0), after=lambda c, t: wind_lines(c, t, 400, 600, 6))
tmt = T('पहाड़, नदी, रेगिस्तान')
S(tmt - .2, montage(tmt), Rath((tmt, tmt + 4.2, 200, 1700, 640, 600), s=.8))
tlg = T('शाम होते होते, विक्रम')
S(tlg - .2, dry_eve, Rath((tlg, tlg + 3, 1500, 1200, 300, 990), s=.75), X(BUDHIYA, 520, G, .6, face=.4, eyes='wide'), X(GUNGUN, 330, G, .46, face=.4, eyes='wide'))
S(T('अम्मा और गुड़िया, झोपड़ी') - .2, dry_eve, X(BUDHIYA, 760, G, .64, face=.3, mouth='flat', arms=('chin', 'down')), X(GUNGUN, 1050, G, .5, face=-.2, mouth='flat', tear=True), push=(1.0, 1.15), focus=(900, 700))
S(T('विक्रम ने कलश, अम्मा के') - .2, dry_eve, X(VV, 1250, G, .62, face=-.4, arms=('down', 'present'), hold=kal(), arm='present'), X(BUDHIYA, 760, G, .64, face=.4, eyes='wide', mouth='o'), X(GUNGUN, 560, G, .5, face=.4, eyes='wide'))
S(T('बोले, अम्मा, ये आपके लिए') - .2, dry_eve, X(VV, 960, CU, 1.4, face=-.1, talk=[sp('बोले, अम्मा, ये आपके लिए', 'साथ बाँटना')], arms=('down', 'present'), hold=kal(.5), arm='present'),
  bubbles=[B('सबके साथ बाँटना', 520, 200, (1, 1), 'पूरे गाँव के साथ बाँटना')])
tjh = T('अम्मा ने कलश झुकाया')
S(tjh - .2, dry_eve, Kal(660, 1000, .55, pour='gehun', dx=380, drop=10), X(BUDHIYA, 420, G, .62, face=.4, eyes='wide', mouth='o', arms=('hat', 'down')),
  X(GUNGUN, 1450, G, .5, face=-.4, laugh=True, arms=('hat', 'hat')), after=burst(tjh + .3, 700, 700, 500))
tdo = T('पूरा गाँव दौड़ कर आया')
S(tdo - .2, dry_eve, Kal(560, 1000, .5, pour='chawal', dx=300, drop=10), F(lambda c, t: villagers(c, t, x0=lerp(1950, 1100, ease(K(t, tdo, 2.5))))))
S(T('सबकी थालियाँ भर गईं') - .2, dry_eve, push=(1.0, 1.06), focus=(960, 650),
  after=lambda c, t: [thali(c, 400 + k * 380, 800 + 40 * (k % 2), .9, t) for k in range(4)])
tbg = T('तभी आसमान में, बादल')
S(tbg - .2, dry_eve, X(BUDHIYA, 700, G, .62, face=.2, eyes='wide', mouth='o', arms=('hat', 'down')), X(GUNGUN, 960, G, .5, face=0, eyes='wide'), F(lambda c, t: villagers(c, t, x0=1250, n=3)),
  after=many(lambda c, t: (kaala_badal(c, 600, 220, 1.2, t, rain=False), kaala_badal(c, 1300, 180, 1.4, t, rain=False)), lambda c, t: bijli(c, t, tbg + .6, x=1100)))
tfr = T('और तीन साल बाद, पहली')
S(tfr - .2, lambda c, t: (haripur_khet(c, t, 'eve', crop='green' if t > tfr + 1.2 else 'dry', tree=True, well_x=-600), hari_barsat(c, t)), X(GUNGUN, 960, G, .5, face=0, laugh=True, arms=('hat', 'hat')),
  after=burst(tfr + 1.2, 960, 850, 900))
S(T('लोग बारिश में नाचने लगे') - .2, green_rain, F(lambda c, t: villagers(c, t, dance=True, x0=300)), X(BUDHIYA, 1300, G, .6, face=-.3, laugh=True, clap=True), X(GUNGUN, 1550, G, .48, face=-.3, laugh=True, clap=True))
S(T('गुड़िया ने पूछा, आप कौन') - .2, green_rain, X(GUNGUN, 960, CU + 60, 1.5, face=.1, talk=[sp('गुड़िया ने पूछा, आप कौन')], arms=('down', 'gesture')),
  bubbles=[B('आप कौन हो?', 1450, 220, (-1, 1), 'गुड़िया ने पूछा, आप कौन')])
S(T('विक्रम मुस्कुराए. बोले, बस') - .2, green_rain, X(VV, 960, CU, 1.4, face=-.1, talk=[sp('बस एक मुसाफ़िर')], mouth=None), bubbles=[B('बस एक मुसाफ़िर', 1450, 200, (-1, 1), 'बस एक मुसाफ़िर')])
tch = T('और वो चुपचाप, अँधेरे में')
S(tch - .2, green_night, X(VV, 0, G, .58, face=.4, move=(tch, tch + 4.5, 900, 1900)), F(lambda c, t: villagers(c, t, dance=True, x0=200, n=3)))
S(T('किसी को पता ही नहीं चला') - .2, green_night, X(VV, 960, CU, 1.4, face=.2, mouth='smile', eyes='closed'), F(lambda c, t: actor(c, 960, CU, 1.4, VIKRAM, t, mouth='smile', eyes='closed') if t > T('कि वो राजा विक्रमादित्य') else None),
  after=many(burst(T('कि वो राजा विक्रमादित्य'), 960, 400, 500), lambda c, t: _stars(c, t, n=30, y1=300)))

# =================================================================== 6. Bhoj's answer
t6 = CH('राजा भोज का जवाब') + 1.4
S(t6 - .2, aangan_fest, throne(glow=.5, gone=0), P(0, 0, .5, spec=CHITRALEKHA, path=(t6, t6 + 1.6, (600, G, .5), (1050, G, .5))), X(BHOJ, 1450, G, .64, face=-.4))
S(T('बोली, राजा भोज, विक्रम') - .2, aangan_fest, P(960, CU, 1.3, spec=CHITRALEKHA, talk=[sp('बोली, राजा भोज, विक्रम', 'कुछ नहीं रखा')], arms=('down', 'gesture')))
S(T('पर उन्होंने अपने लिए, कुछ') - .2, aangan_fest, P(700, G, .55, spec=CHITRALEKHA, talk=[sp('पर उन्होंने अपने लिए, कुछ')]), X(BHOJ, 1500, G, .64, face=-.4, arms=('chin', 'down')),
  after=thought(1100, 340, 200, lambda c, t: (dry_eve(c, t), akshay_kalash(c, 1100, 520, .35, t, glow=.6), actor(c, 1000, 540, .28, BUDHIYA, t, mouth='smile')), tail=(-1, 1)))
S(T('क्या तुम ऐसा कर सकते हो') - .2, aangan_fest, P(960, CU, 1.3, spec=CHITRALEKHA, talk=[sp('क्या तुम ऐसा कर सकते हो')], eyes='wide', arms=('down', 'hat')), after=qmarks(960, 300, 420),
  bubbles=[B('क्या तुम कर सकते हो?', 960, 130, (0, 1), 'क्या तुम ऐसा कर सकते हो')])
S(T('राजा भोज चुप हो गए') - .2, aangan_fest, X(BHOJ, 960, CU, 1.4, face=0, eyes='closed', mouth='flat', arms=('chin', 'down'), brow=.6))
S(T('उन्होंने अपने ख़ज़ाने') - .2, aangan, X(BHOJ, 700, CU, 1.3, face=.3, arms=('chin', 'down'), brow=.6, mouth='flat'),
  after=thought(1400, 360, 210, lambda c, t: (_grad(c, '#5A3A2A', '#8A5A3A', 140, 580), coin_pile(c, 1400, 520, 1.3), manik_pile(c, 1480, 520, .9, t)), tail=(-1, 1)))
S(T('अपने महल के बारे में') - .2, aangan, X(BHOJ, 700, CU, 1.3, face=.3, arms=('chin', 'down'), brow=.6, mouth='flat'),
  after=thought(1400, 360, 210, lambda c, t: (_grad(c, '#9FD3E6', '#F4E6C8', 140, 580), haveli(c, 1400, 540, .5, t)), tail=(-1, 1)))
S(T('फिर धीरे से बोले, अभी नहीं') - .2, aangan_fest, X(BHOJ, 960, CU, 1.4, face=0, talk=[sp('फिर धीरे से बोले, अभी नहीं', 'एक दिन, ज़रूर')], arms=('down', 'gesture')),
  bubbles=[B('एक दिन, ज़रूर!', 960, 150, (0, 1), 'पर एक दिन, ज़रूर')])
tpb = T('और वो फिर, सिंहासन से पीछे')
S(tpb - .2, aangan_fest, throne(glow=.5, gone=0), P(860, G, .5, spec=CHITRALEKHA), X(BHOJ, 0, G, .64, face=-.4, move=(tpb, tpb + 1.6, 1200, 1500)))
tbk = T('चित्रलेखा ख़ुश होकर चमकी')
S(tbk - .2, aangan_fest, throne(glow=.8, gone=0, back=tbk + 2.4), P(0, 0, .55, spec=CHITRALEKHA, path=(tbk + .4, tbk + 2.4, (900, G, .55), (SLOT[0], SLOT[1], .12)), mouth='smile'),
  X(BHOJ, 1500, G, .64, face=-.4, mouth='smile', arms=('down', 'chin')), after=burst(tbk + 2.4, SLOT[0], SLOT[1] - 60, 500))
S(T('पर सिंहासन पर, अभी तीस') - .2, aangan_fest, throne(glow=.7), push=(1.0, 1.2), focus=(620, 700),
  after=lambda c, t: [twinkle(c, 620 + 380 * math.cos(k * .7 + t), 650 + 320 * math.sin(k * .7 + t), 22, '#FFFFFF', 220) for k in range(9)])
S(T('सिंहासन बत्तीसी के ये किस्से') - .2, aangan, throne(glow=.4), X(BHOJ, 1400, G, .64, face=-.4, mouth='smile'), X(MANTRI, 1680, G, .58, face=-.4), push=(1.0, 1.05))
S(T('और इस कहानी की सीख है') - .2, green_rain, Kal(760, 1000, .55, pour='chawal', dx=300, drop=10), X(BUDHIYA, 420, G, .6, face=.4, laugh=True), X(GUNGUN, 1450, G, .48, face=-.4, laugh=True, clap=True),
  after=lambda c, t: heart_icon(c, 1300, 360, 2.0 + .2 * math.sin(t * 6)))
S(T('जो बाँटता है, उसका') - .2, cave_gold, Kal(960, 1240, 1.8, eyes='closed'), after=many(sparkle(960, 500, 500), lambda c, t: coin_pile(c, 1500, 1000, 1.4)))
S(T('अब आप बताइए, अगर आपको') - .2, cave, Kal(960, 1240, 1.8, wink=(T('तो आप उससे क्या माँगते'), T('तो आप उससे क्या माँगते') + 1.0)), after=qmarks(960, 300, 520))
S(T('ऐसी ही और कहानियों') - .2, aangan_fest, throne(glow=.6), P(1150, G, .5, spec=CHITRALEKHA, mouth='smile', arms=('down', 'hat')), X(BHOJ, 1550, G, .62, face=-.4, mouth='smile'), push=(1.0, 1.05), focus=(900, 600))


@doc.screen
def words(c, t):
    ta_, tb_ = T('ये है सिंहासन बत्तीसी की दूसरी') + .2, CH('दूसरी पुतली जागी') - .2
    a = max(0.0, min(1.0, (t - ta_) / .8, (tb_ - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#2A1030', 170 * a, blur=80))
        dtext(c, 'सिंहासन बत्तीसी · कहानी 2', 960, 360, 60, SERIF, '#FFE070', 'center', 255 * a, wght=700)
        dtext(c, 'जादुई', 960, 545, 150, SERIF, '#FFFFFF', 'center', 255 * a, wght=700)
        dtext(c, 'कलश', 960, 735, 170, SERIF, '#F2C84A', 'center', 255 * a, wght=700)
    statement(c, t, T('मैं हूँ चित्रलेखा') - .1, T('फिर सोचना, क्या तुम') - .2, 'चित्रलेखा', sub='दूसरी पुतली', y=200, size=70)
    statement(c, t, T('वहाँ, तीन साल से बारिश') + .3, T('खेत सूख कर, फट गए') - .2, 'तीन साल का सूखा', y=200, size=72)
    statement(c, t, T('सोचिए, आप वहाँ होते') + .2, T('विक्रम ने ठान लिया') - .3, 'आप होते, तो?', sub='सोचिए', y=860, size=72)
    statement(c, t, T('अक्षय कलश. उसका अनाज') - .1, T('पर वहाँ तक, सिर्फ़ वही') - .2, 'अक्षय कलश', sub='कभी ख़ाली नहीं', y=880, size=70)
    statement(c, t, T('पहली परीक्षा, एक गहरी') + .2, T('न पुल, न नाव') - .2, 'पहली परीक्षा', sub='नीली नदी', y=200, size=72)
    statement(c, t, T('दूसरी परीक्षा, तपता हुआ') + .2, T('वहाँ एक प्यासा बूढ़ा') - .2, 'दूसरी परीक्षा', sub='तपता रेगिस्तान', y=200, size=72)
    statement(c, t, T('तीसरी परीक्षा, एक अँधेरी') + .2, T('दरवाज़ा बोला, सच बोलो') - .2, 'तीसरी परीक्षा', sub='बोलने वाली गुफा', y=200, size=72)
    statement(c, t, T('किसी को पता ही नहीं चला') + .3, CH('राजा भोज का जवाब') - .3, 'राजा विक्रमादित्य!', y=880, size=80)
    statement(c, t, T('पर सिंहासन पर, अभी तीस') + 1.0, T('सिंहासन बत्तीसी के ये किस्से') - .2, 'अभी तीस पुतलियाँ और!', y=200, size=64)
    statement(c, t, T('सिंहासन बत्तीसी के ये किस्से') + .2, T('और इस कहानी की सीख है') - .3, 'सिंहासन बत्तीसी', sub='पुरानी लोककथाएँ', y=200, size=80)
    statement(c, t, T('जो बाँटता है, उसका') - .1, T('अब आप बताइए, अगर आपको') - .3, 'जो बाँटता है', sub='उसका ख़ज़ाना कभी ख़ाली नहीं होता', y=200, size=72)
    statement(c, t, T('अब आप बताइए, अगर आपको') + .3, T('ऐसी ही और कहानियों') - .3, 'आप क्या माँगते?', sub='कमेंट में बताओ', y=200, size=72)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)

doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
