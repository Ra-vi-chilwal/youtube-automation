"""घमंडी हाथी और नटखट बंदर (सोने का जादुई आम) — Panchatantra-style jungle comedy, Kissa-Kothri's own story (owner's request
2026-12-31: "bandar hathi vali majedaar video … jisse ache views aaye"). The magic mango tree narrates. 100% cartoon (tools/cartoon.py)."""
import sys, os, math, random
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _grad, _stars, _moon
from doc import text as dtext, SERIF

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'मैं बड़ा, नहीं मैं बड़ा': 'जंगल का झगड़ा', 'उल्लू दादा की शर्त': 'सोने का आम', 'चिंटू और तैरता हुआ लट्ठा': 'लट्ठा या मगरमच्छ?',
    'गज्जू और भनभन मधुमक्खियाँ': 'भन भन भन!', 'दोस्ती की सवारी': 'साथ चलें?', 'सोने के आम का राज़': 'असली जादू'})
def sp(a, b=None, n=1): return (T(a), E(b or a, n))
GROUND = 1010
HEAD = lambda y, s: y - 419 * s
THRONE = (1510, 760, .62)

# ---------------------------------------------------------------- scene builder
class X:
    """one actor: talk=[(a,b)], move=(t0,t1,x0,x1), laugh, tear; ride = Betaal on the shoulder (talk ranges for him);
    hold(c, hx, hy, s, t) draws a prop in the right hand; chandan = sandal dots on the cheeks; smoke = angry ears"""
    def __init__(self, spec, x, y, s, talk=(), move=None, laugh=False, tear=False, ride=None, hold=None, arm='present', chandan=None,
                 smoke=False, garland=False, stone=None, crack=None, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.laugh, self.tear = spec, x, y, s, talk, move, laugh, tear
        self.ride, self.hold, self.arm, self.chandan, self.smoke, self.garland, self.kw = ride, hold, arm, chandan, smoke, garland, kw
        self.stone, self.crack = stone, crack     # stone=(t0, t1) turn to stone (or 1.0 = already stone); crack=(t0, t1) break out
    def draw(self, c, t):
        x = self.x; walking = False; kw = dict(self.kw); y = self.y
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.laugh:
            kw.setdefault('eyes', 'closed'); kw.setdefault('mouth', 'open'); y -= 8 * self.s * abs(math.sin(t * 9))
        f = kw.get('face', 0)
        if self.ride is not None:
            betaal_ride(c, x, y, self.s, t, talk=any(a <= t <= b for a, b in self.ride), face=1 if f >= 0 else -1)
        talking = any(a <= t <= b for a, b in self.talk)
        if self.stone is not None:
            sk = self.stone if not isinstance(self.stone, tuple) else ease(K(t, self.stone[0], self.stone[1] - self.stone[0]))
            ck = 0.0
            if self.crack: ck = K(t, self.crack[0], self.crack[1] - self.crack[0]); sk = sk if ck < 1 else 0.0; ck = math.sin(math.pi * min(ck, 1)) if ck < 1 else 0.0
            patthar_actor(c, x, y, self.s, self.spec, t, k=sk, cracks=ck, talk=talking and sk <= 0, walk=walking, phase=self.x * .01, **kw)
        else:
            actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **kw)
        if self.tear: tears(c, x, y, self.s, t, f)
        if self.garland: varmala(c, x, y, self.s)
        if self.chandan is not None and t >= self.chandan: chandan_cheek(c, x, y, self.s, f)
        if self.smoke: smoke_ears(c, x, y, self.s, t, f)
        if self.hold:
            hx_, hy_ = {'present': (208, -338), 'hold': (44, -214), 'chin': (62, -322), 'gesture': (152, -352), 'hat': (104, -482)}[self.arm]
            self.hold(c, x + hx_ * self.s, y + hy_ * self.s, self.s, t)

class Bt:
    """the Betaal on his own: x,y = anchor; path=(t0,t1,(x0,y0),(x1,y1),h) flies along an arc"""
    def __init__(self, x, y, s, talk=(), path=None, laugh=False):
        self.x, self.y, self.s, self.talk, self.path, self.laugh = x, y, s, talk, path, laugh
    def draw(self, c, t):
        x, y = self.x, self.y
        if self.path:
            t0, t1, p0, p1, h = self.path; k = K(t, t0, t1 - t0)
            x, y = lerp(p0[0], p1[0], ease(k)), lerp(p0[1], p1[1], ease(k)) - h * math.sin(math.pi * k)
        talking = any(a <= t <= b for a, b in self.talk) or (self.laugh and int(t * 6) % 2)
        y2 = y - (10 * self.s * abs(math.sin(t * 9)) if self.laugh else 0)
        betaal(c, x, y2, self.s, t, talk=talking)

def scene(bg, *cast, bubbles=(), push=(1.0, 1.06), focus=(960, 600), after=None, before=None):
    def draw(c, t):
        bg(c, t)
        if before: before(c, t)
        for a in cast: a.draw(c, t) if hasattr(a, "draw") else a(c, t)
        if after: after(c, t)
    def fn(c, t, u):
        z = push[0] + (push[1] - push[0]) * ease(u)
        c.save(); c.translate(focus[0], focus[1]); c.scale(z, z); c.translate(-focus[0], -focus[1]); draw(c, t); c.restore()
        for (txt, bx, by, tail, a, b) in bubbles: speech(c, t, a, b, txt, bx, by, tail=tail)
    return fn

SCENE_T = []
HILLS = set()
def S(t, *a, **k):
    SCENE_T.append(t); a = list(a)
    doc.scene(t, scene(*a, **k), paper_bg=False)
def B(txt, x, y, tail, a, b=None, extra=.6): return (txt, x, y, tail, T(a), E(b or a) + extra)

# ---------------------------------------------------------------- sets + effects
def jungle(c, t): forest_night(c, t); ullu(c, 300, 520, .5, t)
def tree(c, t): betaal_tree(c, t)
def tree_empty(c, t): betaal_tree(c, t, hang=False)
def court(c, t): darbar(c, t)
def store(c, t): bhandar(c, t, rubies=True)
def store_plain(c, t): bhandar(c, t, rubies=False)
def pond(c, t): kamal_talab(c, t)
def varanasi(c, t): palace_terrace(c, t)
def palace_night(c, t): palace_terrace(c, t, mode='night')
def gaon(c, t): village(c, t)
def aangan(c, t): courtyard(c, t); _garlands(c, t)
def _garlands(c, t):
    for k in range(3):
        y = 480 + k * 60
        for j in range(16): circ(c, 1150 + j * 40, y + 20 * math.sin(j / 15 * math.pi), 12, '#F28A1A' if (j + k) % 2 else '#F2C21A', 1.6)
