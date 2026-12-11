"""गरीब की बैलगाड़ी, अमीर की कार — original kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
import sys, os, math
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from doc import text as dtext, SERIF

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'धनपुर का घमंडी सेठ': 'नई लाल कार', 'चंदा और परी': 'दो मीठी आवाज़ें', 'कीचड़ वाली सुबह': 'बारिश के बाद',
    'कीचड़ में फँसी कार': 'घुर्र घुर्र घुर्र', 'हीरा मोती की ताक़त': 'टन टन, टन टन', 'मंच पर दो आवाज़ें': 'पहला इनाम',
    'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
G = 1010

# ---------------------------------------------------------------- scene builder (from the 2026-12-11 template)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, carry=None, hop=False, cry=None, lift=None, fx=None, mud=0.0, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.shiver, self.carry, self.hop, self.cry, self.lift, self.fx, self.mud, self.kw = \
            spec, x, y, s, talk, move, shiver, carry, hop, cry, lift, fx, mud, kw
    def draw(self, c, t):
        x = self.x; y = self.y; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.lift: y = self.lift(t)
        if self.shiver: x += 3.5 * math.sin(t * 47)
        if self.hop: y -= 40 * self.s * abs(math.sin(t * 6))
        talking = any(a <= t <= b for a, b in self.talk)
        if self.kw.get('_back'): self.kw['_back'](c, x, y, self.s, t)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking or self.kw.get('_kick', False), phase=self.x * .01,
              **{k: v for k, v in self.kw.items() if k not in ('_kick', '_back')})
        m = self.mud(t) if callable(self.mud) else self.mud
        if m > 0: mud_on(c, x, y, self.s, t, m)
        if self.carry: self.carry(c, x, y, self.s, t)
        if self.fx: self.fx(c, x, y, self.s, t)
        if self.cry is not None and t >= self.cry: tears(c, x, y, self.s, t, self.kw.get('face', 0))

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
def thought(fn, x=1450, y=300):
    def f(c, t):
        circ(c, x, y, 190, '#FFFDF6', 5); circ(c, x - 220, y + 170, 26, '#FFFDF6', 3); circ(c, x - 270, y + 240, 16, '#FFFDF6', 3); fn(c, t)
    return f
def notes(x, y, col='#3A7EC8'): return lambda c, t: singing_notes(c, t, x, y, 3, col)
def heart(c, x, y, s=1.0):
    p = skia.Path(); p.moveTo(x, y + 26 * s); p.cubicTo(x - 50 * s, y - 6 * s, x - 26 * s, y - 40 * s, x, y - 16 * s)
    p.cubicTo(x + 26 * s, y - 40 * s, x + 50 * s, y - 6 * s, x, y + 26 * s); p.close(); shape(c, p, '#E8506A', 3)
def hearts(x, y, r=160):
    return lambda c, t: [heart(c, x + r * math.cos(t * 1.2 + k * 2.1), y + 40 * math.sin(t * 1.5 + k * 2.1), 1.0) for k in range(3)]

# ---------------------------------------------------------------- the car with people in its windows
def in_car(c, x, y, s, t, spec, seat='front', **kw):
    """head of a rider showing in the car's window (car at x,y, scale s)"""
    sa = .42 * s; wx0, wx1 = (-125, 10) if seat == 'back' else (30, 175)
    hx_ = x + (wx0 + wx1) / 2 * s; fy = y - 228 * s - HEAD_CY * sa
    c.save(); c.clipRect(skia.Rect(x + wx0 * s, y - 262 * s, x + wx1 * s, y - 186 * s))
    actor(c, hx_, fy, sa, spec, t, **kw); c.restore()
def car_with(x, y, s, front=None, back=None, moving=False, fkw=None, bkw=None, sink=0.0):
    """returns draw(c, t, x) for a car with Dhanpat driving (front) and Pari (back)"""
    def f(c, t, xx=None):
        xx = x if xx is None else xx; yy = y + 70 * sink * s
        car(c, xx, yy, s, t, moving=moving)
        if back: in_car(c, xx, yy, s, t, back, 'back', **(bkw or {}))
        if front: in_car(c, xx, yy, s, t, front, 'front', **(fkw or {}))
    return f
def car_go(t0, d, x0, x1, y=G, s=.9, front=DHANPAT, back=PARI, fkw=None, bkw=None):
    def f(c, t):
        k = K(t, t0, d); xx = lerp(x0, x1, ease(k))
        car_with(xx, y, s, front, back, moving=0 < k < 1, fkw=fkw or dict(face=.5, mouth='smile'), bkw=bkw or dict(face=.5))(c, t)
    return f
def parked(x=1350, s=.9, front=None, back=None, fkw=None, bkw=None):
    return lambda c, t: car_with(x, G, s, front, back, fkw=fkw, bkw=bkw)(c, t)

# ---------------------------------------------------------------- sets
def HAVELI(c, t): haveli_front(c, t, night=False)
def HAVELI_CAR(c, t): HAVELI(c, t); car_with(1380, G, .9)(c, t)
def LANE(c, t): village_lane(c, t)
def VIL(c, t): village(c, t)
def HOME(c, t): hut_yard(c, t, hay=True, peg=False)
def RICH(c, t): house_inside(c, t, rich=True)
def SCH(c, t): school(c, t)
def RAINY(c, t): aangan_night(c, t); rain(c, t, 170)
PX = 1000                                     # the big mud puddle on the road
def ROAD(c, t): kachi_sadak(c, t, px=PX)
def ROAD2(c, t): kachi_sadak(c, t, px=PX); kichad(c, 260, 1000, .55, t); kichad(c, 1700, 1010, .6, t)
def ROAD_DRY(c, t): kachi_sadak(c, t, puddle=False, cloudy=False)
def STAGE(c, t): stage(c, t)
def AUD(clap=0.0): return lambda c, t: audience_front(c, t, clap)
def HALL(c, t): school(c, t); sign_board(c, 960, 150, 'शहर का बड़ा स्कूल', s=.8)

