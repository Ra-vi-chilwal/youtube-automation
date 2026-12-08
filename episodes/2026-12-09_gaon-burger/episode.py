"""गाँव में बर्गर — original kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
import sys, os, math
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _mist
from doc import text as dtext, SERIF

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'शहर वाले सेठ जी': 'सुंदरपुर गाँव', 'अम्मा का देसी बर्गर': 'चंपा अम्मा का ठेला', 'सेठ जी की जलन': 'सौ रुपये vs दस रुपये',
    'बन बन गए गेंद': 'कोहरे वाली सुबह', 'मिलकर बना स्वाद': 'सौ देसी बर्गर', 'दावत और नया बोर्ड': 'जन्मदिन की दावत', 'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
G = 1010

# ---------------------------------------------------------------- scene builder (from the 2026-12-08 template)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, carry=None, hop=False, cry=None, lift=None, fx=None, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.shiver, self.carry, self.hop, self.cry, self.lift, self.fx, self.kw = \
            spec, x, y, s, talk, move, shiver, carry, hop, cry, lift, fx, kw
    def draw(self, c, t):
        x = self.x; y = self.y; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.lift: y = self.lift(t)
        if self.shiver: x += 3.5 * math.sin(t * 47)
        if self.hop: y -= 40 * self.s * abs(math.sin(t * 6))
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **self.kw)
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

def S(t, *a, **k): doc.scene(t, scene(*a, **k), paper_bg=False)
def B(txt, x, y, a, b, tail=(0, 1)): return (txt, x, y, tail, a, b)
def many(*fs):
    def f(c, t):
        for g in fs:
            if g: g(c, t)
    return f
def appear(t0, fn): return lambda c, t: fn(c, t) if t >= t0 else None
def until(t1, fn): return lambda c, t: fn(c, t) if t < t1 else None
def flash(t0, dur=.6):
    def f(c, t):
        k = (t - t0) / dur
        if 0 <= k <= 1: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFF8E0', 255 * (1 - k)))
    return f

# ---------------------------------------------------------------- sets, props, carries
def CHP(rate='एक बर्गर ₹100', name='चमन बर्गर पैलेस'): return lambda c, t: chaupal_day(c, t, rate=rate, name=name)
CHP100 = CHP()
CHPNEW = CHP(None, 'चमन-चंपा देसी बर्गर')
def FOG(c, t): chaupal_day(c, t); kohra(c, t, 150)
def VIL(c, t): village(c, t)
def counter(c, t): shop_front(c, t)
def counter_tray(c, t): shop_front(c, t, tray=True)
TH10 = 'देसी बर्गर ₹10'
def amma(x=430, sign=TH10, **kw):
    return X(CHAMPA, x, G, .85, fx=lambda c, x_, y, s, t: thela(c, x_, y, 1.0, t, sign=sign), **kw)
def seth(spec=CHAMAN, x=1500, **kw): return X(spec, x, G, .9, **kw)

def hold_burger(c, x, y, s, t, desi=True): burger(c, x - 208 * s, y - 330 * s, .5 * s / .85, desi=desi)
def hold_burger_r(c, x, y, s, t, desi=True): burger(c, x + 208 * s, y - 330 * s, .5 * s / .85, desi=desi)
def eat_burger(c, x, y, s, t): burger(c, x + 40 * s, y - 330 * s, .55 * s / .85, desi=True)
def hold_phone(c, x, y, s, t): phone(c, x + 70 * s, y - 470 * s, 1.0 * s / .9, ring=False, t=t)
def ring_phone(c, x, y, s, t): phone(c, x - 208 * s, y - 338 * s, 1.3 * s / .9, ring=True, t=t)
def hold_dhol(c, x, y, s, t): dhol(c, x + 40 * s, y - 230 * s, .7 * s / .9, t)
def hold_bun(c, x, y, s, t): burger(c, x + 152 * s, y - 470 * s, .5 * s / .6, stone=True)

def bouncer(t0, x0, x1, ground=G, h=620, dur=2.4, n=3):
    """a stone bun bouncing from x0 to x1: first a big hop (to the 'roof'), then n smaller ones"""
    def f(c, t):
        k = t - t0
        if k < 0: return
        u = min(1, k / dur); x = lerp(x0, x1, u)
        seg = dur / (n + 1); i = min(n, int(k / seg)); ph = (k - i * seg) / seg if k < dur else 1
        hh = h * (.55 ** i)
        y = ground - hh * math.sin(math.pi * min(1, ph))
        burger(c, x, y, .6, stone=True, rot=k * 400)
    return f

def bounce_words(t0):
    def f(c, t):
        for i in range(3):
            ti = t0 + .7 * i
            if ti <= t <= ti + .9:
                dtext(c, 'टप्पा!', 500 + 450 * i, 300 + 80 * (i % 2), 90, SERIF, '#D94F4A', 'center', 255 * min(1, (ti + .9 - t) / .3), wght=700)
    return f

def roof_hit(t0, x=960):
    def f(c, t):
        if t0 <= t <= t0 + .5:
            for k in range(8):
                a = k * math.pi / 4; c.drawLine(x + 40 * math.cos(a), 90 + 40 * math.sin(a), x + 90 * math.cos(a), 90 + 90 * math.sin(a), ink(7, '#F2C84A'))
    return f

def cat_nap(c, t): cat(c, 640, G, .9, t); zzz(c, 720, 880, t)

def build_desi(cues, x=960, y=900, s=2.6):
    def f(c, t):
        n = sum(1 for q in cues if t >= q)
        if n: burger(c, x, y, s, desi=True, upto=n)
    return f

def thought(c, t, fn):
    circ(c, 1450, 300, 190, '#FFFDF6', 5); circ(c, 1230, 470, 26, '#FFFDF6', 3); circ(c, 1180, 540, 16, '#FFFDF6', 3); fn(c, t)

def chair_bench(c, t): bench(c, 1300, G + 10, 1.0)

# =================================================================== cold open (the bouncing bun)
tb = T('सेठ चमनलाल ने बन ज़मीन')
S(0, seth_kitchen, X(CHAMAN_NOSHADES, 600, G, .9, face=.3, eyes='wide', mouth='o', brow=1, arms=('hat', 'present')),
  after=many(bouncer(tb + 1.2, 790, 1100, G, 900, 3.6, 3), roof_hit(tb + 1.2 + .45, 870)), push=(1.0, 1.04))
S(T('टप्पा, टप्पा, टप्पा') - .2, CHP100, after=many(bouncer(T('टप्पा, टप्पा, टप्पा') - .2, 1300, 500, G, 500, 2.2, 3), bounce_words(T('टप्पा, टप्पा, टप्पा') - .1)))
tc = T('टिंकू ने हवा में पकड़ा')
S(tc - .2, CHP100, X(RANI, 1000, G, .6, face=-.3, eyes='wide', mouth='open'),
  X(TINKU, 700, G, .6, face=.3, eyes='wide', mouth='open', arms=('down', 'hat'), lift=lambda t: G - 160 * math.sin(math.pi * K(t, tc, .9)),
    carry=lambda c, x, y, s, t: burger(c, x + 90 * s, y - 760 * s, .6, stone=True) if t > tc + .45 else None),
  after=lambda c, t: burger(c, lerp(1500, 760, K(t, tc - .2, .65)), lerp(500, G - 500, K(t, tc - .2, .65)), .6, stone=True, rot=t * 400) if t < tc + .45 else None,
  bubbles=[B('आउट!', 700, 200, T('और चिल्लाया, आउट'), E('और चिल्लाया, आउट') + .9)])
S(T('सेठ जी के बन तो गेंद') - .2, CHP100, seth(CHAMAN_NOSHADES, 1500, face=-.2, eyes='wide', mouth='o', brow=1, arms=('chin', 'down')), after=counter_tray,
  push=(1.0, 1.14), focus=(1500, 650))
S(T('और कल सरपंच जी की दावत') - .2, pandal, X(SARPANCH, 960, G, .9, face=0, mouth='smile', arms=('present', 'present')),
  after=lambda c, t: party_table(c, n=0), push=(1.0, 1.05))
S(T('अब क्या होगा? आज') - .2, seth_kitchen, X(CHAMAN_NOSHADES, 960, 1320, 1.6, face=0, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat')), focus=(960, 540))
S(T('आज की कहानी है') - .2, CHP100, seth(face=-.3, mouth='smirk', arms=('hip', 'hip')), amma(face=.3, mouth='smile'),
  X(TINKU, 800, G, .6, face=.3, mouth='smile'), X(RANI, 930, G, .6, face=.2, mouth='smile'), after=counter, push=(1.0, 1.04))

# =================================================================== 1. the city seth
tcar = T('धूल उड़ाती एक चमचमाती')
S(CH('शहर वाले सेठ जी') + 1.4, VIL, X(FARMER, 1500, G, .85, face=-.4, eyes='wide', mouth='o'), X(WOMAN, 1700, G, .85, face=-.4, eyes='wide', mouth='o'),
  after=lambda c, t: car(c, lerp(-400, 900, ease(K(t, tcar - .5, 3.5))), G, .9, t, moving=K(t, tcar - .5, 3.5) < 1))
S(T('उसमें से उतरे सेठ') - .2, VIL, X(FARMER, 1600, G, .85, face=-.4, eyes='wide', mouth='o'),
  X(CHAMAN, 1150, G, .9, face=.3, mouth='smirk', arms=('hip', 'down'), move=(T('उसमें से उतरे सेठ'), T('उसमें से उतरे सेठ') + 2.2, 900, 1150)),
  before=lambda c, t: car(c, 700, G, .9, t))
S(T('नीला कोट, लाल टाई') - .2, VIL, X(CHAMAN, 960, 1320, 1.6, face=0, mouth='smirk', arms=('hip', 'hip'), sparkle=1), focus=(960, 540),
  bubbles=[B('नीला कोट, लाल टाई, काला चश्मा!', 960, 150, T('नीला कोट, लाल टाई'), E('और काला चश्मा') + .8)])
S(T('सेठ जी बरसों शहर में') - .2, VIL, X(CHAMAN, 960, G, .9, face=-.4, mouth='smirk', brow_tilt=-1, arms=('chin', 'hip')), push=(1.0, 1.08))
tbd = T('और बड़ा सा बोर्ड लगाया')
S(T('चौपाल के पास उन्होंने') - .2, lambda c, t: chaupal_day(c, t, rate='एक बर्गर ₹100' if t > T('एक बर्गर सौ रुपये') - .2 else None,
                                                           board=t > tbd), seth(face=-.3, mouth='smirk', arms=('gesture', 'hip')), after=many(counter, flash(tbd, .3), flash(T('एक बर्गर सौ रुपये') - .2, .3)))
S(T('उसी चौपाल पर चंपा') - .2, CHP100, amma(face=.3, mouth='smile', arms=('present', 'down')), X(FARMER, 900, G, .85, face=-.3, mouth='smile'),
  seth(face=-.3, mouth='flat'), after=counter, push=(1.0, 1.06), focus=(600, 650))
S(T('अम्मा गरम गरम मक्के') - .2, CHP100, amma(face=.3, mouth='smile', arms=('present', 'down')), after=counter, push=(1.0, 1.35), focus=(500, 700))
S(T('सेठ जी ने नाक सिकोड़ी') - .2, CHP100, X(CHAMAN, 1300, 1320, 1.6, face=-.2, mouth='flat', brow=1, brow_tilt=-1, arms=('gesture', 'hip'),
  talk=[sp('ये गँवार खाना अब', 'शहर का बर्गर')]), focus=(1300, 540),
  bubbles=[B('ये गँवार खाना कौन खाएगा?', 1100, 150, T('ये गँवार खाना अब'), E('अब कौन खाएगा') + .4),
           B('अब चलेगा, शहर का बर्गर!', 1100, 150, T('अब गाँव में चलेगा'), E('शहर का बर्गर') + .9)])
S(T('अम्मा मुस्कुराईं और बोलीं, बेटा') - .2, CHP100, X(CHAMPA, 760, 1300, 1.5, face=.1, mouth='smile', arms=('gesture', 'down'),
  talk=[sp('बेटा, खाना गँवार', 'या बुरा')]), focus=(760, 540),
  bubbles=[B('खाना बस अच्छा होता है, या बुरा.', 900, 150, T('खाना बस अच्छा'), E('या बुरा') + 1.0)])
S(T('पास खड़े टिंकू और रानी') - .2, CHP100, X(TINKU, 800, G, .6, face=.3, eyes='wide', mouth='o'), X(RANI, 960, G, .6, face=.2, eyes='wide', mouth='o', arms=('chin', 'down')),
  amma(face=.3, mouth='smile'), seth(face=-.3, mouth='smirk', arms=('hip', 'hip')), after=counter, push=(1.0, 1.1), focus=(880, 650))

# =================================================================== 2. Amma's desi burger
S(CH('अम्मा का देसी बर्गर') + 1.4, CHP100, amma(face=.3, mouth='smile'),
  X(TINKU, 780, G, .6, face=-.3, mouth='open', move=(CH('अम्मा का देसी बर्गर') + 1.4, CH('अम्मा का देसी बर्गर') + 3.4, 1200, 780)),
  X(RANI, 920, G, .6, face=-.3, mouth='open', move=(CH('अम्मा का देसी बर्गर') + 1.6, CH('अम्मा का देसी बर्गर') + 3.6, 1400, 920)), after=counter)
S(T('रानी ने पूछा') - .2, CHP100, amma(face=.3, mouth='smile'), X(TINKU, 780, G, .6, face=-.3, mouth='smile'),
  X(RANI, 920, G, .6, face=-.4, mouth='open', arms=('chin', 'down'), talk=[sp('अम्मा, ये बर्गर होता')]), after=counter,
  bubbles=[B('ये बर्गर होता क्या है?', 900, 380, T('अम्मा, ये बर्गर होता'), E('अम्मा, ये बर्गर होता') + .9)])
ti = [T('गोल रोटी, बीच में'), T('बीच में टिक्की'), T('और ऊपर से चटनी', 1)]
def explain(c, t):
    if t > ti[0] - .1: roti(c, 1150, 520, 1.3)
    if t > ti[1] - .1: oval(c, 1050, 600, 1250, 650, '#B8743A', 4)
    if t > ti[2] - .1:
        p = skia.Path(); p.addOval(skia.Rect(1070, 680, 1230, 720)); shape(c, p, '#4AAE4A', 4)
S(T('अम्मा हँसीं') - .2, CHP100, X(CHAMPA, 700, G, .85, face=.3, mouth='smile', arms=('gesture', 'down'), talk=[sp('गोल रोटी, बीच में', 'यही है बर्गर')]),
  X(TINKU, 1500, G, .6, face=-.3, eyes='wide', mouth='o'), X(RANI, 1640, G, .6, face=-.3, eyes='wide', mouth='o'), after=explain,
  bubbles=[B('बस यही है बर्गर!', 700, 300, T('बस यही है बर्गर'), E('बस यही है बर्गर') + .9)])
S(T('टिंकू की आँखें चमक') - .2, CHP100, X(TINKU, 960, 1250, 1.25, face=.1, eyes='wide', mouth='open', sparkle=1, arms=('gesture', 'down'),
  talk=[sp('तो अम्मा, हम अपना', 'देसी बर्गर')]), focus=(960, 600),
  bubbles=[B('देसी बर्गर!', 960, 170, T('हम अपना बर्गर बनाएँ'), E('बनाएँ? देसी बर्गर') + .9)])
S(T('अम्मा ने चूल्हे पर तवा') - .2, CHP100, amma(face=.3, mouth='smile', arms=('present', 'down')), X(TINKU, 800, G, .6, face=-.3, mouth='smile'),
  X(RANI, 930, G, .6, face=-.3, mouth='smile'), after=counter, push=(1.0, 1.3), focus=(560, 700))
bq = [T('उन्होंने मक्के की छोटी'), T('बीच में रखी करारी'), T('टिंकू ने ऊपर रखा'), T('और रानी ने डाली'), T('फिर ऊपर से एक और')]
S(bq[0] - .2, CHP100, X(TINKU, 1500, G, .6, face=-.3, mouth='smile', arms=('present', 'down')), X(RANI, 1660, G, .6, face=-.3, mouth='smile', arms=('present', 'down')),
  X(CHAMPA, 450, G, .85, face=.3, mouth='smile', arms=('present', 'down')), after=build_desi(bq, 960, 880, 2.6), push=(1.0, 1.04))
S(T('तैयार था, अम्मा का') - .2, CHP100, after=many(lambda c, t: (c.drawCircle(960, 760, 300, fp('#FFF4B8', 120, blur=40)), burger(c, 960, 900, 3.0, desi=True)),
  flash(T('तैयार था, अम्मा का'), .4)), push=(1.0, 1.06), focus=(960, 760))
S(T('अम्मा ने ठेले पर लिखा') - .2, CHP100, X(CHAMPA, 430, G, .85, face=.3, mouth='smile', arms=('gesture', 'down'),
  fx=lambda c, x, y, s, t: thela(c, x, y, 1.0, t, sign=TH10 if t > T('देसी बर्गर, सिर्फ़ दस') - .2 else None)),
  seth(face=-.3, eyes='wide', mouth='o'), after=many(counter, flash(T('देसी बर्गर, सिर्फ़ दस') - .2, .3)), push=(1.0, 1.15), focus=(500, 750))
S(T('पहला बर्गर खाया रामू') - .2, CHP100, amma(face=.3, mouth='smile'), X(FARMER, 900, G, .85, face=-.3, mouth='smile', arms=('present', 'down'), carry=hold_burger), after=counter)
S(T('एक कौर, और रामू') - .2, CHP100, X(FARMER, 960, 1300, 1.5, face=0, eyes='closed', mouth='open', sparkle=1, arms=('down', 'chin'),
  talk=[sp('वाह अम्मा, ऐसा स्वाद', 'कभी नहीं चखा')]), focus=(960, 540),
  bubbles=[B('वाह अम्मा! ऐसा स्वाद!', 960, 150, T('वाह अम्मा, ऐसा स्वाद'), E('कभी नहीं चखा') + .8)])

# =================================================================== 3. the seth is jealous
QUEUE = ((FARMER, 760, .85), (WOMAN, 920, .85), (OLD_MAN, 1080, .85), (GOLU, 1210, .6), (PINKI, 1310, .6), (MILKMAN, 1450, .85))
S(CH('सेठ जी की जलन') + 1.4, VIL, amma(face=.3, mouth='smile', arms=('present', 'down')),
  *[X(sp_, x, G, s_, face=-.3, mouth='smile') for sp_, x, s_ in QUEUE], push=(1.0, 1.05))
S(T('अम्मा के ठेले पर लंबी') - .2, VIL, amma(face=.3, mouth='open', arms=('down', 'present'), carry=hold_burger_r),
  *[X(sp_, x, G, s_, face=-.3, mouth='smile', move=(T('अम्मा के ठेले पर लंबी') + d, T('अम्मा के ठेले पर लंबी') + d + 2.2, x + 800, x)) for (sp_, x, s_), d in zip(QUEUE, (0, .2, .4, .6, .8, 1.0))])
S(T('कोई दो बर्गर माँगता') - .2, VIL, amma(face=.3, mouth='smile', arms=('down', 'present'), carry=hold_burger_r),
  X(FARMER, 760, G, .85, face=-.3, mouth='open', arms=('gesture', 'down'), talk=[sp('कोई दो बर्गर माँगता')]),
  X(WOMAN, 920, G, .85, face=-.3, mouth='open', arms=('gesture', 'down'), talk=[sp('कोई चार')]),
  bubbles=[B('दो बर्गर!', 760, 330, T('कोई दो बर्गर माँगता'), E('कोई दो बर्गर माँगता') + .5), B('चार!', 1050, 330, T('कोई चार'), E('कोई चार') + .7)])
S(T('और चमन बर्गर पैलेस? वहाँ') - .2, CHP100, seth(face=-.3, eyes='half', mouth='flat', brow_tilt=1, arms=('chin', 'down')), after=many(counter, cat_nap), push=(1.0, 1.08), focus=(1100, 700))
S(T('सेठ जी ने अपना चश्मा') - .2, CHP100,
  X(CHAMAN_NOSHADES, 1300, 1320, 1.6, face=-.1, mouth='flat', brow=1, brow_tilt=-1, arms=('chin', 'hip'), talk=[sp('मेरे सौ रुपये वाले', 'हो ही नहीं सकता')]),
  focus=(1300, 540), after=lambda c, t: chashma(c, 760, 860, 1.3),
  bubbles=[B('दस रुपये का बर्गर?', 1100, 150, T('दस रुपये का बर्गर?'), E('दस रुपये का बर्गर?') + .5),
           B('ऐसा हो ही नहीं सकता!', 1100, 150, T('ऐसा हो ही नहीं सकता'), E('हो ही नहीं सकता') + .9)])
S(T('तभी सरपंच जी ढोल लेकर') - .2, CHP100, X(SARPANCH, 900, G, .9, face=.2, mouth='open', arms=('gesture', 'down'), carry=hold_dhol,
  talk=[(T('सुनो सुनो'), E('गाँव की दावत होगी'))], move=(T('तभी सरपंच जी ढोल लेकर'), T('तभी सरपंच जी ढोल लेकर') + 2.0, 300, 900)),
  seth(face=-.3, eyes='wide', mouth='o'), amma(330, face=.3, mouth='smile'), after=counter,
  bubbles=[B('पोते का पहला जन्मदिन!', 900, 300, T('कल मेरे पोते का'), E('पहला जन्मदिन है') + .4),
           B('पूरे गाँव की दावत!', 900, 300, T('पूरे गाँव की दावत'), E('गाँव की दावत होगी') + .8)])
S(T('सेठ जी लपककर आगे') - .2, CHP100, X(SARPANCH, 700, G, .9, face=.3, mouth='smile', carry=hold_dhol),
  X(CHAMAN, 1050, G, .9, face=-.3, mouth='open', arms=('gesture', 'hip'), move=(T('सेठ जी लपककर आगे'), T('सेठ जी लपककर आगे') + 1.6, 1500, 1050),
    talk=[sp('सरपंच जी, दावत में', 'शहर से मँगवाऊँगा')]),
  bubbles=[B('सौ बर्गर मैं बनाऊँगा!', 1050, 300, T('दावत में सौ बर्गर'), E('मैं बनाऊँगा') + .4),
           B('असली शहर के बन!', 1050, 300, T('असली शहर के बन'), E('शहर से मँगवाऊँगा') + .7)])
S(T('सरपंच जी बोले, ठीक है') - .2, CHP100, X(SARPANCH, 700, G, .9, face=.3, mouth='smile', arms=('gesture', 'down'), carry=hold_dhol,
  talk=[sp('ठीक है सेठ जी', 'कल शाम तक सौ बर्गर')]), X(CHAMAN, 1050, G, .9, face=-.3, mouth='smirk', arms=('hip', 'hip')),
  bubbles=[B('कल शाम तक, सौ बर्गर.', 700, 300, T('कल शाम तक'), E('कल शाम तक सौ बर्गर') + .7)])
S(T('सेठ जी ने अम्मा की तरफ़') - .2, CHP100, amma(face=.3, mouth='smile'), X(CHAMAN, 1100, G, .9, face=-.6, mouth='smirk', brow_tilt=-1, arms=('chin', 'hip'), sparkle=1),
  push=(1.0, 1.08), focus=(800, 600))

# =================================================================== 4. buns become balls
S(CH('बन बन गए गेंद') + 1.4, FOG, push=(1.0, 1.06))
S(T('इतना घना, कि हाथ') - .2, lambda c, t: (village(c, t), kohra(c, t, 200)), X(FARMER, 960, G, .85, face=0, eyes='half', mouth='o', arms=('push', 'push')), push=(1.0, 1.06))
S(T('तभी सेठ जी का फ़ोन') - .2, FOG, X(CHAMAN, 1100, G, .9, face=-.2, eyes='wide', mouth='o', arms=('present', 'down'), carry=ring_phone))
S(T('सेठ जी, बन वाली गाड़ी') - .2, truck_fog,
  bubbles=[B('बन वाली गाड़ी कोहरे में फँस गई!', 960, 200, T('सेठ जी, बन वाली गाड़ी'), E('कोहरे में फँस गई है') + .4, tail=(0, 1)),
           B('आज बन नहीं आ पाएँगे!', 960, 200, T('आज बन नहीं आ'), E('बन नहीं आ पाएँगे') + .7, tail=(0, 1))])
S(T('सेठ जी के हाथ से फ़ोन') - .2, FOG, X(CHAMAN, 960, 1320, 1.6, face=0, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'),
  talk=[sp('अब क्या करूँ', 'शाम तक सौ बर्गर')]), focus=(960, 540),
  bubbles=[B('अब क्या करूँ?', 960, 150, T('अब क्या करूँ'), E('शाम तक सौ बर्गर') + .7)])
S(T('सेठ जी ने सोचा, बन बनाना') - .2, seth_kitchen, X(CHAMAN_NOSHADES, 800, G, .9, face=.2, mouth='smirk', arms=('chin', 'hip'),
  talk=[sp('बन बनाना कौन सा', 'मुश्किल है')]), bubbles=[B('कौन सा मुश्किल है?', 800, 330, T('बन बनाना कौन सा'), E('मुश्किल है') + .7)])
S(T('उन्होंने आटा लिया') - .2, seth_kitchen, X(CHAMAN_NOSHADES, 700, G, .9, face=.2, mouth='open', arms=('present', 'present')),
  after=lambda c, t: (work_table(c, 700, G), aata_parat(c, 700, G - 300), lota(c, 900, G - 300, 1.0, t)), push=(1.0, 1.08), focus=(700, 650))
def rush_kitchen(c, t):
    work_table(c, 700, G); aata_parat(c, 700, G - 300)
    t0 = T('सीधा भट्ठी में डाल')
    if t > t0: bun_tray(c, lerp(1100, 1500, K(t, t0, 1.2)), lerp(G - 300, 820, K(t, t0, 1.2)), .7)
S(T('न ठीक से आटा गूँधा') - .2, seth_kitchen, X(CHAMAN_NOSHADES, 1000, G, .9, face=.4, mouth='smirk', arms=('present', 'present'),
  move=(T('सीधा भट्ठी में डाल'), T('सीधा भट्ठी में डाल') + 1.2, 800, 1150)), after=rush_kitchen)
S(T('थोड़ी देर बाद बन निकले') - .2, seth_kitchen, after=lambda c, t: (work_table(c, 960, G), bun_tray(c, 960, G - 300, 1.6)), push=(1.0, 1.25), focus=(960, 700))
tb2 = T('टप्पा! टप्पा! टप्पा!')
S(T('सेठ जी ने एक बन उठाया') - .2, seth_kitchen, X(CHAMAN_NOSHADES, 700, G, .9, face=.3, eyes='wide', mouth='o', brow=1, arms=('down', 'present'),
  carry=lambda c, x, y, s, t: burger(c, x + 208 * s, y - 338 * s, .5, stone=True) if t < T('और वो हाथ से फिसल') + .3 else None),
  after=many(bouncer(T('और वो हाथ से फिसल') + .3, 890, 1900, G, 700, 3.6, 3), bounce_words(tb2 - .1)))
S(T('बन उछलकर दुकान से बाहर') - .2, CHP100, after=bouncer(T('बन उछलकर दुकान से बाहर') - .2, 1400, 300, G, 400, 2.4, 3))
tc2 = T('टिंकू ने बन हवा में')
S(T('बाहर टिंकू और रानी खेल') - .2, VIL, X(RANI, 1100, G, .6, face=-.3, mouth='open', hop=True),
  X(TINKU, 800, G, .6, face=.3, eyes='wide', mouth='open', arms=('down', 'hat'), lift=lambda t: G - 160 * math.sin(math.pi * K(t, tc2, .9)),
    carry=lambda c, x, y, s, t: burger(c, x + 90 * s, y - 760 * s, .6, stone=True) if t > tc2 + .45 else None),
  after=lambda c, t: burger(c, lerp(1900, 860, K(t, tc2 - .5, .95)), lerp(400, G - 500, K(t, tc2 - .5, .95)), .6, stone=True, rot=t * 400) if tc2 - .5 < t < tc2 + .45 else None,
  bubbles=[B('आउट!', 800, 200, T('और चिल्लाया, आउट', 2), E('और चिल्लाया, आउट', 2) + .9)])
S(T('रानी हँसते हँसते बोली') - .2, CHP100, X(RANI, 900, G, .6, face=.3, eyes='closed', mouth='open', arms=('gesture', 'down'), talk=[sp('सेठ जी, ये बन है', 'या गेंद')]),
  X(TINKU, 700, G, .6, face=.3, mouth='open', carry=hold_bun), seth(CHAMAN_NOSHADES, face=-.3, eyes='wide', mouth='o', brow=1), after=counter,
  bubbles=[B('ये बन है या गेंद?', 900, 380, T('सेठ जी, ये बन है'), E('या गेंद') + 1.0)])

# =================================================================== 5. made together
ts = CH('मिलकर बना स्वाद') + 1.4
S(ts, CHP100, X(CHAMAN_NOSHADES, 1300, G, .9, face=-.3, eyes='half', mouth='flat', brow_tilt=1, arms=('chin', 'down'), lift=lambda t: G + 40 * ease(K(t, ts + .3, .3))),
  before=chair_bench, push=(1.0, 1.1), focus=(1300, 620))
S(T('धीरे से बोले') - .2, CHP100, X(CHAMAN_NOSHADES, 960, 1320, 1.6, face=0, eyes='half', mouth='flat', brow_tilt=1, arms=('chin', 'down'),
  talk=[sp('अब दावत का क्या', 'मुझ पर हँसेगा')]), focus=(960, 540),
  bubbles=[B('अब दावत का क्या होगा?', 960, 150, T('अब दावत का क्या'), E('अब दावत का क्या होगा') + .8)])
S(T('तभी चंपा अम्मा आईं') - .2, CHP100, X(CHAMAN_NOSHADES, 1300, G + 40, .9, face=-.3, eyes='wide', mouth='o'),
  X(CHAMPA, 900, G, .85, face=.3, mouth='smile', arms=('gesture', 'down'), move=(T('तभी चंपा अम्मा आईं'), T('तभी चंपा अम्मा आईं') + 2.0, 300, 900),
    talk=[sp('घबराओ मत बेटा', 'मिलकर बनाएँगे')]), before=chair_bench,
  bubbles=[B('घबराओ मत बेटा!', 900, 330, T('घबराओ मत बेटा'), E('घबराओ मत बेटा') + .6), B('मिलकर बनाएँगे!', 900, 330, T('हम सब मिलकर'), E('मिलकर बनाएँगे') + 1.4)])
S(T('सेठ जी की आँखें भर आईं') - .2, CHP100, X(CHAMAN_NOSHADES, 960, 1320, 1.6, face=0, eyes='half', mouth='flat', brow_tilt=1, arms=('chin', 'down'),
  cry=T('सेठ जी की आँखें भर आईं') + .4, talk=[sp('अम्मा, मैंने आपके', 'मेरी मदद करेंगी')]), focus=(960, 540),
  bubbles=[B('फिर भी मेरी मदद?', 960, 150, T('और आप फिर भी'), E('मेरी मदद करेंगी') + .8)])
S(T('अम्मा मुस्कुराईं. बेटा, खाना') - .2, CHP100, X(CHAMPA, 760, 1300, 1.5, face=.1, mouth='smile', arms=('present', 'down'),
  talk=[sp('बेटा, खाना किसी का', 'भरने के लिए होता है')]), focus=(760, 540),
  bubbles=[B('खाना तो सबका पेट भरने के लिए है', 960, 150, T('खाना तो सबका पेट'), E('भरने के लिए होता है') + 1.0)])
tw_ = [T('अम्मा ने रोटियाँ सेंकीं'), T('सेठ जी ने कोट उतारा'), T('टिंकू ने प्याज़ टमाटर'), T('और रानी ने चटनी लगाई')]
def team_line(c, t):
    party_table(c, 200, 1720, G, n=min(9, int(max(0, t - tw_[0]) * 1.2)))
S(T('फिर तो जैसे मेला लग गया') - .2, CHP100,
  X(CHAMPA, 350, G - 250, .85, face=.3, mouth='smile', arms=('present', 'down')),
  X(CHAMAN_SHIRT, 750, G - 250, .9, face=.3, mouth='smile', arms=('present', 'down')),
  X(TINKU, 1150, G - 250, .6, face=-.2, mouth='open', arms=('present', 'down')), X(RANI, 1450, G - 250, .6, face=-.3, mouth='open', arms=('present', 'down')),
  after=team_line, push=(1.0, 1.04))
S(T('शाम तक तैयार थे, पूरे') - .2, pandal, after=many(lambda c, t: (party_table(c, 60, 1860, G, 9), party_table(c, 260, 1660, G + 70, 7)),
  flash(T('शाम तक तैयार थे, पूरे'), .4)), push=(1.0, 1.06), focus=(960, 800))

# =================================================================== 6. party and the new board
GUESTS = ((FARMER, 300, .85), (WOMAN, 480, .85), (GOLU, 640, .6), (PINKI, 760, .6), (OLD_MAN, 1180, .85), (TINKU, 1340, .6), (RANI, 1460, .6), (MILKMAN, 1640, .85))
S(CH('दावत और नया बोर्ड') + 1.4, pandal, *[X(sp_, x, G, s_, face=.2 if x < 960 else -.2, mouth='smile', carry=eat_burger if s_ > .7 else None) for sp_, x, s_ in GUESTS],
  X(SARPANCH, 960, G, .9, face=0, mouth='smile'), push=(1.0, 1.05))
S(T('सरपंच जी ने दूसरा बर्गर') - .2, pandal, X(SARPANCH, 960, 1300, 1.5, face=0, eyes='closed', mouth='open', sparkle=1, arms=('present', 'down'), carry=hold_burger,
  talk=[sp('वाह! ऐसा बर्गर', 'भी नहीं मिलता')]), focus=(960, 540),
  bubbles=[B('शहर में भी नहीं मिलता!', 960, 150, T('ऐसा बर्गर तो शहर'), E('भी नहीं मिलता') + .9)])
S(T('सेठ जी ने सबके सामने') - .2, pandal, X(CHAMAN_SHIRT, 960, G, .9, face=0, eyes='half', mouth='smile', arms=('hold', 'hold'),
  talk=[sp('मैंने गाँव के खाने', 'तो यहीं है')]), *[X(sp_, x, G, s_, face=.3 if x < 960 else -.3, mouth='smile') for sp_, x, s_ in GUESTS if abs(x - 960) > 250],
  X(CHAMPA, 1180, G, .85, face=-.3, mouth='smile'),
  bubbles=[B('असली स्वाद तो यहीं है.', 960, 300, T('आज पता चला'), E('तो यहीं है') + .9)])
tnb = T('उस पर लिखा था, चमन')
S(T('अगले दिन चौपाल पर एक नया') - .2, lambda c, t: chaupal_day(c, t, rate=None, name='चमन-चंपा देसी बर्गर'),
  after=many(appear(tnb - .1, lambda c, t: sign_board(c, 1640, 520, 'देसी बर्गर ₹20', sub='बच्चों के जन्मदिन पर एक मुफ़्त' if t > T('और नीचे छोटे अक्षरों') else None, s=.62, col='#9FD88A')),
             flash(tnb - .1, .3), counter), push=(1.0, 1.08), focus=(1550, 500))
S(T('अब सेठ जी कोट नहीं') - .2, CHPNEW, X(CHAMAN_KURTA, 1450, G, .9, face=-.3, mouth='smile', arms=('present', 'down'), carry=hold_burger),
  X(CHAMPA, 1700, G, .85, face=-.4, mouth='smile'), after=counter)
def cricket(c, t):
    t0 = T('उनसे टिंकू और रानी आज भी'); k = ((t - t0) % 2.0) / 2.0
    x = lerp(1250, 830, k); y = G - 300 - 120 * math.sin(math.pi * k)
    burger(c, x, y, .5, stone=True, rot=t * 300)
S(T('और वो पत्थर वाले बन') - .2, VIL, X(TINKU, 700, G, .6, face=.4, mouth='open', arms=('down', 'present'), carry=lambda c, x, y, s, t: bat(c, x + 208 * s, y - 338 * s, 1.0, -40 + 30 * math.sin(t * 3))),
  X(RANI, 1350, G, .6, face=-.4, mouth='open', arms=('gesture', 'down')), after=cricket, push=(1.0, 1.06))

# =================================================================== 7. lessons
S(CH('कहानी की सीख') + 1.4, CHPNEW, X(CHAMAN_KURTA, 1450, G, .9, face=-.3, mouth='smile'), amma(430, face=.3, mouth='smile'),
  X(TINKU, 800, G, .6, face=.3, mouth='smile'), X(RANI, 940, G, .6, face=.2, mouth='smile'), after=counter)
S(T('इस कहानी की पहली सीख') - .2, CHP100, X(CHAMAN, 1300, G, .9, face=-.4, mouth='flat', brow_tilt=-1, arms=('gesture', 'hip')), amma(430, face=.3, mouth='smile'), push=(1.0, 1.06))
S(T('दूसरी सीख') - .2, CHP100, seth(CHAMAN_NOSHADES, face=-.3, eyes='half', mouth='flat', brow_tilt=1, arms=('chin', 'down')), after=many(counter, cat_nap), push=(1.0, 1.08), focus=(1100, 700))
S(T('और तीसरी सीख') - .2, pandal, after=lambda c, t: party_table(c, 60, 1860, G, 9),
  *[X(sp_, x, G - 260, s_, face=.2, mouth='smile') for sp_, x, s_ in ((CHAMPA, 500, .85), (CHAMAN_SHIRT, 800, .9), (TINKU, 1100, .6), (RANI, 1300, .6))])
S(T('और हाँ, चूल्हा और भट्ठी') - .2, CHP100, amma(430, face=.3, mouth='smile', arms=('present', 'down')), X(TINKU, 900, G, .6, face=-.3, mouth='smile'),
  X(RANI, 1040, G, .6, face=-.3, mouth='smile'), after=counter)
S(T('ये एक नई कहानी है') - .2, CHPNEW, X(CHAMAN_KURTA, 1450, G, .9, face=-.3, mouth='smile'), amma(430, face=.3, mouth='smile'),
  X(TINKU, 800, G, .6, face=.3, mouth='smile'), X(RANI, 940, G, .6, face=.2, mouth='smile'), after=counter)
S(T('अब तुम बताओ') - .2, CHPNEW, X(RANI, 960, 1250, 1.25, face=.1, arms=('down', 'present'), talk=[sp('अब तुम बताओ', 'ज़रूर बताना')], carry=hold_burger_r), push=(1.0, 1.05))
S(T('ऐसी ही और कहानियों') - .2, CHPNEW, X(CHAMAN_KURTA, 1450, G, .9, face=-.3, mouth='smile', arms=('present', 'down'), carry=hold_burger),
  amma(430, face=.3, mouth='smile'), X(TINKU, 800, G, .6, face=.3, mouth='smile'), X(RANI, 940, G, .6, face=.2, mouth='smile'), after=counter, push=(1.0, 1.04))


@doc.screen
def words(c, t):
    note(c, t, .5, T('टिंकू ने हवा में पकड़ा') - .3, 'एक नई कहानी')
    title_card(c, t, T('आज की कहानी है') + .6, CH('शहर वाले सेठ जी') - .2, 'आज की कहानी', 'गाँव में बर्गर')
    statement(c, t, T('सेठ जी बरसों शहर में') + .2, T('चौपाल के पास उन्होंने') - .3, 'शहर से लौटे सेठ जी', y=200, size=86)
    statement(c, t, T('बस फिर क्या था') + .1, T('अम्मा के ठेले पर लंबी') - .3, 'पूरे गाँव में बात फैल गई!', y=200, size=80)
    statement(c, t, T('और चमन बर्गर पैलेस? वहाँ') + .3, T('सेठ जी ने अपना चश्मा') - .3, 'अकेले सेठ जी... और एक बिल्ली', y=200, size=74)
    statement(c, t, T('न ठीक से आटा गूँधा') + .2, T('सीधा भट्ठी में डाल') - .2, 'जल्दी जल्दी... गड़बड़!', y=200, size=86)
    statement(c, t, T('थोड़ी देर बाद बन निकले') + .3, T('सेठ जी ने एक बन उठाया') - .3, 'पत्थर जैसे बन!', y=200, size=96)
    statement(c, t, T('उनका सारा घमंड हवा') - .1, T('धीरे से बोले') - .3, 'घमंड हवा हो गया', y=200, size=86)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'किसी के खाने का मज़ाक मत उड़ाओ', y=200, size=70)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'घमंड करने वाला अकेला रह जाता है', y=200, size=68)
    statement(c, t, T('और तीसरी सीख') + .2, T('और हाँ, चूल्हा और भट्ठी') - .3, 'मिलकर करो, सब आसान', y=200, size=80)
    statement(c, t, T('और हाँ, चूल्हा और भट्ठी') + .2, T('ये एक नई कहानी है') - .3, 'चूल्हा और भट्ठी', sub='बड़ों का काम है', y=200, size=80)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'तुम्हारे देसी बर्गर में क्या?', sub='मम्मी पापा को बताइए', y=200, size=76)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('सेठ जी ने एक बन उठाया'), T('रानी हँसते हँसते बोली') + 1)],
                  hits=[T('टप्पा, टप्पा, टप्पा'), T('एक बर्गर सौ रुपये'), T('तैयार था, अम्मा का'), T('टप्पा! टप्पा! टप्पा!'), T('और चिल्लाया, आउट', 2), T('शाम तक तैयार थे, पूरे')],
                  drops=[(T('तभी सेठ जी का फ़ोन') - .2, T('तभी सेठ जी का फ़ोन') + 1.5)])
doc.render(6)
film.main()