def baba_hut(c, t): kutiya(c, t)
def shop(c, t): sunar_dukan(c, t)
def wedding(c, t): vivah_mandap(c, t)
def sad_room(c, t): dukh_mahal(c, t)
def night_sky(c, t):
    _grad(c, '#0E1A30', '#24304A', 0, 1080); _stars(c, t, n=60, y1=1000)
    for k in range(5): c.drawCircle(200 + k * 400, 1000, 260, fp('#B8C8C0', 22, blur=40))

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
def qmarks(x, y, r=150, col='#F2C84A'):
    def f(c, t):
        for k in range(3):
            a = t * 1.6 + k * 2.1
            dtext(c, '?', x + r * math.cos(a), y + r * .45 * math.sin(a), 140, SERIF, col, 'center', 230, wght=700)
    return f
def thought(x, y, r, inner, tail=(-1, 1), bg='#FFF2D0'):
    def f(c, t):
        circ(c, x, y, r, '#FFFDF6', 6); circ(c, x + tail[0] * (r + 40), y + tail[1] * (r + 30), 26, '#FFFDF6', 4); circ(c, x + tail[0] * (r + 80), y + tail[1] * (r + 70), 15, '#FFFDF6', 3)
        c.save(); c.clipPath(skia.Path().addCircle(x, y, r - 6), doAntiAlias=True); c.drawRect(skia.Rect(x - r, y - r, x + r, y + r), fp(bg)); inner(c, t); c.restore()
    return f
def word_in(x, y, txt, size=70, col='#B3262A'):
    return lambda c, t: dtext(c, txt, x, y, size, SERIF, col, 'center', 255, wght=700)
def heart(x, y, s=1.6): return lambda c, t: heart_icon(c, x, y, s + .15 * math.sin(t * 6))
def sparkle_burst(x, y, r=170):
    def f(c, t): sparkles_around(c, t, x, y, r, r * .7, 8, '#FFF6C8', 16)
    return f

class F:
    """any drawing as a cast member: fn(c, t)"""
    def __init__(self, fn): self.fn = fn
    def draw(self, c, t): self.fn(c, t)

class Deep:
    """the narrator lamp: flame = number or (t0, t1, f0, f1); gold likewise"""
    def __init__(self, x, y, s, talk=(), flame=1.0, gold=0.0, **kw): self.x, self.y, self.s, self.talk, self.flame, self.gold, self.kw = x, y, s, talk, flame, gold, kw
    def _v(self, v, t):
        if isinstance(v, tuple): t0, t1, a, b = v; return lerp(a, b, ease(K(t, t0, t1 - t0)))
        return v
    def draw(self, c, t):
        bhagya_deep(c, self.x, self.y, self.s, t, flame=self._v(self.flame, t), gold=self._v(self.gold, t),
                    talk=any(a <= t <= b for a, b in self.talk), **self.kw)

class Pari:
    def __init__(self, x, y, s, dim=False, talk=(), rise=None, **kw): self.x, self.y, self.s, self.dim, self.talk, self.rise, self.kw = x, y, s, dim, talk, rise, kw
    def draw(self, c, t):
        y = self.y
        if self.rise: y -= self.rise[2] * ease(K(t, self.rise[0], self.rise[1] - self.rise[0]))
        kw = dict(self.kw)
        if self.dim: kw.setdefault('glow', False); kw.setdefault('wand', False)
        pari(c, self.x, y, self.s, t, spec=BHAGYA_PARI_DIM if self.dim else BHAGYA_PARI, talk=any(a <= t <= b for a, b in self.talk),
             tiara='star', glow_col='#FFE8A0', wing_col='#FFF2C8' if not self.dim else '#C8D0D8', **kw)

# ---------------------------------------------------------------- the animals as cast members
class A:
    """an animal: fn(c, x, y, s, t, talk=, walk=, **kw); move=(t0, t1, x0, x1); hop = little jumps; ymove=(t0, t1, y0, y1)"""
    def __init__(self, fn, x, y, s, talk=(), move=None, ymove=None, hop=0.0, walkkw='walk', **kw):
        self.fn, self.x, self.y, self.s, self.talk, self.move, self.ymove, self.hop, self.walkkw, self.kw = fn, x, y, s, talk, move, ymove, hop, walkkw, kw
    def draw(self, c, t):
        x, y = self.x, self.y; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.ymove:
            t0, t1, y0, y1 = self.ymove; y = lerp(y0, y1, ease(K(t, t0, t1 - t0)))
        if self.hop: y -= self.hop * self.s * abs(math.sin(t * 8))
        kw = dict(self.kw); kw['talk'] = any(a <= t <= b for a, b in self.talk)
        if self.walkkw and walking: kw[self.walkkw] = True
        self.fn(c, x, y, self.s, t, **kw)

def _ullu(c, x, y, s, t, talk=False, **kw): ullu(c, x, y, s, t, hoot=talk and int(t * 6) % 2 == 0)
def _magar(c, x, y, s, t, talk=False, walk=False, **kw): magar(c, x, y, s, t, talk=talk, swim=walk, **kw)
def _titar(c, x, y, s, t, talk=False, walk=False, **kw): titar(c, x, y, s, t, talk=talk, **kw)
CH_ = lambda x, y=1010, s=.9, **k: A(monkey, x, y, s, **k)          # चिंटू
GJ = lambda x, y=1010, s=.75, **k: A(hathi, x, y, s, **k)            # गज्जू
MG = lambda x, y=900, s=.6, **k: A(_magar, x, y, s, **k)             # मगरू
UL = lambda x, y, s=1.0, **k: A(_ullu, x, y, s, walkkw=None, **k)    # उल्लू दादा

# ---------------------------------------------------------------- sets
def van(c, t): jungle_path(c, t, 'day')
def van_eve(c, t): jungle_path(c, t, 'eve') if True else None
def ghat(c, t): nadi(c, t, 'day')
def tapu(c, t, **kw): tapu_nadi(c, t, 'day', **kw)
def tapu_e(c, t, **kw): tapu_nadi(c, t, 'eve', **kw)
def tapu_talk(a, b=None, mode='day', **kw):
    """the island set with the tree talking during the phrase a..b"""
    r = sp(a, b)
    return lambda c, t: tapu_nadi(c, t, mode, talk=r[0] <= t <= r[1], **kw)
