"""गाँव में मोमो — original kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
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
    'आटे की पोटली': 'पहाड़ों वाली मौसी', 'भाप वाला लड्डू': 'एक चख कर तो देखो!', 'तोंदूमल की जलन': 'ग़रीबों का खाना?',
    'जंबो मोमो': 'टप्पा, टप्पा, टप्पा!', 'मोमो मुक़ाबला': 'राज़ बिकाऊ नहीं', 'फट्ट!': 'जल्दी का नतीजा',
    'सच्चा स्वाद': 'मेहनत, सब्र और प्यार', 'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
G = 1010

# ---------------------------------------------------------------- scene builder (from the 2026-12-14 template)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, carry=None, hop=False, cry=None, lift=None, fx=None, cap=None, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.shiver, self.carry, self.hop, self.cry, self.lift, self.fx, self.cap, self.kw = \
            spec, x, y, s, talk, move, shiver, carry, hop, cry, lift, fx, cap, kw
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
        if self.cap is not None and t >= self.cap: momo_on_head(c, x, y, self.s, self.kw.get('face', 0), t)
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
def bunting(c, t):
    for k in range(26):
        x = k * 78; poly(c, [(x, 90 + 20 * math.sin(k)), (x + 39, 140 + 20 * math.sin(k)), (x + 78, 90 + 20 * math.sin(k + 1))], ('#F2C84A', '#D94F4A', '#3A7EC8', '#5AA84A')[k % 4], 2.5)

# ---------------------------------------------------------------- sets
def CHAU(c, t): sundarpur(c, t)
def CHAU_J(c, t): sundarpur(c, t, board='जंबो मोमो ₹5')
def CHAU_END(c, t): sundarpur(c, t, rate=None); sign_board(c, 960, 150, 'मिल कर बनाओ, मिल कर खाओ', s=.8, col='#9FD88A')
def EVE(c, t): sundarpur(c, t, eve=True)
def NIGHT(c, t): sundarpur(c, t, eve=True); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', 90))
def MELA(c, t): sundarpur(c, t, board='मोमो मुक़ाबला'); bunting(c, t)
def JHOP(c, t): jhopdi(c, t)
def KIT(c, t): seth_kitchen(c, t)
def COLD(c, t): sundarpur(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#BFE0F4', 60)); wind(c, t, .7)

# ---------------------------------------------------------------- cast
SA, SK, ST = .9, .6, .95
def pappu(x=700, **kw): return X(PAPPU, x, G, SK, **kw)
def amma(x=400, **kw): return X(MOMO_AMMA, x, G, SA, **kw)
def mausi(x=1100, **kw): return X(MAUSI, x, G, SA, **kw)
def tondu(x=1500, **kw): return X(TONDUMAL, x, G, ST, **kw)
def lallu(x=1100, **kw): return X(LALLU, x, G, .85, **kw)
def dadaji(x=900, **kw): return X(DADAJI, x, G, SA, **kw)
def sarpanch(x=760, **kw): return X(SARPANCH, x, G, SA, **kw)
def guddi(x=900, **kw): return X(GUDDI, x, G, SK, **kw)
CROWD = [(FARMER, .85), (WOMAN, .85), (OLD_MAN, .85), (GUDDI, .6), (TINKU, .6), (GOLU, .6), (PINKI, .6)]
def crowd(xs, hop=False, face=0.0, mouth='open', eyes='dot', k0=0, **kw):
    return [X(CROWD[(i + k0) % 7][0], x, G, CROWD[(i + k0) % 7][1], hop=hop, face=face, mouth=mouth, eyes=eyes, **kw) for i, x in enumerate(xs)]
KIDS = (GUDDI, TINKU, GOLU, PINKI, CHINTU, MINI)
def cart(x=400, **kw): return lambda c, t: momo_thela(c, x, G, 1.0, t, **kw)
def counter(**kw): return lambda c, t: tondumal_counter(c, t, **kw)
def hand(fn):
    """something held in the front hand: fn(c, hx, hy, t)"""
    return lambda c, x, y, s, t: fn(c, x - 208 * s, y - 338 * s, t)
def hold_momo(hard=False, sz=.8): return hand(lambda c, x, y, t: momo(c, x, y + 30, sz, hard=hard, steam=not hard, t=t))
def hold_plate(sz=.5): return hand(lambda c, x, y, t: momo_plate(c, x, y + 40, sz, n=5, t=t))
def pot(x=1000, **kw): return lambda c, t: bada_bhagona(c, x, G, .9, t, **kw)
def lid_fly(t0, x=1000, y0=700, dx=300):
    def f(c, t):
        if t < t0: return
        k = K(t, t0, 1.4); dhakkan(c, x + dx * k, y0 - 900 * math.sin(min(k, 1) * math.pi / 2) , 1.1, rot=k * 9)
    return f
def momo_drop(t0, x, y_end, s=1.5):
    """a fat momo falling from the sky onto a head at (x, y_end)"""
    def f(c, t):
        if t < t0 - .6 or t >= t0: return
        k = K(t, t0 - .6, .6); momo(c, x, lerp(-100, y_end, k * k), s, rot=(1 - k) * 2)
    return f

# =================================================================== cold open: the lid pops, momos rain, one lands on Tondumal's head
tf0 = T('चौपाल पर फट्ट')
S(0, MELA, *crowd([200, 380, 560], face=.3, eyes='wide', mouth='o'), tondu(1500, face=-.4, eyes='wide', mouth='o', brow=1, shiver=True, arms=('hat', 'hat')),
  before=lambda c, t: None, after=many(lambda c, t: bada_bhagona(c, 1000, G, .9, t, shake=1 - K(t, tf0 + .4, .2), puff=1 - K(t, tf0 + .4, .3), lid=t < tf0 + .4),
                                       lid_fly(tf0 + .4, 1000, 700), pop(tf0 + .3, 'फट्ट!', 1000, 330, 160, '#D94F4A', 1.4)), push=(1.0, 1.08))
tp = T('उसके पीछे पीछे')
S(tp - .2, MELA, *crowd([200, 380, 560, 1750], face=.3, eyes='wide', mouth='o', hop=True), tondu(1500, face=-.4, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat')),
  after=many(lambda c, t: bada_bhagona(c, 1000, G, .9, t, lid=False), lambda c, t: momo_rain(c, t, tp, 1000, 760, G, n=16)), push=(1.0, 1.1))
ttp = T('टप्प से')
S(T('और एक मोटा सा मोमो') - .2, MELA, X(TONDUMAL, 960, 1420, 1.6, face=0, eyes='wide', mouth='o', brow=1, cap=ttp),
  after=many(momo_drop(ttp, 960, 1420 - (-HEAD_CY + 62) * 1.6, 2.4), pop(ttp, 'टप्प!', 1450, 330, 140, '#3A7EC8', 1.4)), focus=(960, 540))
S(T('पूरा गाँव हँसते हँसते') - .2, MELA, *crowd([200, 380, 560, 760, 1620, 1800], hop=True, eyes='closed', mouth='open'),
  tondu(1200, face=0, eyes='half', mouth='flat', cap=0))
S(T('पर सेठ तोंदूमल मोमो क्यों') - .2, CHAU, after=many(big_q, lambda c, t: momo(c, 1300, 900, 3.0, steam=True, t=t)), push=(1.0, 1.04))
S(T('और एक ग़रीब बच्चे') - .2, CHAU, X(PAPPU, 760, 1250, 1.2, face=.2, mouth='smile', arms=('present', 'down')), tondu(1500, face=-.3, mouth='smirk', arms=('hip', 'hip')),
  after=many(counter(), sparkles(760, 560, 180)), push=(1.0, 1.08), focus=(900, 640))
S(T('आज की कहानी है') - .2, CHAU, amma(400, face=.3, mouth='smile'), pappu(720, face=.3, mouth='smile'), tondu(1500, face=-.3, mouth='smirk', arms=('hip', 'hip')),
  after=many(cart(400), counter()), push=(1.0, 1.04))

# =================================================================== 1. little dough parcels
c1 = CH('आटे की पोटली') + 1.4
S(c1, COLD, *crowd([500, 700, 1000], shiver=True, eyes='half', mouth='flat', k0=1), push=(1.0, 1.06))
S(T('गाँव के किनारे') - .2, JHOP, amma(1050, face=-.3, mouth='smile'), pappu(780, face=.4, mouth='smile'), push=(1.0, 1.06))
S(T('अम्मा के पास पैसे कम') - .2, JHOP, X(MOMO_AMMA, 900, 1380, 1.5, face=.2, mouth='smile', arms=('present', 'down')),
  after=many(lambda c, t: roti(c, 1350, 760, 1.4), hearts(1350, 520, 130)), focus=(900, 540))
tm = T('एक दिन, पहाड़ों से')
S(tm - .2, JHOP, amma(1050, face=-.3, mouth='open', eyes='wide'), pappu(820, face=-.3, mouth='open', hop=True),
  mausi(-150, move=(tm, tm + 3, -150, 450), face=.4, mouth='smile'))
S(T('उन्होंने अम्मा को एक नई') - .2, JHOP, mausi(560, face=.4, arms=('present', 'down'), talk=[sp('उन्होंने अम्मा को', 'बनाना सिखाया')]), amma(1250, face=-.3, mouth='smile'),
  before=lambda c, t: (work_table(c, 900, G - 40, 1.0), aata_parat(c, 900, G - 340, 1.0)))
tpo = T('आटे की छोटी छोटी पोटलियाँ')
S(tpo - .2, JHOP, before=lambda c, t: work_table(c, 960, G + 60, 1.6),
  after=many(*[(lambda k: (lambda c, t: momo(c, 700 + k * 130, 580, 1.6) if t > tpo + .3 + k * .35 else None))(k) for k in range(5)],
             lambda c, t: [circ(c, 640 + k * 70, 470 + (k % 2) * 20, 18, ('#F2F0E8', '#5AA84A', '#E8742A')[k % 3], 2) for k in range(9)] if t > T('अंदर गोभी') else None),
  push=(1.0, 1.08), focus=(960, 560))
S(T('और फिर भाप में पकाओ') - .2, JHOP, after=many(lambda c, t: steamer(c, 960, 980, 1.6, t, tiers=3), sparkles(960, 300, 260, '#FFFFFF')), push=(1.0, 1.08), focus=(960, 600))
S(T('मौसी बोलीं') - .2, JHOP, X(MAUSI, 800, 1380, 1.5, face=.2, mouth='smile', arms=('present', 'down'), talk=[sp('मौसी बोलीं', 'कहते हैं मोमो')],
  carry=hand(lambda c, x, y, t: momo_plate(c, x, y + 70, 1.0, t=t))), focus=(800, 540),
  bubbles=[B('इसे कहते हैं मोमो!', 1400, 200, T('इसे कहते हैं'), E('कहते हैं मोमो') + .8, (-.6, 1))])
tpe = T('पप्पू ने एक खाया')
S(tpe - .2, JHOP, X(PAPPU, 960, G, .75, face=.1, hop=True, eyes='closed', mouth='open', arms=('present', 'hat'), carry=hold_momo(),
  talk=[sp('अम्मा, ये तो', 'मज़ेदार है')]), amma(1300, face=-.3, mouth='smile'), mausi(600, face=.4, mouth='smile'), after=pop(tpe + 1.0, 'उछल!', 960, 300, 100, '#2E9A4A', 1.0),
  bubbles=[B('बहुत नरम और मज़ेदार!', 960, 170, T('अम्मा, ये तो'), E('मज़ेदार है') + .6, (0, 1))])
tn = T('अगले ही दिन')
S(tn - .2, CHAU, amma(-200, move=(tn, tn + 4, -200, 420), face=.4, mouth='smile'), pappu(60, move=(tn, tn + 4, 60, 740), face=.4, mouth='smile'),
  after=lambda c, t: momo_thela(c, lerp(-200, 420, ease(K(t, tn, 4))), G, 1.0, t, sign=None), push=(1.0, 1.04))
S(T('बोर्ड पर लिखा था') - .2, CHAU, amma(420, face=.3, mouth='smile'), pappu(740, face=.3, mouth='smile', arms=('gesture', 'down')),
  after=many(cart(420), sparkles(420, 860, 220)), push=(1.2, 1.5), focus=(500, 800))

# =================================================================== 2. "a steamed laddoo?"
c2 = CH('भाप वाला लड्डू') + 1.4
S(c2, CHAU, amma(420, face=.3), pappu(740, face=.3), *crowd([1000, 1160, 1330], face=-.3, eyes='wide', mouth='o', k0=2), after=cart(420))
S(T('दादाजी ने चश्मा ठीक') - .2, CHAU, X(DADAJI, 960, 1400, 1.6, face=0, mouth='o', brow=1, arms=('hat', 'down'), talk=[sp('ये क्या है भई', 'भाप वाला लड्डू')]),
  focus=(960, 540), bubbles=[B('भाप वाला लड्डू?', 1450, 200, T('ये क्या है भई'), E('भाप वाला लड्डू') + .8, (-.6, 1))])
S(T('सब हँस पड़े') - .2, CHAU, *crowd([1000, 1160, 1330, 1500], hop=True, eyes='closed', mouth='open', k0=2), dadaji(840, face=.3, mouth='smile'), after=cart(420),
  before=lambda c, t: None)
S(T('पप्पू बोला, दादाजी') - .2, CHAU, pappu(740, face=.4, mouth='smile', arms=('present', 'down'), carry=hold_plate(), talk=[sp('पप्पू बोला', 'तो देखो')]), dadaji(1050, face=-.3),
  after=cart(420, n=3), push=(1.0, 1.15), focus=(900, 640),
  bubbles=[B('एक चख कर तो देखो!', 760, 330, T('एक चख कर'), E('तो देखो') + .6, (0, 1))])
tdj = T('दादाजी ने एक मोमो मुँह')
S(tdj - .2, CHAU, X(DADAJI, 960, 1400, 1.6, face=0, eyes='closed', mouth='smile', arms=('present', 'down'), carry=hold_momo(sz=1.3),
  talk=[sp('वाह! ये तो', 'मुँह में घुल गया')]), focus=(960, 540), after=sparkles(960, 330, 300),
  bubbles=[B('वाह! मुँह में घुल गया!', 1450, 200, T('वाह! ये तो'), E('मुँह में घुल गया') + .8, (-.6, 1))])
tfk = T('फिर क्या था')
S(tfk - .2, CHAU, amma(420, face=.3, mouth='smile'), *[X(sp_, x0, G, sc, move=(tfk, tfk + 3, x0, x1), face=-.4, mouth='open')
                                                         for sp_, sc, x0, x1 in ((GUDDI, .6, 2000, 760), (TINKU, .6, 2150, 900), (FARMER, .85, 2300, 1060),
                                                                                  (GOLU, .6, 2450, 1220), (OLD_MAN, .85, 2600, 1380), (PINKI, .6, 2750, 1540))],
  after=cart(420))
S(T('एक प्लेट मुझे') - .2, CHAU, amma(420, face=.3, mouth='smile', arms=('present', 'down')), *crowd([760, 900, 1060, 1220], face=-.4, mouth='open', hop=True, k0=3),
  after=cart(420),
  bubbles=[B('एक प्लेट मुझे!', 820, 330, T('एक प्लेट मुझे'), E('एक प्लेट मुझे') + .8, (0, 1)),
           B('दो प्लेट हमें!', 1220, 330, T('दो प्लेट हमें'), E('दो प्लेट हमें') + .9, (0, 1))])
S(T('साथ में अम्मा की लाल') - .2, CHAU, after=many(lambda c, t: momo_plate(c, 960, 860, 3.2, n=7, t=t), sparkles(960, 500, 300, '#FFFFFF')), push=(1.0, 1.08), focus=(960, 700))
S(T('पप्पू का ठेला गाँव में') - .2, CHAU, amma(420, face=.3, mouth='smile'), pappu(740, face=.3, mouth='open', arms=('hat', 'down')),
  *crowd([980, 1140, 1300], face=-.3, mouth='smile', k0=4), after=many(cart(420), sparkles(500, 620, 330)))

# =================================================================== 3. Tondumal's jealousy
c3 = CH('तोंदूमल की जलन') + 1.4
S(c3, CHAU, tondu(1500, face=-.2, mouth='smirk', arms=('hip', 'hip')), after=counter(), push=(1.0, 1.08), focus=(1450, 600))
S(T('वहाँ समोसे बिकते') - .2, CHAU, tondu(1500, face=-.2, mouth='smile', arms=('present', 'down')), after=counter(), push=(1.3, 1.5), focus=(1550, 620))
S(T('पर अब उनकी दुकान') - .2, CHAU, tondu(1500, face=0, eyes='half', mouth='flat', arms=('chin', 'down')),
  after=many(counter(), lambda c, t: makkhi(c, 1350, 520, t), lambda c, t: makkhi(c, 1650, 560, t, 2)), push=(1.0, 1.1), focus=(1450, 600))
S(T('सेठ जी ने खिड़की से') - .2, CHAU, amma(300, face=.3), *crowd([560, 700, 840], face=-.4, mouth='smile', k0=1), tondu(1500, face=-.5, eyes='wide', mouth='o'),
  after=many(cart(300), counter()))
S(T('उनका मुँह लाल') - .2, CHAU, X(TONDUMAL, 960, 1420, 1.6, face=0, eyes='half', mouth='flat', brow=-1, arms=('hip', 'hip'),
  talk=[sp('हुँह! ग़रीबों', 'कौन खाएगा')]), focus=(960, 540),
  after=many(lambda c, t: red_face(c, 960, 1420, 1.6, K(t, T('उनका मुँह लाल'), 1.0)), lambda c, t: smoke_ears(c, 960, 1420, 1.6, t)),
  bubbles=[B('ग़रीबों का खाना!', 1480, 200, T('हुँह! ग़रीबों'), E('ग़रीबों का खाना') + .4, (-.6, 1)),
           B('आटे की पोटली कौन खाएगा?', 1440, 200, T('आटे की पोटली कौन'), E('कौन खाएगा') + .6, (-.6, 1))])
tl = T('फिर उन्होंने अपने नौकर')
S(tl - .2, CHAU, lallu(700, move=(tl, tl + 2.5, 400, 1050), face=.4), tondu(1500, face=-.3, mouth='flat', brow=-1, arms=('gesture', 'hip'), talk=[sp('लल्लू, जा', 'क्या जादू है')]),
  after=counter(), bubbles=[B('जा, पता लगा!', 1500, 170, T('लल्लू, जा'), E('क्या जादू है') + .6, (0, 1))])
tcc = T('लल्लू छुप छुप कर')
S(tcc - .2, CHAU, amma(300, face=.3), lallu(1100, move=(tcc, tcc + 2.5, 1300, 900), face=-.4, eyes='wide', mouth='flat'), after=cart(300),
  before=lambda c, t: None, push=(1.0, 1.08), focus=(700, 640))
S(T('सेठ जी, वो लोग') - .2, CHAU, lallu(1100, face=.4, mouth='open', arms=('gesture', 'down'), talk=[sp('सेठ जी, वो लोग', 'रोज़ ताज़ी काटते हैं')]),
  tondu(1500, face=-.3, mouth='flat'), after=counter(),
  bubbles=[B('भाप में धीरे धीरे पकाते हैं!', 1000, 170, T('मोमो को भाप'), E('धीरे धीरे पकाते हैं') + .4, (0, 1)),
           B('सब्ज़ी रोज़ ताज़ी!', 1000, 170, T('और सब्ज़ी रोज़'), E('रोज़ ताज़ी काटते हैं') + .6, (0, 1))])
S(T('सेठ जी ने हाथ झटका') - .2, CHAU, X(TONDUMAL, 960, 1420, 1.6, face=0, eyes='half', mouth='smirk', arms=('gesture', 'hip'),
  talk=[sp('भाप वाप में', 'टाइम ख़राब करे')]), focus=(960, 540),
  bubbles=[B('भाप वाप में कौन टाइम ख़राब करे!', 1380, 190, T('भाप वाप में'), E('टाइम ख़राब करे') + .6, (-.6, 1))])
S(T('मैं बनाऊँगा जंबो मोमो') - .2, CHAU, tondu(700, face=.3, mouth='open', arms=('hat', 'hat'), talk=[sp('मैं बनाऊँगा', 'सबसे सस्ते')]),
  after=thought(lambda c, t: (momo(c, 1450, 420, 3.4, hard=True), sparkles(1450, 300, 130)(c, t)), 1450, 300))

# =================================================================== 4. jumbo momo
c4 = CH('जंबो मोमो') + 1.4
S(c4, CHAU_J, tondu(1500, face=-.2, mouth='smirk', arms=('hip', 'present')), after=counter(jumbo=True), push=(1.0, 1.1), focus=(1500, 560))
S(T('सेठ जी ने जल्दी जल्दी आटा') - .2, KIT, tondu(700, face=.3, mouth='flat', shiver=True, arms=('present', 'present')),
  before=lambda c, t: (work_table(c, 1100, G, 1.0), aata_parat(c, 1100, G - 300, 1.0)), after=pop(T('जल्दी जल्दी आटा'), 'जल्दी! जल्दी!', 1100, 360, 90, '#D94F4A', 1.6))
S(T('अंदर भर दिए') - .2, KIT, tondu(700, face=.3, mouth='smirk', eyes='half'),
  before=lambda c, t: work_table(c, 1100, G, 1.0),
  after=many(lambda c, t: (oval(c, 960, 660, 1240, 720, '#9AA2AA', 4), [circ(c, 1000 + k * 40, 662 - (k % 2) * 14, 22, '#A8925A', 2.5) for k in range(6)]),
             lambda c, t: makkhi(c, 1100, 600, t), lambda c, t: makkhi(c, 1150, 560, t, 3)), push=(1.0, 1.12), focus=(1000, 640))
S(T('और भाप की जगह') - .2, KIT, tondu(650, face=.3, mouth='smirk', arms=('present', 'down')),
  after=many(lambda c, t: stove(c, 1150, G, 1.0, t), lambda c, t: kadhai(c, 1150, G - 150, 1.2, t, n=0),
             *[(lambda k: (lambda c, t: momo(c, 1060 + k * 90, G - 200, 1.0, hard=True)))(k) for k in range(3)]), push=(1.0, 1.1), focus=(1000, 640))
tbd = T('बच्चे दौड़ कर आए')
S(tbd - .2, CHAU_J, tondu(1500, face=-.3, mouth='smirk'), *[X(sp_, x0, G, SK, move=(tbd, tbd + 2.5, x0, x1), face=.4, mouth='open')
                                                            for sp_, x0, x1 in ((GUDDI, -100, 900), (TINKU, -250, 760), (GOLU, -400, 620))],
  after=counter(jumbo=True), bubbles=[B('पाँच रुपये में इतना बड़ा!', 760, 330, T('पाँच रुपये में'), E('इतना बड़ा मोमो') + .5, (0, 1))])
tgd = T('गुड्डी ने एक उठाया')
S(tgd - .2, CHAU_J, X(GUDDI, 900, 1350, 1.4, face=.1, eyes='half', mouth='flat', brow=1, arms=('present', 'down'), carry=hold_momo(True, 1.8)),
  after=pop(T('दाँत से काटा') + .2, 'कड़क!', 1350, 330, 130, '#D94F4A', 1.2), focus=(960, 540))
tsk = T('पर मोमो इतना सख़्त')
def bounce_momo(t0, x0, x1):
    def f(c, t):
        k = K(t, t0, 3.0); momo(c, lerp(x0, x1, k), bounce_y(t, t0, G - 10, 380, .6, 5), 1.5, hard=True, rot=t * 3)
    return f
S(tsk - .2, CHAU_J, guddi(700, face=.4, eyes='wide', mouth='o'), tinku := X(TINKU, 520, G, SK, face=.4, eyes='wide', mouth='o'),
  after=many(counter(jumbo=True), bounce_momo(tsk + 1.0, 820, 1100), pop(T('टप्पा, टप्पा'), 'टप्पा! टप्पा!', 960, 300, 110, '#3A7EC8', 2.4)))
tfb = T('बच्चों ने उससे फ़ुटबॉल')
def football(c, t):
    k = (t - tfb) * .9; x = 960 + 300 * math.sin(k * 2.4); y = G - 10 - 120 * abs(math.sin(k * 4.8))
    momo(c, x, y, 1.3, hard=True, rot=t * 5)
    if t >= T('गोल'): rect(c, 1650, 700, 1680, G, '#FFFFFF', 3); rect(c, 1850, 700, 1880, G, '#FFFFFF', 3); rect(c, 1650, 690, 1880, 712, '#FFFFFF', 3)
S(tfb - .2, CHAU_J, *[X(sp_, x, G, SK, hop=True, eyes='closed', mouth='open', _kick=True, face=(.4 if x < 960 else -.4))
                     for sp_, x in ((GUDDI, 560), (TINKU, 700), (GOLU, 1220), (PINKI, 1360))],
  after=many(football, pop(T('गोल'), 'गोल!', 960, 300, 150, '#2E9A4A', 1.4)))
S(T('सेठ जी चिल्लाए') - .2, CHAU_J, X(TONDUMAL, 960, 1420, 1.6, face=0, eyes='wide', mouth='open', brow=1, arms=('hat', 'gesture'),
  talk=[sp('अरे, ये खाने', 'खेलने के लिए नहीं')]), focus=(960, 540), after=lambda c, t: smoke_ears(c, 960, 1420, 1.6, t),
  bubbles=[B('ये खाने के लिए है!', 1450, 200, T('अरे, ये खाने'), E('खाने के लिए है') + .4, (-.6, 1)),
           B('खेलने के लिए नहीं!', 1450, 200, T('खेलने के लिए नहीं'), E('खेलने के लिए नहीं') + .8, (-.6, 1))])
tbh = T('पर बच्चे हँसते हुए')
S(tbh - .2, CHAU_J, amma(300, face=.3, mouth='smile'), *[X(sp_, x0, G, SK, move=(tbh, tbh + 3, x0, x1), face=-.4, mouth='open')
                                                          for sp_, x0, x1 in ((GUDDI, 1100, 620), (TINKU, 1250, 780), (GOLU, 1400, 940))],
  tondu(1500, face=-.3, eyes='half', mouth='flat'), after=many(cart(300), counter(jumbo=True)))

# =================================================================== 5. the momo contest
c5 = CH('मोमो मुक़ाबला') + 1.4
S(c5, CHAU, sarpanch(760, face=.3, arms=('gesture', 'down')), after=lambda c, t: dhol(c, 930, G - 330, .8, t), push=(1.0, 1.06))
S(T('सुनो सुनो') - .2, CHAU, sarpanch(760, face=.2, arms=('gesture', 'hat'), talk=[sp('सुनो सुनो', 'मोमो मुक़ाबला')]), *crowd([1100, 1260, 1420, 1580], face=-.3, mouth='smile'),
  after=lambda c, t: dhol(c, 930, G - 330, .8, t),
  bubbles=[B('रविवार को मोमो मुक़ाबला!', 760, 170, T('इस रविवार, सर्दी'), E('मोमो मुक़ाबला') + .6, (0, 1))])
S(T('जिसके मोमो सबसे') - .2, CHAU, sarpanch(700, face=.3, arms=('gesture', 'down'), talk=[sp('जिसके मोमो', 'पूरा ऑर्डर')]),
  after=many(lambda c, t: trophy(c, 1250, G - 40, 1.6, t), sparkles(1250, 700, 200)), push=(1.0, 1.08),
  bubbles=[B('ट्रॉफ़ी और पूरा ऑर्डर!', 700, 170, T('उसे मिलेगी ट्रॉफ़ी'), E('पूरा ऑर्डर') + .6, (0, 1))])
S(T('सेठ जी ने मूँछ पर ताव') - .2, CHAU, X(TONDUMAL, 960, 1420, 1.6, face=0, eyes='half', mouth='smirk', arms=('chin', 'hip'),
  talk=[sp('ट्रॉफ़ी तो मेरी', 'मेरी ही है')]), focus=(960, 540),
  bubbles=[B('ट्रॉफ़ी तो मेरी ही है!', 1450, 200, T('ट्रॉफ़ी तो मेरी'), E('मेरी ही है') + .7, (-.6, 1))])
tur = T('उस रात सेठ जी पप्पू')
S(tur - .2, NIGHT, pappu(820, face=.3, mouth='smile', arms=('present', 'down')), tondu(1300, move=(tur, tur + 3, 1800, 1150), face=-.4, mouth='smirk'),
  after=cart(400, plates=False, sign=None))
S(T('सौ रुपये का नोट') - .2, NIGHT, pappu(800, face=.3, eyes='wide', mouth='o'), tondu(1100, face=-.4, mouth='smirk', arms=('present', 'hip'),
  carry=hand(lambda c, x, y, t: note100(c, x, y + 20, .9, rot=.1 * math.sin(t * 4))), talk=[sp('ऐ लड़के', 'राज़ बेच दे')]),
  after=cart(400, plates=False, sign=None), push=(1.0, 1.12), focus=(900, 620),
  bubbles=[B('अपना राज़ बेच दे!', 1100, 180, T('ऐ लड़के'), E('राज़ बेच दे') + .6, (0, 1))])
S(T('पप्पू मुस्कुराया') - .2, NIGHT, X(PAPPU, 900, 1300, 1.3, face=.2, mouth='smile', arms=('down', 'gesture'), talk=[sp('सेठ जी, हमारा', 'बिकाऊ नहीं है')]),
  focus=(900, 560), bubbles=[B('हमारा राज़ बिकाऊ नहीं है.', 1420, 200, T('सेठ जी, हमारा'), E('बिकाऊ नहीं है') + .6, (-.6, 1))])
S(T('पर आप चाहें, तो') - .2, NIGHT, X(PAPPU, 900, 1300, 1.3, face=.2, mouth='smile', arms=('present', 'down'), talk=[sp('पर आप चाहें', 'सब्र रखना पड़ेगा')]),
  focus=(900, 560), after=hearts(1400, 620, 120),
  bubbles=[B('मैं मुफ़्त में सिखा दूँ!', 1420, 200, T('पर आप चाहें'), E('मुफ़्त में सिखा दूँ') + .4, (-.6, 1)),
           B('आटा प्यार से, और सब्र!', 1420, 200, T('बस आटा प्यार'), E('सब्र रखना पड़ेगा') + .6, (-.6, 1))])
S(T('सेठ जी ठहाका मार') - .2, NIGHT, X(TONDUMAL, 960, 1420, 1.6, face=0, eyes='closed', mouth='open', arms=('hip', 'hip'), talk=[sp('प्यार और सब्र', 'मोमो बनते हैं')]),
  focus=(960, 540), after=pop(T('सेठ जी ठहाका'), 'हा हा हा!', 1450, 360, 100, '#D94F4A', 1.6),
  bubbles=[B('प्यार और सब्र से? हा!', 1450, 200, T('प्यार और सब्र'), E('मोमो बनते हैं') + .5, (-.6, 1))])
S(T('मैं तो बड़ा भगोना') - .2, NIGHT, tondu(700, face=.3, mouth='smirk', arms=('chin', 'hip'), talk=[sp('मैं तो बड़ा', 'एक साथ पकाऊँगा')]),
  after=thought(lambda c, t: bada_bhagona(c, 1450, 440, .5, t), 1450, 300))

# =================================================================== 6. Phatt!
c6 = CH('फट्ट!') + 1.4
S(c6, MELA, *crowd([300, 460, 620, 1300, 1460, 1620], face=.1, mouth='smile'), push=(1.0, 1.05))
S(T('एक तरफ़ पप्पू और अम्मा') - .2, MELA, amma(500, face=.3, mouth='smile'), pappu(820, face=.3, mouth='smile'), after=cart(500, glow=True), push=(1.0, 1.1), focus=(600, 640))
S(T('दूसरी तरफ़ सेठ तोंदूमल, एक बहुत') - .2, MELA, tondu(1550, face=-.4, mouth='smirk', arms=('hip', 'hip')), after=pot(1050), push=(1.0, 1.08), focus=(1250, 640))
tth = T('सेठ जी ने भगोने में')
def stuff(c, t):
    for k in range(5):
        u = ((t - tth) * 1.3 + k * .2) % 1
        momo(c, lerp(1350, 1050, u), 650 - 220 * math.sin(math.pi * u), 1.0, rot=u * 3)
S(tth - .2, MELA, tondu(1500, face=-.4, mouth='open', arms=('present', 'present')), after=many(pot(1050, lid=False), stuff, pop(T('सौ मोमो ठूँस'), 'सौ मोमो!', 1050, 300, 110, '#E8602A', 1.6)),
  push=(1.0, 1.08), focus=(1200, 640))
S(T('ऊपर से ढक्कन') - .2, MELA, tondu(1500, face=-.4, mouth='smirk', arms=('hip', 'hip'), talk=[sp('जल्दी पकेंगे', 'जल्दी जीतूँगा')]), after=pot(1050),
  bubbles=[B('जल्दी पकेंगे, जल्दी जीतूँगा!', 1450, 170, T('जल्दी पकेंगे'), E('जल्दी जीतूँगा') + .7, (0, 1))])
tk = T('भगोना काँपने लगा')
S(tk - .2, MELA, tondu(1550, face=-.4, mouth='smile', arms=('hip', 'hip')), lallu(500, face=.4, eyes='wide', mouth='o', shiver=True),
  after=many(lambda c, t: bada_bhagona(c, 1050, G, .9, t, shake=K(t, tk, .8), puff=K(t, T('फुस्स'), .4)),
             pop(T('फुस्स'), 'फुस्स!', 760, 380, 90, '#3A7EC8', .9), pop(T('फुस्स', 2), 'फुस्स!', 1340, 340, 90, '#3A7EC8', .9), pop(T('फुस्स', 3), 'फुस्स!', 1050, 260, 110, '#3A7EC8', 1.0)),
  push=(1.0, 1.08), focus=(1050, 620))
S(T('लल्लू ने कहा') - .2, MELA, lallu(560, face=.4, eyes='wide', mouth='open', arms=('gesture', 'hat'), talk=[sp('सेठ जी, थोड़ी', 'निकाल दो')]),
  tondu(1550, face=.4, eyes='closed', mouth='smirk', arms=('hip', 'hip')), after=pot(1050, shake=1, puff=1),
  bubbles=[B('थोड़ी भाप निकाल दो!', 560, 300, T('सेठ जी, थोड़ी'), E('निकाल दो') + .6, (0, 1))])
tph = T('और फिर, फट्ट')
S(tph - .2, MELA, *crowd([200, 360, 1700], face=.2, eyes='wide', mouth='o', hop=True), lallu(520, face=.4, eyes='wide', mouth='o'),
  tondu(1500, face=-.4, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'), shiver=True),
  after=many(lambda c, t: bada_bhagona(c, 1000, G, .9, t, shake=1 - K(t, tph + .5, .2), puff=1 - K(t, tph + .5, .3), lid=t < tph + .5),
             lid_fly(tph + .5, 1000, 700, -200), lambda c, t: momo_rain(c, t, tph + .7, 1000, 760, G, n=18, seed=7),
             pop(tph + .4, 'फट्ट!', 1000, 330, 170, '#D94F4A', 1.4)), push=(1.0, 1.06))
tmh = T('एक मोमो सेठ जी के सिर')
S(tmh - .2, MELA, X(TONDUMAL, 960, 1420, 1.6, face=0, eyes='wide', mouth='o', brow=1, cap=tmh + 1.0), focus=(960, 540),
  after=momo_drop(tmh + 1.0, 960, 1420 - (-HEAD_CY + 62) * 1.6, 2.4))
S(T('किसी को चोट नहीं') - .2, MELA, *crowd([200, 360, 520, 680, 1620, 1780], hop=True, eyes='closed', mouth='open', k0=2),
  tondu(1150, face=0, eyes='half', mouth='flat', cap=0), after=lambda c, t: [momo(c, 300 + k * 260, G + 30, .9, rot=k) for k in range(6)])
tsd = T('फिर सरपंच जी और दादाजी')
S(tsd - .2, MELA, amma(400, face=.3, mouth='smile'), sarpanch(780, face=-.3, carry=hold_momo()), dadaji(980, face=-.3, carry=hold_momo()), after=cart(400))
S(T('नरम, गरम, और ताज़ा') - .2, MELA, after=many(lambda c, t: momo_plate(c, 960, 860, 3.2, n=7, t=t), sparkles(960, 500, 320)), push=(1.0, 1.08), focus=(960, 700))
tst = T('सरपंच जी बोले, ट्रॉफ़ी')
S(tst - .2, MELA, sarpanch(1100, face=-.3, mouth='smile', arms=('present', 'down'), talk=[sp('सरपंच जी बोले', 'अम्मा को')]),
  amma(560, face=.3, mouth='open', eyes='wide'), X(PAPPU, 800, G, SK, face=.3, hop=True, eyes='closed', mouth='open', arms=('hat', 'hat')),
  *crowd([1400, 1560, 1720], hop=True, mouth='open', eyes='closed', k0=3),
  after=many(lambda c, t: trophy(c, lerp(1000, 820, ease(K(t, tst + 1.5, 1.2))), 650, .9, t), sparkles(820, 520, 160)),
  bubbles=[B('ट्रॉफ़ी जाती है, पप्पू और अम्मा को!', 1100, 170, T('ट्रॉफ़ी जाती है'), E('अम्मा को', 2) + .8, (0, 1))])

# =================================================================== 7. the real taste
c7 = CH('सच्चा स्वाद') + 1.4
S(c7, MELA, X(TONDUMAL, 960, G, .95, face=0, eyes='half', mouth='flat', brow=1, arms=('down', 'down')), push=(1.0, 1.15), focus=(960, 600))
tpg = T('पप्पू एक प्लेट मोमो लेकर')
S(tpg - .2, MELA, pappu(500, move=(tpg, tpg + 2.4, 400, 760), face=.4, mouth='smile', arms=('present', 'down'), carry=hold_plate(), talk=[sp('सेठ जी, आप भी', 'आप भी खाइए')]),
  tondu(1150, face=-.3, eyes='half', mouth='flat'),
  bubbles=[B('सेठ जी, आप भी खाइए.', 760, 330, T('सेठ जी, आप भी'), E('आप भी खाइए') + .7, (0, 1))])
tse = T('सेठ जी ने एक मोमो खाया')
S(tse - .2, MELA, X(TONDUMAL, 960, 1420, 1.6, face=0, eyes='half', mouth='smile', arms=('present', 'down'), carry=hold_momo(sz=1.3), cry=tse + 1.4,
  talk=[sp('ये तो सच में', 'लाजवाब है')]), focus=(960, 540),
  bubbles=[B('ये तो सच में लाजवाब है!', 1450, 200, T('ये तो सच में'), E('लाजवाब है') + .7, (-.6, 1))])
S(T('बेटा, मैंने तुम्हारे') - .2, MELA, pappu(700, face=.4, mouth='smile'), tondu(1100, face=-.3, eyes='closed', mouth='flat', arms=('present', 'present'),
  talk=[sp('बेटा, मैंने', 'माफ़ कर दो')]), push=(1.0, 1.1), focus=(900, 600),
  bubbles=[B('मुझे माफ़ कर दो.', 1100, 170, T('मुझे माफ़ कर'), E('माफ़ कर दो') + .8, (0, 1))])
S(T('अम्मा मुस्कुराईं') - .2, MELA, X(MOMO_AMMA, 900, 1380, 1.5, face=.2, mouth='smile', arms=('down', 'gesture'), talk=[sp('सेठ जी, स्वाद', 'प्यार से आता है')]),
  focus=(900, 540), after=hearts(1400, 640, 120),
  bubbles=[B('स्वाद पैसों से नहीं...', 1420, 200, T('सेठ जी, स्वाद'), E('पैसों से नहीं') + .3, (-.6, 1)),
           B('मेहनत, सब्र और प्यार से!', 1420, 200, T('मेहनत, सब्र और'), E('प्यार से आता है') + .7, (-.6, 1))])
S(T('उस दिन के बाद') - .2, JHOP, amma(560, face=.4, mouth='smile', arms=('gesture', 'down')), tondu(1300, face=-.3, mouth='smile', arms=('present', 'present')),
  before=lambda c, t: (work_table(c, 930, G - 40, 1.0), aata_parat(c, 930, G - 340, 1.0)),
  after=many(lambda c, t: [momo(c, 840 + k * 70, G - 410, .8) for k in range(int(min(4, K(t, T('उस दिन के बाद'), 3) * 4)))], hearts(930, 480, 140)))
S(T('अब तोंदूमल स्वीट्स के आगे') - .2, CHAU_END, tondu(1500, face=-.3, mouth='smile', arms=('present', 'down')), amma(560, face=.3, mouth='smile'),
  pappu(860, face=.3, mouth='open', arms=('hat', 'down')), *crowd([1080, 200], face=0, mouth='smile', k0=3),
  after=many(cart(560), counter(), sparkles(1550, 520, 300)))

# =================================================================== 8. lessons
c8 = CH('कहानी की सीख') + 1.4
S(c8, CHAU_END, amma(560, face=.3, mouth='smile'), pappu(860, face=.3), tondu(1500, face=-.3, mouth='smile'), after=many(cart(560), counter()))
S(T('इस कहानी की पहली सीख') - .2, CHAU, after=many(lambda c, t: momo_plate(c, 960, 860, 3.2, n=7, t=t), hearts(960, 420, 260)), push=(1.0, 1.06), focus=(960, 700))
S(T('दूसरी सीख') - .2, MELA, after=many(pot(960, shake=1, puff=1), pop(T('दूसरी सीख') + .5, 'फुस्स!', 960, 300, 110, '#3A7EC8', 1.2)), push=(1.0, 1.06))
S(T('और तीसरी सीख') - .2, JHOP, pappu(760, face=.4, mouth='smile'), tondu(1100, face=-.3, mouth='smile'), after=many(lambda c, t: steamer(c, 1400, G, .9, t), hearts(930, 420, 140)))
S(T('ये एक नई कहानी है') - .2, CHAU_END, *crowd([200, 1800], mouth='smile'), amma(560, face=.3, mouth='smile'), pappu(860, face=.3, mouth='smile'),
  dadaji(1080, face=-.2, mouth='smile'), tondu(1500, face=-.3, mouth='smile'), after=many(cart(560), counter()))
S(T('अब तुम बताओ') - .2, CHAU, X(PAPPU, 960, 1300, 1.3, face=.1, arms=('down', 'gesture'), talk=[sp('अब तुम बताओ', 'ज़रूर बताना')]),
  after=lambda c, t: (momo(c, 620, 880, 2.0, steam=True, t=t), samosa(c, 1300, 880, 2.0)), push=(1.0, 1.05), focus=(960, 560))
S(T('ऐसी ही और कहानियों') - .2, CHAU_END, amma(560, face=.3, mouth='smile'), pappu(860, face=.3, mouth='smile'), tondu(1500, face=-.3, mouth='smile'),
  after=many(cart(560), counter()), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('आज की कहानी है') + .6, CH('आटे की पोटली') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#F4E6C8', 170 * a, blur=80))
        dtext(c, 'आज की कहानी', 960, 360, 50, SERIF, '#9A6A10', 'center', 255 * a, wght=700)
        dtext(c, 'गाँव में', 960, 540, 150, SERIF, '#2A1D12', 'center', 255 * a, wght=700)
        dtext(c, 'मोमो', 960, 730, 190, SERIF, '#C9881A', 'center', 255 * a, wght=700)
    statement(c, t, T('बोर्ड पर लिखा था') + 1.0, CH('भाप वाला लड्डू') - .3, 'गरम मोमो, दस रुपये प्लेट', y=200, size=70)
    statement(c, t, T('अगले दिन, तोंदूमल') + .3, T('सेठ जी ने जल्दी जल्दी आटा') - .3, 'जंबो मोमो, सिर्फ़ पाँच रुपये!', y=200, size=70)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'किसी की ग़रीबी का मज़ाक मत उड़ाओ', y=200, size=62)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'जल्दबाज़ी और शॉर्टकट से काम नहीं बनता', y=200, size=58)
    statement(c, t, T('और तीसरी सीख') + .2, T('ये एक नई कहानी है') - .3, 'जलन नहीं, सीखने का मन रखो', y=200, size=66)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'मोमो या समोसे? तुम्हें क्या पसंद है?', sub='मम्मी पापा को बताइए', y=200, size=62)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('भगोना काँपने लगा'), T('एक मोमो सेठ जी के सिर'))],
                  hits=[T('चौपाल पर फट्ट') + .3, T('टप्पा, टप्पा'), T('गोल'), T('और फिर, फट्ट') + .4],
                  drops=[(T('पर सेठ तोंदूमल मोमो क्यों') - .2, T('पर सेठ तोंदूमल मोमो क्यों') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
