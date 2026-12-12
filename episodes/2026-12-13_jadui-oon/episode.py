"""जादुई ऊन का गोला — original kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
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
    'सीतापुर की ठंड': 'किटकिट किटकिट', 'ठिठुरती चिड़िया': 'आख़िरी ऊन', 'सबके लिए स्वेटर': 'टिक टिक टिक',
    'लालची सेठानी की नज़र': 'मैं मालामाल!', 'ऊन का तूफ़ान': 'सर्र्र्र!', 'दादी का बड़ा दिल': 'माफ़ी और गर्मी',
    'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
G = 1010

# ---------------------------------------------------------------- scene builder (from the 2026-12-11 template)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, carry=None, hop=False, cry=None, lift=None, fx=None, mud=0.0, knit=None, tangle=0.0, **kw):
        self.knit, self.tangle = knit, tangle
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
        tg = self.tangle(t) if callable(self.tangle) else self.tangle
        kw_ = {k: v for k, v in self.kw.items() if k not in ('_kick', '_back')}
        if tg > 0: tangled(c, x, y, self.s, self.spec, t, tg, talk=talking, phase=self.x * .01, **kw_)
        else:
            actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking or self.kw.get('_kick', False), phase=self.x * .01, **kw_)
            if self.knit: knit_on(c, x, y, self.s, girl=self.spec.get('jama') is not None and self.spec.get('hair') == 'long')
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
def heart(c, x, y, s=1.0):
    p = skia.Path(); p.moveTo(x, y + 26 * s); p.cubicTo(x - 50 * s, y - 6 * s, x - 26 * s, y - 40 * s, x, y - 16 * s)
    p.cubicTo(x + 26 * s, y - 40 * s, x + 50 * s, y - 6 * s, x, y + 26 * s); p.close(); shape(c, p, '#E8506A', 3)
def hearts(x, y, r=160):
    return lambda c, t: [heart(c, x + r * math.cos(t * 1.2 + k * 2.1), y + 40 * math.sin(t * 1.5 + k * 2.1), 1.0) for k in range(3)]
def notes(x, y, col='#3A7EC8'): return lambda c, t: singing_notes(c, t, x, y, 3, col)
def big_q(c, t):
    c.drawCircle(960, 560, 260, fp('#FFE08A', 70, blur=40))
    dtext(c, '?', 960, 700 + 10 * math.sin(t * 5), 420, SERIF, '#3A7EC8', 'center', 255, wght=700)

# ---------------------------------------------------------------- sets
def VIL(c, t): village(c, t)
def FOG(c, t): village(c, t); kohra(c, t, 150)
def NIGHTV(c, t): aangan_night(c, t)
def YARD(c, t): hut_yard(c, t, hay=False, peg=False)
def JHOP(c, t): jhopdi(c, t)
def JHOPN(c, t): jhopdi(c, t, night=True)
def SHOP(c, t): oon_bhandar(c, t)
def SHOP_FREE(c, t): oon_bhandar(c, t, free=True)
def HAV(c, t): house_inside(c, t, rich=True)
def HAVN(c, t): haveli_inside(c, t)
def HAVF(c, t): haveli_front(c, t, night=False)
def LANE(c, t): village_lane(c, t)
def LANEN(c, t): village_lane(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', 150))

# ---------------------------------------------------------------- cast
SDd, SR, SKc = .9, .6, .95
def dadi(x=700, **kw): return X(SARLA, x, G, SDd, **kw)
def rinku(x=1000, sw=False, **kw): return X(RINKU_SW if sw else RINKU, x, G, SR, knit=sw or None, **kw)
def kanchan(x=1300, **kw): return X(KANCHAN, x, G, SKc, **kw)
KIDS = [(CHINTU, '#D94F4A'), (MINI, '#F2C84A'), (GUDDI, '#4CB050'), (TINKU, '#E05A8E'), (GOLU, '#3A7EC8'), (PINKI, '#F28A2A')]
def kid_sw(spec, col): return dict(spec, **{'suit': col, 'suit_d': col, 'shirt': col, 'tie': col}, **({'jama': col} if spec.get('jama') else {}))
def kids(xs, sw=False, hop=False, shiver=False, face=0.0, mouth='smile', eyes='dot'):
    return [X(kid_sw(*KIDS[i % 6]) if sw else KIDS[i % 6][0], x, G, SR, knit=sw or None, hop=hop, shiver=shiver, face=face, mouth=mouth, eyes=eyes)
            for i, x in enumerate(xs)]
def ball(x, y, r=40, col='#D94F4A', glow=False): return lambda c, t: oon_gola(c, x, y, r, col, t, glow=glow)
def gold_ball(x, y, r=46): return ball(x, y, r, GOLD_WOOL, True)
def bird(x, y, s=1.0, **kw): return lambda c, t: chidiya(c, x, y, s, t, **kw)
def needles(x, s=SDd, col='#D94F4A', fast=0.0, piece=1.0): return lambda c, t: knitting(c, x, G, s, t, col, fast, piece)
def kn(x, col='#D94F4A', fast=0.0, piece=1.0): return lambda c, xx, y, s, t: knitting(c, xx, y, s, t, col, fast, piece)
def hand_ball(col='#D94F4A', glow=False, r=26):
    return lambda c, x, y, s, t: oon_gola(c, x - 208 * s, y - 338 * s, r, col, t, glow=glow, tail=False)
def hand_bird(**kw):
    return lambda c, x, y, s, t: chidiya(c, x - 208 * s, y - 330 * s, .6, t, **kw)
def kits(x, y): return lambda c, t: dtext(c, 'किटकिट!', x, y + 6 * math.sin(t * 30), 70, SERIF, '#3A7EC8', 'center', 230, wght=700)
def khaat_sleep(c, t):
    khaat(c, 820, G, .9); actor(c, 760, G - 120, .55, SARLA, t, eyes='closed', mouth='flat')
    razai(c, 820, G - 170, w=520, h=170, col='#8A6A9A', patched=True)
    actor(c, 1000, G - 90, .4, RINKU, t, eyes='closed', mouth='flat'); zzz(c, 900, 600, t)
def table_ball(col='#F2C84A', glow=False, x=1450):
    return lambda c, t: (small_table(c, x, G, .8), oon_gola(c, x, G - 165 - 30, 34, col, t, glow=glow))
def thread_lane(c, t): golden_thread(c, 1950, 960, -40, 990, t)
def window_peek(c, t):
    c.save(); c.clipRect(skia.Rect(1243, 263, 1517, 477)); actor(c, 1380, 790, .9, KANCHAN, t, face=-.4, eyes='wide', mouth='o', brow=1); c.restore()
    c.drawLine(1380, 260, 1380, 300, ink(5))
def dark(a=150): return lambda c, t: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', a))
def grow_pile(t0, t1, x=1300, n=9):
    return lambda c, t: sweater_pile(c, x, G, 1.0, max(1, int(lerp(1, n, K(t, t0, t1 - t0)))))

# =================================================================== cold open: the golden wool storm
tw0 = T('ऊन का धागा गोल गोल')
S(0, HAV, kanchan(960, tangle=lambda t: lerp(.15, .55, K(t, 1.5, 6)), eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'), shiver=True),
  after=many(lambda c, t: wool_swirl(c, 960, 640, t), gold_ball(1400, 960, 40)), push=(1.0, 1.08))
S(tw0 - .2, HAV, kanchan(960, tangle=lambda t: lerp(.55, .95, K(t, tw0, 6)), eyes='wide', mouth='o', brow=1),
  after=lambda c, t: wool_swirl(c, 960, 640, t, r=320), push=(1.25, 1.45), focus=(960, 650))
tb0 = T('सेठानी उछल उछल कर')
S(tb0 - .2, HAV, kanchan(960, tangle=1.0, hop=True, eyes='wide', move=(tb0, tb0 + 4, 700, 1200)),
  after=lambda c, t: wool_swirl(c, 960, 600, t, r=380, n=8),
  bubbles=[B('बचाओ! ये ऊन तो रुकता ही नहीं!', 960, 200, T('बचाओ! बचाओ!'), E('रुकता ही नहीं') + .6)])
S(T('पर एक छोटा सा ऊन') - .2, JHOPN, after=many(gold_ball(960, 600, 90), sparkles(960, 600, 220)), push=(1.0, 1.1))
S(T('और ये सेठानी उसमें') - .2, HAV, after=big_q, push=(1.0, 1.04))
S(T('आज की कहानी है') - .2, VIL, dadi(560, face=.4, arms=('hold', 'hold'), carry=kn(0, GOLD_WOOL)), rinku(760, sw=True, face=.4),
  kanchan(1450, face=-.4, mouth='smirk', arms=('hip', 'hip')), after=bird(1000, G, 1.1, gold=True, cap=True), push=(1.0, 1.04))

# =================================================================== 1. the cold in Sitapur
c1 = CH('सीतापुर की ठंड') + 1.4
S(c1, FOG, *kids([700, 900, 1150], shiver=True, eyes='half', mouth='flat'), push=(1.0, 1.06))
S(T('सुबह कोहरा') - .2, FOG, X(FARMER, 600, G, .85, shiver=True, arms=('hold', 'hold')), X(WOMAN, 1300, G, .85, shiver=True, arms=('hold', 'hold')),
  after=lambda c, t: wind(c, t, .7), push=(1.0, 1.08))
S(T('और रात को तो दाँत') - .2, NIGHTV, X(RINKU, 960, 1300, 1.5, shiver=True, eyes='wide', mouth='flat'), focus=(960, 540),
  after=many(kits(1350, 300), kits(560, 420)))
S(T('गाँव के किनारे एक छोटी') - .2, YARD, dadi(700, face=.4), rinku(950, face=-.3), push=(1.0, 1.08), focus=(900, 700))
S(T('दादी बहुत गरीब थीं') - .2, JHOP, X(SARLA, 900, 1330, 1.6, face=.2, arms=('hold', 'hold'), carry=kn(0, '#3A7EC8', .3)), focus=(900, 540),
  after=sparkles(900, 700, 220))
S(T('वो इतने सुंदर स्वेटर') - .2, JHOP, dadi(600, face=.4, arms=('hold', 'hold'), carry=kn(0, '#E05A8E', .4)),
  after=many(lambda c, t: [sweater(c, 1080 + k * 260, 330 + 20 * math.sin(t * 2 + k), .9, WOOL_COLS[k * 2]) for k in range(3)], sparkles(1340, 450, 300)))
S(T('पर इस साल उनके पास') - .2, JHOP, X(SARLA, 900, 1330, 1.6, face=.2, eyes='half', mouth='flat', brow_tilt=1, arms=('present', 'down'),
  carry=hand_ball(r=30)), focus=(900, 540), after=pop(T('बस एक छोटा सा गोला') + .3, 'बस एक गोला!', 1350, 260, 80, '#D94F4A', 2.0))
S(T('रिंकू का पुराना स्वेटर') - .2, JHOP, X(RINKU, 960, 1250, 1.35, shiver=True, eyes='half', mouth='flat', talk=[sp('दादी, बहुत ठंड')]), focus=(960, 540),
  after=kits(1400, 320), bubbles=[B('दादी, बहुत ठंड लग रही है.', 960, 150, T('दादी, बहुत ठंड'), E('ठंड लग रही है') + .6)])
S(T('दादी ने उसे गले लगाया') - .2, JHOP, dadi(1000, face=-.3, eyes='closed', arms=('hold', 'hold'), talk=[sp('चिंता मत कर बेटा', 'मोज़े बना दूँगी')]),
  rinku(860, face=.4, eyes='closed', arms=('hold', 'hold')), after=hearts(930, 380), push=(1.1, 1.25), focus=(930, 650),
  bubbles=[B('चिंता मत कर बेटा!', 1300, 200, T('चिंता मत कर बेटा'), E('मोज़े बना दूँगी') + .6, (-.5, 1))])
S(T('गाँव के बीच में थी') - .2, SHOP, kanchan(1460, face=-.2, mouth='smirk', arms=('hip', 'hip')), push=(1.0, 1.06), focus=(1400, 600))
S(T('एक स्वेटर, पाँच सौ') - .2, SHOP, X(KANCHAN, 1300, 1350, 1.6, face=-.3, mouth='smirk', arms=('hip', 'gesture')), focus=(1300, 540),
  after=pop(T('पाँच सौ रुपये') - .1, '₹500!', 650, 330, 160, '#D94F4A', 2.0))
S(T('गाँव के बच्चे दुकान के बाहर') - .2, SHOP, *kids([380, 560, 740], shiver=True, face=.5, eyes='half', mouth='flat'),
  kanchan(1500, face=-.3, mouth='smirk', arms=('hip', 'hip')), after=kits(560, 420))
S(T('सेठानी हँसकर कहतीं') - .2, SHOP, X(KANCHAN, 1300, 1350, 1.6, face=-.3, eyes='closed', mouth='open', arms=('hip', 'gesture'),
  talk=[sp('ठंड बढ़ेगी', 'काँपते रहो')]), focus=(1300, 540),
  bubbles=[B('ठंड बढ़ेगी, तो दाम भी डबल!', 700, 200, T('ठंड बढ़ेगी'), E('दाम भी डबल') + .3, (.6, 1)),
           B('पैसे नहीं हैं, तो काँपते रहो!', 700, 200, T('पैसे नहीं हैं'), E('काँपते रहो') + .8, (.6, 1))])

# =================================================================== 2. the shivering sparrow
c2 = CH('ठिठुरती चिड़िया') + 1.4
S(c2, YARD, rinku(800, face=.4, mouth='open', hop=True, arms=('gesture', 'gesture')), push=(1.0, 1.06))
tn = T('तभी उसे नीम के पेड़')
S(tn - .2, YARD, rinku(600, face=.5, eyes='wide', mouth='o', move=(tn + .3, tn + 3, 600, 1380)), after=bird(1650, G, 1.0, shiver=True, face=-1))
S(T('एक नन्ही सी चिड़िया') - .2, YARD, after=many(bird(960, 1000, 3.6, shiver=True, face=-1), lambda c, t: [circ(c, 760 + k * 60, 620 - k * 30, 14, '#DDEEFF', 3) for k in range(3)]),
  push=(1.0, 1.06), focus=(960, 700))
tr = T('रिंकू उसे हथेली में')
S(tr - .2, YARD, rinku(1500, face=-.5, eyes='wide', mouth='open', arms=('present', 'down'), carry=hand_bird(shiver=True, face=-1),
  move=(tr + .2, tr + 3.5, 1500, 500), talk=[sp('दादी, दादी, देखो', 'काँप रही है')]),
  bubbles=[B('दादी, देखो! ये काँप रही है!', 960, 200, T('दादी, दादी, देखो'), E('काँप रही है') + .6)])
S(T('दादी ने चिड़िया को देखा') - .2, JHOP, dadi(760, face=.4, eyes='wide', arms=('present', 'down'), carry=hand_ball()),
  rinku(1150, face=-.4, arms=('present', 'down'), carry=hand_bird(shiver=True, face=-1)))
ts = T('सलाइयाँ चलने लगीं')
S(ts - .2, JHOP, X(SARLA, 900, 1330, 1.6, face=.2, arms=('hold', 'hold'), carry=kn(0, '#D94F4A', 1.0, .3)), focus=(900, 540),
  after=many(pop(T('टिक टिक, टिक टिक'), 'टिक टिक... टिक टिक...', 1350, 260, 80, '#E8602A', 2.4), bird(1500, 1060, 1.2, shiver=True, face=-1)))
S(T('थोड़ी ही देर में') - .2, JHOP, after=many(bird(960, 860, 2.6, cap=True), sparkles(960, 650, 260)), push=(1.0, 1.08), focus=(960, 650))
S(T('रिंकू बोला, दादी, ये तो') - .2, JHOP, X(RINKU, 960, 1250, 1.35, face=.2, eyes='wide', mouth='open', arms=('gesture', 'down'), talk=[sp('दादी, ये तो आपके', 'ऊन था')]),
  focus=(960, 540), bubbles=[B('ये तो आपके मोज़ों का ऊन था!', 960, 150, T('दादी, ये तो आपके'), E('मोज़ों का ऊन था') + .6)])
S(T('दादी मुस्कुराईं, मेरे पैर') - .2, JHOP, X(SARLA, 900, 1330, 1.6, face=.2, mouth='smile', arms=('down', 'gesture'),
  talk=[sp('मेरे पैर तो रज़ाई', 'कहाँ जाएगी')]), focus=(900, 540),
  bubbles=[B('मेरे पैर तो रज़ाई में भी गर्म हो जाएँगे.', 960, 150, T('मेरे पैर तो रज़ाई'), E('गर्म हो जाएँगे बेटा') + .3),
           B('ये नन्ही जान, ठंड में कहाँ जाएगी?', 960, 150, T('पर ये नन्ही जान'), E('कहाँ जाएगी') + .8)])
tg = T('और अचानक, वो चमकने')
S(T('चिड़िया ने टोपी पहनी') - .2, JHOP, dadi(600, face=.4, eyes='wide', mouth='o'), rinku(1340, face=-.4, eyes='wide', mouth='o'),
  after=lambda c, t: chidiya(c, 960, 900, 2.2, t, cap=True, gold=t > tg + .4, glow=t > tg), push=(1.0, 1.08), focus=(960, 650))
S(T('चिड़िया बोली, दादी, मैं वन') - .2, JHOP, after=lambda c, t: chidiya(c, 960, 1000, 3.6, t, cap=True, gold=True,
  talk=any(a <= t <= b for a, b in [sp('दादी, मैं वन देवी', 'मेरा तोहफ़ा')])), focus=(960, 540),
  bubbles=[B('मैं वन देवी की सुनहरी चिड़िया हूँ!', 960, 150, T('दादी, मैं वन देवी'), E('सुनहरी चिड़िया हूँ') + .5),
           B('ये लीजिए, मेरा तोहफ़ा!', 960, 150, T('इसलिए ये लीजिए'), E('मेरा तोहफ़ा') + .6)])
tc = T('और उसकी चोंच से')
S(tc - .2, JHOP, dadi(760, face=.4, eyes='wide', mouth='o', arms=('hold', 'hold')), rinku(560, face=.4, eyes='wide', mouth='o'),
  after=many(bird(1150, 640, 1.3, gold=True, cap=True, fly=True, face=-1),
             lambda c, t: oon_gola(c, lerp(1100, 760, ease(K(t, tc + .8, 1.4))), lerp(600, G - 214 * SDd, ease(K(t, tc + .8, 1.4))), 40, GOLD_WOOL, t, glow=True)))
S(T('चिड़िया बोली, ये ऊन कभी') - .2, JHOP, dadi(760, face=.4, mouth='smile', arms=('hold', 'hold'), carry=lambda c, x, y, s, t: oon_gola(c, x, y - 214 * s, 40, GOLD_WOOL, t, glow=True)),
  after=bird(1150, 640, 1.3, gold=True, cap=True, fly=True, face=-1, talk=True),
  bubbles=[B('ये ऊन कभी ख़त्म नहीं होगा!', 1250, 220, T('ये ऊन कभी ख़त्म'), E('ख़त्म नहीं होगा') + .6, (0, 1))])
S(T('पर याद रखना') - .2, JHOP, after=many(lambda c, t: chidiya(c, 960, 1000, 3.6, t, cap=True, gold=True, talk=int(t * 3) % 2 == 0)), focus=(960, 540))
tf = T('चिड़िया फुर्र से')
S(T('इतना कहकर') - .2, YARD, dadi(600, face=.4, mouth='smile', arms=('down', 'gesture')), rinku(800, face=.4, arms=('gesture', 'down')),
  after=lambda c, t: chidiya(c, lerp(1000, 2100, ease(K(t, tf, 2.4))), lerp(820, 120, ease(K(t, tf, 2.4))), 1.2, t, gold=True, cap=True, fly=True))

# =================================================================== 3. a sweater for everyone
c3 = CH('सबके लिए स्वेटर') + 1.4
S(c3, JHOP, dadi(800, face=.4, arms=('hold', 'hold'), carry=kn(0, '#3A7EC8', .2)), after=gold_ball(1150, G - 40, 46))
S(T('सलाइयाँ अपने आप तेज़') - .2, JHOP, X(SARLA, 900, 1330, 1.6, face=.2, eyes='wide', mouth='o', arms=('hold', 'hold'), carry=kn(0, '#3A7EC8', 1.0, .8)),
  focus=(900, 540), after=pop(T('टिक टिक टिक टिक'), 'टिक टिक टिक टिक!', 1350, 260, 90, '#E8602A', 2.0))
S(T('गोला छोटा ही नहीं') - .2, JHOP, after=many(gold_ball(960, 700, 120), sparkles(960, 700, 260)), push=(1.0, 1.1), focus=(960, 650))
tp = T('पहले बना रिंकू के लिए')
S(tp - .2, JHOP, rinku(960, sw=True, face=.2, eyes='closed', mouth='open', hop=True, arms=('hat', 'hat'), talk=[sp('वाह दादी', 'धूप जैसा गर्म है')]),
  dadi(600, face=.4, mouth='smile'), push=(1.0, 1.1), focus=(900, 700),
  bubbles=[B('ये तो धूप जैसा गर्म है!', 1300, 250, T('वाह दादी'), E('धूप जैसा गर्म है') + .6, (-.5, 1))])
S(T('फिर दादी ने सोचा') - .2, JHOP, dadi(700, face=.3, arms=('chin', 'down'), eyes='half'),
  after=thought(lambda c, t: [actor(c, 1380 + k * 110, 400, .3, KIDS[k][0], t, eyes='half', mouth='flat', phase=k) for k in range(2)], 1440, 280))
tl = T('लाल स्वेटर, पीला स्वेटर')
S(T('बस, फिर क्या था') - .2, JHOP, dadi(600, face=.4, arms=('hold', 'hold'), carry=kn(0, '#D94F4A', 1.0, .6)),
  after=many(lambda c, t: sweater_pile(c, 1250, G, 1.6, max(1, int(lerp(1, 9, K(t, tl - .5, T('ढेर लग गया') + 1 - tl))))),
             pop(tl, 'लाल!', 1100, 300, 80, '#D94F4A', 1.0), pop(T('पीला स्वेटर'), 'पीला!', 1300, 300, 80, '#E0A020', 1.0),
             pop(T('हरा स्वेटर'), 'हरा!', 1500, 300, 80, '#3A9A4A', 1.0), pop(T('गुलाबी स्वेटर'), 'गुलाबी!', 1300, 300, 80, '#E05A8E', 1.2)))
S(T('दादी ने गाँव के हर बच्चे') - .2, VIL, dadi(500, face=.4, mouth='smile', arms=('present', 'down'), carry=lambda c, x, y, s, t: sweater(c, x - 208 * s, y - 360 * s, .45, '#F2C84A')),
  *kids([800, 1000, 1200, 1400], sw=True, face=-.3), after=sparkles(1100, 500, 300))
S(T('बच्चे झूम झूम कर') - .2, VIL, *kids([500, 720, 940, 1160, 1380], sw=True, hop=True, mouth='open', eyes='closed'),
  after=many(notes(960, 300), sparkles(960, 500, 400)),
  bubbles=[B('दादी का स्वेटर, सबसे बढ़िया स्वेटर!', 960, 170, T('दादी का स्वेटर'), E('सबसे बढ़िया स्वेटर') + .8)])
S(T('बूढ़े बाबा को शॉल') - .2, VIL, X(OLD_MAN, 700, G, .9, face=.4, mouth='smile', knit=True), X(SERVANT, 1150, G, .9, face=-.3, mouth='smile', knit=True),
  dadi(1450, face=-.4, mouth='smile'), push=(1.0, 1.06))
S(T('पूरा गाँव रंग बिरंगा') - .2, VIL, *kids([300, 520, 740, 1180, 1400, 1620], sw=True, hop=True), dadi(960, face=0, mouth='smile', arms=('gesture', 'gesture')),
  after=sparkles(960, 450, 600), push=(1.0, 1.05))

# =================================================================== 4. the greedy sethani's eye
c4 = CH('लालची सेठानी की नज़र') + 1.4
S(c4, SHOP, kanchan(1460, face=-.3, eyes='half', mouth='flat', arms=('chin', 'down')), after=pop(c4 + 1.5, 'कोई ग्राहक नहीं...', 600, 350, 80, '#6A5A4A', 3.0))
S(T('सेठानी परेशान होकर बोलीं') - .2, SHOP, X(KANCHAN, 1300, 1350, 1.6, face=-.3, eyes='wide', mouth='open', brow=1, arms=('hat', 'gesture'),
  talk=[sp('ये बच्चे मेरी दुकान', 'क्यों नहीं आते')]), focus=(1300, 540),
  bubbles=[B('ये बच्चे मेरी दुकान पर क्यों नहीं आते?', 700, 200, T('ये बच्चे मेरी दुकान'), E('क्यों नहीं आते') + .8, (.6, 1))])
S(T('फिर उन्होंने खिड़की से') - .2, JHOP, dadi(600, face=.4, arms=('hold', 'hold'), carry=kn(0, '#4CB050', .6)), after=many(gold_ball(900, G - 40, 46), window_peek))
S(T('सेठानी की आँखें फैल') - .2, JHOP, after=window_peek, push=(2.4, 2.6), focus=(1380, 380),
  bubbles=[B('अरे बाप रे!', 900, 200, T('अरे बाप रे'), E('अरे बाप रे') + .8, (.7, 1))])
S(T('ये ऊन तो कभी ख़त्म ही') - .2, SHOP, X(KANCHAN, 1300, 1350, 1.6, face=-.3, eyes='wide', mouth='open', arms=('gesture', 'gesture'),
  talk=[sp('ये ऊन तो कभी ख़त्म ही', 'मालामाल हो जाऊँगी')], sparkle=1), focus=(1300, 540),
  after=thought(lambda c, t: (sweater_pile(c, 520, 380, .7, 7), coin_pile(c, 520, 420, .6)), 520, 270))
S(T('मैं तो मालामाल') - .2, SHOP, kanchan(1300, face=0, eyes='closed', mouth='open', hop=True, arms=('hat', 'hat')),
  after=many(lambda c, t: coins_out(c, 980, 420 + 40 * math.sin(t * 3), 1.0)),
  bubbles=[B('मैं तो मालामाल हो जाऊँगी!', 700, 200, T('मैं तो मालामाल'), E('मालामाल हो जाऊँगी') + .8, (.6, 1))])
S(T('उसी रात, जब दादी') - .2, JHOPN, after=many(khaat_sleep, table_ball(GOLD_WOOL, True)), push=(1.0, 1.06))
td = T('सेठानी दबे पाँव')
S(td - .2, JHOPN, kanchan(1900, face=-.5, eyes='half', mouth='smirk', move=(td + .2, td + 3.4, 1900, 1600)), before=khaat_sleep,
  after=many(table_ball(GOLD_WOOL, True, 1450)))
S(T('उन्होंने सुनहरा गोला उठाया') - .2, JHOPN, kanchan(1650, face=-.4, mouth='smirk', arms=('present', 'down'),
  carry=lambda c, x, y, s, t: oon_gola(c, x - 208 * s, y - 338 * s, 34, GOLD_WOOL, t, glow=t < T('मामूली सा पीला गोला'), tail=False)),
  before=khaat_sleep, after=table_ball('#F2C84A', False, 1450), push=(1.0, 1.1), focus=(1400, 700))
S(T('फिर फुसफुसाईं') - .2, JHOPN, X(KANCHAN, 1300, 1350, 1.6, face=-.2, eyes='half', mouth='smirk', arms=('present', 'down'), talk=[sp('हीहीही', 'जादू मेरा है')],
  carry=lambda c, x, y, s, t: oon_gola(c, x - 208 * s, y - 338 * s, 50, GOLD_WOOL, t, glow=True, tail=False)), focus=(1300, 540),
  bubbles=[B('हीहीही, अब ये जादू मेरा है!', 700, 200, T('हीहीही'), E('जादू मेरा है') + .6, (.6, 1))])
tq = T('और चुपके से अपनी हवेली')
S(tq - .2, LANEN, kanchan(300, face=.5, mouth='smirk', arms=('present', 'down'), move=(tq, tq + 3.5, 300, 2200),
  carry=lambda c, x, y, s, t: oon_gola(c, x - 208 * s, y - 338 * s, 30, GOLD_WOOL, t, glow=True, tail=False)))

# =================================================================== 5. the wool storm
c5 = CH('ऊन का तूफ़ान') + 1.4
S(c5, HAVN, kanchan(900, face=.2, mouth='smirk', arms=('hold', 'hold'), carry=kn(0, GOLD_WOOL, .3)), after=gold_ball(1250, G - 40, 46))
S(T('वो गाती जा रही थीं') - .2, HAVN, kanchan(900, face=.2, eyes='closed', mouth='open', arms=('hold', 'hold'), carry=kn(0, GOLD_WOOL, .5),
  talk=[(T('बुन बुन बुन'), E('पाँच सौ रुपये', 2))]), after=many(gold_ball(1250, G - 40, 46), notes(1100, 380, '#C9A227')),
  bubbles=[B('बुन बुन बुन, हज़ार स्वेटर!', 900, 170, T('बुन बुन बुन'), E('हज़ार स्वेटर') + .3),
           B('हर स्वेटर के ₹500!', 900, 170, T('हर स्वेटर के'), E('पाँच सौ रुपये', 2) + .6)])
tu = T('पर ये क्या? सलाइयाँ अपने आप उल्टी')
S(tu - .2, HAVN, X(KANCHAN, 900, 1350, 1.6, face=.1, eyes='wide', mouth='o', brow=1, arms=('hold', 'hold'), carry=kn(0, GOLD_WOOL, 2.0, .5)), focus=(900, 540),
  after=pop(tu + 1.0, 'उल्टी!', 1400, 260, 100, '#D94F4A', 1.8))
tj = T('गोला उछला')
S(tj - .2, HAVN, kanchan(900, face=.3, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat')),
  after=many(lambda c, t: oon_gola(c, 1250, G - 40 - 260 * abs(math.sin((t - tj) * 4)) * (t > tj), 46, GOLD_WOOL, t, glow=True),
             lambda c, t: wool_swirl(c, 900, 600, t, min(1, max(0, (t - tj - 1.2) / 1.0)))))
tw1 = T('सर्र्र्र')
S(T('धागा सेठानी के हाथों') - .2, HAVN, kanchan(900, tangle=lambda t: lerp(.2, .85, K(t, T('धागा सेठानी के हाथों'), T('फिर सिर पर') + .6 - T('धागा सेठानी के हाथों'))),
  eyes='wide', mouth='o', brow=1, shiver=True), after=many(lambda c, t: wool_swirl(c, 900, 640, t, r=300), pop(tw1 - .1, 'सर्र्र्र!', 1450, 300, 100, '#C9A227', 1.4)),
  push=(1.0, 1.15), focus=(900, 650))
S(T('सेठानी चिल्लाईं, अरे रुक') - .2, HAVN, X(KANCHAN, 900, 1350, 1.6, tangle=.85, eyes='wide', mouth='open', brow=1, talk=[sp('अरे रुक', 'मालकिन हूँ')]), focus=(900, 540),
  after=lambda c, t: wool_swirl(c, 900, 500, t, r=500),
  bubbles=[B('अरे रुक! रुक जा!', 1350, 180, T('अरे रुक'), E('रुक जा') + .3, (-.6, 1)), B('मैं तेरी मालकिन हूँ!', 1350, 180, T('मैं तेरी मालकिन'), E('मालकिन हूँ') + .8, (-.6, 1))])
S(T('पर ऊन कहाँ रुकने') - .2, HAVN, kanchan(900, tangle=lambda t: lerp(.85, 1.0, K(t, T('पर ऊन कहाँ रुकने'), 2)), eyes='wide', shiver=True),
  after=lambda c, t: wool_swirl(c, 900, 640, t, r=340, n=8))
S(T('देखते ही देखते') - .2, HAVN, X(KANCHAN, 900, 1350, 1.6, tangle=1.0, eyes='wide'), focus=(900, 540),
  after=pop(T('सुनहरी गठरी बन गईं') - .1, 'सुनहरी गठरी!', 1450, 260, 90, '#C9A227', 2.4))
tk = T('वो उछल उछल कर पूरे')
S(tk - .2, HAVN, kanchan(500, tangle=1.0, hop=True, eyes='wide', move=(tk, tk + 5, 400, 1450)), after=lambda c, t: wool_swirl(c, 900, 600, t, .6, r=500),
  bubbles=[B('बचाओ! बचाओ!', 960, 200, T('बचाओ! बचाओ!', 2), E('रुकता ही नहीं', 2) + .6)])
S(T('और सुनहरा धागा, खिड़की से') - .2, LANEN, after=thread_lane, push=(1.0, 1.06))

# =================================================================== 6. Dadi's big heart
c6 = CH('दादी का बड़ा दिल') + 1.4
S(c6, JHOP, rinku(800, face=.3, eyes='half', mouth='flat', arms=('down', 'chin')), after=table_ball('#F2C84A', False, 1150))
S(T('देखा, गोला बदल गया') - .2, JHOP, X(RINKU, 900, 1250, 1.35, face=.3, eyes='wide', mouth='o', brow=1), focus=(900, 540),
  after=many(table_ball('#F2C84A', False, 1450), pop(T('गोला बदल गया') + .2, 'ये तो मामूली गोला है!', 1250, 230, 70, '#D94F4A', 2.4)))
S(T('और दरवाज़े से एक सुनहरा') - .2, YARD, rinku(800, face=.5, eyes='wide', mouth='o'), after=lambda c, t: golden_thread(c, 840, 760, 1950, 1000, t), push=(1.0, 1.06))
tm = T('रिंकू और दादी धागे के पीछे')
S(tm - .2, LANE, dadi(300, face=.5, move=(tm, tm + 6, 300, 1300)), rinku(150, face=.5, move=(tm, tm + 6, 150, 1550)), before=thread_lane)
S(T('सीधे सेठानी की हवेली तक') - .2, HAVF, dadi(500, face=.4, eyes='wide'), rinku(700, face=.4, eyes='wide'),
  before=lambda c, t: golden_thread(c, -40, 1000, 960, 760, t), push=(1.0, 1.08))
S(T('अंदर सेठानी, गठरी बनी') - .2, HAV, kanchan(1200, tangle=1.0, eyes='half'), dadi(500, face=.4, eyes='wide', mouth='o'), rinku(700, face=.4, eyes='wide', mouth='o'),
  after=pop(T('थककर बैठी थीं'), 'हाय...', 1350, 300, 80, '#6A5A4A', 1.6))
S(T('दादी को देखते ही रो पड़ीं') - .2, HAV, X(KANCHAN, 1200, 1350, 1.6, tangle=1.0, eyes='closed', cry=T('रो पड़ीं'), talk=[sp('दादी, मुझे माफ़', 'गोला चुराया')]), focus=(1200, 540),
  bubbles=[B('दादी, मुझे माफ़ कर दो!', 600, 200, T('दादी, मुझे माफ़'), E('माफ़ कर दो') + .3, (.6, 1)),
           B('मैं लालच में अंधी हो गई थी.', 600, 200, T('मैं लालच में'), E('अंधी हो गई थी') + .3, (.6, 1)),
           B('मैंने आपका गोला चुराया.', 600, 200, T('मैंने आपका गोला'), E('गोला चुराया') + .6, (.6, 1))])
S(T('दादी ने प्यार से सिर पर') - .2, HAV, dadi(950, face=.3, mouth='smile', arms=('down', 'hat'), talk=[sp('कंचन, ये गोला', 'कमाने के लिए नहीं')]), kanchan(1200, tangle=1.0, eyes='wide'),
  push=(1.1, 1.25), focus=(1050, 650),
  bubbles=[B('ये गोला गर्मी बाँटने के लिए है,', 700, 180, T('कंचन, ये गोला'), E('बाँटने के लिए है') + .3, (.5, 1)),
           B('पैसे कमाने के लिए नहीं.', 700, 180, T('पैसे कमाने के लिए'), E('कमाने के लिए नहीं') + .8, (.5, 1))])
S(T('सेठानी ने हाथ जोड़े') - .2, HAV, X(KANCHAN, 1200, 1350, 1.6, tangle=1.0, eyes='closed', mouth='smile', talk=[sp('अब मैं समझ गई', 'गर्मी बाँटूँगी')]), focus=(1200, 540),
  bubbles=[B('आज से मैं भी गर्मी बाँटूँगी!', 600, 200, T('आज से मैं भी'), E('गर्मी बाँटूँगी') + .8, (.6, 1))])
tw2 = T('उसने एक मीठी सी सीटी')
S(T('तभी खिड़की पर, वही') - .2, HAV, dadi(500, face=.4, eyes='wide', mouth='o'), kanchan(1100, tangle=1.0, eyes='wide'),
  after=bird(1620, 700, 1.4, gold=True, cap=True, face=-1, glow=True))
S(tw2 - .2, HAV, dadi(500, face=.4, mouth='smile'), rinku(700, face=.4, eyes='wide', mouth='o'),
  kanchan(1100, tangle=lambda t: 1.0 - ease(K(t, tw2 + 1.6, 2.2)), eyes='wide', mouth='o'),
  after=many(bird(1620, 700, 1.4, gold=True, cap=True, face=-1, glow=True, talk=True), notes(1550, 520, '#C9A227'),
             lambda c, t: wool_swirl(c, 1100, 650, t, max(0, 1 - K(t, tw2 + 1.6, 2.2)), r=260),
             lambda c, t: oon_gola(c, 1400, G - 40, 20 + 30 * K(t, tw2 + 1.6, 2.2), GOLD_WOOL, t, glow=True)))
S(T('सेठानी आज़ाद हो गईं') - .2, HAV, kanchan(1100, face=0, eyes='closed', mouth='open', hop=True, arms=('hat', 'hat')), dadi(600, face=.4, mouth='smile'),
  after=many(gold_ball(1400, G - 40, 50), sparkles(1100, 450, 200)))
S(T('उसी दिन, कंचन ऊनी भंडार') - .2, SHOP_FREE, kanchan(1000, face=-.3, mouth='smile', arms=('present', 'down'),
  carry=lambda c, x, y, s, t: sweater(c, x - 208 * s, y - 360 * s, .45, '#D94F4A')), *kids([360, 540, 720], face=.4, mouth='open'), push=(1.0, 1.05))
S(T('अब सेठानी और दादी, दोनों') - .2, VIL, dadi(760, face=.4, mouth='smile', arms=('hold', 'hold'), carry=kn(0, GOLD_WOOL, .6)),
  kanchan(1160, face=-.4, mouth='smile', arms=('hold', 'hold'), carry=kn(0, '#4CB050', .6)), after=many(gold_ball(560, G - 40, 40), (lambda c, t: sweater_pile(c, 1450, G, .8, 8))))
S(T('उस सर्दी, सीतापुर में') - .2, VIL, *kids([300, 520, 740, 1180, 1400, 1620], sw=True, hop=True, mouth='open'), dadi(860, face=.2, mouth='smile'),
  kanchan(1060, face=-.2, mouth='smile'), after=sparkles(960, 450, 600))
S(T('और नीम के पेड़ पर') - .2, YARD, after=many(bird(1600, 430, 1.6, gold=True, cap=True, face=-1, talk=True), notes(1480, 300, '#C9A227')),
  push=(1.5, 1.7), focus=(1600, 420))

# =================================================================== 7. lessons
c7 = CH('कहानी की सीख') + 1.4
S(c7, VIL, dadi(560, face=.4), rinku(760, sw=True, face=.4), kanchan(1300, face=-.4, mouth='smile'), after=bird(1000, G, 1.1, gold=True, cap=True))
S(T('इस कहानी की पहली सीख') - .2, JHOP, after=many(bird(960, 900, 2.6, cap=True), sparkles(960, 650, 260)), push=(1.0, 1.06), focus=(960, 650))
S(T('दूसरी सीख') - .2, HAVN, kanchan(960, tangle=1.0, eyes='wide', shiver=True), after=lambda c, t: wool_swirl(c, 960, 640, t, r=320))
S(T('और तीसरी सीख') - .2, VIL, dadi(700, face=.4, mouth='smile', arms=('present', 'down'), carry=hand_ball(GOLD_WOOL, True, 34)), *kids([1000, 1200, 1400], sw=True, face=-.3),
  after=sparkles(1000, 450, 300))
S(T('ये एक नई कहानी है') - .2, VIL, *kids([300, 500, 1420, 1620], sw=True), dadi(800, face=.3), kanchan(1100, face=-.3, mouth='smile'))
S(T('अब तुम बताओ') - .2, VIL, X(RINKU_SW, 960, 1250, 1.25, face=.1, arms=('down', 'gesture'), knit=True, talk=[sp('अब तुम बताओ', 'ज़रूर बताना')]), push=(1.0, 1.05))
S(T('ऐसी ही और कहानियों') - .2, YARD, dadi(700, face=.3, mouth='smile', arms=('hold', 'hold'), carry=kn(0, GOLD_WOOL, .2)), rinku(950, sw=True, face=-.2),
  after=bird(1600, 430, 1.4, gold=True, cap=True, face=-1), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('आज की कहानी है') + .6, CH('सीतापुर की ठंड') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#F4E6C8', 170 * a, blur=80))
        dtext(c, 'आज की कहानी', 960, 360, 50, SERIF, '#9A6A10', 'center', 255 * a, wght=700)
        dtext(c, 'जादुई ऊन', 960, 540, 160, SERIF, '#2A1D12', 'center', 255 * a, wght=700)
        dtext(c, 'का गोला', 960, 720, 160, SERIF, '#C9881A', 'center', 255 * a, wght=700)
    statement(c, t, T('पर याद रखना') + .3, T('इतना कहकर') - .3, 'सिर्फ़ उनके लिए, जो गर्मी बाँटें', y=200, size=66)
    statement(c, t, T('दादी ने गाँव के हर बच्चे') + 2.0, T('बच्चे झूम झूम कर') - .3, 'एक पैसा भी नहीं लिया!', y=200, size=80)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'छोटे से छोटे जीव पर भी दया करो', y=200, size=62)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'लालच का धागा उलझा देता है', y=200, size=70)
    statement(c, t, T('और तीसरी सीख') + .2, T('ये एक नई कहानी है') - .3, 'जो बाँटता है, उसके पास कमी नहीं', y=200, size=62)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'तुम किसके लिए स्वेटर बनाते?', sub='मम्मी पापा को बताइए', y=200, size=70)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('पर ये क्या? सलाइयाँ अपने आप उल्टी'), T('और सुनहरा धागा, खिड़की से'))],
                  hits=[T('और अचानक, वो चमकने'), T('गोला उछला'), T('देखते ही देखते'), T('सेठानी आज़ाद हो गईं')],
                  drops=[(T('पर एक छोटा सा ऊन') - .2, T('पर एक छोटा सा ऊन') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