def tree_cu(talk=None, mode='day', eyes='dot', mouth=None, glow=1.0, mangoes=0, shake=0.0):
    r = sp(*talk) if talk else (-1, -1)
    def f(c, t):
        _grad(c, '#8FD0EC' if mode == 'day' else '#F28A4A', '#E4F6FA' if mode == 'day' else '#FCD8A0', 0, 1080)
        aam_ped(c, 960, 1260, 1.1, t, talk=r[0] <= t <= r[1], eyes=eyes, mouth=mouth, glow=glow, mangoes=mangoes, shake=shake)
    return f
def ullu_branch(c, t, mode='day'):
    jungle_path(c, t, mode); c.drawLine(300, 470, 1500, 430, ink(40, '#7A5032'))
    for (cx, cy, r) in ((300, 380, 160), (1500, 340, 170), (900, 300, 200)): circ(c, cx, cy, r, '#3E8E3E', 5)
def owl_cu(talk=None, eyes=None):
    r = sp(*talk) if talk else (-1, -1)
    def f(c, t):
        _grad(c, '#8FD0EC', '#E4F6FA', 0, 1080)
        for (cx, cy, rr) in ((200, 200, 300), (1700, 180, 320), (960, 60, 300)): circ(c, cx, cy, rr, '#3E8E3E', 5)
        c.drawLine(0, 1000, 1920, 960, ink(70, '#7A5032'))
        ullu(c, 960, 990, 4.2, t, hoot=r[0] <= t <= r[1] and int(t * 6) % 2 == 0)
    return f