# ---------------------------------------------------------------- cast helpers
SD_, SK, SC = .9, .85, .6
def dhan(x=1100, **kw): return X(DHANPAT, x, G, SD_, **kw)
def kisan(x=760, **kw): return X(KISAN, x, G, SK, **kw)
def chanda(x=600, **kw): return X(CHANDA, x, G, SC, **kw)
def pari(x=1300, **kw): return X(PARI, x, G, SC, **kw)
def bulls(x=1250, y=G, s=.85, walk=False, garland=False, nod=0.0):
    return lambda c, t: (bull(c, x + 60 * s, y - 20 * s, s * .95, t + .9, BULL_COLS[1], walk=walk, garland=garland, nod=nod),
                         bull(c, x, y, s, t, BULL_COLS[0], walk=walk, garland=garland, nod=nod))
def cart(x, y=G + 40, s=.7, riders=(), moving=False, **kw):
    return lambda c, t: cart_riders(c, x, y, s, t, riders, moving=moving, **kw)
def cart_go(t0, d, x0, x1, y=G + 40, s=.7, riders=(), always=False, **kw):
    def f(c, t):
        k = K(t, t0, d) if d > 0 else 1.0
        cart_riders(c, lerp(x0, x1, ease(k)), y, s, t, riders, moving=(0 < k < 1) or always, **kw)
    return f
R_KC = [(KISAN, -170, 1.05, dict(face=.3, mouth='smile')), (CHANDA, 20, .72, dict(face=.3, mouth='smile'))]
R_ALL = [(KISAN, -230, 1.05, dict(face=.3, mouth='smile')), (CHANDA, -60, .72, dict(face=.3, mouth='open')),
         (PARI, 40, .72, dict(face=.3, mouth='open')), (DHANPAT, 140, 1.0, dict(face=.4, eyes='half', mouth='flat'))]
def r_all(seth_kw=None, girls_sing=True):
    r = [list(x) for x in R_ALL]
    if seth_kw: r[3][3] = seth_kw
    if not girls_sing:
        r[1][3] = dict(face=.3, mouth='smile'); r[2][3] = dict(face=.3, mouth='smile')
    return [tuple(x) for x in r]
KIDS = ((GOLU, .6), (PINKI, .6), (TINKU, .6))
def big_q(c, t):
    c.drawCircle(960, 560, 260, fp('#FFE08A', 70, blur=40))
    dtext(c, '?', 960, 700 + 10 * math.sin(t * 5), 420, SERIF, '#3A7EC8', 'center', 255, wght=700)
def stuck(x=PX, spin=False, spray=0.0, sink=1.0, front=None, back=None, fkw=None, bkw=None):
    def f(c, t):
        sunk_car(c, x, 930, t, 1.0, sink, spin, spray)
        if back: in_car(c, x, 930 + 70 * sink, 1.0, t, back, 'back', **(bkw or {}))
        if front: in_car(c, x, 930 + 70 * sink, 1.0, t, front, 'front', **(fkw or {}))
        kichad_front(c, x, 930, 1.0, 460)
    return f
def muddy_feet(x, s):
    def f(c, t):
        for k in range(6): circ(c, x - 40 * s + k * 16 * s, G - 8 - (k % 2) * 10, 12 * s / .6, '#6A4A2E', 0.1)
    return f
def mud_seat(x, y=G):
    return lambda c, t: kichad_front(c, x, y - 40, 1.0, 260)

# =================================================================== cold open: the shiny car stuck in the mud
S(0, ROAD, after=many(stuck(spin=True), pop(T('घुर्र घुर्र घुर्र') + .1, 'घुर्र घुर्र घुर्र!', 960, 300, 100, '#D94F4A', 1.8)), push=(1.0, 1.1), focus=(PX, 800))
S(T('उल्टा और नीचे धँसती') - .2, ROAD, after=lambda c, t: stuck(spin=True, sink=lerp(.6, 1.4, K(t, T('उल्टा और नीचे धँसती'), 3)))(c, t),
  push=(1.2, 1.4), focus=(PX, 850))
S(T('बाहर खड़े सेठ धनपत') - .2, ROAD, X(DHANPAT, 760, 1350, 1.7, face=.3, eyes='wide', mouth='open', brow=1, arms=('hat', 'gesture'),
  talk=[sp('अरे कोई तो धक्का लगाओ')], mud=.5), focus=(760, 540),
  bubbles=[B('अरे कोई तो धक्का लगाओ!', 1350, 200, T('अरे कोई तो धक्का'), E('धक्का लगाओ') + .8, (-.6, 1))])
S(T('और अंदर बैठी उनकी') - .2, ROAD, after=stuck(back=PARI, bkw=dict(face=.2, eyes='closed', mouth='open')), push=(1.6, 1.8), focus=(PX - 60, 720),
  bubbles=[B('पापा, मेरा गाना छूट जाएगा!', 960, 200, T('पापा, मेरा गाना छूट'), E('पापा, मेरा गाना छूट जाएगा') + .8)])
tdur = T('तभी दूर से आवाज़')
S(tdur - .2, ROAD, after=many(stuck(), cart_go(tdur, 6, -500, 200, G + 40, .45, R_KC), pop(T('टन टन, टन टन') + .1, 'टन टन... टन टन...', 500, 300, 80, '#C9A227', 2.0)))
S(T('पर अब इस घमंडी') - .2, ROAD, after=big_q, push=(1.0, 1.04))
S(T('आज की कहानी है') - .2, VIL, after=many(car_with(1400, G, .8, DHANPAT, PARI, fkw=dict(face=-.5, mouth='smirk'), bkw=dict(face=-.5)),
  cart(420, G + 40, .6, R_KC, garland=True)), push=(1.0, 1.04))

# =================================================================== 1. the proud seth of Dhanpur
c1 = CH('धनपुर का घमंडी सेठ') + 1.4
S(c1, HAVELI, dhan(960, face=0, mouth='smirk', arms=('hip', 'hip')), push=(1.0, 1.08))
S(T('बड़ी सी हवेली') - .2, HAVELI, X(DHANPAT, 960, 1350, 1.7, face=0, mouth='smirk', arms=('hip', 'gesture'), sparkle=1), focus=(960, 540),
  after=sparkles(1220, 420, 120, '#F2C84A'))
