"""नीला सियार — Panchatantra classic (रँगा सियार / चंडरव), told by दादी to the kids, kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
import sys, os, math, random
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _grad, _c, _stars, _moon
from doc import text as dtext, SERIF

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'भूखा चंडू': 'सूखा जंगल', 'रंगरेज़ का नीला हौज़': 'छपाक!', 'जंगल में नीला जानवर': 'भागो! भागो!',
    'राजा नीलकंठ': 'नकली राजा', 'पूरे चाँद की रात': 'हुआँ… हुआँ…', 'सच सामने आया': 'रंग बह गया', 'दादी की सीख': 'अपने तो अपने होते हैं'})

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

def scene(bg, *cast, bubbles=(), push=(1.0, 1.06), focus=(960, 600), after=None, before=None, over=None):
    def draw(c, t):
        bg(c, t)
        if before: before(c, t)
        for a in cast: a.draw(c, t)
        if after: after(c, t)
    def fn(c, t, u):
        z = push[0] + (push[1] - push[0]) * ease(u)
        c.save(); c.translate(focus[0], focus[1]); c.scale(z, z); c.translate(-focus[0], -focus[1]); draw(c, t); c.restore()
        for (txt, bx, by, tail, a, b) in bubbles: speech(c, t, a, b, txt, bx, by, tail=tail)
        if over: over(c, t)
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

# ---------------------------------------------------------------- cast
def CHD(x=700, y=1000, s=.7, **kw): return Ac(siyar, x, y, s, **{**dict(face=1), **kw})              # चंडू (blue= for the dye)
def NIL(x=960, y=1000, s=.7, **kw): return CHD(x, y, s, **{**dict(blue=1.0), **kw})                  # राजा नीलकंठ (blue)
def KING(s=.62, **kw): return NIL(960, 750, s, **{**dict(crown=True, mala=True), **kw})             # on the throne
def DOG(k, x, y=1000, s=.6, **kw): return Ac(siyar, x, y, s, dog=k, **{**dict(face=1), **kw})
def DOST(k, x, y=1000, s=.55, **kw): return Ac(siyar, x, y, s, phase=k, **{**dict(face=1), **kw}) if False else Ac(siyar, x, y, s, **{**dict(face=1), **kw})
def BABA(x=1300, y=1000, s=.62, **kw): return Ac(siyar, x, y, s, old=True, **{**dict(face=-1), **kw})
def KHR(x=700, y=1000, s=.5, **kw): return Ac(khargosh, x, y, s, walkable=False, **{**dict(face=1), **kw})
def TOTA(x, y, s=.8, face=1, talk=None):
    return Fn(lambda c, t: tota(c, x, y, s, t, talk=bool(talk and any(a <= t <= b for a, b in talk)), face=face, flap=True))
def kwf_face(per=1.2):
    return lambda t: dict(face=1 if int(t / per) % 2 == 0 else -1)
def shake(t): return dict(scared=True)

# ---------------------------------------------------------------- sets
def night_over(c, t, a=150): c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', a)); _stars(c, t, 40, 420); _moon(c, 1620, 160)
def JUNGLE(c, t): jungle_path(c, t)
def JUNGLE_N(c, t): jungle_path(c, t); night_over(c, t)
def DRY(c, t):
    jungle_path(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#C8782A', 90))
    for (x, s_) in ((260, .9), (1500, 1.1), (1780, .7)): sukha_ped(c, x, 800, s_, '#6A4A2A')
    heat(c, t)
def TREE(c, t): jungle_ped(c, t)
def SABHA(c, t): jungle_path(c, t); bargad(c, 960, 900, 1.0, t)
def TOWN_N(c, t): village(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', 160)); _stars(c, t, 30, 380); _moon(c, 1620, 150)
def LANE_N(c, t): village_lane(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', 160)); _moon(c, 300, 140)
def RANG(c, t): rangrez_aangan(c, t, 'night')
def RANG_V(splash_t):
    def f(c, t):
        rangrez_aangan(c, t, 'night', vat_x=None)
        k = (t - splash_t) / 1.4 if splash_t else 0
        hauz(c, 1100, 1000, 1.0, t, '#2A3E9E', ripple=1 if k > 0 else .4, splash_k=k if 0 < k < 1 else 0)
    return f
def vat_front(c, t): hauz(c, 1100, 1000, 1.0, t, '#2A3E9E', front=True)
def THRONE(c, t): jungle_path(c, t); pathar_singhasan(c, 960, 1000, 1.0, t)
def THRONE_N(c, t): jungle_path(c, t); night_over(c, t, 140); pathar_singhasan(c, 960, 1000, 1.0, t); c.drawCircle(960, 700, 360, fp('#F4F0DC', 30, blur=60))
def hill_set(mode):
    def f(c, t):
        if mode == 'night': _grad(c, '#0E1838', '#2E3E6A', 0, 760); _stars(c, t, 50, 500); c.drawCircle(1500, 260, 220, fp('#F4F0DC', 60, blur=60)); circ(c, 1500, 260, 130, '#F4F0DC', 4)
        elif mode == 'eve': _grad(c, '#F29A5A', '#FBE3B0', 0, 760); circ(c, 1500, 330, 90, '#FFD08A', 4)
        else: _grad(c, '#F4C8A0', '#FFF0D8', 0, 760); circ(c, 1500, 380, 80, '#FFE08A', 4)
        p = skia.Path(); p.moveTo(0, 820); p.quadTo(500, 520, 960, 600); p.quadTo(1400, 680, 1920, 560); p.lineTo(1920, 1080); p.lineTo(0, 1080); p.close()
        shape(c, p, {'night': '#1E3A2A', 'eve': '#7A8A4A', 'dawn': '#7EA85A'}[mode], 4)
        rect(c, 0, 980, 1920, 1080, {'night': '#16281E', 'eve': '#6A7A3E', 'dawn': '#6E9A4E'}[mode], 0)
        for x in (200, 1750): circ(c, x, 900, 90, {'night': '#142A1E', 'eve': '#5A6A34', 'dawn': '#4E8E44'}[mode], 4)
    return f
HILL_N, HILL_E, HILL_D = hill_set('night'), hill_set('eve'), hill_set('dawn')
def far_howl(c, t):      # tiny jackal silhouettes howling on the far ridge under the moon
    for k, x in enumerate((1260, 1380, 1620)):
        siyar(c, x, 650 + k * 6, .34, t, face=1 if k < 2 else -1, howl=1, dog=None)
def RIVER_R(c, t): nadi(c, t, 'night', tree=False); rain(c, t, 170, 110)
def JUNGLE_R(c, t): jungle_path(c, t); night_over(c, t, 170); rain(c, t, 170, 110)
def DADI(talk=(), kids=(), point=False):
    def f(c, t): dadi_frame(c, t, talk=any(a <= t <= b for a, b in talk), kids_talk=any(a <= t <= b for a, b in kids), point=point)
    return f
def SKYG(c, t):
    _grad(c, '#3A6AD8', '#BFD8FF', 0, 1080)
    for k in range(5): cloud(c, (200 + k * 420 + t * 20) % 2200 - 140, 200 + (k % 2) * 160, 1.0)
WIDE = (JUNGLE, JUNGLE_N, DRY, TREE, SABHA, TOWN_N, LANE_N, RANG, THRONE, THRONE_N, HILL_N, HILL_E, HILL_D, RIVER_R, JUNGLE_R)
def tk(a, b=None, n=1): return [sp(a, b, n)]
def crown_on_ground(x, y): return lambda c, t: poly(c, [(x - 50, y), (x - 50, y - 50), (x - 28, y - 24), (x - 4, y - 64), (x + 20, y - 24), (x + 42, y - 50), (x + 42, y)], '#F2C84A', 4)
def blue_stream(c, t):
    for k in range(14):
        u = (t * .6 + k / 14) % 1; c.drawCircle(700 + u * 900, 860 + 20 * math.sin(u * 9 + t), 30 * (1 - u) + 6, fp('#3A62D8', 200 * (1 - u)))
def fruits(c, t):
    mango_basket(c, 700, 1000, .8); jamun_bundle(c, 1220, 990, .8)
def q_big(c, t): dim(110)(c, t); big_q(c, t)
def fan(t): return dict(trunk='up' if int(t * 2.5) % 2 else 'down')
def rub(t): return dict(scared=True, eyes='closed' if int(t * 3) % 2 else 'dot')
def howl_up(t0, d=2.0): return lambda t: dict(howl=min(1.0, max(0.0, (t - t0) / d)), scared=t < t0 + d)
def fade_blue(t0, d=4.0): return lambda t: dict(blue=max(0.0, 1 - (t - t0) / d), drip=1.0)

# =================================================================== cold open
S(0, THRONE_N, KING(), SHR(470, 1000, .62, face=1, eyes='closed'), HAT(1500, 1000, .6, face=-1, kwf=fan), push=(1.0, 1.06))
S(T('उस पर बैठा है') - .2, THRONE_N, KING(eyes='half'), push=(2.5, 2.65), focus=(1065, 560))
tmk = T('सिर पर मुकुट')
S(tmk - .2, THRONE_N, KING(eyes='happy'), push=(2.5, 2.65), focus=(1065, 560), after=sparkles(1020, 470, 90))
S(T('शेर उसके सामने') - .2, THRONE_N, KING(), SHR(560, 1000, .8, face=1, eyes='closed', mouth='flat'), push=(1.3, 1.4), focus=(640, 700))
S(T('हाथी उसे सूँड़') - .2, THRONE_N, KING(eyes='happy'), HAT(1420, 1000, .8, face=-1, kwf=fan), push=(1.2, 1.3), focus=(1250, 650))
thw = T('तभी, दूर पहाड़ी से')
S(thw - .2, HILL_N, Fn(far_howl), push=(1.0, 1.15), focus=(1450, 600), after=pop(T('हुआँ… हुआँ…') if False else thw + 2.2, 'हुआँ… हुआँ…', 1450, 420, 90, '#F4F0DC', 2.6))
S(T('नीले राजा के कान') - .2, THRONE_N, KING(eyes='wide', mouth='o'), push=(2.5, 2.65), focus=(1065, 560), over=pop(T('नीले राजा के कान') + .3, '!', 1500, 330, 200, '#F2C84A', 1.5))
S(T('उसका गला खुजलाने') - .2, THRONE_N, KING(eyes='wide', kwf=lambda t: dict(scared=True, howl=.25 + .1 * math.sin(t * 6))), push=(2.5, 2.65), focus=(1065, 560))
S(T('तो फिर… ये नीला राजा') - .2, THRONE_N, KING(), after=q_big)
S(T('सर्दी की रात थी') - .2, DADI(), push=(1.0, 1.05), focus=(900, 700))
S(T('दादी ने बच्चों पर') - .2, DADI(tk('और बोलीं', 'नीला सियार')), push=(1.25, 1.35), focus=(1050, 700))

# =================================================================== 1. भूखा चंडू
c1 = CH('भूखा चंडू') + 1.4
S(c1, JUNGLE, CHD(500, 1000, .65, move=(c1, c1 + 3, 300, 900)), KHR(1500, 1000, .45, face=-1), birds(3), push=(1.0, 1.06))
tnm = T('उसका नाम था, चंडू')
S(tnm - .2, JUNGLE, CHD(900, 1100, 1.3, eyes='happy', mouth='grin'), push=(1.0, 1.05), focus=(1100, 600))
S(T('चंडू अपने दोस्तों') - .2, HILL_D, CHD(600, 1000, .55), DOST(0, 950, 1000, .5, face=-1, hop=True), DOST(1, 1250, 1000, .5, face=-1, eyes='happy'), push=(1.0, 1.06))
S(T('उस साल बारिश नहीं') - .2, DRY, push=(1.0, 1.1), after=many(lambda c, t: sooraj(c, 1600, 180, 110, t), pop(T('उस साल बारिश नहीं') + .8, 'सूखा!', 960, 380, 110, '#B3262A', 1.6)))
S(T('पेड़ सूख गए') - .2, DRY, CHD(900, 1000, .7, eyes='half', mouth='sad', walk=True, move=(T('पेड़ सूख गए'), T('पेड़ सूख गए') + 5, 600, 1100)))
tpt = T('चंडू के पेट में')
S(tpt - .2, DRY, CHD(900, 1100, 1.35, eyes='half', mouth='sad'), push=(1.0, 1.05), focus=(1100, 600),
  after=many(pop(tpt + .8, 'गुड़ गुड़!', 700, 330, 100, '#8E5A30', 1.6), Fn(lambda c, t: [chuha(c, 760 + 60 * math.sin(t * 4 + k), 830, .35, t) for k in range(2)]).draw))
S(T('उसने सोचा, जंगल में') - .2, DRY, CHD(600, 1000, .8, eyes='dot', mouth='flat', brow=.5), after=thought(lambda c, t: (c.save(), c.translate(1350 - 330, 320 - 250), c.scale(.34, .34), village(c, t), roti(c, 960, 900, 1.6) if False else mango_basket(c, 960, 1000, 2.0), c.restore()), 1350, 320, 220, -1, 1))
S(T('वहाँ ज़रूर कुछ') - .2, DRY, CHD(900, 1100, 1.3, eyes='happy', mouth='grin'), focus=(1100, 600), push=(1.0, 1.06), after=sparkles(1100, 420, 200))
S(T('दोस्तों ने कहा') - .2, HILL_D, CHD(600, 1000, .7), DOST(0, 1200, 1000, .7, face=-1, talk=tk('चंडू, शहर मत जा', 'कुत्ते बहुत हैं'), eyes='wide'), push=(1.15, 1.25), focus=(1000, 700),
  bubbles=[B('शहर मत जा!', 1250, 250, T('चंडू, शहर मत जा'), E('कुत्ते बहुत हैं') + .4, (0, 1))])
S(T('पर चंडू नहीं माना') - .2, HILL_D, CHD(900, 1100, 1.3, face=-1, eyes='half', mouth='flat', brow=1), focus=(1000, 600), push=(1.0, 1.05), after=pop(T('पर चंडू नहीं माना') + .4, 'हुँह!', 600, 330, 100, '#3A7EC8', 1.4))
trh = T('रात होते ही')
S(trh - .2, JUNGLE_N, CHD(400, 1000, .6, move=(trh, trh + 5, 300, 1700)))
S(T('बच्चों, सोचो') - .2, TOWN_N, CHD(900, 1000, .45, eyes='wide', move=(T('बच्चों, सोचो'), T('बच्चों, सोचो') + 6, 500, 1100)), push=(1.0, 1.1))
tpb = T('और तभी… पीछे से')
S(tpb - .2, LANE_N, CHD(1200, 1060, 1.1, eyes='wide', mouth='o', kwf=shake), push=(1.0, 1.08), focus=(1200, 600), after=pop(tpb + 1.6, 'भौं!', 500, 330, 140, '#D94F4A', 1.6))

# =================================================================== 2. रंगरेज़ का नीला हौज़
c2 = CH('रंगरेज़ का नीला हौज़') + 1.4
S(c2, LANE_N, *[DOG(k, 200 + k * 300, 1000, .6, run=True, talk=tk('भौं भौं भौं'), move=(c2, c2 + 2.5, -300 + k * 250, 300 + k * 320)) for k in range(3)],
  after=pop(c2 + .2, 'भौं भौं!', 960, 300, 110, '#D94F4A', 2.2))
tek = T('एक नहीं, दो नहीं')
S(tek - .2, TOWN_N, *[DOG(k, 260 + k * 350, 1000, .55, face=1, eyes='dot', mouth='grin') for k in range(5)], push=(1.0, 1.06),
  after=lambda c, t: [dtext(c, '१२३४५'[k], 300 + k * 350, 560, 90, SERIF, '#F2C84A', 'center', 255, wght=700) for k in range(5) if t > tek + .3 * k])
S(T('चंडू की जान निकल') - .2, LANE_N, CHD(960, 1100, 1.4, eyes='wide', mouth='o', kwf=shake), focus=(1150, 560), push=(1.0, 1.06))
tbg = T('वो भागा, गली से')
S(tbg - .2, TOWN_N, CHD(900, 1000, .5, run=True, move=(tbg, tbg + 3, 300, 2100)),
  *[DOG(k, 0, 1000, .45, run=True, move=(tbg + .8, tbg + 4, -200 - k * 160, 1900 - k * 160)) for k in range(3)])
tkp = T('कुत्ते भी पीछे')
S(tkp - .2, LANE_N, CHD(900, 1000, .6, face=-1, run=True, move=(tkp, tkp + 2.6, 2000, -300)),
  *[DOG(k, 0, 1000, .55, face=-1, run=True, move=(tkp + .6, tkp + 3.5, 2200 + k * 200, -200 + k * 200)) for k in range(2)])
S(T('सामने एक रंगरेज़') - .2, RANG, CHD(300, 1070, .55, run=True, move=(T('सामने एक रंगरेज़'), T('सामने एक रंगरेज़') + 2, -200, 450)), push=(1.0, 1.06))
S(T('रंगरेज़ कपड़े रँगता') - .2, RANG, push=(1.5, 1.6), focus=(900, 420))
tbn = T('और बीच में रखा था')
S(tbn - .2, RANG, push=(1.5, 1.7), focus=(1100, 840), after=many(sparkles(1100, 730, 170, '#BFD8FF'), pop(tbn + 1.5, 'नीला रंग!', 1100, 420, 100, '#3A62D8', 2.0)))
tav = T('चंडू ने आव देखा')
S(tav - .2, RANG_V(None), CHD(500, 1070, .6, run=True, move=(tav + .6, tav + 2.6, 300, 1050, 1070, 760)))
tcp = T('सीधे हौज़ में कूद')
S(tcp - .4, RANG_V(tcp), push=(1.2, 1.35), focus=(1100, 760), after=pop(tcp + .1, 'छपाक!', 1100, 360, 150, '#3A62D8', 1.8))
tka = T('कुत्ते आँगन में आए')
S(tka - .2, RANG, DOG(0, 560, 1070, .55, kwf=kwf_face(1.0)), DOG(1, 880, 1070, .5, kwf=kwf_face(1.3)), DOG(2, 1500, 1070, .5, face=-1, kwf=kwf_face(.9)))
S(T('सियार तो कहीं नहीं') - .2, RANG, DOG(0, 700, 1160, 1.2, eyes='wide', mouth='o'), push=(1.0, 1.05), focus=(900, 600), after=lambda c, t: dtext(c, '?', 500, 400 + 10 * math.sin(t * 5), 220, SERIF, '#F2C84A', 'center', 255, wght=700))
tbl = T('वो भौंकते हुए लौट')
S(tbl - .2, RANG, *[DOG(k, 0, 1070, .5, face=-1, move=(tbl, tbl + 3, 500 + k * 300, -300 + k * 100)) for k in range(3)])
tdb = T('थोड़ी देर बाद')
S(tdb - .2, RANG_V(None), NIL(1100, 900, .7, drip=1, eyes='half', kwf=lambda t: dict(y_off=0)) if False else NIL(1090, 900, .7, drip=1, eyes='half'), after=vat_front, push=(1.3, 1.4), focus=(1100, 700))
tpr = T('और तब उसने पानी')
S(tpr - .2, RANG, NIL(900, 1100, 1.45, eyes='wide', mouth='o', drip=1), push=(1.0, 1.05), focus=(1000, 560),
  after=many(burst(T('पूरा नीला हो चुका') - .2, 1000, 500, 1.6, 700), pop(T('पूरा नीला हो चुका') + .2, 'नीला!!', 1500, 330, 130, '#3A62D8', 2.2)))

# =================================================================== 3. जंगल में नीला जानवर
c3 = CH('जंगल में नीला जानवर') + 1.4
S(c3, JUNGLE, NIL(500, 1000, .65, drip=1, move=(c3, c3 + 4, 300, 1000)), birds(2))
S(T('उसने अपने को खूब') - .2, JUNGLE, NIL(900, 1100, 1.3, kwf=rub, mouth='sad'), focus=(1000, 600), push=(1.0, 1.05), after=pop(T('पर रंग नहीं छूटा'), 'रंग नहीं छूटा!', 960, 300, 90, '#3A62D8', 1.6))
thr = T('तभी हिरनी ने')
S(thr - .2, JUNGLE, NIL(500, 1000, .6), HIR(1400, 1000, .75, face=-1, scared=True, eyes='wide'), push=(1.2, 1.3), focus=(1300, 650))
tbh = T('भागो! भागो!')
S(tbh - .2, JUNGLE, HIR(1100, 1000, .7, face=1, jump=True, scared=True, eyes='wide', move=(tbh, tbh + 6, 300, 1800)), KHR(500, 1000, .4, pose='run', run=True, move=(tbh + .5, tbh + 5, 100, 1500)), after=pop(tbh + .1, 'भागो!', 700, 330, 130, '#D94F4A', 1.8))
S(T('बंदर पेड़ पर चढ़') - .2, TREE, BAN(820, 445, .55, face=1, eyes='wide', mouth='o', shiver=True), NIL(1500, 1000, .55, face=-1), push=(1.0, 1.08))
tkb = T('खरगोश बिलों में')
S(tkb - .2, JUNGLE, KHR(700, 1000, .5, pose='run', run=True, move=(tkb, tkb + 4, 700, -200)), KHR(1000, 1000, .45, pose='run', run=True, move=(tkb + .4, tkb + 4.4, 1000, -200), face=-1), NIL(1500, 1000, .55, face=-1))
S(T('यहाँ तक कि शेर') - .2, SABHA, SHR(420, 1000, .6, face=1, eyes='wide'), HAT(760, 1000, .55, face=1, eyes='wide'), NIL(1550, 1000, .6, face=-1), push=(1.0, 1.06))
S(T('चंडू ने सोचा, अरे वाह') - .2, JUNGLE, NIL(900, 1100, 1.35, eyes='happy', mouth='grin'), focus=(1000, 600), push=(1.0, 1.06), after=pop(T('अरे वाह') + .2, 'अरे वाह!', 600, 330, 100, '#2E8A3E', 1.4))
S(T('और उसके दिमाग़ में') - .2, JUNGLE, NIL(800, 1100, 1.3, eyes='dot', mouth='grin', brow=.6), focus=(900, 600), push=(1.0, 1.05), after=bulb(1350, 320))
tsf = T('उसने सीना फुलाया')
S(tsf - .2, SABHA, NIL(1300, 1000, .9, face=-1, brow=1, talk=tk('डरो मत, जंगल वालो')), SHR(400, 1000, .55, eyes='wide'), HAT(700, 1000, .5, eyes='wide'), push=(1.0, 1.08),
  bubbles=[B('डरो मत!', 1300, 250, T('डरो मत, जंगल वालो'), E('डरो मत, जंगल वालो') + .5, (0, 1))])
tna = T('मुझे नीले आसमान ने')
S(tna - .2, SKYG, NIL(960, 1100, 1.2, talk=tk('मुझे नीले आसमान ने', 'भेजा है', 1), eyes='happy'), after=many(burst(tna + .3, 960, 500, 1.6, 700), sparkles(960, 450, 300)), push=(1.0, 1.08), focus=(960, 600))
S(T('मेरा नाम है, महाराज') - .2, SKYG, NIL(960, 1100, 1.2, talk=tk('मेरा नाम है, महाराज', 'नीलकंठ'), brow=.5), push=(1.08, 1.14), focus=(960, 600), after=sparkles(960, 450, 300))
S(T('आज से, मैं तुम्हारा') - .2, SABHA, NIL(1400, 1000, .8, face=-1, talk=tk('आज से, मैं तुम्हारा', 'राजा हूँ'), brow=.8), SHR(380, 1000, .5), HAT(680, 1000, .48), HIR(950, 1000, .45), BAN(1120, 1000, .45),
  bubbles=[B('मैं राजा हूँ!', 1400, 250, T('मैं तुम्हारा राजा'), E('राजा हूँ') + .5, (0, 1))])
S(T('सब जानवर एक दूसरे') - .2, SABHA, SHR(700, 1000, .8, face=1, eyes='wide'), HAT(1250, 1000, .75, face=-1, eyes='wide'), push=(1.2, 1.3), focus=(960, 650))
S(T('आप होते, तो मान') - .2, SABHA, NIL(960, 1000, .7), after=q_big)
S(T('पर जंगल वाले') - .2, SABHA, SHR(420, 1000, .55, eyes='closed'), HAT(720, 1000, .5, eyes='closed'), HIR(1000, 1000, .45, eyes='closed'), NIL(1450, 1000, .8, face=-1, eyes='happy', mouth='grin'), after=sparkles(1450, 500, 160))

# =================================================================== 4. राजा नीलकंठ
c4 = CH('राजा नीलकंठ') + 1.4
S(c4, THRONE, KING(eyes='happy'), BAN(400, 1000, .5, hop=True, eyes='happy', mouth='grin'), HIR(1550, 1000, .5, face=-1, hop=True, eyes='happy'), after=many(petals(c4), sparkles(960, 500, 200)), push=(1.0, 1.06))
tsk = T('शेर ने अपना पत्थर')
S(tsk - .2, THRONE, SHR(900, 1000, .6, face=-1, walk=True, move=(tsk, tsk + 2.5, 960, 420)), NIL(1500, 1000, .55, face=-1, move=(tsk + 2, tsk + 4.5, 1500, 960, 1000, 750)))
tml = T('हाथी ने फूलों की')
S(tml - .2, THRONE, KING(eyes='happy', mouth='grin'), HAT(1450, 1000, .7, face=-1, trunk='up', eyes='happy'), push=(1.2, 1.3), focus=(1150, 600), after=many(hearts(1000, 380, 180), petals(tml)))
tdl = T('बंदर ढोल बजाने')
S(tdl - .2, THRONE, KING(eyes='happy'), BAN(430, 1000, .6, hop=True, eyes='happy', mouth='grin'), Fn(lambda c, t: dhol(c, 600, 900, .7, t)), TOTA(1500, 560, .9, -1, [(tdl, tdl + 5)]),
  after=many(lambda c, t: singing_notes(c, t, 1450, 380, 4), pop(tdl + .2, 'धिन धिन धा!', 500, 330, 90, '#E8602A', 1.6)))
tfl = T('सुबह शाम, जानवर')
S(tfl - .2, THRONE, KING(eyes='happy', talk=tk('मीठे फल और खाना')), Fn(fruits), KHR(500, 1000, .45, hop=True), HIR(1500, 1000, .5, face=-1), push=(1.0, 1.06))
S(T('शेर उसका सेनापति') - .2, THRONE, SHR(560, 1000, .85, face=1, eyes='dot', mouth='smile', brow=.6), KING(), push=(1.2, 1.3), focus=(700, 650))
S(T('हाथी उसका पहरेदार') - .2, THRONE, KING(), HAT(1420, 1000, .85, face=-1, trunk='up'), push=(1.2, 1.3), focus=(1300, 600))
S(T('चंडू को बड़ा मज़ा') - .2, THRONE, KING(eyes='happy', mouth='grin', kwf=lambda t: dict(scared=False)), push=(2.5, 2.65), focus=(1065, 560), over=pop(T('चंडू को बड़ा मज़ा') + .3, 'हा हा हा!', 1450, 250, 110, '#2E8A3E', 1.6))
S(T('पर उसके मन में') - .2, THRONE_N, KING(eyes='half', mouth='sad'), push=(2.5, 2.65), focus=(1065, 560))
S(T('अगर किसी सियार ने') - .2, THRONE, KING(eyes='wide', mouth='o'), push=(1.5, 1.55), focus=(900, 560),
  after=thought(lambda c, t: (jungle_path(c, t), siyar(c, 1340, 420, .32, t, face=-1, talk=True, eyes='wide')), 1300, 330, 140, -1, 1))
thk = T('इसलिए उसने हुक्म')
S(thk - .2, THRONE, KING(brow=1, talk=tk('आज से, कोई भी सियार', 'बाहर निकालो')), SHR(500, 1000, .6, face=1), push=(1.2, 1.3), focus=(960, 600),
  bubbles=[B('सियार बाहर!', 1400, 250, T('आज से, कोई भी सियार'), E('बाहर निकालो') + .5, (-.3, 1))])
tbn2 = T('जंगल से सारे सियार')
S(tbn2 - .2, JUNGLE, SHR(300, 1000, .6, face=1, roar=True, walk=True, move=(tbn2 + .3, tbn2 + 3.5, 200, 900)),
  DOST(0, 0, 1000, .45, run=True, move=(tbn2, tbn2 + 3, 900, 2100)), DOST(1, 0, 1000, .42, run=True, move=(tbn2 + .3, tbn2 + 3.3, 1200, 2200)), after=roars(700, 560, 1, tbn2 + 2.2, 1.5))
tud = T('उसके अपने पुराने दोस्त')
S(tud - .2, HILL_E, DOST(0, 0, 1000, .5, eyes='half', mouth='sad', walk=True, move=(tud, tud + 5, 400, 1100)), DOST(1, 0, 1000, .5, eyes='half', mouth='sad', walk=True, move=(tud + .5, tud + 5.5, 150, 850)))
S(T('अपने ही दोस्तों को') - .2, HILL_E, DOST(0, 900, 1060, 1.1, face=-1, eyes='half', mouth='sad'), push=(1.0, 1.05), focus=(900, 600), after=lambda c, t: broken_heart(c, 1300, 420, 3.0, min(1, (t - T('अपने ही दोस्तों को')) / 1.5)))

# =================================================================== 5. पूरे चाँद की रात
c5 = CH('पूरे चाँद की रात') + 1.4
S(c5, HILL_E, BABA(1250, 1000, .65), DOST(0, 500, 1000, .5), DOST(1, 800, 1000, .5, eyes='half'), push=(1.0, 1.06))
S(T('उन्होंने चश्मा ठीक') - .2, HILL_E, BABA(1000, 1100, 1.35, talk=tk('वो नीला राजा चलता', 'सियार जैसी है')), focus=(900, 600), push=(1.0, 1.05))
S(T('उसकी पूँछ भी') - .2, HILL_E, BABA(1500, 1000, .7, talk=tk('उसकी पूँछ भी')), after=thought(lambda c, t: (SKYG(c, t), siyar(c, 760, 470, .38, t, blue=1, face=1)), 760, 340, 230, 1, 1))
tdk = T('मुझे तो दाल में')
S(tdk - .2, HILL_E, BABA(1000, 1100, 1.35, brow=1, eyes='half', talk=tk('मुझे तो दाल में', 'काला लगता है')), focus=(900, 600), push=(1.05, 1.12), after=pop(tdk + .2, 'हम्म!', 500, 330, 110, '#8E5A30', 1.6))
S(T('सब सियार बोले') - .2, HILL_E, DOST(0, 600, 1000, .7, talk=tk('तो अब क्या करें', 'बाबा')), DOST(1, 900, 1000, .65, eyes='wide'), BABA(1400, 1000, .7), push=(1.1, 1.2), focus=(960, 650))
S(T('बाबा मुस्कुराए') - .2, HILL_E, BABA(1000, 1100, 1.35, eyes='happy', talk=tk('आज पूरे चाँद की', 'हम सब मिलकर ज़ोर से गाएँगे')), focus=(900, 600), push=(1.0, 1.06))
S(T('फिर देखना, क्या') - .2, HILL_E, BABA(1300, 1000, .7, eyes='happy', mouth='grin'), DOST(0, 600, 1000, .6, eyes='happy', hop=True), DOST(1, 880, 1000, .6, eyes='happy', hop=True))
S(T('रात हुई') - .2, HILL_N, push=(1.0, 1.2), focus=(1500, 300))
S(T('दरबार सजा था') - .2, THRONE_N, KING(eyes='happy'), SHR(440, 1000, .5), HAT(1500, 1000, .5, face=-1), HIR(1760, 1000, .4, face=-1), BAN(200, 1000, .42), push=(1.0, 1.06))
tph = T('और तभी पहाड़ी से आवाज़')
S(tph - .2, HILL_N, BABA(1250, 1000, .5, face=-1, howl=1), DOST(0, 700, 1000, .45, howl=1), DOST(1, 950, 1000, .45, howl=1, face=-1),
  after=pop(tph + 1.2, 'हुआँ… हुआँ…', 960, 400, 110, '#F4F0DC', 3.6))
S(T('चंडू के कान खड़े') - .2, THRONE_N, KING(eyes='wide', mouth='o'), push=(2.5, 2.65), focus=(1065, 560))
tmd = T('उसने अपना मुँह दबाया')
S(tmd - .2, THRONE_N, KING(eyes='closed', mouth='flat', kwf=shake), push=(2.5, 2.65), focus=(1065, 560), over=pop(T('मत गाना चंडू'), 'मत गाना!', 500, 250, 120, '#D94F4A', 2.0))
S(T('पर गला तो') - .2, THRONE_N, KING(eyes='wide', kwf=lambda t: dict(scared=True, howl=.3 + .1 * math.sin(t * 8))), push=(2.5, 2.65), focus=(1065, 560))
tmu = T('और फिर… उसका मुँह')
S(tmu - .2, THRONE_N, KING(eyes='closed', kwf=howl_up(tmu + .8, 2.0)), push=(2.0, 2.2), focus=(1065, 520))

# =================================================================== 6. सच सामने आया
c6 = CH('सच सामने आया') + 1.2
S(c6, THRONE_N, KING(eyes='closed', howl=1), push=(2.5, 2.65), focus=(1065, 560), over=many(lambda c, t: roar_lines(c, 1250, 330, t, 1), pop(c6 + .1, 'हुआँ!', 500, 300, 170, '#F4F0DC', 2.2)))
S(T('नीले राजा ने, सबके') - .2, THRONE_N, KING(eyes='closed', howl=1), SHR(440, 1000, .5, eyes='wide'), HAT(1500, 1000, .5, face=-1, eyes='wide'), HIR(1760, 1000, .4, face=-1, eyes='wide'), BAN(200, 1000, .42, eyes='wide', mouth='o'))
S(T('पूरा दरबार चुप') - .2, THRONE_N, SHR(600, 1000, .8, eyes='wide', mouth='o'), HAT(1300, 1000, .75, face=-1, eyes='wide'), push=(1.1, 1.2), focus=(960, 650), after=pop(T('पूरा दरबार चुप') + .3, '…', 960, 300, 160, '#F4F0DC', 2))
S(T('हिरनी की आँखें') - .2, THRONE_N, HIR(900, 1100, 1.4, eyes='wide', mouth='o'), push=(1.0, 1.05), focus=(1100, 540))
tbm = T('बंदर की माला')
S(tbm - .2, THRONE_N, BAN(900, 1060, 1.2, eyes='wide', mouth='o'), push=(1.0, 1.05), focus=(900, 560),
  after=lambda c, t: phool_mala(c, 1050, 700 + min(300, 400 * max(0, t - tbm - .5) ** 2), 1.0, t))
S(T('शेर बोला, ये आवाज़') - .2, THRONE_N, SHR(800, 1100, 1.35, face=1, eyes='wide', brow=1, talk=tk('ये आवाज़', 'सियार की आवाज़ है')), push=(1.0, 1.05), focus=(1000, 560),
  bubbles=[B('सियार की आवाज़!', 1450, 230, T('ये तो सियार की आवाज़'), E('सियार की आवाज़ है') + .4, (-.4, 1))])
S(T('ये कोई आसमान का') - .2, THRONE_N, SHR(500, 1000, .7, face=1, brow=1, talk=tk('ये कोई आसमान का', 'हमें बेवकूफ़ बनाया')), KING(eyes='wide', mouth='o', kwf=shake), push=(1.1, 1.2), focus=(800, 650),
  bubbles=[B('रँगा सियार!', 480, 250, T('ये तो रँगा हुआ'), E('हमें बेवकूफ़ बनाया') + .3, (0, 1))])
tsd = T('शेर ज़ोर से दहाड़ा')
S(tsd - .2, THRONE_N, SHR(900, 1100, 1.5, face=1, roar=True, brow=1), push=(1.0, 1.08), focus=(1100, 540), after=many(roars(1300, 480, 1), pop(tsd + .3, 'दहाड़!', 700, 280, 140, '#D94F4A', 1.6)))
tmg = T('चंडू का मुकुट गिर')
S(tmg - .2, THRONE_N, NIL(960, 1000, .6, run=True, eyes='wide', mouth='o', move=(tmg + .5, tmg + 5.5, 960, 2200, 750, 1000)), after=many(crown_on_ground(1100, 1000), lambda c, t: phool_mala(c, 800, 880, .9, t)))
tbr = T('भागते भागते, ज़ोर की')
S(tbr - .2, JUNGLE_R, NIL(900, 1000, .55, run=True, eyes='wide', drip=1, move=(tbr, tbr + 4, 200, 1900)), after=lambda c, t: bijli(c, t) if False else None)
tnd = T('और नदी पार करते')
S(tnd - .2, RIVER_R, CHD(960, 870, .7, kwf=fade_blue(tnd + .5, 4.5), eyes='closed', move=(tnd, tnd + 6, 800, 1150)), after=blue_stream, push=(1.0, 1.08))
S(T('अब वो फिर से') - .2, JUNGLE_R, CHD(900, 1100, 1.35, eyes='half', mouth='sad', wet=True), focus=(1000, 600), push=(1.0, 1.05), after=burst(T('वही पुराना भूरा') - .1, 1000, 500, 1.4, 500))
S(T('ठंड में काँपता') - .2, JUNGLE_R, CHD(960, 1000, .55, eyes='half', mouth='sad', scared=True), push=(1.0, 1.12))
tpp = T('आख़िर में वो पहाड़ी')
S(tpp - .2, HILL_D, CHD(600, 1000, .6, eyes='half', mouth='sad', walk=True, move=(tpp, tpp + 3, 200, 800)), BABA(1300, 1000, .6), DOST(0, 1560, 1000, .5, face=-1))
S(T('मुझे माफ़ कर दो') - .2, HILL_D, CHD(800, 1100, 1.35, eyes='half', mouth='sad', talk=tk('मुझे माफ़ कर दो', 'अपनों को ही भगा दिया')), focus=(900, 600), push=(1.0, 1.06),
  bubbles=[B('मुझे माफ़ कर दो', 700, 230, T('मुझे माफ़ कर दो'), E('मुझे माफ़ कर दो') + .8, (.3, 1))])
tgl = T('बाबा ने उसे गले')
S(tgl - .2, HILL_D, CHD(840, 1060, 1.05, eyes='happy'), BABA(1120, 1060, 1.05, eyes='happy'), push=(1.0, 1.05), focus=(980, 600), after=many(hearts(980, 380, 200), sparkles(980, 500, 260)))
S(T('चल, पागल') - .2, HILL_D, BABA(1000, 1100, 1.35, eyes='happy', mouth='grin', talk=tk('चल, पागल', 'अपने होते हैं')), focus=(900, 600), push=(1.0, 1.06),
  bubbles=[B('अपने तो अपने होते हैं', 600, 230, T('अपने तो अपने'), E('अपने होते हैं') + .6, (.3, 1))])

# =================================================================== 7. दादी की सीख
c7 = CH('दादी की सीख') + 1.2
S(c7, DADI(tk('बच्चों, ये कहानी पंचतंत्र', 'दिया जाता है')), push=(1.0, 1.05), focus=(900, 700))
S(T('पुरानी कहानी में') - .2, DADI(tk('पुरानी कहानी में', 'प्यार से सुनाया है')), push=(1.3, 1.4), focus=(1150, 650))
tps = T('इस कहानी की पहली सीख')
S(tps - .2, JUNGLE, CHD(960, 1100, 1.3, kwf=lambda t: dict(blue=.5 + .5 * math.sin(t * 2))), focus=(1000, 600), push=(1.0, 1.05), after=bulb(1450, 330))
S(T('दूसरी सीख') - .2, HILL_D, CHD(700, 1000, .7, eyes='happy', mouth='grin'), DOST(0, 1050, 1000, .6, face=-1, eyes='happy', hop=True), DOST(1, 1350, 1000, .6, face=-1, eyes='happy'), after=sparkles(700, 500, 200))
S(T('और तीसरी सीख') - .2, HILL_N, CHD(700, 1000, .65, eyes='happy'), BABA(1000, 1000, .65, face=-1, eyes='happy'), DOST(0, 1300, 1000, .55, face=-1, eyes='happy'), after=hearts(1000, 450, 260))
S(T('बच्चे खिलखिलाकर') - .2, DADI(kids=tk('दादी, हम कभी', 'नहीं बनेंगे')), push=(1.3, 1.4), focus=(700, 700))
S(T('अब आप बताइए') - .2, DADI(tk('अब आप बताइए', 'ज़रूर बताना')), after=q_big)
S(T('ऐसी ही और कहानियों') - .2, DADI(point=True), push=(1.0, 1.04))

# =================================================================== extra shots (no picture holds > ~6 s)
S(T('इसका सच, कहानी के') - .2, THRONE_N, KING(eyes='half'), push=(1.15, 1.5), focus=(960, 520), after=sparkles(960, 400, 200, '#BFD8FF'))
S(T('आज सुनो, पंचतंत्र की') - .2, DADI(tk('आज सुनो, पंचतंत्र की', 'नीला सियार')), push=(1.0, 1.05))
tcl = T('चलो, पास वाले शहर')
S(tcl - .2, DRY, CHD(500, 1000, .65, eyes='happy', mouth='grin', move=(tcl, tcl + 4, 400, 1500)), push=(1.0, 1.06))
S(T('आगे क्या होगा', 1) - .2, TOWN_N, CHD(1100, 1000, .45, eyes='wide'), after=q_big)
S(T('वहाँ रस्सियों पर') - .2, RANG, push=(1.6, 1.75), focus=(1450, 430), after=lambda c, t: sparkles_around(c, t, 1450, 420, 300, 80, 8, '#FFFFFF'))
S(T('मीठे फल और खाना') - .2, THRONE, KING(eyes='happy', mouth='grin'), Fn(fruits), push=(1.4, 1.5), focus=(960, 820))
S(T('तो मेरा सच खुल') - .2, THRONE_N, KING(eyes='wide', mouth='o', kwf=shake), push=(2.5, 2.65), focus=(1065, 560), over=pop(T('तो मेरा सच खुल') + .3, 'डर!', 500, 300, 130, '#D94F4A', 1.4))
S(T('मेरे दरबार में नहीं') - .2, THRONE, KING(brow=1, talk=tk('मेरे दरबार में नहीं')), push=(2.5, 2.65), focus=(1065, 560))
S(T('वो नीला राजा चलता') - .2, HILL_E, BABA(1500, 1000, .7, eyes='half', talk=tk('वो नीला राजा चलता', 'सियार जैसा है')),
  after=thought(lambda c, t: (JUNGLE(c, t), siyar(c, 760 + (t * 80) % 200 - 100, 500, .45, t, blue=1, walk=True)), 760, 340, 230, 1, 1))
S(T('आज पूरे चाँद की') - .2, HILL_E, DOST(0, 600, 1000, .6, eyes='wide'), DOST(1, 880, 1000, .6, eyes='wide'), BABA(1350, 1000, .7, eyes='happy', talk=tk('आज पूरे चाँद की', 'ज़ोर से गाएँगे')),
  after=lambda c, t: c.drawCircle(1500, 330, 130, fp('#FFF2C0', 120, blur=40)), push=(1.0, 1.08))
S(T('शेर, हाथी, हिरन') - .2, THRONE_N, SHR(440, 1000, .5), HAT(1500, 1000, .5, face=-1), HIR(1760, 1000, .4, face=-1), BAN(200, 1000, .42), KING(), push=(1.3, 1.4), focus=(500, 700))
S(T('हमें बेवकूफ़ बनाया') - .2, THRONE_N, HAT(700, 1000, .7, face=1, eyes='wide', trunk='up'), HIR(1200, 1000, .6, face=-1, eyes='wide'), BAN(1550, 1000, .55, face=-1, eyes='wide', mouth='o'), push=(1.1, 1.2), focus=(1100, 650))
S(T('मैंने झूठ बोला, और') - .2, HILL_D, DOST(0, 700, 1000, .65, eyes='half', mouth='sad'), DOST(1, 1000, 1000, .62, face=-1, eyes='wide'), BABA(1350, 1000, .7, face=-1), push=(1.1, 1.2), focus=(1000, 650))
S(T('हमने इसे अपने शब्दों') - .2, DADI(tk('हमने इसे अपने शब्दों', 'प्यार से सुनाया है'), point=True), push=(1.2, 1.3), focus=(900, 700), after=hearts(700, 420, 160))
S(T('सच एक दिन सामने') - .2, THRONE_N, KING(eyes='closed', howl=1), push=(2.5, 2.65), focus=(1065, 560), over=lambda c, t: roar_lines(c, 1250, 330, t, 1))
S(T('जो जैसा है, वैसा') - .2, JUNGLE, CHD(900, 1100, 1.35, eyes='happy', mouth='grin'), focus=(1000, 600), push=(1.0, 1.06), after=sparkles(1000, 450, 240))
S(T('रंग बदलने से कोई') - .2, RANG_V(None), NIL(1090, 900, .7, eyes='wide', mouth='grin', drip=1), after=vat_front, push=(1.3, 1.4), focus=(1100, 700))
S(T('बड़े बनकर भी') - .2, HILL_N, CHD(800, 1060, 1.0, eyes='happy'), DOST(0, 1150, 1060, .95, face=-1, eyes='happy'), push=(1.0, 1.05), focus=(960, 620), after=hearts(980, 380, 200))

S(T('जिसका श्रेय विष्णु') - .2, SABHA, CHD(500, 1000, .55), SHR(800, 1000, .5), HAT(1450, 1000, .5, face=-1), BAN(1150, 1000, .45, face=-1), push=(1.0, 1.06))
S(T('दादी, हम कभी') - .2, DADI(kids=tk('दादी, हम कभी', 'नहीं बनेंगे')), push=(1.5, 1.6), focus=(700, 760))


@doc.screen
def words(c, t):
    t0, t1 = T('आज सुनो, पंचतंत्र की') + .2, CH('भूखा चंडू') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#E6ECFA', 175 * a, blur=80))
        dtext(c, 'दादी सुनाती हैं', 960, 360, 50, SERIF, '#3A4A8E', 'center', 255 * a, wght=700)
        dtext(c, 'नीला सियार', 960, 600, 190, SERIF, '#2A48C8', 'center', 255 * a, wght=700)
        dtext(c, 'पंचतंत्र की कहानी', 960, 740, 60, SERIF, '#8E5A30', 'center', 255 * a, wght=700)
    statement(c, t, T('उसका नाम था, चंडू') + .2, T('चंडू अपने दोस्तों') - .3, 'चंडू सियार', y=200, size=70)
    statement(c, t, T('मेरा नाम है, महाराज') + .6, T('आज से, मैं तुम्हारा') - .3, 'महाराज नीलकंठ?', y=200, size=70)
    statement(c, t, T('शेर उसका सेनापति') + .2, T('हाथी उसका पहरेदार') - .2, 'सेनापति: शेर', y=200, size=66)
    statement(c, t, T('हाथी उसका पहरेदार') + .2, T('चंडू को बड़ा मज़ा') - .2, 'पहरेदार: हाथी', y=200, size=66)
    statement(c, t, T('बच्चों, ये कहानी पंचतंत्र') + .2, T('पुरानी कहानी में') - .3, 'पंचतंत्र की कहानी', sub='श्रेय: विष्णु शर्मा', y=200, size=70)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'झूठ ज़्यादा दिन नहीं चलता', y=200, size=62)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'रंग बदलने से कोई राजा नहीं बनता', y=200, size=56)
    statement(c, t, T('और तीसरी सीख') + .2, T('बच्चे खिलखिलाकर') - .3, 'अपनों को कभी मत भूलो', y=200, size=62)
    statement(c, t, T('अब आप बताइए') + .3, T('ऐसी ही और कहानियों') - .3, 'आप चंडू होते तो क्या करते?', sub='मम्मी पापा को बताइए', y=200, size=58)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('सर्दी की रात थी'))],
                  pulse=[(T('भौं भौं भौं'), T('सामने एक रंगरेज़')), (T('और तभी पहाड़ी से आवाज़'), T('शेर ज़ोर से दहाड़ा'))],
                  hits=[T('सीधे हौज़ में कूद'), T('हुआँ! हुआँ!'), T('शेर ज़ोर से दहाड़ा')],
                  drops=[(T('तो फिर… ये नीला राजा') - .2, T('तो फिर… ये नीला राजा') + 1.2)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