def dawat(c, t):
    jungle_path(c, t, 'night' if False else 'eve')
    for k in range(9): oval(c, 760 + (k % 5) * 80 - (k // 5) * -40, 1000 - (k // 5) * 50, 820 + (k % 5) * 80 - (k // 5) * -40, 1060 - (k // 5) * 50, '#F2B830', 3, '#8A5A10')
    for k in range(5):
        x = 200 + k * 380; c.drawLine(x, 120, x + 380, 160, ink(3, '#5A3A22'))
        circ(c, x + 190, 160, 22, ['#E8402A', '#F2C84A', '#3A9A4A', '#3A7EC8', '#E05AA8'][k], 3)
def burst(t0, x, y, col='#FFE08A'): return lambda c, t: magic_burst(c, t, t0, x, y, 2.2, 700, col)
def ring_sparkle(x, y, r, col='#F2C84A'): return lambda c, t: sparkles_around(c, t, x, y, r, r * .7, 9, col, 16)
def notes(x, y, col='#3A7EC8'): return lambda c, t: singing_notes(c, t, x, y, 3, col)
def wf(y0=900, x0=0, x1=1920): return lambda c, t: water_front(c, t, y0, x0=x0, x1=x1)
def splash_at(t0, x, y, s=1.5): return lambda c, t: splash(c, x, y, t, t0, s)
def bees(x, y, n=14, r=200, follow=None):
    def f(c, t):
        xx = x if not follow else lerp(follow[2], follow[3], ease(K(t, follow[0], follow[1] - follow[0])))
        makkhi_jhund(c, xx, y, t, n, r, 1.2)
    return f
def peel(x, y, s=1.2): return lambda c, t: chhilka(c, x, y, s)
def gold_aam(x, y, s=1.4, glow=1.0): return lambda c, t: sona_aam(c, x, y, s, t, glow)
def banana(c, hx, hy): oval(c, hx - 10, hy - 50, hx + 12, hy + 10, '#F2D23A', 3, '#8A6A10')
def aam_hold(c, hx, hy): sona_aam(c, hx, hy - 40, .9, 0.0, .8)
def sun_clock(txt):
    def f(c, t):
        from doc import tw
        w = tw(txt, 44, SERIF) + 50; cx = min(1730, 1890 - w / 2)
        circ(c, cx, 160, 70, '#FFD23A', 5); c.drawCircle(cx, 160, 120, fp('#FFE08A', 120, blur=30))
        rect(c, cx - w / 2, 250, cx + w / 2, 310, '#2A1D12', 0.1, r=16); dtext(c, txt, cx, 296, 44, SERIF, '#FFFFFF', 'center', 255, wght=700)
    return f
GROUND = 1010
WL_ = lambda c, t: wind_lines(c, t, 700, 800, 6, -1)

# =================================================================== 0. cold open (present tense) + title
S(0, tapu, GJ(800, 1060, .8, face=1, eyes='closed', mouth='o', trunk='up'), F(wf(900, 0, 1150)), after=many(splash_at(0.2, 800, 900, 2.0), pop(.2, 'धड़ाम!', 800, 220, 140, '#E8402A', 1.6)),
  push=(1.0, 1.08), focus=(900, 650))
S(T('और एक बंदर, पूँछ से') - .2, ghat, CH_(NADI_LOW[0], NADI_LOW[1], 1.0, pose='hang', eyes='wide', mouth='o'), MG(860, 860, .9, face=-1, jaw=.8, water=860), push=(1.0, 1.1), focus=(500, 600))
S(T('और दोनों की नज़र') - .2, tree_cu(talk=('मुझ पर है',)), push=(1.0, 1.05), focus=(960, 500))
S(T('मैं हूँ, नदी के उस पार') - .2, tapu_talk('मैं हूँ, नदी के उस पार', 'जादुई पेड़', tree_x=1150, tree_s=1.05), push=(1.0, 1.12), focus=(1150, 400))
S(T('पर ये दोनों, यहाँ आए') - .2, van, CH_(700, 1010, 1.0, face=1, eyes='wide', mouth='o'), GJ(1250, 1010, .85, face=-1, eyes='wide', mouth='o'), after=qmarks(960, 300, 300))
S(T('और मेरा सोने का आम') - .2, tree_cu(talk=('और मेरा सोने का आम', 'मिला किसे')), push=(1.0, 1.25), focus=(960, 330))
S(T('ये राज़, कहानी के आख़िर') - .2, tapu_e, push=(1.0, 1.06), after=sun_clock('राज़?'))
S(T('तो सुनिए, घमंडी हाथी') - .2, van, push=(1.0, 1.05))

# =================================================================== 1. मैं बड़ा, नहीं मैं बड़ा
t1 = CH('मैं बड़ा, नहीं मैं बड़ा') + 1.4
S(t1 - .2, van, push=(1.0, 1.1), focus=(960, 600), after=many(lambda c, t: titli(c, 500 + 60 * math.sin(t), 500, t), lambda c, t: titli(c, 1400, 420 + 40 * math.sin(t * 1.3), t, '#7AC8F0', 1)))
S(T('हरे भरे जंगल में, एक हाथी') - .2, van, GJ(0, move=(T('हरे भरे जंगल में, एक हाथी'), T('हरे भरे जंगल में, एक हाथी') + 4, 200, 900), face=1), after=pop(T('नाम था, गज्जू'), 'गज्जू', 900, 200, 110, '#5A6AA8', 2.4))
S(T('बड़ा सा, ताक़तवर') - .2, van, GJ(960, 1450, 1.7, face=.6, trunk='up', eyes='half', mouth='smile'), push=(1.0, 1.06))
S(T('और उसी जंगल में रहता था') - .2, van, CH_(0, move=(T('और उसी जंगल में रहता था'), T('और उसी जंगल में रहता था') + 3, 1700, 1000), face=-1, hop=40), after=pop(T('चिंटू. छोटा सा'), 'चिंटू', 1000, 300, 110, '#B8682A', 2.4))
S(T('छोटा सा, फुर्तीला') - .2, van, CH_(960, 1250, 2.4, face=.6, eyes='closed', mouth='open', arms=('down', 'wave')), push=(1.0, 1.05))
S(T('एक सुबह, गज्जू नदी पर') - .2, ghat, GJ(1100, 1010, .8, face=-1, trunk='reach', reach=40), CH_(NADI_LOW[0], NADI_LOW[1], .8, pose='hang'))
S(T('ऊपर पेड़ पर बैठे चिंटू') - .2, ghat, CH_(NADI_LOW[0], NADI_LOW[1] + 10, .9, face=1, arms=('down', 'eat'), hold=banana, talk=[]), GJ(1250, 1010, .8, face=-1, trunk='reach', reach=40), push=(1.0, 1.12), focus=(500, 500))
tc = T('और छिलका, नीचे फेंक')
S(T('और छिलका, नीचे फेंक') - .2, ghat, CH_(NADI_LOW[0], NADI_LOW[1] + 10, .9, face=1, arms=('down', 'throw'), eyes='closed', mouth='open'),
  F(lambda c, t: chhilka(c, lerp(500, 980, ease(K(t, tc, 1.2))), lerp(500, 1000, ease(K(t, tc, 1.2))), 1.2)), GJ(1250, 1010, .8, face=-1))
tp = T('गज्जू का पैर पड़ा')
S(tp - .2, ghat, peel(1000, 1005), GJ(0, move=(tp, tp + 2.5, 1300, 1050), face=-1), push=(1.0, 1.1), focus=(1050, 800))
td = T('और… धड़ाम')
S(td - .2, ghat, GJ(1050, 1010, .8, face=-1, eyes='closed', mouth='o', trunk='up', ymove=(td, td + .4, 1010, 1060)), after=many(splash_at(td + .3, 1050, 1000, 2.2), pop(td + .3, 'धड़ाम!', 1050, 230, 150, '#E8402A', 1.6)),
  push=(1.0, 1.04))
S(T('पूरा जंगल हँस पड़ा') - .2, van, CH_(500, 1010, 1.0, face=1, eyes='closed', mouth='open', hop=30), A(_titar, 800, 1010, .6, walkkw=None, hop=20), A(lambda c, x, y, s, t, **k: kauwa(c, x, y, s, t, talk=True), 1150, 1010, .8, walkkw=None, hop=15),
  A(lambda c, x, y, s, t, **k: khargosh(c, x, y, s, t, eyes='closed', mouth='open'), 1450, 1010, .7, walkkw=None, hop=25), after=pop(T('पूरा जंगल हँस पड़ा') + .2, 'हा हा हा!', 960, 220, 120, '#E8602A', 2.2))
S(T('गज्जू ग़ुस्से में चिंघाड़ा') - .2, ghat, GJ(960, 1500, 1.8, face=-.3, trunk='up', talk=[sp('अरे छोटू', 'तो तू उड़ जाए')]), after=pop(T('गज्जू ग़ुस्से में चिंघाड़ा') + .3, 'हुआआँ!', 1400, 250, 110, '#5A6AA8', 1.4),
  bubbles=[B('अरे छोटू!', 700, 160, (.3, 1), 'अरे छोटू')])
S(T('मैं जंगल का सबसे ताक़तवर') - .2, ghat, GJ(1100, 1010, .85, face=-1, talk=[sp('मैं जंगल का सबसे ताक़तवर', 'तो तू उड़ जाए')], trunk='up'), CH_(NADI_LOW[0], NADI_LOW[1], .8, pose='hang', eyes='wide'),
  bubbles=[B('एक फूँक, और तू उड़ जाए!', 1100, 200, (0, 1), 'एक फूँक मारूँ')])
S(T('चिंटू हँसा. ताक़त से') - .2, ghat, CH_(960, 1250, 2.4, face=.3, talk=[sp('चिंटू हँसा. ताक़त से', 'हाथी दादा')], arms=('down', 'hip')))
S(T('मैं पल भर में') - .2, ghat, CH_(0, 1010, .9, move=(T('मैं पल भर में'), T('मैं पल भर में') + 1.2, 1200, NADI_TOP[0]), ymove=(T('मैं पल भर में') + 1.2, T('मैं पल भर में') + 2.4, 1010, NADI_TOP[1] + 10), face=-1),
  after=lambda c, t: wind_lines(c, t, 700, 500, 5, 1))
S(T('तुम तो पेड़ पर चढ़ भी') - .2, ghat, CH_(NADI_LOW[0], NADI_LOW[1] + 10, .9, face=1, talk=[sp('तुम तो पेड़ पर चढ़ भी', 'नहीं सकते')], arms=('down', 'wave')), GJ(1250, 1010, .8, face=-1, eyes='wide', mouth='o'),
  bubbles=[B('चढ़ के दिखाओ!', 500, 200, (0, 1), 'तुम तो पेड़ पर चढ़ भी')])
S(T('मैं बड़ा! नहीं, मैं बड़ा') - .2, van, CH_(760, 1010, 1.0, face=1, talk=[sp('नहीं, मैं बड़ा')], hop=30, arms=('down', 'fist')), GJ(1250, 1010, .85, face=-1, talk=[sp('मैं बड़ा! नहीं')], trunk='up'),
  bubbles=[B('मैं बड़ा!', 1300, 200, (0, 1), 'मैं बड़ा! नहीं'), B('नहीं, मैं बड़ा!', 600, 260, (.3, 1), 'नहीं, मैं बड़ा')])
S(T('और तभी ऊपर से') - .2, ullu_branch, UL(960, 470, 1.6), CH_(500, 1010, .9, face=1, eyes='wide', mouth='o'), GJ(1400, 1010, .75, face=-1, eyes='wide', mouth='o'),
  after=pop(T('किसी ने ज़ोर से कहा') + 1.0, 'चुप!', 960, 160, 160, '#E8402A', 1.6), push=(1.0, 1.08), focus=(960, 450))

# =================================================================== 2. उल्लू दादा की शर्त
t2 = CH('उल्लू दादा की शर्त') + 1.4
S(t2 - .2, owl_cu(talk=('वो थे उल्लू दादा', 'सबसे समझदार')), push=(1.0, 1.06), after=pop(T('वो थे उल्लू दादा') + .2, 'उल्लू दादा', 960, 160, 100, '#7A5032', 2.6))
S(T('बोले, झगड़ा बंद करो') - .2, ullu_branch, UL(960, 470, 1.6, talk=[sp('बोले, झगड़ा बंद करो')]), CH_(500, 1010, .9, face=1, mouth='flat'), GJ(1400, 1010, .75, face=-1, mouth='flat'),
  bubbles=[B('झगड़ा बंद!', 960, 160, (0, 1), 'बोले, झगड़ा बंद करो')])
S(T('नदी के उस पार, एक जादुई') - .2, tapu_talk('नदी के उस पार, एक जादुई', 'पेड़ है'), push=(1.0, 1.12), focus=(1500, 500))
S(T('उस पर साल में एक बार') - .2, tree_cu(), push=(1.2, 1.55), focus=(960, 330), after=pop(T('एक सोने का आम उगता') + .2, 'सोने का आम!', 960, 180, 110, '#E8A020', 2.4))
S(T('जो उसे लाएगा') - .2, owl_cu(talk=('जो उसे लाएगा', 'वही सबसे बड़ा')), push=(1.0, 1.05))
S(T('पर याद रखना, सूरज') - .2, tapu_e, after=sun_clock('सूरज ढलने से पहले!'), push=(1.0, 1.06))
S(T('क्योंकि रात होते ही') - .2, lambda c, t: tapu_nadi(c, t, 'night', glow=max(0, 1 - K(t, T('वो आम ग़ायब') , 1.0))), push=(1.0, 1.15), focus=(1500, 300))
S(T('गज्जू बोला, ये तो मैं ही') - .2, van, GJ(960, 1500, 1.8, face=.2, trunk='up', talk=[sp('गज्जू बोला, ये तो मैं ही', 'लाऊँगा')]), bubbles=[B('मैं ही लाऊँगा!', 960, 160, (0, 1), 'ये तो मैं ही लाऊँगा')])
S(T('चिंटू बोला, सपने में') - .2, van, CH_(960, 1250, 2.4, face=.2, talk=[sp('चिंटू बोला, सपने में', 'भी नहीं')], arms=('down', 'wave'), eyes='closed'), bubbles=[B('सपने में भी नहीं!', 960, 160, (0, 1), 'सपने में भी नहीं')])
tr = T('और दोनों, नदी की तरफ़ भागे')
S(tr - .2, van, CH_(0, move=(tr, tr + 2.5, 300, 2100), face=1, hop=30), GJ(0, move=(tr + .3, tr + 3.2, -200, 2200), face=1), after=WL_)
S(T('सोचिए, आप होते') - .2, lambda c, t: _grad(c, '#3A8A5A', '#7AC88A', 0, 1080), CH_(600, 1010, 1.1, face=1, mouth='smile', arms=('down', 'wave')), GJ(1300, 1010, .85, face=-1, trunk='up'),
  after=many(qmarks(960, 330, 260, '#FFFFFF'), pop(T('हाथी की, या बंदर की'), 'हाथी?', 1300, 200, 90, '#FFFFFF', 1.2), pop(T('या बंदर की'), 'बंदर?', 600, 200, 90, '#FFE08A', 1.4)))
S(T('पर दोनों को, एक बात') - .2, ghat, MG(800, WL + 40, .7, face=1, water=WL + 40, eyes='half'), push=(1.0, 1.12), focus=(800, 700))
S(T('उस नदी में… कोई और') - .2, ghat, MG(1150, WL + 40, 1.6, face=-1, water=WL + 40, mood='laugh'), push=(1.0, 1.06), focus=(960, 700))

# =================================================================== 3. चिंटू और तैरता हुआ लट्ठा
t3 = CH('चिंटू और तैरता हुआ लट्ठा') + 1.4
S(t3 - .2, ghat, CH_(0, move=(t3, t3 + 2.5, -100, 450), face=1, hop=30), push=(1.0, 1.05))
S(T('नदी चौड़ी थी') - .2, tapu, CH_(330, 1010, .9, face=1, eyes='wide', mouth='o', arms=('down', 'scratch')), push=(1.0, 1.04), after=WL_)
S(T('तभी उसे, पानी पर') - .2, ghat, MG(900, WL + 40, .8, face=-1, water=WL + 40, eyes='closed', mood='smile'), CH_(420, 1010, .9, face=1, mouth='smile', arms=('down', 'present')))
tj = T('चिंटू कूदा, और लट्ठे पर')
S(tj - .2, ghat, MG(900, WL + 40, .8, face=-1, water=WL + 40, eyes='closed',
  rider=lambda c, bx, by: monkey(c, bx, by, .7, 0, face=1, mouth='smile', arms=('down', 'wave'))) , push=(1.0, 1.1), focus=(900, 700), after=splash_at(tj + .3, 900, WL + 10, 1.0))
S(T('बोला, वाह, मेरी अपनी नाव') - .2, ghat, MG(900, WL + 40, .8, face=-1, water=WL + 40, eyes='closed',
  rider=lambda c, bx, by: monkey(c, bx, by, .7, 0, face=1, mouth='open', eyes='closed', arms=('down', 'wave'))), bubbles=[B('मेरी अपनी नाव!', 900, 250, (0, 1), 'मेरी अपनी नाव')])
S(T('पर तभी… लट्ठे ने आँखें') - .2, ghat, MG(1150, WL + 40, 1.8, face=-1, water=WL + 40, eyes='wide' if True else 'dot'), push=(1.0, 1.15), focus=(800, 700))
S(T('वो लट्ठा नहीं') - .2, ghat, MG(900, WL + 40, .8, face=-1, water=WL + 40, jaw=.7,
  rider=lambda c, bx, by: monkey(c, bx, by - 30, .7, 0, face=1, eyes='wide', mouth='o', arms=('up', 'up'))), after=pop(T('मगरू मगरमच्छ था') , 'मगरू!', 900, 230, 120, '#2E8A3E', 2.2))
S(T('मगरू बोला, आहा') - .2, ghat, MG(1150, WL + 40, 1.7, face=-1, water=WL + 40, talk=[sp('मगरू बोला, आहा', 'बंदर का नाश्ता')]), bubbles=[B('बंदर का नाश्ता!', 960, 170, (0, 1), 'बंदर का नाश्ता')])
tu = T('चिंटू उछला')
S(tu - .2, ghat, CH_(0, 0, .8, move=(tu, tu + .8, 900, NADI_LOW[0]), ymove=(tu, tu + .8, 760, NADI_LOW[1]), face=-1, eyes='wide', mouth='o', arms=('up', 'up')), MG(900, WL + 40, .8, face=-1, water=WL + 40, jaw=.9),
  push=(1.0, 1.05))
S(T('पूँछ से उल्टा लटक गया') - .2, ghat, CH_(NADI_LOW[0], NADI_LOW[1], 1.0, pose='hang', eyes='wide', mouth='o'), MG(860, 860, .9, face=-1, jaw=.8, water=860), push=(1.0, 1.1), focus=(450, 600))
S(T('नीचे मगरू, कट कट') - .2, ghat, MG(1150, WL + 40, 1.7, face=-1, water=WL + 40, talk=[sp('नीचे मगरू, कट कट', 'दाँत बजा रहा था')]), after=pop(T('कट कट') , 'कट! कट!', 960, 200, 120, '#FFFFFF', 2.0))
tb = T('चिंटू काँपता हुआ')
S(tb - .2, van, CH_(0, move=(tb, tb + 2.0, 1600, 800), face=-1, shiver=True, eyes='wide', mouth='o'))
S(T('बोला, बाप रे') - .2, van, CH_(960, 1250, 2.4, face=.2, shiver=True, talk=[sp('बोला, बाप रे', 'तैरना भी नहीं आता')], arms=('scratch', 'down')), bubbles=[B('बाप रे!', 960, 160, (0, 1), 'बोला, बाप रे')])
S(T('और वो, एक पत्थर पर') - .2, tapu, F(lambda c, t: oval(c, 200, 960, 470, 1040, '#9A948A', 5)), CH_(335, 980, .8, face=1, mouth='flat', eyes='half', arms=('down', 'down')), push=(1.0, 1.08), focus=(400, 800))
S(T('तभी पीछे से, धम धम') - .2, van, F(lambda c, t: c.translate(0, 6 * math.sin(t * 30) * (int(t * 2) % 2))), CH_(800, 1010, .9, face=-1, eyes='wide', mouth='o'),
  after=many(pop(T('धम धम की आवाज़'), 'धम!', 1400, 300, 120, '#5A6AA8', .7), pop(T('धम धम की आवाज़') + .7, 'धम!', 1550, 360, 120, '#5A6AA8', .8)))

# =================================================================== 4. गज्जू और भनभन मधुमक्खियाँ
t4 = CH('गज्जू और भनभन मधुमक्खियाँ') + 1.4
S(t4 - .2, tapu, GJ(0, move=(t4, t4 + 2.5, -200, 450), face=1, talk=[sp('देखा छोटू', 'असली ताक़त')]), CH_(250, 1010, .75, face=1, mouth='flat'), bubbles=[B('देखा छोटू?', 500, 230, (0, 1), 'देखा छोटू')])
tg = T('वो धम धम, नदी में उतर गया')
S(tg - .2, tapu, GJ(0, 1040, .8, move=(tg, tg + 3, 450, 800), face=1), F(wf(910, 560, 1150)), after=splash_at(tg + .5, 600, 920, 1.5))
S(T('मगरू ने उसकी टाँग पर') - .2, tapu, GJ(850, 1040, .8, face=1, eyes='wide'), F(wf(910, 560, 1150)), MG(650, 910, .55, face=1, water=910, jaw=.8), push=(1.0, 1.1), focus=(750, 850))
S(T('पर बोला, उई माँ') - .2, ghat, MG(1150, WL + 40, 1.7, face=-1, water=WL + 40, talk=[sp('पर बोला, उई माँ', 'पत्थर का खंभा')], tears_=True, eyes='closed'), bubbles=[B('उई माँ!', 960, 170, (0, 1), 'पर बोला, उई माँ')])
S(T('और मगरू, चुपचाप') - .2, tapu, GJ(850, 1040, .8, face=1, eyes='half', mouth='smile'), F(wf(910, 560, 1150)), MG(0, 910, .5, face=-1, water=910, move=(T('और मगरू, चुपचाप'), T('और मगरू, चुपचाप') + 3, 650, 100)))
S(T('गज्जू नदी पार करके') - .2, tapu, GJ(1200, 960, .7, face=1), push=(1.0, 1.1), focus=(1400, 650))
S(T('मेरी सबसे ऊँची डाल पर') - .2, tree_cu(talk=('मेरी सबसे ऊँची डाल पर', 'चमक रहा था')), push=(1.2, 1.5), focus=(960, 330))
S(T('गज्जू ने सूँड लंबी की') - .2, tapu, GJ(1250, 960, .7, face=1, trunk='up'), push=(1.0, 1.1), focus=(1450, 600), after=pop(T('पर आम, बहुत ऊपर था'), 'उफ़्फ़!', 1250, 330, 90, '#5A6AA8', 1.6))
ts = T('फिर उसने मुझे, ज़ोर ज़ोर')
S(ts - .2, lambda c, t: tapu_nadi(c, t, 'day', shake=1.0, eyes='wide', mouth='o'), GJ(1250, 960, .7, face=1, trunk='up', eyes='closed'), after=pop(ts + .5, 'हिल हिल!', 1500, 200, 90, '#2E8A3E', 2.0), push=(1.0, 1.06), focus=(1400, 600))
S(T('आम तो नहीं गिरा') - .2, tree_cu(eyes='closed', mouth='smile'), push=(1.2, 1.3), focus=(960, 330))
th = T('मधुमक्खियों का छत्ता')
S(T('पर गिरा… मधुमक्खियों') - .2, lambda c, t: tapu_nadi(c, t, 'day', hive=False), GJ(1250, 960, .7, face=1, eyes='wide', mouth='o', trunk='up'),
  F(lambda c, t: chhatta(c, 1500 + AAM_HIVE[0] * .9, lerp(900 + AAM_HIVE[1] * .9, 860, ease(K(t, th - .5, .8))), .9, t)), after=bees(1300, 650, 14, 180), push=(1.0, 1.1), focus=(1350, 650))
tbh = T('भन भन भन')
S(tbh - .2, tapu, GJ(0, 1040, .8, move=(tbh, tbh + 2.5, 1250, 700), face=-1, eyes='wide', mouth='o', trunk='up'), F(wf(910, 560, 1150)), after=many(bees(0, 600, 20, 200, follow=(tbh, tbh + 2.5, 1400, 850)),
  pop(tbh, 'भन भन भन!', 960, 200, 110, '#E8A020', 2.4)))
tdu = T('और छपाक से, नदी में')
S(tdu - .2, tapu, GJ(750, 1040, .8, face=-1, eyes='closed', ymove=(tdu + .4, tdu + 1.0, 1040, 1250)), F(wf(910, 560, 1150)), after=many(splash_at(tdu + .6, 750, 910, 2.4), bees(850, 600, 14, 220),
  pop(tdu + .6, 'छपाक!', 750, 250, 130, '#3A7EC8', 1.6)))
S(T('सूरज ढलने में, अब थोड़ा') - .2, tapu_e, after=sun_clock('थोड़ा ही वक़्त!'), push=(1.0, 1.08), focus=(960, 500))
S(T('गज्जू ने किनारे की तरफ़') - .2, tapu_e, GJ(800, 1040, .8, face=-1, eyes='half', mouth='flat'), F(wf(910, 560, 1150)), F(lambda c, t: oval(c, 200, 960, 470, 1040, '#9A948A', 5)),
  CH_(335, 980, .8, face=1, mouth='flat', eyes='half'))

# =================================================================== 5. दोस्ती की सवारी
t5 = CH('दोस्ती की सवारी') + 1.4
S(t5 - .2, tapu_e, GJ(0, 1010, .8, move=(t5, t5 + 3, 800, 520), face=-1), F(lambda c, t: oval(c, 120, 960, 390, 1040, '#9A948A', 5)), CH_(255, 980, .8, face=1, mouth='flat'))
S(T('धीरे से बोला, मैं नदी') - .2, van_eve, GJ(960, 1500, 1.8, face=-.2, talk=[sp('धीरे से बोला, मैं नदी', 'नहीं चढ़ सकता')], eyes='half'))
S(T('चिंटू बोला, और मैं पेड़') - .2, van_eve, CH_(960, 1250, 2.4, face=.2, talk=[sp('चिंटू बोला, और मैं पेड़', 'पार नहीं कर सकता')], eyes='half', mouth=None))
S(T('दोनों चुप हो गए') - .2, van_eve, CH_(700, 1010, 1.0, face=1, mouth='flat'), GJ(1200, 1010, .85, face=-1, mouth='flat'), push=(1.0, 1.08))
S(T('फिर दोनों एक साथ बोले') - .2, van_eve, CH_(700, 1010, 1.0, face=1, talk=[sp('तो क्यों ना, साथ चलें')], hop=20), GJ(1200, 1010, .85, face=-1, talk=[sp('तो क्यों ना, साथ चलें')], trunk='up'),
  after=many(bulb(960, 300), heart(960, 480)), bubbles=[B('साथ चलें?', 960, 170, (0, 1), 'तो क्यों ना, साथ चलें')])
tk = T('चिंटू कूद कर')
def riding(c, x, y, s, t, **kw):
    hathi(c, x, y, s, t, face=1, **{k: v for k, v in kw.items() if k in ('talk', 'trunk', 'walk', 'eyes', 'mouth')})
    monkey(c, x + 255 * s, y - 585 * s, .9 * s / .8, t, face=1, mouth='smile', arms=('down', 'wave'))
S(tk - .2, van_eve, GJ(1100, 1010, .8, face=1), CH_(0, 0, .9, move=(tk, tk + 1.2, 600, 1100 + 255 * .8), ymove=(tk, tk + 1.2, 1010, 1010 - 585 * .8), face=1, hop=0), push=(1.0, 1.05))
tn = T('गज्जू नदी में उतरा')
S(tn - .2, tapu_e, A(riding, 0, 1040, .8, move=(tn, tn + 6, 350, 900)), F(wf(910, 560, 1150)))
S(T('मगरू फिर आया') - .2, tapu_e, A(riding, 800, 1040, .8, eyes='wide'), F(wf(910, 560, 1150)), MG(1080, 910, .55, face=-1, water=910, jaw=.8))
tf = T('पर गज्जू ने सूँड में')
def spray(c, t):
    k = K(t, T('और फ़ुर्र') - .2, 1.2)
    if 0 < k < 1:
        for j in range(16):
            r_ = random.Random(j); px = 1000 + 400 * k * r_.uniform(.6, 1.1); py = 700 - 120 * math.sin(math.pi * k) + r_.uniform(-50, 50)
            circ(c, px, py, 14, '#9AD0F0', 2)
S(tf - .2, tapu_e, A(riding, 800, 1040, .8, trunk='up'), F(wf(910, 560, 1150)), MG(0, 910, .55, face=-1, water=910, move=(T('मगरू उल्टा तैरता'), T('मगरू उल्टा तैरता') + 2.5, 1080, 1400), eyes='closed'),
  after=many(spray, pop(T('और फ़ुर्र'), 'फ़ुर्र!', 1100, 300, 120, '#3A7EC8', 1.6)))
S(T('दोनों मेरे पास पहुँचे') - .2, tapu_talk('दोनों मेरे पास पहुँचे', mode='eve'), A(riding, 1200, 960, .7), push=(1.0, 1.1), focus=(1400, 600))
tcl = T('चिंटू, गज्जू की सूँड पर')
def climb(c, t):
    k = ease(K(t, tcl, 6.0))
    x = lerp(1310, 1500 + AAM_TOP[0] * .9 - 40, k); y = lerp(960 - 450, 900 + AAM_TOP[1] * .9 + 120, k)
    monkey(c, x, y, .65, t, face=1, arms=('up', 'branch'), mouth='smile')
S(tcl - .2, tapu_e, GJ(1250, 960, .7, face=1, trunk='up'), F(climb), push=(1.0, 1.15), focus=(1450, 500))
tt = T('चिंटू ने, सोने का आम तोड़')
S(T('और ठीक उसी पल') - .2, lambda c, t: tapu_nadi(c, t, 'eve', mango=t < tt + .3), GJ(1250, 960, .7, face=1, trunk='up', eyes='wide'),
  CH_(1500 - 60, 900 + AAM_TOP[1] * .9 + 140, .65, face=1, arms=('down', 'up'), hold=lambda c, hx, hy: sona_aam(c, hx, hy - 40, .8, 0, 1) if True else None, eyes='wide', mouth='o'),
  after=many(burst(tt + .2, 1450, 250), pop(tt + .4, 'मिल गया!', 1000, 200, 120, '#E8A020', 2.2)), push=(1.0, 1.15), focus=(1450, 450))
S(T('पूरा आसमान, सुनहरी') - .2, lambda c, t: (_grad(c, '#FFE8A0', '#F6C86A', 0, 1080), sparkles_around(c, t, 960, 540, 800, 420, 16, '#FFFFFF', 18)), F(gold_aam(960, 380, 3.0)), push=(1.0, 1.1), focus=(960, 500))

# =================================================================== 6. सोने के आम का राज़
t6 = CH('सोने के आम का राज़') + 1.4
S(t6 - .2, ullu_branch, UL(960, 470, 1.6), A(riding, 0, 1010, .75, move=(t6, t6 + 3, 100, 600)), push=(1.0, 1.05))
S(T('उल्लू दादा ने पूछा') - .2, owl_cu(talk=('उल्लू दादा ने पूछा', 'आम किसने लाया')), bubbles=[B('आम किसने लाया?', 960, 160, (0, 1), 'आम किसने लाया')])
S(T('चिंटू बोला, गज्जू दादा') - .2, van, CH_(960, 1250, 2.4, face=-.2, talk=[sp('चिंटू बोला, गज्जू दादा')], hold=aam_hold, arms=('down', 'present')), bubbles=[B('गज्जू दादा ने!', 960, 160, (0, 1), 'चिंटू बोला, गज्जू दादा')])
S(T('गज्जू बोला, नहीं, चिंटू') - .2, van, GJ(960, 1500, 1.8, face=.2, talk=[sp('गज्जू बोला, नहीं, चिंटू')]), bubbles=[B('नहीं, चिंटू ने!', 960, 160, (0, 1), 'गज्जू बोला, नहीं, चिंटू')], after=heart(1400, 300))
S(T('उल्लू दादा हँस पड़े') - .2, owl_cu(talk=('उल्लू दादा हँस पड़े', 'जो मिलकर काम करे')), after=many(bulb(1500, 250), heart(450, 300)))
tm = T('और तभी, वो सोने का आम चमका')
def multiply(c, t):
    van(c, t); k = K(t, tm + 1.0, 4.0); n = 1 if k <= 0 else int(1 + 99 * ease(k))
    r_ = random.Random(3)
    for j in range(min(n, 60)):
        x = 960 + r_.uniform(-800, 800) * min(1, k * 1.5); y = 560 + r_.uniform(-380, 300) * min(1, k * 1.5)
        sona_aam(c, x, y, 1.0 if j == 0 else .8, t, .6)
    dtext(c, str(n), 960, 980, 120, SERIF, '#E8A020', 'center', 255 if k > 0 else 0, wght=700)
S(tm - .2, multiply, after=burst(tm + .2, 960, 560), push=(1.0, 1.05))
S(T('और मैं? मैं उस दिन से') - .2, tree_cu(talk=('और मैं? मैं उस दिन से', 'मीठे आम उगाता हूँ'), mangoes=24, glow=0.0), push=(1.0, 1.15), focus=(960, 400))
S(T('उस रात, पूरे जंगल में') - .2, dawat, CH_(600, 1010, .9, face=1, eyes='closed', mouth='open', hop=40, arms=('up', 'up')), GJ(1350, 1010, .8, face=-1, trunk='up', eyes='closed'),
  A(_titar, 950, 1010, .5, walkkw=None, hop=20), after=notes(960, 300, '#E8402A'))
S(T('गज्जू नाचा, चिंटू गाया') - .2, dawat, GJ(800, 1010, .8, face=1, hop=10, trunk='up', eyes='closed'), CH_(0, 0, .9, move=(0, 1, 1250, 1250), ymove=(0, 1, 1010, 1010), face=-1, talk=[sp('चिंटू गाया')], hop=30),
  after=many(notes(1250, 500, '#3A7EC8'), ring_sparkle(960, 400, 500, '#FFFFFF')))
S(T('तो बच्चो, इस कहानी की सीख') - .2, tree_cu(talk=('तो बच्चो, इस कहानी की सीख', 'आसान हो जाती है'), mangoes=24, glow=0.0, mode='eve'), push=(1.0, 1.06), focus=(960, 400), after=bulb(1500, 250))
S(T('अब आप बताइए') - .2, lambda c, t: _grad(c, '#3A8A5A', '#7AC88A', 0, 1080), A(riding, 960, 1010, .85, mouth='smile'), after=many(heart(500, 330), heart(1420, 330)))
S(T('ऐसी ही और कहानियों') - .2, lambda c, t: tapu_nadi(c, t, 'eve', mango=False, mangoes=24), A(riding, 600, 1010, .75), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('तो सुनिए, घमंडी हाथी') + .4, CH('मैं बड़ा, नहीं मैं बड़ा') - .2
    a = max(0.0, min(1.0, (t - t0) / .6, (t1 - t) / .6))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#0E2A1A', 160 * a, blur=80))
        dtext(c, 'जंगल की मज़ेदार कहानी', 960, 360, 60, SERIF, '#BFF0C8', 'center', 255 * a, wght=700)
        dtext(c, 'घमंडी हाथी', 960, 545, 150, SERIF, '#FFFFFF', 'center', 255 * a, wght=700)
        dtext(c, 'और नटखट बंदर', 960, 735, 140, SERIF, '#F2C84A', 'center', 255 * a, wght=700)
    statement(c, t, T('हरे भरे जंगल में, एक हाथी') + 4.5, T('और उसी जंगल में रहता था') - .3, 'गज्जू हाथी', sub='ताक़तवर, थोड़ा घमंडी', y=200, size=80)
    statement(c, t, T('छोटा सा, फुर्तीला') + .2, T('एक सुबह, गज्जू नदी पर') - .3, 'चिंटू बंदर', sub='फुर्तीला और शरारती', y=200, size=80)
    statement(c, t, T('तो बच्चो, इस कहानी की सीख') + .2, T('अब आप बताइए') - .3, 'मिलकर काम = हर मुश्किल आसान', y=200, size=60)
    statement(c, t, T('अब आप बताइए') + .3, T('ऐसी ही और कहानियों') - .3, 'आपका पक्का दोस्त कौन?', sub='कमेंट में बताओ', y=200, size=80)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('तो सुनिए, घमंडी हाथी'))],
                  pulse=[(T('पर तभी… लट्ठे ने आँखें'), T('चिंटू काँपता हुआ')), (T('भन भन भन'), T('सूरज ढलने में, अब थोड़ा'))],
                  hits=[T('और… धड़ाम') + .3, T('मगरू मगरमच्छ था') + .1, T('मधुमक्खियों का छत्ता') + .2, T('चिंटू ने, सोने का आम तोड़') + .3],
                  drops=[(T('दोनों चुप हो गए') - .2, T('दोनों चुप हो गए') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