S(T('अभी अभी ख़रीदी') - .2, HAVELI, dhan(700, face=.5, mouth='smile', arms=('hip', 'gesture')), after=many(parked(1350), sparkles(1350, 820, 240)), push=(1.0, 1.08), focus=(1100, 700))
S(T('सेठ जी दिन में दस बार') - .2, HAVELI, dhan(600, face=.5, mouth='open', arms=('hip', 'gesture'), talk=[sp('सेठ जी दिन में दस बार')]),
  after=many(parked(1350), lambda c, t: actor(c, 1350 + 120 * math.sin(t * 2), G + 30, .7, SERVANT, t, face=-.3, arms=('present', 'down')),
             pop(T('दस बार') + .2, 'दिन में दस बार!', 1000, 300, 90, '#D94F4A', 1.6)))
tl = T('और जब गाँव की गली')
S(tl - .2, LANE, X(FARMER, 1500, G - 140, .7, face=-.4, eyes='wide', mouth='o', hop=True), X(WOMAN, 500, G - 120, .7, face=.4, eyes='wide', mouth='o', hop=True),
  after=car_go(tl, 5.5, -500, 2400, G + 10, .85, fkw=dict(face=.5, mouth='open')),
  bubbles=[B('पीं पीं! हटो हटो!', 960, 260, T('पीं पीं'), E('सेठ जी की गाड़ी आ रही है') + .6)])
S(T('उसी गाँव में रहता था') - .2, HOME, kisan(650, face=.4, mouth='smile'), after=bulls(1150), push=(1.0, 1.06))
tb = T('और दो प्यारे बैल')
S(T('छोटा सा घर, दो खेत') - .2, HOME, kisan(650, face=.4, mouth='smile', arms=('down', 'gesture')), after=many(bulls(1150),
  pop(tb + .8, 'हीरा', 1260, 620, 70, '#7A1E12', 3.0), pop(tb + 1.3, 'मोती', 1460, 600, 70, '#7A1E12', 2.6)), push=(1.0, 1.12), focus=(1100, 700))
S(T('किसन की बैलगाड़ी पुरानी') - .2, HOME, kisan(1500, face=-.4, mouth='smile', arms=('present', 'down')), after=cart(600, G + 40, .7, (), garland=False),
  push=(1.0, 1.08), focus=(900, 700))
S(T('बैलों के गले में घंटियाँ') - .2, HOME, after=many(bulls(800, G + 330, 1.8, nod=1), pop(T('टन टन, टन टन', 2) + .1, 'टन टन, टन टन!', 600, 300, 90, '#C9A227', 2.0)), focus=(960, 500))
te = T('एक दिन सेठ जी की कार')
S(te - .2, VIL, after=many(cart(420, G + 40, .6, R_KC[:1]), car_go(te, 3, 2400, 1450, fkw=dict(face=-.5, mouth='smirk'), bkw=dict(face=-.5))))
S(T('सेठ जी ने शीशा नीचे') - .2, VIL, after=lambda c, t: car_with(960, 1300, 2.2, DHANPAT, fkw=dict(face=-.4, mouth='open' if any(a <= t <= b for a, b in
  [sp('अरे किसन! अब भी', 'बातें करती है')]) and int(t * 9) % 2 else 'smirk', eyes='half', brow_tilt=-1))(c, t), focus=(960, 600),
  bubbles=[B('अब भी ये बैलगाड़ी?', 600, 200, T('अरे किसन! अब भी'), E('अब भी ये बैलगाड़ी') + .3), B('पुराने ज़माने की चीज़!', 600, 200, T('ये तो पुराने'), E('ज़माने की चीज़ है') + .3),
           B('मेरी गाड़ी हवा से बातें करती है!', 600, 200, T('मेरी गाड़ी देखो'), E('बातें करती है') + .8)])
S(T('किसन ने मुस्कुराकर कहा') - .2, VIL, X(KISAN, 800, 1330, 1.6, face=.3, mouth='smile', arms=('down', 'present'), talk=[sp('सेठ जी, हीरा मोती मेरे', 'धोखा नहीं देते')]),
  focus=(800, 540),
  bubbles=[B('हीरा मोती मेरे दोस्त हैं.', 1300, 200, T('सेठ जी, हीरा मोती मेरे'), E('मेरे दोस्त हैं') + .3, (-.6, 1)),
           B('कभी धोखा नहीं देते.', 1300, 200, T('धीरे चलते हैं'), E('धोखा नहीं देते') + .8, (-.6, 1))])
tth = T('सेठ जी ठहाका मारकर')
S(tth - .2, VIL, kisan(420, face=.4, eyes='closed', mouth='o', arms=('chin', 'down')),
  after=many(car_go(tth + .8, 3, 1450, 2600, fkw=dict(face=.5, eyes='closed', mouth='open')), pop(tth + .2, 'हा हा हा!', 1450, 330, 80, '#E8602A', 1.4)))

# =================================================================== 2. Chanda and Pari
c2 = CH('चंदा और परी') + 1.4
S(c2, SCH, chanda(760, face=.3, mouth='smile'), pari(1160, face=-.3, mouth='smile'), push=(1.0, 1.08))
S(T('दोनों एक ही स्कूल') - .2, SCH, chanda(800, face=.3, mouth='open'), pari(1120, face=-.3, mouth='open'),
  after=many(notes(760, 480), notes(1100, 480, '#C84AA8')), push=(1.0, 1.12), focus=(960, 700))
tm = T('एक दिन मास्टर जी ने')
S(tm - .2, SCH, X(MASTERJI, 1450, G, .85, face=-.4, mouth='open', arms=('present', 'down'), talk=[sp('बच्चो, रविवार को', 'चंदा और परी')]),
  *[X(sp_, x, G, s_, face=.4, mouth='smile') for (sp_, s_), x in zip(KIDS, (300, 440, 580))], chanda(760, face=.4), pari(900, face=.4),
  bubbles=[B('रविवार को गाने का मुक़ाबला!', 1300, 250, T('बच्चो, रविवार को'), E('गाने का मुक़ाबला है') + .3),
           B('चंदा और परी!', 1300, 250, T('हमारे स्कूल से जाएँगी'), E('चंदा और परी') + .8)])
