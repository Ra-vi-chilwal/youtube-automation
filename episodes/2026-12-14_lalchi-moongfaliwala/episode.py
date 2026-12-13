"""लालची मूँगफलीवाला — original kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
import sys, os, math, random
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
    'गरम गरम मूँगफली': 'कुरकुरी, पर...', 'हरिया काका की मेहनत': 'बस पचास रुपये?', 'दादाजी का दाँत': 'कड़क!',
    'सरपंच जी का ऐलान': 'दस गुना दाम!', 'पानी वाली जाँच': 'तैरे या डूबे?', 'सच्चा तोल': 'माफ़ी और मेहनत',
    'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
G = 1010

# ---------------------------------------------------------------- scene builder (from the 2026-12-13 template)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, carry=None, hop=False, cry=None, lift=None, fx=None, hay=False, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.shiver, self.carry, self.hop, self.cry, self.lift, self.fx, self.hay, self.kw = \
            spec, x, y, s, talk, move, shiver, carry, hop, cry, lift, fx, hay, kw
    def draw(self, c, t):
        x = self.x; y = self.y; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.lift: y = self.lift(t)
        if self.shiver: x += 3.5 * math.sin(t * 47)
        if self.hop: y -= 40 * self.s * abs(math.sin(t * 6))
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking or self.kw.get('_kick', False), phase=self.x * .01,
              **{k: v for k, v in self.kw.items() if k != '_kick'})
        if self.hay: hay_on(c, x, y, self.s, t)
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
def heart(c, x, y, s=1.0):
    p = skia.Path(); p.moveTo(x, y + 26 * s); p.cubicTo(x - 50 * s, y - 6 * s, x - 26 * s, y - 40 * s, x, y - 16 * s)
    p.cubicTo(x + 26 * s, y - 40 * s, x + 50 * s, y - 6 * s, x, y + 26 * s); p.close(); shape(c, p, '#E8506A', 3)
def hearts(x, y, r=160):
    return lambda c, t: [heart(c, x + r * math.cos(t * 1.2 + k * 2.1), y + 40 * math.sin(t * 1.5 + k * 2.1), 1.0) for k in range(3)]
def big_q(c, t):
    c.drawCircle(960, 560, 260, fp('#FFE08A', 70, blur=40))
    dtext(c, '?', 960, 700 + 10 * math.sin(t * 5), 420, SERIF, '#3A7EC8', 'center', 255, wght=700)
def bulb(x, y):
    def f(c, t):
        c.drawCircle(x, y, 70, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=30))
        circ(c, x, y, 40, '#FFF2A0', 4); rect(c, x - 18, y + 36, x + 18, y + 62, '#9A9AA8', 3, r=4)
    return f
def falling(t0, x, y0, y1, n=8, dur=1.6, peb=True, spread=60):
    """things falling from y0 to y1 between t0 and t0+dur (pebbles or peanuts)"""
    def f(c, t):
        r = random.Random(5)
        for i in range(n):
            u = (t - t0 - i * dur / n * .6) / .5
            if not 0 <= u <= 1: continue
            px, py = x + r.uniform(-spread, spread), lerp(y0, y1, u * u)
            if peb: kankad(c, px, py, 1.2, i)
            else: moongfali(c, px, py, 1.2, rot=i * 40)
    return f
def dark(a=150): return lambda c, t: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', a))
def dusk(c, t): c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#F28A2A', 34))

# ---------------------------------------------------------------- sets
def CHAU(c, t): chaupal_peepal(c, t)
def EVE(c, t): chaupal_peepal(c, t); c.drawRect(skia.Rect(0, 0, 1920, 760), fp('#E8703A', 60))
def VIL(c, t): village(c, t)
def NIGHT(c, t): hut_yard(c, t, night=True, hay=False, peg=False)
def YARD(c, t): hut_yard(c, t, hay=True, peg=False)
def JHOP(c, t): jhopdi(c, t)

# ---------------------------------------------------------------- cast
SM, SH, SK, SA = .95, .9, .6, .9
def mangalu(x=960, **kw): return X(MANGALU, x, G, SM, **kw)
def hariya(x=600, **kw): return X(HARIYA, x, G, SH, **kw)
def chintu(x=1300, **kw): return X(CHINTU, x, G, SK, **kw)
def mini(x=1450, **kw): return X(MINI, x, G, SK, **kw)
def dadaji(x=700, **kw): return X(DADAJI, x, G, SA, **kw)
def sarpanch(x=760, **kw): return X(SARPANCH, x, G, SA, **kw)
CROWD = [(FARMER, .85), (WOMAN, .85), (OLD_MAN, .85), (GUDDI, .6), (TINKU, .6), (GOLU, .6), (PINKI, .6)]
def crowd(xs, hop=False, face=0.0, mouth='open', eyes='dot', **kw):
    return [X(CROWD[i % 7][0], x, G, CROWD[i % 7][1], hop=hop, face=face, mouth=mouth, eyes=eyes, **kw) for i, x in enumerate(xs)]
def cart(x=960, board=None, sign='गरम मूँगफली'): return lambda c, t: moongfali_thela(c, x, G, 1.0, t, sign=sign, board=board)
def hand_pudiya(peb=False, s=.6):
    return lambda c, x, y, sc, t: pudiya(c, x - 208 * sc, y - 338 * sc + 70 * s, s, pebbles=peb)
def hand_bori(**kw):
    return lambda c, x, y, sc, t: bori(c, x - 150 * sc, y - 250 * sc, .55, **kw)
def head_bori(c, x, y, s, t): bori(c, x, y - 540 * s, .7, label='मूँगफली')
def coins(x, y, n=12): return lambda c, t: coin_pile(c, x, y, 1.0, n=n)
def scale_(x=1250, reading='', tilt=0.0, t0=None, t1=None, r1=None):
    def f(c, t):
        tl = tilt if t0 is None else lerp(tilt, r1, ease(K(t, t0, (t1 or t0 + .8) - t0)))
        kaanta(c, x, G, 1.0, t, reading if (t0 is None or t > (t1 or t0 + .8)) else '', tl)
    return f
def sack_on(x=1250, **kw): return lambda c, t: bori(c, x, G - 70, 1.0, **kw)
def stack(*fs): return many(*fs)

# =================================================================== cold open: pebbles everywhere, Mangalu in the haystack
S(0, CHAU, *crowd([300, 470, 1620, 1780], face=.2, eyes='wide', mouth='o'), mangalu(1000, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'), shiver=True),
  after=many(lambda c, t: tub(c, 680, G, .8, t, floats=4, sinks=12), lambda c, t: pebbles_spill(c, 1000, G + 20, 1.0, 16, 300),
             sack_on(1300, open_top=True, pebbles=True, label=None)), push=(1.0, 1.08))
ts0 = T('मंगलू पीछे हटा')
S(ts0 - .2, CHAU, mangalu(1000, move=(ts0, ts0 + 3.4, 1000, 1500), eyes='wide', mouth='o', arms=('hat', 'gesture'), _kick=True),
  after=many(lambda c, t: pebbles_spill(c, 1200, G + 20, 1.0, 18, 340), lambda c, t: haystack(c, 1650, G + 40, 1.0),
             pop(T('सर्र्र्र'), 'सर्ररर!', 1300, 300, 120, '#3A7EC8', 1.6)), push=(1.0, 1.1), focus=(1300, 650))
S(T('बस दो टाँगें') - .2, CHAU, *crowd([300, 520, 760, 1640, 1820], hop=True, eyes='closed', mouth='open'),
  after=many(lambda c, t: bhusa_heap(c, 1150, G + 40, 1.1, puff=max(0, 1 - K(t, T('बस दो टाँगें'), 1.2))), lambda c, t: legs_out(c, 1150, G + 40, 1.1, t, '#F2EEE6')))
S(T('पर मूँगफली की बोरी में') - .2, CHAU, after=many(big_q, sack_on(1400, open_top=True, pebbles=True, label=None)), push=(1.0, 1.04))
S(T('और एक छोटी सी बच्ची') - .2, CHAU, mini(960, face=.1, mouth='smile', arms=('chin', 'down')), after=bulb(960, 560), push=(1.25, 1.4), focus=(960, 720))
S(T('आज की कहानी है') - .2, CHAU, hariya(420, face=.4), mini(620, face=.4), chintu(760, face=.4), mangalu(1300, face=-.3, mouth='smirk', arms=('hip', 'hip')),
  after=cart(1300), push=(1.0, 1.04))

# =================================================================== 1. hot peanuts (and the greedy secret)
c1 = CH('गरम गरम मूँगफली') + 1.4
S(c1, EVE, *crowd([500, 1400], face=.1, mouth='smile'), push=(1.0, 1.06))
S(T('शाम होते ही ठंडी हवा') - .2, EVE, chintu(800, shiver=True, eyes='half', mouth='flat'), mini(1000, shiver=True, eyes='half', mouth='flat'),
  after=lambda c, t: wind(c, t, .7))
S(T('कुरकुरी मूँगफली') - .4, EVE, mangalu(960, face=0, mouth='open', arms=('gesture', 'hat'), talk=[sp('कुरकुरी मूँगफली')]),
  after=cart(960), push=(1.05, 1.25), focus=(960, 560),
  bubbles=[B('गरम गरम मूँगफली!', 960, 140, T('कुरकुरी मूँगफली') - .3, E('मूँगफलीवाले की') + .4, (0, 1))])
S(T('मंगलू का ठेला गाँव में') - .2, EVE, mangalu(1100, face=-.2, mouth='smile', arms=('down', 'gesture')), *crowd([450, 640]), after=cart(1100))
S(T('ठेले पर रेत की कढ़ाई') - .2, EVE, mangalu(960, face=0, mouth='smile', arms=('down', 'down')), after=cart(960), push=(1.5, 1.8), focus=(1110, 760))
tb = T('बच्चे, बूढ़े, सब दौड़')
S(tb - .2, EVE, chintu(200, move=(tb, tb + 2.5, 200, 640), face=.4, mouth='open'), mini(80, move=(tb, tb + 2.5, 80, 800), face=.4, mouth='open'),
  dadaji(-100, move=(tb, tb + 3, -100, 440), face=.4), mangalu(1300, face=-.3, mouth='smile', arms=('present', 'down'), carry=hand_pudiya()),
  after=cart(1300), bubbles=[B('एक पुड़िया देना!', 620, 300, T('एक पुड़िया देना'), E('मंगलू भैया') + .5, (0, 1))])
S(T('पर मंगलू का दिल') - .2, EVE, X(MANGALU, 960, 1400, 1.6, face=0, mouth='smirk', eyes='half', brow=-1), push=(1.0, 1.06), focus=(960, 540))
S(T('उसे बस एक ही बात') - .2, EVE, mangalu(700, face=.3, mouth='smirk', arms=('chin', 'down')),
  after=thought(lambda c, t: (coin_pile(c, 1450, 360, .9, n=12), sparkles(1450, 280, 120)(c, t)), 1450, 300))

ti = T('एक रात, जब पूरा गाँव')
S(ti - .2, NIGHT, mangalu(900, face=.3, eyes='half', mouth='smirk'), after=many(lambda c, t: bori(c, 1250, G, 1.0, open_top=True), lambda c, t: pebble_basket(c, 560, G, 1.0)))
tm = T('मंगलू ने मुट्ठी भर कंकड़')
S(tm - .2, NIGHT, mangalu(900, face=.4, mouth='smile', arms=('down', 'gesture')), after=many(lambda c, t: bori(c, 1250, G, 1.0, open_top=True, pebbles=True),
  lambda c, t: pebble_basket(c, 560, G, 1.0), falling(tm + .3, 1250, 600, 800, 10, 2.4)), push=(1.0, 1.12), focus=(1100, 700))
th = T('हीहीही')
S(th - .2, NIGHT, X(MANGALU, 900, 1350, 1.5, face=.2, eyes='closed', mouth='open', talk=[sp('हीहीही', 'कमाई भी डबल')], arms=('hip', 'hip')), focus=(900, 540),
  bubbles=[B('किसी को पता भी नहीं चलेगा!', 1440, 200, T('किसी को पता'), E('नहीं चलेगा') + .3, (-.6, 1)),
           B('वज़न डबल, कमाई डबल!', 1440, 200, T('तराज़ू पर वज़न'), E('कमाई भी डबल') + .7, (-.6, 1))])
ta = T('अगले दिन से हर पुड़िया')
S(ta - .2, CHAU, mangalu(1250, face=-.3, mouth='smirk', arms=('present', 'down'), carry=hand_pudiya(True, .9)), chintu(760, face=.4), after=cart(1250),
  push=(1.0, 1.35), focus=(1050, 640))
S(T('और मंगलू की गुल्लक') - .2, NIGHT, after=many(lambda c, t: gullak(c, 960, 860, 1.6), lambda c, t: coin_pile(c, 960, G, 1.0, n=int(lerp(4, 18, K(t, T('और मंगलू की गुल्लक'), 3)))),
  sparkles(960, 720, 220)), push=(1.0, 1.08), focus=(960, 760))

# =================================================================== 2. Hariya's hard work
c2 = CH('हरिया काका की मेहनत') + 1.4
S(c2, YARD, hariya(800, face=.3, mouth='smile', arms=('present', 'down'), carry=lambda c, x, y, s, t: moongfali(c, x - 208 * s, y - 338 * s, 2.2, roasted=False)),
  after=lambda c, t: peanut_heap(c, 1250, G, 1.6, 30), push=(1.0, 1.06))
S(T('उनके छोटे से खेत में') - .2, YARD, after=many(lambda c, t: peanut_heap(c, 960, G, 3.0, 40), sparkles(960, 700, 260)), push=(1.0, 1.1), focus=(960, 800))
te = T('एक सुबह, हरिया काका')
S(te - .2, CHAU, hariya(100, move=(te, te + 4, 100, 620), face=.4, arms=('hat', 'hat'), carry=head_bori), mangalu(1250, face=-.3), after=cart(1250))
S(T('इस बार फ़सल') - .5, CHAU, hariya(700, face=.4, mouth='smile', talk=[sp('इस बार फ़सल', 'ये बोरी ले लो')]), mangalu(1250, face=-.3),
  after=many(cart(1250), lambda c, t: bori(c, 900, G, .9)),
  bubbles=[B('इस बार फ़सल बहुत अच्छी है.', 700, 220, T('इस बार फ़सल'), E('ये बोरी ले लो') + .4, (0, 1))])
S(T('मंगलू ने बोरी देखी') - .2, CHAU, hariya(700, face=.4, eyes='wide'), mangalu(1250, face=-.3, mouth='flat', brow=-1, arms=('hip', 'chin'),
  talk=[sp('ऊँह', 'पचास रुपये दूँगा')]), after=many(cart(1250), lambda c, t: bori(c, 900, G, .9)), push=(1.0, 1.15), focus=(1100, 600),
  bubbles=[B('बस पचास रुपये!', 1250, 160, T('बस पचास रुपये'), E('रुपये दूँगा') + .7, (0, 1))])
S(T('हरिया काका उदास') - .2, CHAU, X(HARIYA, 900, 1380, 1.5, face=.2, eyes='half', mouth='flat', brow=1, cry=T('हरिया काका उदास') + .5,
  talk=[sp('पचास रुपये? पूरे', 'मेहनत है, भैया')]), focus=(900, 540),
  bubbles=[B('पूरे तीन महीने की मेहनत है!', 1420, 180, T('पूरे तीन महीने'), E('मेहनत है, भैया') + .6, (-.6, 1))])
tg = T('हरिया काका ने चुपचाप')
S(T('पर गाँव में मूँगफली ख़रीदने') - .2, CHAU, hariya(750, move=(tg, tg + 3.5, 750, 200), face=-.3, eyes='half', mouth='flat'),
  mangalu(1250, face=-.3, mouth='smirk', arms=('hip', 'hip')), after=many(cart(1250), lambda c, t: bori(c, 950, G, .9)))
tc = T('ये सब, पेड़ के पीछे')
S(tc - .2, CHAU, chintu(470, face=.4, eyes='wide', mouth='o'), mini(580, face=.4, eyes='wide', mouth='flat', brow=1), push=(1.3, 1.5), focus=(520, 720))
S(T('मिनी बोली') - .2, CHAU, chintu(450, face=.4), X(MINI, 700, 1300, 1.3, face=.3, mouth='flat', brow=1, talk=[sp('चिंटू, मंगलू', 'अच्छा नहीं कर रहे')]),
  focus=(700, 540), bubbles=[B('मंगलू भैया अच्छा नहीं कर रहे.', 1300, 200, T('चिंटू, मंगलू'), E('अच्छा नहीं कर रहे') + .7, (-.6, 1))])

# =================================================================== 3. Dadaji's tooth
c3 = CH('दादाजी का दाँत') + 1.4
S(c3, EVE, dadaji(600, face=.4, arms=('down', 'down')), chintu(380, face=.4), mini(240, face=.4), mangalu(1250, face=-.3, mouth='smile', arms=('present', 'down'),
  carry=hand_pudiya(True)), after=cart(1250))
tk = T('और कड़क')
S(T('दादाजी ने बड़े मज़े से') - .2, EVE, X(DADAJI, 960, 1400, 1.6, face=0, mouth='smile', arms=('present', 'down'), carry=lambda c, x, y, s, t: pudiya(c, x - 208 * s, y - 338 * s + 60, .9, pebbles=True)),
  focus=(960, 540), after=pop(tk, 'कड़क!', 1450, 300, 150, '#D94F4A', 1.4))
S(T('अरे बाप रे') - .2, EVE, X(DADAJI, 960, 1400, 1.6, face=0, eyes='wide', mouth='o', brow=1, arms=('hat', 'down'), talk=[sp('अरे बाप रे', 'ये तो पत्थर है')], shiver=True),
  focus=(960, 540), bubbles=[B('ये तो पत्थर है!', 1450, 200, T('ये कैसी मूँगफली'), E('ये तो पत्थर है') + .5, (-.6, 1))])
tn = T('दादाजी का नकली दाँत')
def teeth_fly(c, t):
    k = K(t, tn + .3, 1.6); x = lerp(980, 1550, k); y = 560 - 380 * math.sin(math.pi * k) + 300 * k
    nakli_daant(c, x, y, 2.2, rot=k * 6.0)
S(tn - .2, EVE, dadaji(900, face=.3, eyes='wide', mouth='o', arms=('hat', 'hat')), chintu(560, face=.4, eyes='wide', mouth='open'), after=teeth_fly, push=(1.0, 1.08))
S(T('चिंटू हँसते हँसते') - .2, EVE, X(CHINTU, 760, G, .75, hop=True, eyes='closed', mouth='open', arms=('hat', 'hat')), dadaji(1150, face=-.3, mouth='smile'),
  after=lambda c, t: nakli_daant(c, 1350, 640, 1.2), push=(1.0, 1.1))
S(T('पर मिनी ने पुड़िया खोली') - .2, EVE, X(MINI, 760, 1500, 1.5, face=.3, eyes='wide', mouth='o', arms=('present', 'down')),
  after=lambda c, t: pudiya(c, 1250, 760, 2.4, pebbles=True), focus=(960, 540), push=(1.0, 1.08))
S(T('उसमें मूँगफली के बीच') - .2, EVE, after=many(lambda c, t: pudiya(c, 960, 880, 4.0, pebbles=True), sparkles(960, 330, 260, '#FFFFFF')), push=(1.0, 1.12), focus=(960, 380))
tw = T('मिनी मंगलू के पास गई')
S(tw - .2, EVE, mini(300, move=(tw, tw + 2.5, 300, 760), face=.4, mouth='flat', brow=1, talk=[sp('आपकी पुड़िया में', 'कंकड़ हैं')]),
  mangalu(1250, face=-.3, mouth='smile'), after=cart(1250),
  bubbles=[B('आपकी पुड़िया में कंकड़ हैं!', 760, 330, T('आपकी पुड़िया में'), E('कंकड़ हैं') + .6, (0, 1))])
S(T('मंगलू ने आँखें घुमाईं') - .2, EVE, mini(760, face=.4, eyes='wide', mouth='o'), mangalu(1250, face=-.3, eyes='half', mouth='smirk', arms=('hip', 'gesture'),
  talk=[sp('कंकड़? हुँह', 'भागो यहाँ से')]), after=cart(1250), push=(1.0, 1.12), focus=(1050, 600),
  bubbles=[B('ज़रूर तुम्हारी जेब के होंगे!', 1250, 150, T('ज़रूर तुम्हारी जेब'), E('जेब के होंगे') + .3, (0, 1)),
           B('चलो भागो यहाँ से!', 1250, 150, T('चलो भागो'), E('भागो यहाँ से') + .6, (0, 1))])
S(T('मिनी चुप हो गई') - .2, EVE, X(MINI, 960, 1350, 1.4, face=.1, mouth='flat', arms=('chin', 'down')), focus=(960, 540))
S(T('पर उसका दिमाग़ चलने') - .2, EVE, X(MINI, 960, 1350, 1.4, face=.1, mouth='smile', arms=('chin', 'down')), focus=(960, 540), after=bulb(1350, 260))

# =================================================================== 4. the Sarpanch's announcement
c4 = CH('सरपंच जी का ऐलान') + 1.4
S(c4, CHAU, sarpanch(760, face=.3, arms=('gesture', 'down')), after=lambda c, t: dhol(c, 1050, G, 1.0, t), push=(1.0, 1.06))
S(T('सुनो सुनो') - .2, CHAU, sarpanch(760, face=.2, arms=('gesture', 'hat'), talk=[sp('सुनो सुनो', 'दस गुना दाम')]), *crowd([1250, 1450, 1650, 1800], face=-.3, mouth='smile'),
  after=lambda c, t: dhol(c, 1050, G, 1.0, t),
  bubbles=[B('रविवार को सर्दी मेला!', 760, 180, T('इस रविवार स्कूल'), E('सर्दी मेला है') + .5, (0, 1)),
           B('पचास किलो मूँगफली!', 760, 180, T('बच्चों के लिए पचास'), E('ख़रीदी जाएगी') + .5, (0, 1))])
S(T('जिसकी बोरी सबसे भारी') - .2, CHAU, sarpanch(760, face=.2, arms=('gesture', 'down'), talk=[sp('जिसकी बोरी', 'दस गुना दाम')]),
  after=many(lambda c, t: bori(c, 1300, G, 1.3, bulge=.8), lambda c, t: coin_pile(c, 1560, G, 1.0, n=16)), push=(1.0, 1.08))
S(T('मंगलू की आँखें चमक') - .2, CHAU, X(MANGALU, 960, 1400, 1.6, face=0, eyes='wide', mouth='open', talk=[sp('दस गुना? मैं', 'मालामाल हो जाऊँगा')],
  arms=('hat', 'hat')), focus=(960, 540), after=many(sparkles(820, 380, 60, '#FFE08A'), sparkles(1100, 380, 60, '#FFE08A')),
  bubbles=[B('मैं तो मालामाल!', 1450, 180, T('मैं तो मालामाल'), E('हो जाऊँगा') + .6, (-.6, 1))])
tr = T('उस रात मंगलू ने')
S(tr - .2, NIGHT, mangalu(800, face=.4, mouth='smirk', arms=('down', 'gesture')),
  after=many(lambda c, t: bori(c, 1250, G, 1.2, bulge=K(t, tr, 5), open_top=True, pebbles=True), lambda c, t: pebble_basket(c, 450, G, 1.0),
             falling(tr + .6, 1250, 520, 790, 14, 4.0)))
S(T('और हरिया काका ने, अपनी') - .2, JHOP, hariya(760, face=.4, mouth='smile', arms=('present', 'down'),
  carry=lambda c, x, y, s, t: moongfali(c, x - 208 * s, y - 338 * s, 1.6)), after=many(lambda c, t: bori(c, 1150, G, 1.0, open_top=True), hearts(1150, 600, 140)))
S(T('उधर मिनी ने भी') - .2, YARD, chintu(1050, face=-.3, eyes='wide', mouth='smile'), mini(880, face=.4, mouth='smile', arms=('hat', 'down'),
  talk=[sp('उसने चिंटू के कान', 'कुछ कहा')]), push=(1.2, 1.4), focus=(960, 760), after=bulb(960, 420))

# =================================================================== 5. the water test
c5 = CH('पानी वाली जाँच') + 1.4
S(c5, CHAU, *crowd([200, 360, 520, 1680, 1820], face=.2), sarpanch(960, face=0), after=scale_(1250), push=(1.0, 1.04))
th1 = T('सबसे पहले तराज़ू पर')
S(th1 - .2, CHAU, hariya(800, face=.4, mouth='smile'), sarpanch(1740, face=-.3),
  after=many(scale_(1150, '20 किलो', 0, th1 + 1.2, th1 + 2.6, .4), lambda c, t: bori(c, 1150, G - 70, .95)), push=(1.0, 1.1), focus=(1150, 600))
tdh = T('धम्म')
S(T('फिर मंगलू ने अपनी बोरी') - .2, CHAU, mangalu(780, face=.4, mouth='smirk'), sarpanch(1740, face=-.3, eyes='wide', mouth='o'),
  after=many(scale_(1150, '50 किलो', 0, tdh, tdh + .9, .95), lambda c, t: bori(c, 1150, G - 70, 1.1, bulge=1.0), pop(tdh, 'धम्म!', 1150, 260, 130, '#D94F4A', 1.2)),
  push=(1.0, 1.1), focus=(1150, 600))
S(T('मंगलू ने मूँछों पर ताव') - .2, CHAU, X(MANGALU, 900, 1380, 1.5, face=.2, eyes='half', mouth='smirk', arms=('chin', 'hip'),
  talk=[sp('देखा? सबसे', 'बोरी, मंगलू की')]), focus=(900, 540),
  bubbles=[B('सबसे भारी बोरी, मंगलू की!', 1420, 190, T('देखा? सबसे'), E('बोरी, मंगलू की') + .6, (-.6, 1))])
tmi = T('तभी मिनी आगे आई')
S(tmi - .2, CHAU, mini(300, move=(tmi, tmi + 2.2, 300, 760), face=.4, talk=[sp('सरपंच जी, बच्चों', 'जाँच कर लें')]), sarpanch(1150, face=-.3), mangalu(1500, face=-.3),
  bubbles=[B('एक पानी वाली जाँच कर लें?', 760, 320, T('एक पानी वाली'), E('जाँच कर लें') + .6, (0, 1))])
S(T('सरपंच जी मुस्कुराए') - .2, CHAU, mini(760, face=.4), sarpanch(1150, face=-.3, mouth='smile', talk=[sp('कैसी जाँच', 'बिटिया')]), mangalu(1500, face=-.3, eyes='wide', mouth='flat'),
  bubbles=[B('कैसी जाँच, बिटिया?', 1150, 180, T('कैसी जाँच'), E('बिटिया') + .8, (0, 1))])
tt = T('मिनी ने पानी से भरा')
S(tt - .2, CHAU, chintu(500, face=.4, mouth='open'), mini(700, face=.4, mouth='smile'),
  after=lambda c, t: tub(c, lerp(2300, 1150, ease(K(t, tt + .5, 2.2))), G, 1.0, t), push=(1.0, 1.05))
S(T('मेरी दादी कहती हैं') - .2, CHAU, X(MINI, 640, G, .8, face=.4, arms=('gesture', 'down'), talk=[sp('मेरी दादी', 'डूब जाते हैं')]),
  after=many(lambda c, t: tub(c, 1150, G, 1.0, t)), push=(1.0, 1.08), focus=(900, 650))
tp1 = T('पहले हरिया काका की मूँगफली')
S(tp1 - .2, CHAU, hariya(700, face=.4, mouth='smile', arms=('present', 'present')),
  after=many(lambda c, t: tub(c, 1150, G, 1.0, t, floats=int(lerp(0, 22, K(t, tp1 + .6, 2.4)))), lambda c, t: pour_sack(c, 1150, G, 1.0, t, tp1 + .4, 2.0, False)))
S(T('सारी की सारी ऊपर') - .2, CHAU, after=many(lambda c, t: tub(c, 960, G + 200, 2.2, t, floats=26), sparkles(960, 560, 320)), push=(1.0, 1.06), focus=(960, 600))
S(T('फिर मंगलू की बारी') - .2, CHAU, X(MANGALU, 960, 1400, 1.6, face=0, eyes='wide', mouth='o', brow=1, shiver=True, arms=('hat', 'hat'),
  talk=[sp('अरे, रहने दो', 'रहने दो')]), focus=(960, 540),
  bubbles=[B('रहने दो, रहने दो!', 1450, 200, T('अरे, रहने दो'), T('अरे, रहने दो') + 2.2, (-.6, 1))])
tp2 = T('पर बोरी टब में उलट')
S(tp2 - .2, CHAU, sarpanch(700, face=.4, arms=('present', 'present')), mangalu(1600, face=-.4, eyes='wide', mouth='o', shiver=True),
  after=many(lambda c, t: tub(c, 1150, G, 1.0, t, floats=int(lerp(0, 5, K(t, tp2 + .6, 2))), sinks=int(lerp(0, 16, K(t, tp2 + .6, 2))),
                                splash_k=K(t, tp2 + .8, .7) if t < tp2 + 1.6 else 0), lambda c, t: pour_sack(c, 1150, G, 1.0, t, tp2 + .4, 2.0, True)))
tch = T('छपाक छपाक')
S(T('थोड़ी सी मूँगफली ऊपर') - .2, CHAU, after=many(lambda c, t: tub(c, 960, G + 200, 2.2, t, floats=5, sinks=18, splash_k=K(t, tch, .8) if tch <= t < tch + 1.6 else 0),
  pop(tch, 'छपाक!', 960, 220, 140, '#3A7EC8', 1.6)), push=(1.0, 1.08), focus=(960, 600))
S(T('पूरा गाँव चिल्लाया') - .2, CHAU, *crowd([260, 440, 620, 1300, 1480, 1660], eyes='wide', mouth='o', hop=True), mini(800, face=.2, mouth='smile'), chintu(960, mouth='open'),
  bubbles=[B('कंकड़!', 960, 200, T('पूरा गाँव चिल्लाया') + .6, T('पूरा गाँव चिल्लाया') + 2.2, (0, 1))])
tf = T('मंगलू भागने को पीछे')
S(tf - .2, CHAU, mangalu(900, move=(tf, tf + 2.6, 900, 1500), face=.4, eyes='wide', mouth='o', arms=('hat', 'gesture'), _kick=True),
  after=many(lambda c, t: pebbles_spill(c, 1150, G + 20, 1.0, 18, 300), lambda c, t: haystack(c, 1700, G + 40, 1.0) if t < tf + 2.6 else
             (bhusa_heap(c, 1700, G + 40, 1.0, puff=max(0, 1 - K(t, tf + 2.6, 1.0))), legs_out(c, 1700, G + 40, 1.0, t, '#F2EEE6'))), push=(1.0, 1.08), focus=(1300, 650))

# =================================================================== 6. honest weight
c6 = CH('सच्चा तोल') + 1.4
tpu = T('हरिया काका और चिंटू ने')
S(tpu - .2, CHAU, hariya(560, face=.4, arms=('present', 'present')), chintu(720, face=.4, arms=('present', 'present')),
  mangalu(1000, lift=lambda t: G + 400 * (1 - ease(K(t, tpu + .5, 1.8))), face=0, eyes='wide', mouth='o', hay=True),
  before=lambda c, t: haystack(c, 1250, G + 40, .9))
S(T('उसके बालों में भूसा') - .2, CHAU, X(MANGALU, 960, 1400, 1.6, face=0, eyes='half', mouth='flat', hay=True), focus=(960, 540), push=(1.0, 1.05))
S(T('मंगलू ने सबके सामने सिर') - .2, CHAU, hariya(500, face=.4), chintu(320, face=.4), mini(180, face=.4), sarpanch(1740, face=-.3),
  mangalu(1000, face=-.1, eyes='closed', mouth='flat', arms=('present', 'present'), hay=True, talk=[sp('मुझे माफ़ कर दो', 'सबको धोखा दिया')]),
  bubbles=[B('मुझे माफ़ कर दो.', 1000, 160, T('मुझे माफ़ कर दो'), E('सबको धोखा दिया') + .4, (0, 1))])
S(T('हरिया काका, मैंने आपकी') - .2, CHAU, hariya(650, face=.4, mouth='smile'), mangalu(1150, face=-.4, eyes='half', mouth='flat', arms=('present', 'present'), hay=True,
  talk=[sp('हरिया काका, मैंने आपकी', 'सही दाम नहीं दिया')]), push=(1.0, 1.12), focus=(900, 600))
tsk = T('सरपंच जी ने कहा')
S(tsk - .2, CHAU, sarpanch(760, face=.4, mouth='smile', arms=('present', 'down'), talk=[sp('सरपंच जी ने कहा', 'पूरा दाम मिलेगा')]),
  hariya(1250, face=-.3, mouth='open', eyes='wide'), after=many(lambda c, t: bori(c, 1000, G, .9), lambda c, t: coin_pile(c, 1450, G, 1.0, n=int(lerp(2, 16, K(t, tsk + 2, 2.5))))),
  bubbles=[B('हरिया काका को पूरा दाम!', 760, 180, T('और पूरा दाम'), E('पूरा दाम मिलेगा') + .8, (0, 1))])
S(T('हरिया काका ने मुस्कुरा कर') - .2, CHAU, X(HARIYA, 800, 1380, 1.5, face=.3, mouth='smile', arms=('down', 'gesture'),
  talk=[sp('मंगलू, अगर तुम सच्चे', 'ईमानदारी से बेचना')]), focus=(800, 540),
  bubbles=[B('मेरे साथ काम करो.', 1400, 200, T('तो मेरे साथ'), E('काम करो') + .6, (-.6, 1)),
           B('तुम ईमानदारी से बेचना.', 1400, 200, T('और तुम ईमानदारी'), E('ईमानदारी से बेचना') + .8, (-.6, 1))])
S(T('उस दिन से मंगलू के ठेले') - .2, CHAU, mangalu(1100, face=-.2, mouth='smile', arms=('present', 'down'), carry=hand_pudiya()), hariya(1500, face=-.3, mouth='smile'),
  after=cart(1100, board='पूरा तोल, सच्चा मोल'), push=(1.0, 1.06))
tme = T('और सर्दी मेले में')
S(tme - .2, VIL, *[X(sp_, x, G, .6, hop=True, eyes='closed', mouth='open', arms=('present', 'down'),
                     carry=lambda c, x_, y_, s_, t_: pudiya(c, x_ - 208 * s_, y_ - 338 * s_ + 40, .45))
                   for sp_, x in ((CHINTU, 300), (MINI, 480), (GUDDI, 660), (TINKU, 1260), (GOLU, 1440), (PINKI, 1620))],
  mangalu(960, face=0, mouth='open'), after=sparkles(960, 420, 600))
S(T('दादाजी ने भी, अपने') - .2, VIL, X(DADAJI, 960, 1400, 1.6, face=0, eyes='closed', mouth='open', arms=('present', 'down'),
  carry=lambda c, x, y, s, t: pudiya(c, x - 208 * s, y - 338 * s + 60, .9)), focus=(960, 540), after=sparkles(960, 330, 300))

# =================================================================== 7. lessons
c7 = CH('कहानी की सीख') + 1.4
S(c7, CHAU, mini(700, face=.4), chintu(860, face=.4), hariya(1050, face=-.2, mouth='smile'), mangalu(1350, face=-.3, mouth='smile'))
S(T('इस कहानी की पहली सीख') - .2, CHAU, after=lambda c, t: tub(c, 960, G + 200, 2.2, t, floats=5, sinks=18), push=(1.0, 1.06), focus=(960, 600))
S(T('दूसरी सीख') - .2, YARD, hariya(800, face=.3, mouth='smile', arms=('present', 'down'), carry=lambda c, x, y, s, t: moongfali(c, x - 208 * s, y - 338 * s, 2.0)),
  after=many(lambda c, t: bori(c, 1200, G, 1.0), lambda c, t: coin_pile(c, 1450, G, 1.0, n=14)))
S(T('और तीसरी सीख') - .2, CHAU, X(MINI, 960, 1350, 1.4, face=.1, mouth='smile', arms=('chin', 'down')), focus=(960, 540), after=bulb(1350, 260))
S(T('ये एक नई कहानी है') - .2, CHAU, *crowd([200, 1750], mouth='smile'), mini(500, face=.4), chintu(640, face=.4), dadaji(800, face=.3),
  hariya(1500, face=-.3, mouth='smile'), mangalu(1150, face=-.2, mouth='smile'))
S(T('अब तुम बताओ') - .2, CHAU, X(MINI, 960, 1300, 1.3, face=.1, arms=('down', 'gesture'), talk=[sp('अब तुम बताओ', 'ज़रूर बताना')]), push=(1.0, 1.05), focus=(960, 560))
S(T('ऐसी ही और कहानियों') - .2, CHAU, mangalu(1100, face=-.2, mouth='smile'), mini(560, face=.4), chintu(700, face=.4),
  after=cart(1100, board='पूरा तोल, सच्चा मोल'), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('आज की कहानी है') + .6, CH('गरम गरम मूँगफली') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#F4E6C8', 170 * a, blur=80))
        dtext(c, 'आज की कहानी', 960, 360, 50, SERIF, '#9A6A10', 'center', 255 * a, wght=700)
        dtext(c, 'लालची', 960, 540, 160, SERIF, '#2A1D12', 'center', 255 * a, wght=700)
        dtext(c, 'मूँगफलीवाला', 960, 720, 160, SERIF, '#C9881A', 'center', 255 * a, wght=700)
    statement(c, t, T('जिसकी बोरी सबसे भारी') + .3, T('मंगलू की आँखें चमक') - .3, 'सबसे भारी बोरी, दस गुना दाम!', y=200, size=70)
    statement(c, t, T('मेरी दादी कहती हैं') + 2.0, T('पहले हरिया काका की मूँगफली') - .3, 'मूँगफली तैरती है, कंकड़ डूबते हैं', y=200, size=66)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'बेईमानी एक दिन पकड़ी ही जाती है', y=200, size=64)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'किसान की मेहनत का पूरा दाम दो', y=200, size=66)
    statement(c, t, T('और तीसरी सीख') + .2, T('ये एक नई कहानी है') - .3, 'ग़ुस्सा नहीं, दिमाग़ से काम लो', y=200, size=70)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'तुम मंगलू को कैसे पकड़ते?', sub='मम्मी पापा को बताइए', y=200, size=70)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('फिर मंगलू की बारी'), T('पूरा गाँव चिल्लाया'))],
                  hits=[T('और कड़क'), T('धम्म'), T('छपाक छपाक'), T('पूरा गाँव चिल्लाया')],
                  drops=[(T('पर मूँगफली की बोरी में') - .2, T('पर मूँगफली की बोरी में') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
