"""जादुई कढ़ाई — original kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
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
    'बिट्टू का छोटा ठेला': 'चंदनपुर गाँव', 'ठंडी शाम का मेहमान': 'दिसंबर की एक शाम', 'कढ़ाई का जादू': 'कभी ख़त्म न होने वाले पकौड़े',
    'सेठानी का लालच': 'एक झूठी पूजा', 'भागते पकौड़े': 'टप, टप, टप!', 'गरम पकौड़ा': 'दिल गरम होना चाहिए', 'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
G = 1010

# ---------------------------------------------------------------- scene builder (from the 2026-12-09 template)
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
def pop(t0, txt, x, y, size=90, col='#D94F4A', dur=1.0):
    def f(c, t):
        if t0 <= t <= t0 + dur:
            dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
    return f
def taps(t0, xs=(520, 960, 1400), ys=(300, 260, 300), gap=.45):
    return many(*[pop(t0 + gap * i, 'टप!', x, y, 96) for i, (x, y) in enumerate(zip(xs, ys))])
def sparkles(x, y, r=150):
    def f(c, t):
        for k in range(7):
            a = t * 1.4 + k * .9; sx_, sy_ = x + r * math.cos(a), y + r * .6 * math.sin(a * 1.3)
            c.drawLine(sx_ - 12, sy_, sx_ + 12, sy_, ink(3.5, '#FFF2A0')); c.drawLine(sx_, sy_ - 12, sx_, sy_ + 12, ink(3.5, '#FFF2A0'))
    return f
def thought(fn):
    def f(c, t):
        circ(c, 1450, 300, 190, '#FFFDF6', 5); circ(c, 1230, 470, 26, '#FFFDF6', 3); circ(c, 1180, 540, 16, '#FFFDF6', 3); fn(c, t)
    return f

# ---------------------------------------------------------------- sets, cast helpers, carries
CHN = lambda c, t: chandanpur(c, t)
CHN_FREE = lambda c, t: chandanpur(c, t, rate=None, board='आज बच्चों के लिए मुफ़्त जलेबी')
EVE = chandanpur_eve
def KIT(c, t): sethani_rasoi(c, t)
def LANE(c, t): village_lane(c, t)
def LANE_HAY(c, t): village_lane(c, t); bhusa_heap(c, 1250, 870, 1.0)
def counter(c, t): mithai_counter(c, t)
def counter_empty(c, t): mithai_counter(c, t, empty=True)

def maa(x=430, magic=False, n=6, hop=0.0, sign='पकौड़े ₹5', **kw):
    return X(BITTU_MAA, x, G, .85, fx=lambda c, x_, y, s, t: pakoda_thela(c, x_, y, 1.0, t, sign=sign, magic=magic, n=n, hop=hop), **kw)
def bittu(x=800, **kw): return X(BITTU, x, G, .6, **kw)
def dhan(spec=DHANWANTI, x=1500, **kw): return X(spec, x, G, .9, **kw)
def baba(x=1000, spec=JADU_BABA, **kw): return X(spec, x, G, .85, **kw)

def dona_r(c, x, y, s, t): dona(c, x + 208 * s, y - 330 * s, .9 * s / .6)
def dona_l(c, x, y, s, t): dona(c, x - 208 * s, y - 330 * s, .9 * s / .6)
def dona_eat(c, x, y, s, t): dona(c, x + 60 * s, y - 300 * s, .8 * s / .6)
def kadhai_r(c, x, y, s, t): kadhai(c, x + 208 * s, y - 320 * s, .55 * s / .85, t, n=0, glow=True, oil=False)
def kadhai_l(c, x, y, s, t): kadhai(c, x - 208 * s, y - 320 * s, .55 * s / .85, t, n=0, glow=True, oil=False)
def tokra_l(c, x, y, s, t, n=0): tokra(c, x - 230 * s, y - 250 * s, .5 * s / .9, n=n)
def jalebi_r(c, x, y, s, t): jalebi_tray(c, x + 208 * s, y - 320 * s, .5)

def fly_out(t0, x0=960, y0=G - 360, x1=1580, y1=420, n=6, gap=.35, dur=1.1):
    """pakodas leaping one by one out of the kadhai, up and out through the window"""
    def f(c, t):
        for i in range(n):
            k = (t - t0 - i * gap) / dur
            if 0 <= k <= 1:
                x = lerp(x0 + (i % 3 - 1) * 40, x1, k); y = lerp(y0, y1, k) - 260 * math.sin(math.pi * k)
                pakoda(c, x, y, 1.3, rot=k * 540, face=True)
    return f
def runaway(t0, x0=-100, x1=2100, ground=G - 40, n=6, dur=4.5, gap=.3, s=1.3):
    return many(*[(lambda i: (lambda c, t: hopping_pakoda(c, x0, x1, ground + (i % 2) * 30, t, t0 + i * gap, dur, 170, 5, s, i)))(i) for i in range(n)])
def lane_y(x): return 800 + 60 * x / 1920 + 180
def lane_pakodas(t0, x0=200, x1=2200, n=6, dur=4.0, over=None):
    """pakodas hopping along the sloping lane (over=(x, h): a big leap over the haystack there)"""
    def f(c, t):
        for i in range(n):
            u = (t - t0 - i * .28) / dur
            if u < 0: continue
            u = min(1, u); x = lerp(x0, x1, u); ph = (u * 6) % 1
            hh = 150
            if over and abs(x - over[0]) < 260: hh = over[1]; ph = (x - over[0] + 260) / 520
            y = lane_y(x) - 20 - hh * math.sin(math.pi * ph) + (i % 2) * 24
            pakoda(c, x, y, 1.2, rot=t * 300 + i * 50, face=True)
    return f

# =================================================================== cold open (the runaway pakodas)
t0 = T('सेठानी धनवंती की कढ़ाई से')
S(0, KIT, X(DHANWANTI, 560, G, .9, face=.3, eyes='wide', mouth='o', brow=1, arms=('hat', 'present')),
  after=many(lambda c, t: sethani_stove(c, 960, G, 1.0, t, n=5, hop=1.0), lambda c, t: tokra(c, 1200, G, .9, 8, t, hop=1.0),
             fly_out(T('पकौड़े उछले') + .2, n=7), pop(T('और खिड़की से बाहर') + .3, 'कूद गए!', 1580, 170, 90)), push=(1.0, 1.04))
tt = T('टप, टप, टप')
S(tt - .2, LANE, after=many(lane_pakodas(tt - .2, -100, 2100, 7, 4.5), taps(tt)))
tr = T('और पीछे पीछे भाग')
S(tr - .2, LANE, X(DHANWANTI, 900, G - 40, .9, face=.5, eyes='wide', mouth='open', brow=1, arms=('present', 'present'), move=(tr - .2, tr + 4.5, 200, 1300),
  carry=lambda c, x, y, s, t: tokra(c, x + 208 * s, y - 250 * s, .55, n=0)), after=lane_pakodas(tr - 1.0, 500, 2300, 6, 4.5))
S(T('रुको! मेरे पकौड़े') - .2, LANE, X(DHANWANTI, 960, 1320, 1.6, face=.2, eyes='wide', mouth='open', brow=1, arms=('present', 'hat'),
  talk=[sp('रुको! मेरे पकौड़े', 'पकौड़े, रुको')]), focus=(960, 540),
  bubbles=[B('रुको! मेरे पकौड़े, रुको!', 960, 150, T('रुको! मेरे पकौड़े'), E('पकौड़े, रुको') + .8)])
S(T('पर पकौड़े रुके नहीं') - .2, LANE, after=lane_pakodas(T('पर पकौड़े रुके नहीं') - .2, 300, 2300, 5, 3.0))
def big_pakoda(c, t):
    c.drawCircle(960, 560, 260, fp('#FFE08A', 70, blur=40))
    pakoda(c, 960, 560 - 60 * abs(math.sin(t * 4)), 5.0, rot=8 * math.sin(t * 3), face=True)
    dtext(c, '?', 1300, 380 + 10 * math.sin(t * 5), 180, SERIF, '#3A7EC8', 'center', 255, wght=700)
S(T('आख़िर पकौड़े भाग क्यों') - .2, LANE, after=big_pakoda, push=(1.0, 1.04))
S(T('आज की कहानी है') - .2, CHN, maa(magic=True, face=.3, mouth='smile'), bittu(face=.2, mouth='smile', carry=dona_r),
  dhan(face=-.3, mouth='smirk', arms=('hip', 'hip')), after=counter, push=(1.0, 1.04))

# =================================================================== 1. Bittu's little cart
S(CH('बिट्टू का छोटा ठेला') + 1.4, CHN, maa(face=.3, mouth='smile'), bittu(face=.2, mouth='smile'),
  X(FARMER, 1080, G, .85, face=-.3, mouth='smile'), dhan(face=-.3, mouth='flat'), after=counter, push=(1.0, 1.06), focus=(700, 600))
S(T('ठेला था बिट्टू और') - .2, CHN, maa(face=.3, mouth='smile', arms=('present', 'down')),
  bittu(face=-.2, mouth='smile', arms=('down', 'present'), move=(T('ठेला था बिट्टू और'), T('ठेला था बिट्टू और') + 1.6, 1200, 800)),
  push=(1.0, 1.25), focus=(600, 700))
S(T('माँ चूल्हे पर गरम गरम') - .2, CHN, maa(face=.3, mouth='smile', arms=('present', 'down')), bittu(face=.2, mouth='smile'),
  push=(1.15, 1.45), focus=(560, 720))
S(T('और बिट्टू दोने में') - .2, CHN, maa(face=.3, mouth='smile'), bittu(face=.4, mouth='open', arms=('down', 'present'), carry=dona_r),
  X(FARMER, 1100, G, .85, face=-.3, mouth='smile', arms=('present', 'down')), push=(1.0, 1.1), focus=(800, 650))
S(T('एक दोना, सिर्फ़ पाँच') - .2, CHN, maa(face=.3, mouth='smile'), after=flash(T('एक दोना, सिर्फ़ पाँच') - .1, .3), push=(1.3, 1.5), focus=(430, 860))
S(T('कमाई थोड़ी थी') - .2, CHN, maa(face=.3, eyes='closed', mouth='open'), bittu(face=-.2, eyes='closed', mouth='open', arms=('present', 'down')),
  push=(1.05, 1.2), focus=(600, 650))
S(T('ठेले के ठीक सामने') - .2, CHN, after=counter_empty, push=(1.0, 1.25), focus=(1500, 450))
S(T('उसकी मालकिन थीं') - .2, CHN, dhan(face=-.2, mouth='smirk', arms=('hip', 'hip'), move=(T('उसकी मालकिन थीं'), T('उसकी मालकिन थीं') + 1.8, 2100, 1500)),
  after=counter, push=(1.0, 1.1), focus=(1500, 600))
S(T('गले में मोतियों की') - .2, CHN, X(DHANWANTI, 1300, 1320, 1.6, face=-.2, eyes='half', mouth='smirk', brow_tilt=-1, arms=('hip', 'chin'), sparkle=1),
  after=lambda c, t: coin_pile(c, 760, 1000, 1.3), focus=(1300, 540))
S(T('उनकी दुकान पर पकौड़ों') - .2, CHN, dhan(face=-.3, mouth='smirk', arms=('gesture', 'hip')),
  after=many(counter, flash(T('पचास रुपये की') - .1, .3)), push=(1.05, 1.3), focus=(1560, 560))
S(T('सेठानी जी रोज़ बिट्टू') - .2, CHN, X(DHANWANTI, 1300, 1320, 1.6, face=-.4, mouth='flat', brow=1, brow_tilt=-1, arms=('gesture', 'hip'),
  talk=[sp('अरे, फटा ठेला', 'कौन खाएगा')]), focus=(1300, 540),
  bubbles=[B('फटा ठेला, ठंडे पकौड़े!', 1100, 150, T('अरे, फटा ठेला'), E('और ठंडे पकौड़े') + .4),
           B('इनको कौन खाएगा?', 1100, 150, T('इनको कौन खाएगा'), E('इनको कौन खाएगा') + .8)])
S(T('बिट्टू कुछ नहीं बोलता') - .2, CHN, X(BITTU, 960, 1250, 1.25, face=.1, mouth='smile', arms=('down', 'down')), focus=(960, 600))

# =================================================================== 2. the guest on a cold evening
S(CH('ठंडी शाम का मेहमान') + 1.4, EVE, maa(face=.3, mouth='smile', n=4), bittu(face=.2, mouth='smile'), dhan(face=-.3, mouth='flat'),
  after=counter, push=(1.0, 1.06))
tb = T('चौपाल पर एक बूढ़े बाबा')
S(tb - .2, EVE, baba(1000, face=.2, eyes='half', mouth='flat', shiver=True, move=(tb, tb + 2.6, -200, 1000)),
  maa(face=.3, mouth='smile', n=4), after=counter, push=(1.0, 1.06))
S(T('पतली सी धोती') - .2, EVE, X(JADU_BABA, 960, 1300, 1.5, face=0, eyes='half', mouth='flat', brow_tilt=1, arms=('hold', 'hold'), shiver=True),
  after=lambda c, t: _mist(c, t, 900, 40), focus=(960, 540))
S(T('बाबा पहले सेठानी जी की') - .2, EVE, baba(1060, face=.4, eyes='half', mouth='flat', shiver=True, arms=('present', 'down'),
  talk=[sp('बेटी, बहुत भूख', 'खाने को मिलेगा')]), dhan(face=-.3, mouth='flat', brow_tilt=-1), after=counter,
  bubbles=[B('बेटी, बहुत भूख लगी है.', 1000, 300, T('बेटी, बहुत भूख'), E('बहुत भूख लगी है') + .4),
           B('कुछ खाने को मिलेगा?', 1000, 300, T('कुछ खाने को मिलेगा'), E('खाने को मिलेगा') + .7)])
S(T('सेठानी जी ने हाथ नचाया') - .2, EVE, X(DHANWANTI, 1300, 1320, 1.6, face=-.4, mouth='flat', brow=1, brow_tilt=-1, arms=('gesture', 'hip'),
  talk=[sp('पैसे हैं? नहीं', 'आगे बढ़ो')]), focus=(1300, 540),
  bubbles=[B('पैसे हैं? नहीं?', 1100, 150, T('पैसे हैं? नहीं'), E('पैसे हैं? नहीं') + .3),
           B('तो चलो, आगे बढ़ो!', 1100, 150, T('तो चलो, आगे'), E('आगे बढ़ो') + .9)])
tw = T('बाबा धीरे धीरे बिट्टू')
S(tw - .2, EVE, maa(face=.3, mouth='smile', n=4), bittu(face=.3, eyes='wide', mouth='o'),
  baba(1050, face=-.3, eyes='half', mouth='flat', shiver=True, move=(tw, tw + 2.4, 1400, 1050)), after=counter)
S(T('उस दिन कढ़ाई में बस चार') - .2, EVE, maa(face=.3, mouth='flat', n=4), after=pop(T('बस चार पकौड़े') + .2, '४', 620, 520, 120, '#F2C84A'),
  push=(1.35, 1.6), focus=(620, 720))
S(T('वो बिट्टू और माँ का रात') - .2, EVE, maa(face=.4, eyes='half', mouth='flat', n=4), bittu(face=-.4, eyes='half', mouth='flat'),
  push=(1.05, 1.2), focus=(620, 650))
S(T('बिट्टू ने माँ की तरफ़') - .2, EVE, maa(face=.4, mouth='smile', n=4, lift=None), bittu(face=-.5, eyes='wide', mouth='o'),
  after=pop(T('माँ ने हाँ में सिर') + .1, 'हाँ!', 430, 330, 90, '#5AA84A'), push=(1.05, 1.2), focus=(620, 650))
tg = T('बिट्टू ने चारों पकौड़े')
S(tg - .2, EVE, maa(face=.3, mouth='smile', n=0), bittu(face=.4, mouth='smile', arms=('down', 'present'), carry=dona_r),
  baba(1050, face=-.3, mouth='o', shiver=True, arms=('present', 'down')), push=(1.0, 1.08), focus=(800, 650))
S(T('माँ ने अपनी शॉल भी') - .2, EVE, X(BITTU_MAA, 820, G, .85, face=.3, mouth='smile', arms=('present', 'present')),
  baba(1050, spec=JADU_BABA_SHAWL, face=-.3, eyes='closed', mouth='smile'), bittu(600, face=.3, mouth='smile'),
  after=flash(T('ओढ़ा दी') - .1, .4), push=(1.0, 1.1), focus=(900, 650))
S(T('बाबा ने पकौड़े खाए') - .2, EVE, X(JADU_BABA_SHAWL, 960, 1300, 1.5, face=0, eyes='closed', mouth='open', sparkle=1, arms=('down', 'present'), carry=dona_eat),
  focus=(960, 540))
tk = T('फिर उन्होंने अपने झोले से')
S(tk - .2, EVE, baba(1050, spec=JADU_BABA_SHAWL, face=-.3, mouth='smile', arms=('present', 'down'), carry=lambda c, x, y, s, t: kadhai_l(c, x, y, s, t) if t > tk + 1.2 else None),
  bittu(780, face=.3, eyes='wide', mouth='o'), maa(430, face=.3, eyes='wide', mouth='o', n=0), after=flash(tk + 1.2, .4))
S(T('बेटा, ये कढ़ाई रख लो') - .2, EVE, X(JADU_BABA_SHAWL, 960, 1300, 1.5, face=0, mouth='smile', arms=('present', 'down'),
  talk=[sp('बेटा, ये कढ़ाई रख लो', 'कभी ख़त्म नहीं होगा'), sp('पर याद रखना', 'लालच नहीं सहती')],
  carry=lambda c, x, y, s, t: kadhai(c, x - 208 * s, y - 330 * s, .8, t, n=0, glow=True, oil=False)), focus=(960, 540),
  bubbles=[B('जो बाँटोगे, कभी ख़त्म नहीं होगा.', 1000, 150, T('इसमें जो भी प्यार से'), E('कभी ख़त्म नहीं होगा') + .5),
           B('ये कढ़ाई लालच नहीं सहती!', 1000, 150, T('पर याद रखना'), E('लालच नहीं सहती') + .9)])
tv = T('इतना कहकर बाबा कोहरे')
def vanish(c, t):
    kohra(c, t, 60 + 140 * K(t, tv, 2.5))
    if t > tv + 1.6: sparkles(1050, 650, 160)(c, t)
S(tv - .2, EVE, bittu(780, face=.3, eyes='wide', mouth='o', carry=kadhai_r),
  X(JADU_BABA_SHAWL, 1050, G, .85, face=-.3, mouth='smile', lift=lambda t: G if t < tv + 1.6 else 5000), after=vanish, push=(1.0, 1.08))

# =================================================================== 3. the magic
S(CH('कढ़ाई का जादू') + 1.4, CHN, maa(magic=True, face=.3, mouth='smile', arms=('present', 'down')), bittu(face=.2, mouth='smile'), after=counter)
S(T('अगली सुबह माँ ने जादुई') - .2, CHN, maa(magic=True, face=.3, mouth='smile', arms=('present', 'down')), bittu(face=-.3, eyes='wide', mouth='o'),
  push=(1.25, 1.45), focus=(560, 720))
tn1, tn2 = T('बिट्टू ने पकौड़े निकाले'), T('उसने फिर निकाले')
def refill(c, t):
    n = 6
    for q in (tn1, tn2):
        if q + .4 < t < q + 1.4: n = 1
    X(BITTU_MAA, 430, G, .85, face=.3, eyes='wide' if t > tn1 + 1.4 else 'dot', mouth='o' if t > tn1 + 1.4 else 'smile',
      fx=lambda c_, x_, y, s, t_: pakoda_thela(c_, x_, y, 1.0, t_, magic=True, n=n)).draw(c, t)
    for q in (tn1 + 1.4, tn2 + 1.4): flash(q, .3)(c, t)
S(tn1 - .2, CHN, bittu(800, face=-.3, eyes='wide', mouth='o', arms=('present', 'down'), carry=dona_l), before=refill,
  after=many(pop(tn1 + 1.5, 'फिर भरी!', 620, 250, 90, '#D94F4A'), pop(tn2 + 1.5, 'फिर भरी!', 620, 250, 90, '#D94F4A')), push=(1.1, 1.25), focus=(640, 700))
S(T('बिट्टू उछल पड़ा') - .2, CHN, X(BITTU, 960, 1250, 1.25, face=.1, eyes='wide', mouth='open', sparkle=1, arms=('hat', 'hat'), hop=True,
  talk=[sp('माँ, ये तो सच में')]), focus=(960, 600),
  bubbles=[B('माँ, ये तो सच में जादुई है!', 960, 150, T('माँ, ये तो सच में'), E('माँ, ये तो सच में') + .9)])
KIDS = ((GOLU, 1000), (PINKI, 1130), (TINKU, 1260), (RANI, 1390))
tkd = T('तभी गली के कुछ बच्चे')
S(tkd - .2, CHN, maa(magic=True, face=.3, mouth='smile'), bittu(face=.3, mouth='smile'),
  *[X(sp_, x, G, .6, face=-.3, eyes='half', mouth='flat', move=(tkd + i * .2, tkd + 2 + i * .2, x + 700, x)) for i, (sp_, x) in enumerate(KIDS)])
S(T('बिट्टू ने सबको गरम') - .2, CHN, maa(magic=True, face=.3, mouth='smile'), bittu(face=.3, mouth='open', arms=('down', 'present'), carry=dona_r,
  talk=[sp('आज सबके लिए मुफ़्त')]),
  *[X(sp_, x, G, .6, face=-.3, eyes='closed', mouth='open', carry=dona_eat) for sp_, x in KIDS],
  bubbles=[B('आज सबके लिए मुफ़्त!', 800, 330, T('आज सबके लिए मुफ़्त'), E('आज सबके लिए मुफ़्त') + .9)])
QUEUE = ((FARMER, 1000, .85), (MUNNI, 1150, .6), (OLD_MAN, 1290, .85), (WOMAN, 1440, .85), (MILKMAN, 1600, .85), (GOLU, 1740, .6))
tq = T('फिर आए रामू काका')
S(tq - .2, CHN, maa(magic=True, face=.3, mouth='smile'), bittu(face=.3, mouth='smile', arms=('down', 'present'), carry=dona_r),
  *[X(sp_, x, G, s_, face=-.3, mouth='smile', move=(tq + d, tq + d + 2.2, x + 700, x)) for (sp_, x, s_), d in zip(QUEUE, (0, .2, .4, .6, .8, 1.0))])
S(T('बिट्टू देता गया') - .2, CHN, maa(magic=True, face=.3, mouth='open'), bittu(face=.3, mouth='open', arms=('down', 'present'), carry=dona_r),
  *[X(sp_, x, G, s_, face=-.3, mouth='smile', carry=dona_eat if s_ > .7 else None) for sp_, x, s_ in QUEUE], push=(1.0, 1.06))
S(T('माँ ने कहा, बेटा, दाम') - .2, CHN, X(BITTU_MAA, 760, 1300, 1.5, face=.1, mouth='smile', arms=('gesture', 'down'),
  talk=[sp('बेटा, दाम मत', 'उसे मुफ़्त')]), focus=(760, 540),
  bubbles=[B('दाम मत बढ़ाना.', 1000, 150, T('बेटा, दाम मत'), E('दाम मत बढ़ाना') + .4),
           B('जो भूखा हो, उसे मुफ़्त.', 1000, 150, T('और जो भूखा हो'), E('उसे मुफ़्त') + 1.0)])
S(T('उधर धनवंती मिठाई भंडार') - .2, CHN, dhan(face=-.3, eyes='half', mouth='flat', brow_tilt=1, arms=('chin', 'down')),
  after=many(counter, lambda c, t: (makkhi(c, 1450, 560, t), makkhi(c, 1600, 600, t, 2))), push=(1.0, 1.15), focus=(1500, 650))

# =================================================================== 4. the sethani's greed
tsp = CH('सेठानी का लालच') + 1.4
S(tsp, CHN, maa(magic=True, face=.3, mouth='smile'), bittu(face=.3, mouth='smile', carry=dona_r),
  X(DHANWANTI, 1000, G, .9, face=-.6, eyes='wide', mouth='o', arms=('chin', 'down')), before=lambda c, t: None,
  after=lambda c, t: peepal(c, 1060, 1010, .55), push=(1.0, 1.06))
S(T('उनकी आँखें फैल गईं') - .2, CHN, X(DHANWANTI, 960, 1320, 1.6, face=-.2, eyes='wide', mouth='o', brow=1, sparkle=1, arms=('chin', 'chin')),
  focus=(960, 540))
S(T('कभी ख़त्म न होने वाले') - .2, CHN, X(DHANWANTI, 700, 1320, 1.6, face=.3, mouth='smirk', brow_tilt=-1, arms=('chin', 'hip'),
  talk=[sp('कभी ख़त्म न होने वाले', 'लाखों कमाऊँगी')], sparkle=1), focus=(700, 540),
  after=thought(lambda c, t: (coin_pile(c, 1380, 380, 1.1), pakoda(c, 1520, 300, 1.4), sign_board(c, 1450, 200, '₹100 प्लेट', s=.5, col='#FFFFFF'))),
  bubbles=[B('लाखों कमाऊँगी!', 700, 150, T('लाखों कमाऊँगी'), E('लाखों कमाऊँगी') + .9)])
tm = T('अगले दिन सेठानी जी मीठी')
S(tm - .2, CHN, maa(magic=True, face=.3, mouth='smile'), bittu(face=.3, eyes='wide', mouth='o'),
  X(DHANWANTI, 1080, G, .9, face=-.3, eyes='closed', mouth='smile', arms=('hold', 'hold'), move=(tm, tm + 2.4, 1600, 1080)), after=counter)
S(T('बिट्टू बेटा, कल मेरे') - .2, CHN, bittu(face=.3, eyes='wide', mouth='o'),
  X(DHANWANTI, 1080, G, .9, face=-.3, mouth='smile', arms=('present', 'hold'), talk=[sp('बिट्टू बेटा, कल मेरे', 'कढ़ाई उधार दे दो')]),
  maa(magic=True, face=.3, mouth='flat'),
  bubbles=[B('कल मेरे घर बड़ी पूजा है!', 1080, 300, T('कल मेरे घर बड़ी'), E('बड़ी पूजा है') + .4),
           B('बस एक दिन, उधार दे दो!', 1080, 300, T('बस एक दिन के लिए'), E('कढ़ाई उधार दे दो') + .8)])
S(T('बिट्टू का दिल साफ़ था') - .2, CHN, X(BITTU, 960, 1250, 1.25, face=.1, mouth='smile', arms=('chin', 'down'), sparkle=1), focus=(960, 600))
tgv = T('उसने कढ़ाई दे दी')
S(tgv - .2, CHN, maa(magic=False, n=0, face=.3, eyes='wide', mouth='o'),
  bittu(face=.3, mouth='smile', arms=('down', 'present'), carry=lambda c, x, y, s, t: kadhai_r(c, x, y, s, t) if t < tgv + 1.0 else None),
  X(DHANWANTI, 1080, G, .9, face=-.3, mouth='smirk', arms=('present', 'hold'), carry=lambda c, x, y, s, t: kadhai_l(c, x, y, s, t) if t >= tgv + 1.0 else None))
S(T('पर माँ ने धीरे से कहा') - .2, CHN, X(BITTU_MAA, 760, 1300, 1.5, face=.1, eyes='half', mouth='flat', brow_tilt=1, arms=('chin', 'down'),
  talk=[sp('बेटा, बाबा की बात', 'लालच नहीं सहती', 1)]), focus=(760, 540),
  bubbles=[B('बाबा की बात याद है ना?', 1000, 150, T('बेटा, बाबा की बात'), E('याद है ना') + .3),
           B('ये कढ़ाई लालच नहीं सहती.', 1000, 150, T('ये कढ़ाई लालच नहीं सहती', 2), E('ये कढ़ाई लालच नहीं सहती', 2) + .9)])
trun = T('सेठानी जी कढ़ाई लेकर भागीं')
S(trun - .2, lambda c, t: haveli_front(c, t, night=False),
  X(DHANWANTI, 960, G, .9, face=.5, mouth='smirk', arms=('present', 'down'), carry=kadhai_l, move=(trun - .2, trun + 2.2, 200, 960),
    lift=lambda t: G if t < trun + 2.4 else 5000), after=pop(T('घर का दरवाज़ा बंद') + .3, 'धड़!', 960, 300, 110))
S(T('पूजा वूजा कुछ नहीं') - .2, KIT, X(DHANWANTI, 600, G, .9, face=.3, mouth='smirk', brow_tilt=-1, arms=('hip', 'chin')),
  after=many(lambda c, t: sethani_stove(c, 960, G, 1.0, t, n=0), lambda c, t: (tokra(c, 1300, G, .9), tokra(c, 1620, G, .9), tokra(c, 1460, G - 120, .8))),
  push=(1.0, 1.06))

# =================================================================== 5. the runaway pakodas
tf = CH('भागते पकौड़े') + 1.4
S(tf, KIT, X(DHANWANTI, 600, G, .9, face=.3, mouth='smile', arms=('present', 'down')), after=lambda c, t: sethani_stove(c, 960, G, 1.0, t, n=6), push=(1.0, 1.1), focus=(800, 650))
S(T('वाह! कढ़ाई तो सच में') - .2, KIT, X(DHANWANTI, 600, G, .9, face=.3, eyes='wide', mouth='open', sparkle=1, arms=('hat', 'present'),
  talk=[sp('वाह! कढ़ाई तो', 'मेरे पैसे')]), after=lambda c, t: sethani_stove(c, 960, G, 1.0, t, n=7),
  bubbles=[B('मेरे पकौड़े, मेरे पैसे!', 600, 300, T('मेरे पकौड़े, मेरे पैसे'), E('मेरे पैसे') + .8)])
tfill = T('वो पकौड़े टोकरे में')
S(tfill - .2, KIT, X(DHANWANTI, 600, G, .9, face=.3, mouth='smirk', brow_tilt=-1, arms=('present', 'down'), talk=[sp('किसी को एक भी', 'सौ रुपये प्लेट')]),
  after=many(lambda c, t: sethani_stove(c, 960, G, 1.0, t, n=7), lambda c, t: tokra(c, 1300, G, .9, n=min(14, int(max(0, t - tfill) * 2)))),
  bubbles=[B('किसी को एक भी नहीं!', 700, 300, T('किसी को एक भी'), E('नहीं दूँगी') + .4), B('सौ रुपये प्लेट!', 700, 300, T('सौ रुपये प्लेट'), E('सौ रुपये प्लेट') + .8)])
th = T('तभी कढ़ाई में कुछ हिला')
S(th - .2, KIT, X(DHANWANTI, 600, G, .9, face=.3, eyes='wide', mouth='o', brow=1), after=many(
  lambda c, t: sethani_stove(c, 960, G, 1.0, t, n=7, hop=min(1, max(0, t - th - .5))), lambda c, t: tokra(c, 1300, G, .9, n=14)),
  push=(1.2, 1.5), focus=(960, 650))
tj = T('एक पकौड़ा उछला')
S(tj - .2, KIT, X(DHANWANTI, 600, G, .9, face=.3, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat')),
  after=many(lambda c, t: sethani_stove(c, 960, G, 1.0, t, n=4, hop=1), lambda c, t: tokra(c, 1300, G, .9, n=14),
             *[(lambda q: (lambda c, t: pakoda(c, 960 + 40 * i_, G - 400 - 260 * math.sin(math.pi * min(1, max(0, (t - q) / 1.0))), 1.4, rot=t * 400, face=True) if t > q else None))(q)
               for i_, q in enumerate((tj, T('फिर दूसरा'), T('फिर तीसरा')))]))
ta = T('टोकरे के सारे पकौड़े भी')
S(ta - .2, KIT, X(DHANWANTI, 600, G, .9, face=.3, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat')),
  after=many(lambda c, t: sethani_stove(c, 960, G, 1.0, t, n=4, hop=1), lambda c, t: tokra(c, 1300, G, .9, n=14, t=t, hop=1.0), taps(T('टप, टप, टप', 2))),
  push=(1.0, 1.06))
tx = T('पकौड़े खिड़की से कूदे')
S(tx - .2, KIT, X(DHANWANTI, 600, G, .9, face=.5, eyes='wide', mouth='open', brow=1, arms=('present', 'present')),
  after=many(lambda c, t: sethani_stove(c, 960, G, 1.0, t, n=2, hop=1), lambda c, t: tokra(c, 1200, G, .9, n=max(0, 14 - int(max(0, t - tx) * 5)), t=t, hop=1.0),
             fly_out(tx, n=6), fly_out(tx + .2, 1200, G - 200, n=6)))
tch = T('सेठानी जी टोकरा लेकर पीछे')
S(tch - .2, LANE, X(DHANWANTI, 900, G - 40, .9, face=.5, eyes='wide', mouth='open', brow=1, arms=('present', 'present'), move=(tch - .2, tch + 4.0, 100, 1100),
  carry=lambda c, x, y, s, t: tokra(c, x + 208 * s, y - 250 * s, .55, n=0)), after=lane_pakodas(tch - 1.2, 400, 2300, 6, 4.0))
S(T('रुको! मेरे पकौड़े', 2) - .2, LANE, X(DHANWANTI, 960, 1320, 1.6, face=.3, eyes='wide', mouth='open', brow=1, arms=('present', 'hat'),
  talk=[sp('रुको! मेरे पकौड़े', 'पकौड़े, रुको', 2)]), focus=(960, 540),
  bubbles=[B('रुको! रुको!', 960, 150, T('रुको! मेरे पकौड़े', 2), E('पकौड़े, रुको', 2) + .7)])
tpa = T('पर पकौड़े आगे')
S(tpa - .2, LANE, X(DHANWANTI, 600, G - 40, .9, face=.5, eyes='wide', mouth='open', arms=('present', 'present'), move=(tpa - .2, tpa + 3.0, 200, 700)),
  after=lane_pakodas(tpa - .6, 900, 2300, 6, 3.0))
thay = T('गली में भूसे का ढेर आया')
S(thay - .2, LANE_HAY, after=lane_pakodas(thay, 400, 2300, 6, 3.4, over=(1250, 330)), push=(1.0, 1.04))
td = T('और सेठानी जी, धड़ाम')
def fall(c, t):
    k = K(t, td - .9, 1.0)
    if t < td + .1:
        x = lerp(500, 1150, ease(k))
        actor(c, x, lane_y(x) - 30, .9, DHANWANTI, t, face=.5, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'), walk=k < 1)
    else:
        bhusa_heap(c, 1250, 870, 1.0, puff=min(1, (t - td) / .8))
        legs_out(c, 1250, 870, 1.0, t)
S(td - 1.0, LANE_HAY, after=many(fall, pop(td + .1, 'धड़ाम!', 1250, 330, 120)), push=(1.0, 1.1), focus=(1150, 650))
tbk = T('वो सारे उछलते हुए पहुँचे')
S(T('और पकौड़े? वो सारे') - .2, CHN, maa(magic=False, n=0, face=-.3, eyes='wide', mouth='o'), bittu(face=-.4, eyes='wide', mouth='o'),
  after=many(counter_empty, runaway(T('और पकौड़े? वो सारे') - .2, 2100, 520, G - 330, 6, 3.0, .25, 1.1)))
def donas_fill(c, t):
    t0_ = T('और अपने आप दोनों में')
    for k in range(3):
        n = 1 + min(3, int(max(0, t - t0_ - .3 * k) * 3))
        dona(c, 300 + k * 200, 900, 1.8, n=n)
S(T('और अपने आप दोनों में') - .2, CHN, after=many(lambda c, t: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#2A1A0A', 60)), donas_fill,
  sparkles(500, 700, 300)), push=(1.0, 1.06), focus=(500, 800))

# =================================================================== 6. a hot pakoda
tsw = CH('गरम पकौड़ा') + 1.4
S(tsw, CHN, maa(magic=True, face=.3, mouth='smile'), bittu(face=.3, mouth='smile'),
  X(DHANWANTI, 1080, G, .9, face=-.3, eyes='half', mouth='flat', brow_tilt=1, arms=('down', 'down'), move=(tsw, tsw + 2.4, 1700, 1080),
    carry=lambda c, x, y, s, t: (hay_on(c, x, y, s, t), tokra(c, x - 230 * s, y - 250 * s, .5, n=0))))
S(T('बालों में भूसा') - .2, CHN, X(DHANWANTI, 960, 1320, 1.6, face=0, eyes='half', mouth='flat', brow_tilt=1, arms=('down', 'down'),
  fx=lambda c, x, y, s, t: hay_on(c, x, y, s, t)), focus=(960, 540))
LAUGH = ((FARMER, 1300, .85), (WOMAN, 1460, .85), (GOLU, 1600, .6), (PINKI, 1720, .6))
S(T('सारे गाँव वाले हँसने') - .2, CHN, maa(magic=True, face=.3, mouth='smile'), bittu(face=.3, mouth='smile'),
  X(DHANWANTI, 1080, G, .9, face=-.3, eyes='half', mouth='flat', brow_tilt=1, fx=lambda c, x, y, s, t: hay_on(c, x, y, s, t)),
  *[X(sp_, x, G, s_, face=-.3, eyes='closed', mouth='open', hop=True) for sp_, x, s_ in LAUGH])
S(T('सेठानी जी ने सिर झुका') - .2, CHN, X(DHANWANTI, 1100, 1320, 1.6, face=-.2, eyes='half', mouth='flat', brow_tilt=1, arms=('hold', 'hold'),
  talk=[sp('बिट्टू, मैंने तुमसे', 'अमीर बनना चाहती थी')], fx=lambda c, x, y, s, t: hay_on(c, x, y, s, t)), focus=(1100, 540),
  bubbles=[B('मैंने झूठ बोला था.', 1000, 150, T('बिट्टू, मैंने तुमसे'), E('कोई पूजा नहीं थी') + .4),
           B('मैं अमीर बनना चाहती थी.', 1000, 150, T('मैं तो पकौड़े बेचकर'), E('अमीर बनना चाहती थी') + .7)])
tgiv = T('बिट्टू ने कुछ नहीं कहा')
S(tgiv - .2, CHN, maa(magic=True, face=.3, mouth='smile'), bittu(880, face=.4, mouth='smile', arms=('down', 'present'), carry=dona_r),
  X(DHANWANTI, 1130, G, .9, face=-.3, eyes='wide', mouth='o', arms=('present', 'down'), fx=lambda c, x, y, s, t: hay_on(c, x, y, s, t)),
  push=(1.0, 1.15), focus=(1000, 650))
S(T('सेठानी जी की आँखों में') - .2, CHN, X(DHANWANTI, 1100, 1320, 1.6, face=-.2, eyes='half', mouth='open', brow_tilt=1, arms=('present', 'down'),
  cry=T('सेठानी जी की आँखों में') + .4, talk=[sp('मैंने तुम्हारे पकौड़ों', 'दे रहे हो')],
  carry=lambda c, x, y, s, t: dona(c, x - 208 * s, y - 330 * s, 1.6, n=1), fx=lambda c, x, y, s, t: hay_on(c, x, y, s, t)), focus=(1100, 540),
  bubbles=[B('और तुम मुझे गरम पकौड़ा?', 1000, 150, T('और तुम मुझे गरम'), E('दे रहे हो') + .8)])
S(T('माँ मुस्कुराईं. बहन जी') - .2, CHN, X(BITTU_MAA, 760, 1300, 1.5, face=.1, mouth='smile', arms=('gesture', 'down'),
  talk=[sp('बहन जी, पकौड़ा गरम', 'होना चाहिए')]), focus=(760, 540),
  bubbles=[B('दिल गरम होना चाहिए.', 1000, 150, T('दिल गरम होना चाहिए'), E('दिल गरम होना चाहिए') + 1.2)])
KIDS2 = ((GOLU, 900), (PINKI, 1010), (TINKU, 1110), (BITTU, 790))
S(T('उस दिन के बाद सेठानी') - .2, CHN_FREE, X(DHANWANTI, 1500, G, .9, face=-.3, mouth='smile', arms=('down', 'present'), carry=lambda c, x, y, s, t: jalebi_tray(c, x - 208 * s, y - 320 * s, .6)),
  *[X(sp_, x, G, .6, face=.3, eyes='closed', mouth='open') for sp_, x in KIDS2], maa(430, magic=True, face=.3, mouth='smile'),
  after=lambda c, t: mithai_counter(c, t, empty=True), push=(1.0, 1.08), focus=(1300, 600))
tbb = T('और दूर पीपल के पेड़')
S(tbb - .2, CHN_FREE, X(JADU_BABA_SHAWL, 760, G - 120, .6, face=.2, mouth='smile', sparkle=1), after=sparkles(760, 650, 130),
  push=(1.1, 1.5), focus=(760, 700))

# =================================================================== 7. lessons
S(CH('कहानी की सीख') + 1.4, CHN_FREE, maa(magic=True, face=.3, mouth='smile'), bittu(face=.3, mouth='smile', carry=dona_r),
  X(DHANWANTI, 1500, G, .9, face=-.3, mouth='smile'), after=lambda c, t: mithai_counter(c, t, empty=True))
S(T('इस कहानी की पहली सीख') - .2, CHN, maa(magic=True, face=.3, mouth='open'), bittu(face=.3, mouth='open', arms=('down', 'present'), carry=dona_r),
  *[X(sp_, x, G, s_, face=-.3, mouth='smile', carry=dona_eat if s_ > .7 else None) for sp_, x, s_ in QUEUE[:4]], push=(1.0, 1.05))
S(T('दूसरी सीख') - .2, LANE_HAY, after=many(lambda c, t: legs_out(c, 1250, 870, 1.0, t), lane_pakodas(T('दूसरी सीख') - .2, 300, 2300, 5, 4.0, over=(1250, 330))))
S(T('और तीसरी सीख') - .2, EVE, baba(1050, spec=JADU_BABA_SHAWL, face=-.3, eyes='closed', mouth='smile'),
  X(BITTU_MAA, 820, G, .85, face=.3, mouth='smile'), bittu(620, face=.3, mouth='smile'))
S(T('और हाँ, चूल्हा और गरम तेल') - .2, CHN, maa(magic=True, face=.3, mouth='smile', arms=('present', 'down')), bittu(900, face=-.3, mouth='smile'))
S(T('ये एक नई कहानी है') - .2, CHN_FREE, maa(magic=True, face=.3, mouth='smile'), bittu(face=.3, mouth='smile'),
  X(DHANWANTI, 1500, G, .9, face=-.3, mouth='smile'), after=lambda c, t: mithai_counter(c, t, empty=True))
S(T('अब तुम बताओ') - .2, CHN, X(BITTU, 960, 1250, 1.25, face=.1, arms=('down', 'present'), talk=[sp('अब तुम बताओ', 'ज़रूर बताना')],
  carry=lambda c, x, y, s, t: kadhai(c, x + 208 * s, y - 330 * s, .7, t, n=6, glow=True)), push=(1.0, 1.05))
S(T('ऐसी ही और कहानियों') - .2, CHN_FREE, maa(magic=True, face=.3, mouth='smile'), bittu(face=.3, mouth='smile', carry=dona_r),
  X(DHANWANTI, 1500, G, .9, face=-.3, mouth='smile'), after=lambda c, t: mithai_counter(c, t, empty=True), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    note(c, t, .5, T('टप, टप, टप') - .3, 'एक नई कहानी')
    title_card(c, t, T('आज की कहानी है') + .6, CH('बिट्टू का छोटा ठेला') - .2, 'आज की कहानी', 'जादुई कढ़ाई')
    statement(c, t, T('कमाई थोड़ी थी') + .2, T('ठेले के ठीक सामने') - .3, 'कमाई थोड़ी, ख़ुशी पूरी', y=200, size=86)
    statement(c, t, T('दिसंबर की एक ठंडी') + .1, T('चौपाल पर एक बूढ़े बाबा') - .3, 'दिसंबर की ठंडी शाम...', y=200, size=86)
    statement(c, t, T('तभी गली के कुछ बच्चे') - 3.0, T('तभी गली के कुछ बच्चे') - .3, 'कढ़ाई फिर भर गई!', y=200, size=96)
    statement(c, t, T('उधर धनवंती मिठाई भंडार') + .3, CH('सेठानी का लालच') - .3, 'सेठानी जी... और मक्खियाँ', y=200, size=76)
    statement(c, t, T('पूजा वूजा कुछ नहीं') + .2, CH('भागते पकौड़े') - .3, 'पूजा? कोई पूजा नहीं थी!', y=200, size=80)
    statement(c, t, T('तभी कढ़ाई में कुछ हिला') + .2, T('एक पकौड़ा उछला') - .2, 'कुछ हिला...', y=200, size=96)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'जो बाँटता है, उसका भंडार भरा रहता है', y=200, size=60)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'लालच और झूठ से कुछ नहीं मिलता', y=200, size=66)
    statement(c, t, T('और तीसरी सीख') + .2, T('और हाँ, चूल्हा और गरम तेल') - .3, 'दिल गरम रखो', y=200, size=96)
    statement(c, t, T('और हाँ, चूल्हा और गरम तेल') + .2, T('ये एक नई कहानी है') - .3, 'चूल्हा और गरम तेल', sub='बड़ों का काम है', y=200, size=80)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'तुम जादुई कढ़ाई में क्या बनाते?', sub='मम्मी पापा को बताइए', y=200, size=70)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('एक पकौड़ा उछला'), T('और अपने आप दोनों में') + 1)],
                  hits=[T('टप, टप, टप'), T('बस चार पकौड़े'), T('बिट्टू उछल पड़ा'), T('एक पकौड़ा उछला'), T('और सेठानी जी, धड़ाम'), T('पकौड़े खिड़की से कूदे')],
                  drops=[(T('इतना कहकर बाबा कोहरे') - .2, T('इतना कहकर बाबा कोहरे') + 1.5)])
doc.render(6)
film.main()