S(T('सुबह दस बजे पहुँचना') - .2, SCH, X(MASTERJI, 1250, G, .85, face=-.4, mouth='open', arms=('gesture', 'down'), talk=[sp('सुबह दस बजे', 'नाम कट जाएगा')]),
  after=lambda c, t: ghadi(c, 700, 500, 1.6, 10.0), push=(1.0, 1.06),
  bubbles=[B('देर हुई तो नाम कट!', 1250, 250, T('देर हुई तो'), E('नाम कट जाएगा') + .8)])
S(T('चंदा ख़ुशी से उछल') - .2, SCH, X(CHANDA, 960, 1250, 1.25, face=0, eyes='closed', mouth='open', arms=('hat', 'hat'), hop=True), focus=(960, 600),
  after=sparkles(960, 420, 260))
th = T('घर आकर वो हीरा मोती')
S(th - .2, HOME, chanda(760, face=.5, mouth='open', arms=('down', 'present')), after=many(bulls(1150, nod=1), notes(800, 500, '#E8783A')))
S(T('और हीरा मोती सिर हिलाकर') - .2, HOME, after=many(bulls(800, G + 330, 1.8, nod=1)), focus=(960, 500),
  bubbles=[B('वाह चंदा, वाह!', 700, 200, T('वाह चंदा'), E('वाह चंदा, वाह') + .9, (.5, 1))])
tp = T('उधर हवेली में परी')
S(tp - .2, RICH, pari(900, face=.2, mouth='open'), after=many(lambda c, t: harmonium(c, 1150, G, 1.0, t), notes(900, 420, '#C84AA8')), push=(1.0, 1.1), focus=(1000, 650))
S(T('परी को चंदा अच्छी') - .2, RICH, X(PARI, 760, 1250, 1.25, face=.3, mouth='smile', arms=('chin', 'down')), focus=(760, 600),
  after=thought(lambda c, t: actor(c, 1450, 520, .4, CHANDA, t, face=0, mouth='open')))
S(T('पर सेठ जी कहते') - .2, RICH, dhan(1250, face=-.4, mouth='open', brow_tilt=-1, arms=('hip', 'gesture'), talk=[sp('बेटी, उन गाँव वालों', 'दूर रहा करो')]),
  pari(800, face=.4, eyes='half', mouth='flat', brow_tilt=1),
  bubbles=[B('उन गाँव वालों से दूर रहा करो.', 1150, 250, T('बेटी, उन गाँव वालों'), E('दूर रहा करो') + .8)])

# =================================================================== 3. the muddy morning
c3 = CH('कीचड़ वाली सुबह') + 1.4
S(c3, RAINY, push=(1.0, 1.06), after=pop(c3 + 1.0, 'झम झम झम...', 700, 300, 80, '#C8D8EA', 2.4))
S(T('रविवार की सुबह गाँव') - .2, ROAD, push=(1.0, 1.15), focus=(PX, 850))
tk = T('किसन ने सोचा')
S(tk - .2, HOME, X(KISAN, 760, 1330, 1.6, face=.3, eyes='half', mouth='flat', arms=('chin', 'down')), focus=(760, 540),
  after=thought(lambda c, t: car(c, 1450, 400, .45, t)))
S(T('किसन और चंदा हवेली') - .2, HAVELI, kisan(700, face=.4, move=(T('किसन और चंदा हवेली'), T('किसन और चंदा हवेली') + 2.5, -200, 700)),
  chanda(560, face=.4, move=(T('किसन और चंदा हवेली'), T('किसन और चंदा हवेली') + 2.5, -340, 560)), dhan(1100, face=-.4, mouth='flat'),
  after=parked(1550, .8))
S(T('चंदा ने हाथ जोड़कर') - .2, HAVELI, X(CHANDA, 900, 1250, 1.25, face=.3, mouth='open', arms=('hold', 'hold'), talk=[sp('सेठ जी, क्या मैं भी', 'चल सकती हूँ')]),
  focus=(900, 600), bubbles=[B('क्या मैं भी परी के साथ चल सकती हूँ?', 960, 180, T('सेठ जी, क्या मैं भी'), E('चल सकती हूँ') + .8)])
S(T('सेठ जी ने चंदा के मिट्टी') - .2, HAVELI, chanda(700, face=.4, mouth='smile'), dhan(1100, face=-.4, eyes='half', mouth='flat', brow=1, brow_tilt=-1, arms=('hip', 'chin')),
  after=muddy_feet(700, SC), push=(1.0, 1.25), focus=(900, 800))
S(T('मेरी नई गाड़ी में मिट्टी') - .2, HAVELI, X(DHANPAT, 1100, 1350, 1.7, face=-.2, eyes='half', mouth='open', brow=1, brow_tilt=-1, arms=('gesture', 'hip'),
  talk=[sp('मेरी नई गाड़ी में मिट्टी', 'गंदी हो जाएगी')]), focus=(1100, 540),
  bubbles=[B('मिट्टी वाले जूते? बिल्कुल नहीं!', 600, 200, T('मेरी नई गाड़ी में मिट्टी'), E('बिल्कुल नहीं') + .3, (.6, 1)),
           B('सीट गंदी हो जाएगी!', 600, 200, T('सीट गंदी'), E('गंदी हो जाएगी') + .8, (.6, 1))])
S(T('परी ने धीरे से कहा') - .2, HAVELI, X(PARI, 900, 1250, 1.25, face=.2, eyes='half', mouth='flat', brow_tilt=1, arms=('hold', 'down'), talk=[sp('पापा, चंदा मेरी दोस्त')]),
  focus=(900, 600), bubbles=[B('पापा, चंदा मेरी दोस्त है.', 960, 180, T('पापा, चंदा मेरी दोस्त'), E('पापा, चंदा मेरी दोस्त है') + .8)])
tg = T('उन्होंने कार चालू की')
S(T('पर सेठ जी ने सुना ही') - .2, HAVELI, kisan(500, face=.4, mouth='flat'), chanda(650, face=.4, eyes='half', mouth='flat'),
  after=car_go(tg, 3, 1300, 2600, fkw=dict(face=.5, mouth='flat', brow_tilt=-1), bkw=dict(face=-.5, eyes='half', mouth='flat')))
tsp = T('छपाक', 1)
def splash_scene(c, t):
    kichad(c, 1000, 1000, .7, t); car_go(tsp - 1.6, 2.6, -400, 2500, G + 20, .9, fkw=dict(face=.5, mouth='flat'), bkw=dict(face=-.5, eyes='half', mouth='flat'))(c, t)
    mud_blast(c, 1000, 960, t, tsp, 1.0)
S(T('रास्ते के गड्ढे का गंदा') - .2, LANE, kisan(700, face=.4, eyes='wide', mouth='o', mud=lambda t: 1.0 if t > tsp + .4 else 0),
  chanda(560, face=.4, eyes='wide', mouth='o', mud=lambda t: .8 if t > tsp + .4 else 0),
  before=lambda c, t: kichad(c, 1000, 1000, .7, t), after=many(lambda c, t: (car_go(tsp - 1.6, 2.6, -400, 2500, G + 40, .9,
  fkw=dict(face=.5, mouth='flat'), bkw=dict(face=-.5, eyes='half', mouth='flat'))(c, t), mud_blast(c, 820, 940, t, tsp, 1.0)),
  pop(tsp + .1, 'छपाक!', 960, 300, 130, '#6A4A2E', 1.5)))
S(T('परी ने पीछे मुड़कर') - .2, LANE, after=lambda c, t: car_with(960, 1350, 2.2, None, PARI, bkw=dict(face=-.6, eyes='half', mouth='flat', brow_tilt=1))(c, t), focus=(700, 600))
tw = T('किसन ने अपने गमछे')
S(tw - .2, LANE, kisan(800, face=-.3, mouth='smile', arms=('present', 'down'), mud=1.0, talk=[sp('कोई बात नहीं बेटी', 'तैयार करते हैं')]),
  chanda(620, face=.4, mouth='smile', mud=lambda t: lerp(.8, .15, K(t, tw, 3))), push=(1.0, 1.15), focus=(720, 650),
  bubbles=[B('कोई बात नहीं बेटी.', 960, 250, T('कोई बात नहीं बेटी'), E('कोई बात नहीं बेटी') + .3),
           B('हमारे पास हीरा मोती हैं ना!', 960, 250, T('हमारे पास हीरा मोती'), E('हीरा मोती हैं ना') + .3),
           B('चलो, बैलगाड़ी तैयार करते हैं.', 960, 250, T('चलो, बैलगाड़ी तैयार'), E('तैयार करते हैं') + .8)])

# =================================================================== 4. the car stuck in the mud
c4 = CH('कीचड़ में फँसी कार') + 1.4
S(c4, ROAD, after=car_go(c4, 4, -400, 500, G + 10, .8, fkw=dict(face=.5, mouth='smirk'), bkw=dict(face=.5)), push=(1.0, 1.04))
S(T('आगे एक बहुत बड़ा') - .2, ROAD, push=(1.3, 1.5), focus=(PX, 900))
S(T('परी बोली, पापा, धीरे') - .2, ROAD, after=lambda c, t: car_with(960, 1350, 2.2, None, PARI, moving=True, bkw=dict(face=.3, eyes='wide', mouth='open'))(c, t),
  focus=(700, 600), bubbles=[B('पापा, धीरे!', 1300, 200, T('परी बोली, पापा, धीरे'), E('पापा, धीरे') + .9, (-.6, 1))])
S(T('सेठ जी हँसे') - .2, ROAD, after=lambda c, t: car_with(800, 1350, 2.2, DHANPAT, moving=True, fkw=dict(face=.4, eyes='closed', mouth='open'))(c, t),
  focus=(960, 600), bubbles=[B('ये गाड़ी है, बैलगाड़ी नहीं!', 600, 200, T('अरे ये गाड़ी है'), E('बैलगाड़ी नहीं', 1) + .3),
                             B('उड़ के निकल जाएगी!', 600, 200, T('उड़ के निकल'), E('निकल जाएगी') + .8)])
ti = T('और उन्होंने गाड़ी गड्ढे')
def drive_in(c, t):
    k = ease(K(t, ti, 2.2))
    if k < 1: car_with(lerp(-300, PX, k), lerp(G - 10, 930, k), 1.0, DHANPAT, PARI, moving=True, fkw=dict(face=.5, mouth='open'), bkw=dict(face=.5, eyes='wide', mouth='o'))(c, t)
    else: stuck(sink=.7, front=DHANPAT, back=PARI, fkw=dict(face=.4, eyes='wide', mouth='o'), bkw=dict(face=.4, eyes='wide', mouth='o'))(c, t)
S(ti - .2, ROAD, after=many(drive_in, pop(ti + 2.2, 'छप्प!', PX, 400, 100, '#6A4A2E', 1.2)))
S(T('फिर हुआ, घुर्र') - .2, ROAD, after=many(stuck(spin=True, front=DHANPAT, back=PARI, fkw=dict(face=.4, eyes='wide', mouth='o'), bkw=dict(face=.4, eyes='wide', mouth='o')),
  pop(T('फिर हुआ, घुर्र') + .3, 'घुर्र घुर्र घुर्र!', 960, 300, 100, '#D94F4A', 2.0)), push=(1.0, 1.1), focus=(PX, 800))
tm2 = T('तो पहियों से कीचड़ उछला')
S(T('सेठ जी ने और ज़ोर से') - .2, ROAD, after=stuck(spin=True, spray=1.0, front=DHANPAT, fkw=dict(face=.4, eyes='wide', mouth='open', brow=1)), push=(1.0, 1.1), focus=(PX, 800))
S(tm2 + 1.0, ROAD, X(DHANPAT, 960, 1350, 1.7, face=0, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'), mud=lambda t: min(1, K(t, T('छपाक', 2), .4) * 1.2)), focus=(960, 540),
  after=pop(T('छपाक', 2) + .05, 'छपाक!', 960, 200, 130, '#6A4A2E', 1.5))
tn = T('सेठ जी नीचे उतरे')
S(tn - .2, ROAD, X(DHANPAT, PX - 520, G - 30, SD_, face=.6, eyes='closed', mouth='open', arms=('present', 'gesture'), shiver=True, mud=.7,
  talk=[sp('एक, दो, तीन, ज़ोर', 'ज़ोर लगाओ')]), before=stuck(back=PARI, bkw=dict(face=-.4, eyes='wide', mouth='o')),
  bubbles=[B('एक, दो, तीन, ज़ोर लगाओ!', 600, 250, T('एक, दो, तीन'), E('ज़ोर लगाओ') + .5)])
tf = T('धड़ाम से कीचड़')
def fall_y(t): return G - 30 + 150 * ease(K(t, tf - .4, .5))
S(T('पर उनका पैर फिसला') - .2, ROAD, X(DHANPAT, PX - 380, G, SD_, face=.3, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'), mud=1.0, lift=fall_y),
  before=stuck(), after=many(lambda c, t: kichad_front(c, PX - 380, G + 40, 1.0, 300) if t > tf - .2 else None, pop(tf + .1, 'धड़ाम!', 960, 300, 130, '#D94F4A', 1.4)))
S(T('सेठ जी ने फ़ोन निकाला') - .2, ROAD, X(DHANPAT, 900, 1500, 1.7, face=.2, eyes='half', mouth='flat', brow_tilt=1, arms=('down', 'gesture'), mud=1.0,
  fx=lambda c, x, y, s, t: phone(c, x + 152 * s, y - 352 * s - 40, 1.6)), focus=(900, 500),
  after=pop(T('नेटवर्क ही नहीं') + .1, 'नेटवर्क नहीं!', 1350, 300, 90, '#D94F4A', 2.0))
S(T('घड़ी में नौ बज') - .2, ROAD, after=lambda c, t: (c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 90)), ghadi(c, 960, 520, 3.0, 9.0)))
S(T('परी रोने लगी') - .2, ROAD, X(PARI, 900, 1250, 1.25, face=.2, eyes='closed', mouth='open', brow_tilt=1, arms=('hold', 'hold'), cry=T('परी रोने लगी') + .2,
  talk=[(T('पापा, मेरा गाना', 2), E('छूट जाएगा', 2))]), focus=(900, 600),
  bubbles=[B('मेरा गाना छूट जाएगा!', 960, 180, T('परी रोने लगी') + 1.0, T('सेठ जी के पास इतना') - .2)])
S(T('सेठ जी के पास इतना') - .2, ROAD, X(DHANPAT, PX - 380, G + 120, SD_, face=.2, eyes='half', mouth='flat', brow_tilt=1, arms=('hold', 'hold'), mud=1.0),
  before=stuck(), after=many(mud_seat(PX - 380, G + 120), thought(lambda c, t: coin_pile(c, 1450, 520, 1.3, mud=True), 1450, 480)))

# =================================================================== 5. the strength of Heera-Moti
c5 = CH('हीरा मोती की ताक़त') + 1.4
S(c5, ROAD, after=many(stuck(), cart_go(c5, 6, -700, 160, G + 40, .5, R_KC, garland=False), pop(c5 + .2, 'टन टन, टन टन', 520, 300, 80, '#C9A227', 2.2)))
S(T('हीरा और मोती धीरे धीरे') - .2, ROAD_DRY, after=cart_go(0, 0, 0, 700, G + 120, .95, R_KC, always=True), push=(1.0, 1.06), focus=(960, 650))
S(T('सेठ जी ने शर्म से') - .2, ROAD, X(DHANPAT, 960, 1350, 1.7, face=.9, eyes='closed', mouth='flat', brow_tilt=1, arms=('down', 'chin'), mud=1.0), focus=(960, 540))
S(T('किसन ने बैलगाड़ी रोकी') - .2, ROAD, dhan(1450, face=-.4, eyes='half', mouth='flat', mud=1.0), after=many(stuck(x=1250), cart(260, G + 40, .5, R_KC)))
S(T('चंदा बोली, बापू') - .2, ROAD, X(CHANDA, 900, 1250, 1.25, face=-.2, mouth='open', arms=('down', 'gesture'), talk=[sp('बापू, परी भी तो', 'मदद करनी चाहिए')], mud=.15), focus=(900, 600),
  bubbles=[B('बापू, परी भी तो गाने जा रही है.', 960, 180, T('बापू, परी भी तो'), E('गाने जा रही है') + .3),
           B('हमें उनकी मदद करनी चाहिए!', 960, 180, T('हमें उनकी मदद'), E('मदद करनी चाहिए') + .8)])
tr = T('किसन ने मोटी रस्सी')
def rope_scene(tight_from=None, pull=False):
    def f(c, t):
        tt_ = 1.0 if tight_from is None or t > tight_from else .0
        cart_riders(c, 260 + (8 * math.sin(t * 20) if pull else 0), G + 40, .5, t, [], moving=pull, pull=1 if pull else 0)
    return f
th2 = T('हइशा')
def pull_scene(c, t):
    k = ease(K(t, T('और कार, फच्च'), 1.6)); sink = lerp(1.0, 0.0, k); xx = PX - 300 + 0 * k
    sunk_car(c, PX - 450, 930, t, 1.0, sink, spin=k < 1, mud_spray=0)
    in_car(c, PX - 450, 930 + 70 * sink, 1.0, t, PARI, 'back', face=.4, eyes='wide' if k < 1 else 'closed', mouth='o' if k < 1 else 'open')
    kichad_front(c, PX - 450, 930, 1.0, 460 if k < 1 else 1)
    rassi(c, PX - 140, 900 + 70 * sink, 1080 + 40 * k - 160, G + 40 - 120, 1.0)
    cart_riders(c, 1080 + 40 * k, G + 40, .55, t, [], moving=True, pull=1)
S(tr - .2, ROAD, kisan(1700, face=-.4, mouth='smile', arms=('present', 'gesture')), before=pull_scene, push=(1.0, 1.06))
S(T('फिर बोला, हीरा, मोती') - .2, ROAD, kisan(1700, face=-.4, mouth='open', arms=('gesture', 'hat'), talk=[sp('हीरा, मोती, ज़ोर लगाओ', 'हइशा')]),
  before=pull_scene, after=pop(th2 + .05, 'हइशा!', 960, 300, 120, '#E8602A', 1.4),
  bubbles=[B('हीरा, मोती, ज़ोर लगाओ!', 1500, 220, T('हीरा, मोती, ज़ोर लगाओ'), E('हीरा, मोती, ज़ोर लगाओ') + .3)])
S(T('बैलों ने पूरी ताक़त') - .2, ROAD, kisan(1700, face=-.4, eyes='closed', mouth='open', arms=('hat', 'hat'), hop=True), dhan(300, face=.4, eyes='wide', mouth='o', mud=1.0),
  before=pull_scene, after=pop(T('फच्च की आवाज़') + .05, 'फच्च!', 700, 300, 130, '#6A4A2E', 1.4))
S(T('पर आगे की पूरी सड़क') - .2, ROAD2, push=(1.0, 1.06))
S(T('किसन ने कहा, सेठ जी, आगे') - .2, ROAD2, X(KISAN, 800, 1330, 1.6, face=.3, mouth='smile', arms=('down', 'present'), talk=[sp('सेठ जी, आगे कार', 'बैठ जाइए')]),
  focus=(800, 540), bubbles=[B('आगे कार नहीं चलेगी.', 1300, 200, T('सेठ जी, आगे कार'), E('कार नहीं चलेगी') + .3, (-.6, 1)),
                            B('आइए, बैलगाड़ी में बैठ जाइए!', 1300, 200, T('आइए, बैलगाड़ी में'), E('बैठ जाइए') + .8, (-.6, 1))])
S(T('और फिर, धनपुर के सबसे') - .2, ROAD_DRY, after=cart(560, G + 90, .85, r_all(dict(face=.4, eyes='wide', mouth='o', brow=1), girls_sing=False)),
  push=(1.0, 1.2), focus=(700, 650))
tsg = T('रास्ते भर चंदा और परी')
S(tsg - .2, ROAD_DRY, after=many(cart_go(0, 0, 0, 520, G + 90, .85, r_all(), always=True), notes(500, 330, '#E8783A'), notes(640, 330, '#C84AA8')), push=(1.0, 1.06))
S(T('हीरा मोती की घंटियाँ') - .2, ROAD_DRY, after=many(bulls(800, G + 200, 1.6, walk=True, nod=1), pop(T('टन टन, टन टन', 4) + .1, 'टन टन, टन टन!', 600, 300, 90, '#C9A227', 2.0)),
  focus=(960, 500))
S(T('और सेठ जी, पहली बार') - .2, ROAD_DRY, after=cart(300, G + 330, 1.6, r_all(dict(face=.2, eyes='closed', mouth='smile', sparkle=1)), moving=True),
  focus=(800, 420))

# =================================================================== 6. two voices on the stage
c6 = CH('मंच पर दो आवाज़ें') + 1.4
S(c6, HALL, after=many(cart_go(c6, 3.5, -900, 560, G + 40, .55, r_all(girls_sing=False)), lambda c, t: ghadi(c, 1500, 420, 1.0, 10.0)))
S(T('मास्टर जी बोले, बस एक') - .2, HALL, X(MASTERJI, 1350, G, .85, face=-.4, eyes='wide', mouth='open', arms=('hat', 'gesture'), talk=[sp('बस एक मिनट और', 'नाम कट जाता')]),
  chanda(800, face=.4), pari(940, face=.4),
  bubbles=[B('बस एक मिनट और...', 1350, 250, T('बस एक मिनट और'), E('बस एक मिनट और') + .3), B('...और नाम कट जाता!', 1350, 250, T('और नाम कट जाता'), E('नाम कट जाता') + .8)])
S(T('पहले परी का नाम') - .2, STAGE, pari(800, face=.3), chanda(1120, face=-.3), after=AUD())
S(T('पर दोनों ने कहा') - .2, STAGE, X(CHANDA, 760, 1250, 1.25, face=.3, mouth='open', arms=('down', 'gesture'), talk=[sp('हम साथ गाएँगी', 'साथ गाना सीखा है')]),
  X(PARI, 1160, 1250, 1.25, face=-.3, mouth='open', arms=('gesture', 'down'), talk=[sp('हम साथ गाएँगी')]), focus=(960, 600),
  bubbles=[B('हम साथ गाएँगी!', 960, 180, T('हम साथ गाएँगी'), E('हम साथ गाएँगी') + .3), B('रास्ते में साथ गाना सीखा है!', 960, 180, T('रास्ते में हमने'), E('साथ गाना सीखा है') + .8)])
S(T('और दोनों ने मिलकर') - .2, STAGE, chanda(820, face=.2, mouth='open'), pari(1100, face=-.2, mouth='open'),
  after=many(notes(820, 420, '#E8783A'), notes(1100, 420, '#C84AA8'), AUD(1)), push=(1.0, 1.1), focus=(960, 650))
S(T('जजों ने कहा') - .2, STAGE, chanda(820, face=.2, eyes='closed', mouth='open', hop=True), pari(1100, face=-.2, eyes='closed', mouth='open', hop=True),
  after=many(lambda c, t: trophy(c, 960, G - 10, 1.1, t), sparkles(960, 700, 220), AUD(1)),
  bubbles=[B('पहला इनाम, इस प्यारी जोड़ी को!', 960, 250, T('पहला इनाम'), E('प्यारी जोड़ी को') + .9)])
S(T('सबसे पीछे खड़े सेठ') - .2, HALL, X(DHANPAT, 960, 1350, 1.7, face=0, eyes='closed', mouth='open', arms=('hold', 'hold'), hop=True, mud=.8), focus=(960, 540),
  after=pop(T('सबसे ज़ोर से ताली') + .1, 'ताली ताली ताली!', 1450, 300, 70, '#E8602A', 2.2))
S(T('फिर वो किसन के पास') - .2, HALL, dhan(1150, face=-.4, eyes='half', mouth='flat', brow_tilt=1, arms=('hold', 'hold'), mud=.8,
  talk=[sp('किसन भाई, मुझे माफ़', 'बहुत बड़ा है')]), kisan(800, face=.4, mouth='smile'),
  bubbles=[B('किसन भाई, मुझे माफ़ कर दो.', 1150, 250, T('किसन भाई, मुझे माफ़'), E('माफ़ कर दो') + .3),
           B('मैंने तुम्हें छोटा समझा.', 1150, 250, T('मैंने तुम्हें तुम्हारी'), E('छोटा समझा') + .3),
           B('तुम्हारा दिल मेरी कार से बड़ा है!', 1150, 250, T('पर आज पता चला'), E('बहुत बड़ा है') + .8)])
S(T('किसन मुस्कुराया') - .2, HALL, X(KISAN, 800, 1330, 1.6, face=.3, mouth='smile', arms=('down', 'present'), talk=[sp('सेठ जी, गाँव में सब', 'असली दौलत है')]), focus=(800, 540),
  bubbles=[B('गाँव में सब एक दूसरे के काम आते हैं.', 1250, 200, T('सेठ जी, गाँव में सब'), E('काम आते हैं') + .3, (-.6, 1)),
           B('यही तो असली दौलत है!', 1250, 200, T('यही तो असली'), E('असली दौलत है') + .8, (-.6, 1))])
S(T('अगले दिन सेठ जी हीरा') - .2, HOME, dhan(600, face=.5, mouth='smile', arms=('present', 'down')), kisan(380, face=.4, mouth='smile'),
  after=many(bulls(1150, garland=True, nod=1), sparkles(1300, 720, 200)))
tb2 = T('अब बारिश के दिनों में')
S(tb2 - .2, LANE, after=many(lambda c, t: rain(c, t, 110), car_go(tb2, 6, -500, 2400, G + 10, .9, front=DHANPAT, back=GOLU, fkw=dict(face=.5, mouth='smile'),
  bkw=dict(face=.5, mouth='open'))), push=(1.0, 1.04))
S(T('और हर रविवार, सेठ जी') - .2, ROAD_DRY, after=cart_go(0, 0, 0, 560, G + 90, .85,
  [(KISAN, -170, 1.05, dict(face=.3, mouth='smile')), (DHANPAT, 40, 1.0, dict(face=.4, eyes='closed', mouth='open'))], always=True, garland=True))
S(T('और चंदा और परी?') - .2, HOME, chanda(820, face=.4, eyes='closed', mouth='open', arms=('down', 'gesture')), pari(1060, face=-.4, eyes='closed', mouth='open', arms=('gesture', 'down')),
  after=hearts(940, 420), push=(1.0, 1.12), focus=(940, 650))

# =================================================================== 7. lessons
c7 = CH('कहानी की सीख') + 1.4
S(c7, VIL, kisan(560, face=.4), chanda(720, face=.4, mouth='smile'), pari(1180, face=-.4, mouth='smile'), dhan(1380, face=-.4, mouth='smile'))
S(T('इस कहानी की पहली सीख') - .2, HAVELI, chanda(800, face=.4, mouth='smile'), after=muddy_feet(800, SC), push=(1.2, 1.35), focus=(800, 800))
S(T('दूसरी सीख') - .2, ROAD, after=stuck(spin=True), push=(1.0, 1.06))
S(T('और तीसरी सीख') - .2, ROAD, kisan(1700, face=-.4, mouth='smile', arms=('gesture', 'down')), before=pull_scene)
S(T('ये एक नई कहानी है') - .2, ROAD_DRY, after=cart_go(0, 0, 0, 520, G + 90, .85, r_all(dict(face=.4, mouth='smile')), always=True, garland=True))
S(T('अब तुम बताओ') - .2, VIL, X(CHANDA, 960, 1250, 1.25, face=.1, arms=('down', 'gesture'), talk=[sp('अब तुम बताओ', 'ज़रूर बताना')]), push=(1.0, 1.05))
S(T('ऐसी ही और कहानियों') - .2, VIL, after=many(cart(560, G + 60, .7, r_all(dict(face=.4, mouth='smile'), girls_sing=False), garland=True),
  car_with(1600, G, .6, None, None)), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    note(c, t, .5, T('पर अब इस घमंडी') - .3, 'एक नई कहानी')
    t0, t1 = T('आज की कहानी है') + .6, CH('धनपुर का घमंडी सेठ') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#F4E6C8', 170 * a, blur=80))
        dtext(c, 'आज की कहानी', 960, 360, 50, SERIF, '#9A6A10', 'center', 255 * a, wght=700)
        dtext(c, 'गरीब की बैलगाड़ी,', 960, 540, 150, SERIF, '#2A1D12', 'center', 255 * a, wght=700)
        dtext(c, 'अमीर की कार', 960, 720, 150, SERIF, '#B3262A', 'center', 255 * a, wght=700)
    statement(c, t, T('सेठ जी ठहाका मारकर') + .3, CH('चंदा और परी') - .3, 'धीमे चलते हैं, धोखा नहीं देते', y=200, size=66)
    statement(c, t, T('रविवार की सुबह गाँव') + .2, T('किसन ने सोचा') - .3, 'कीचड़ ही कीचड़!', y=200, size=96)
    statement(c, t, T('सेठ जी के पास इतना') + .2, CH('हीरा मोती की ताक़त') - .3, 'कीचड़ में पैसा किसी काम का नहीं', y=200, size=66)
    statement(c, t, T('पर आगे की पूरी सड़क') + .2, T('किसन ने कहा, सेठ जी, आगे') - .3, 'आगे भी कीचड़!', y=200, size=96)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'किसी को उसकी चीज़ों से छोटा मत समझो', y=200, size=58)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'घमंड कीचड़ में फँसाता है', y=200, size=72)
    statement(c, t, T('और तीसरी सीख') + .2, T('ये एक नई कहानी है') - .3, 'असली अमीर वो, जो काम आए', y=200, size=70)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'क्या तुम मदद करते?', sub='मम्मी पापा को बताइए', y=200, size=80)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('और उन्होंने गाड़ी गड्ढे'), T('घड़ी में नौ बज'))],
                  hits=[T('छपाक', 1), T('धड़ाम से कीचड़'), T('और कार, फच्च'), T('जजों ने कहा')],
                  drops=[(T('पर अब इस घमंडी') - .2, T('पर अब इस घमंडी') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
