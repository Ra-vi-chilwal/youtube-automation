"""कुएँ का पानी किसका? — Akbar-Birbal classic (the well sold without its water), kids' cartoon kahani (100% cartoon, tools/cartoon.py).
Narration: सीधा कथावाचक (daily_style 2026-12-27). Magic angle (OWNER 2026-12-24 trend rule): the 'जादुई मीठा कुआँ' whose water makes crops shine gold."""
import sys, os, math, random
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _grad
from doc import text as dtext, SERIF

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'जादुई मीठा कुआँ': 'हरिपुर का मीठा पानी', 'सौ अशर्फ़ियों का सौदा': 'आज से ये कुआँ माधव का', 'पानी मेरा है!': 'कुआँ बेचा, पानी नहीं?',
    'बादशाह का दरबार': 'इंसाफ़ कौन करेगा?', 'बीरबल का फ़ैसला': 'पानी निकालो, या किराया दो!', 'सबका मीठा पानी': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
G = 1010
HEAD = lambda y, s: y - 419 * s
WX, WS = 1300, .95                       # the well in haripur_khet

# ---------------------------------------------------------------- scene builder (from the 2026-12-22 template)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, xf=None, shiver=False, look=None, laugh=False, bounce=None, carry=None, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.xf = spec, x, y, s, talk, move, xf
        self.shiver, self.look, self.laugh, self.bounce, self.carry, self.kw = shiver, look, laugh, bounce, carry, kw
    def pos(self, t):
        x = self.x; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.xf: x, walking = self.xf(t)
        return x, walking
    def draw(self, c, t):
        x, walking = self.pos(t); kw = dict(self.kw); y = self.y
        if self.shiver: x += 3.5 * math.sin(t * 47)
        if self.look: kw['face'] = self.look[0] * math.sin(t * self.look[1])
        if self.laugh:
            kw.setdefault('eyes', 'closed'); kw.setdefault('mouth', 'open'); y -= 8 * self.s * abs(math.sin(t * 9))
        if self.bounce and self.bounce[0] <= t <= self.bounce[1]: y -= 30 * self.s * abs(math.sin((t - self.bounce[0]) * 7))
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **kw)
        if self.carry == 'ghada': ghada(c, x, y - 530 * self.s, .32 * self.s, t, xray=False)
        elif self.carry == 'balti':
            hx, hy = hand_xy(x, y, self.s, kw.get('arms', ('down', 'down'))[1], 1); balti(c, hx, hy + 60 * self.s, .55 * self.s, t)
        elif self.carry == 'patta':
            hx, hy = hand_xy(x, y, self.s, 'present', 1); patta(c, hx + (40 if kw.get('face', 0) >= 0 else -40) * self.s, hy - 40 * self.s, .3 * self.s, t)
        elif self.carry == 'thaili':
            hx, hy = hand_xy(x, y, self.s, 'present', 1); thaili(c, hx, hy + 40 * self.s, .5 * self.s, t)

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
def B(txt, x, y, tail, a, b=None, extra=.6, n=1): return (txt, x, y, tail, T(a, n), E(b or a, n) + extra)
def C1(spec, x=960, talk=(), **kw): return X(spec, x, 1300, 1.6, talk=talk, **kw)          # close-up

# ---------------------------------------------------------------- sets + effects
def khet(mode='day', crop='dry', glow=0.0, **kw): return lambda c, t: haripur_khet(c, t, mode, crop, WX, WS, glow, **kw)
def court(c, t): darbar(c, t)
def gaon(c, t): chaupal_peepal(c, t)
def haveli(c, t): haveli_day(c, t)
def raasta(c, t): kachi_sadak(c, t, puddle=False, cloudy=False)
def nadi_(c, t): river_day(c, t)
def raat(c, t): hut_night(c, t)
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
def thought(x, y, r, inner, tail=(-1, 1)):
    def f(c, t):
        circ(c, x, y, r, '#FFFDF6', 6); circ(c, x + tail[0] * (r + 40), y + tail[1] * (r + 30), 26, '#FFFDF6', 4); circ(c, x + tail[0] * (r + 80), y + tail[1] * (r + 70), 15, '#FFFDF6', 3)
        c.save(); c.clipPath(skia.Path().addCircle(x, y, r - 6), doAntiAlias=True)
        k = 2.0 * r / 1000.0; c.translate(x, y); c.scale(k, k); c.translate(-960, -640); inner(c, t); c.restore()
    return f
def tear(x, y, s): return lambda c, t: tears(c, x, y, s, t)
def sweat_drops(x, y, s, n=2):
    def f(c, t):
        for k in range(n):
            u = (t * .9 + k / n) % 1; dx = (-70 if k % 2 else 75) * s * (1 + .2 * (k // 2)); yy = HEAD(y, s) - 40 * s + 120 * s * u
            p = skia.Path(); p.moveTo(x + dx, yy - 18 * s); p.quadTo(x + dx + 12 * s, yy, x + dx, yy + 8 * s); p.quadTo(x + dx - 12 * s, yy, x + dx, yy - 18 * s)
            shape(c, p, '#8AD0F0', 2.5)
    return f
def qm(x, y, col='#3A7EC8'):
    def f(c, t):
        for k in range(3): a = t * 1.8 + k * 2.1; dtext(c, '?', x + 130 * math.cos(a), y + 45 * math.sin(a), 100, SERIF, col, 'center', 240, wght=700)
    return f
def sparkle(x, y, rx=200, ry=160, n=9, seed=3): return lambda c, t: sparkles_around(c, t, x, y, rx, ry, n, '#FFF6C8', 16, seed)
def burst(t0, x, y, r=600, col='#FFF2B0', dur=1.6): return lambda c, t: magic_burst(c, t, t0, x, y, dur, r, col)
def tag(name, x, y, t0, t1, col='#B3262A'):
    def f(c, t):
        if t0 <= t <= t1:
            a = min(1, (t - t0) / .3, (t1 - t) / .3); c.drawCircle(x, y + 260, 200, fp('#FFE08A', 90 * a, blur=40))
            dtext(c, name, x, y, 80, SERIF, col, 'center', 255 * a, wght=700)
    return f
def bucket(k_of_t, x=WX, s=WS):
    return lambda c, t: kuan_balti(c, x, 1000, s, max(0, min(1, k_of_t(t))))
def AR(t0, x, y0, y1, n=12, dur=1.4, spread=260): return lambda c, t: ashrafi_rain(c, t, t0, x, y0, y1, n, dur, spread)
def coins_heap(x, y, s=1.0): return lambda c, t: coin_pile(c, x, y, s)
def hearts(x, y):
    def f(c, t):
        for k in range(3): heart_icon(c, x + 140 * math.cos(t + k * 2.1), y + 40 * math.sin(t * 1.5 + k), .9)
    return f
def gold_dream(c, t):
    haripur_khet(c, t, 'day', 'gold', WX, WS, 1.0)
    actor(c, 700, 1010, .9, MADHAV, t, eyes='closed', mouth='open', arms=('hat', 'hat'))
def coins_dream(c, t):
    haveli_inside(c, t); coin_pile(c, 960, 1000, 2.2); thaili(c, 1300, 1000, 1.4, t)
def villagers(y=G, s=.72, laugh=False, xs=(260, 470, 1620, 1800), **kw):
    specs = (GAON1, GAON2, DADI, OLD_MAN)
    return [X(sp_, x, y, s, face=.3 if x < 960 else -.3, laugh=laugh, **kw) for sp_, x in zip(specs, xs)]
def labels(t0):
    def f(c, t):
        if t >= t0:
            a = min(1, (t - t0) / .3); rect(c, 1010, 240, 1590, 330, '#FFFDF6', 4, r=20) if a > .5 else None
            dtext(c, 'कुआँ: माधव का', 1300, 305, 62, SERIF, '#2E6E4A', 'center', 255 * a, wght=700)
        if t >= t0 + 1.6:
            a = min(1, (t - t0 - 1.6) / .3); rect(c, 960, 570, 1640, 660, '#FFFDF6', 4, r=20)
            dtext(c, 'पानी: गोवर्धन का', 1300, 635, 62, SERIF, '#7A3E8E', 'center', 255 * a, wght=700)
    return f
def neeche(level=1.0, bucket_k=None, face=None):
    def f(c, t): kuan_neeche(c, t, level, bucket_k(t) if bucket_k else 0.0, face)
    return f
def splash_at(t0, x, y, s=1.4): return lambda c, t: splash(c, x, y, t, t0, s)
def elephant_ride(t0, t1, x0, x1):
    def f(c, t):
        k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        hathi(c, x, 1010, .75, t, face=-1, walk=walking, trunk='up' if k >= 1 else 'down')
        actor(c, x + 30, 1010 - 340, .48, AKBAR, t, face=-.3, mouth='smile', arms=('down', 'gesture'))
        rect(c, x - 150, 1010 - 400, x + 210, 1010 - 335, '#B3262A', 4, r=12)
        for k_ in range(6): circ(c, x - 125 + k_ * 64, 1010 - 367, 10, '#F2C84A', 2)
    return f
def utsav(c, t):
    haripur_khet(c, t, 'eve', 'gold', WX, WS, .8); toran(c, 90, '#F28A1A')
def pyaau_set(c, t):
    village(c, t); pyaau(c, 960, 1000, 1.3, t); sign_board(c, 960, 300, 'मीठा पानी, सबके लिए', s=.9)

# =================================================================== cold open
tc = T('मीठे पानी वाले कुएँ पर')
S(0, khet('dawn', 'dry'), X(MADHAV, 1040, G, .86, face=.4, arms=('down', 'present')), after=bucket(lambda t: 1 - K(t, .8, 2.6)), push=(1.0, 1.06), focus=(1200, 600))
tv = T('पीछे से एक मोटी सी आवाज़')
S(tv - .2, khet('dawn', 'dry'), C1(MADHAV, 760, face=.5, eyes='wide', mouth='o', brow=1, arms=('down', 'present')), after=pop(tv + .5, '!', 1320, 300, 200, '#D94F4A', 2.2), push=(1.0, 1.04))
S(T('रुको! ये पानी मेरा है') - .2, khet('dawn', 'dry'), C1(GOVARDHAN, 960, face=-.1, brow=1, mouth=None, arms=('gesture', 'down'), talk=[sp('रुको! ये पानी मेरा है')]),
  bubbles=[B('रुको! ये पानी मेरा है!', 960, 160, (0, 1), 'रुको! ये पानी मेरा है')], after=lambda c, t: roar_lines(c, 960, 620, t, -1, .8), push=(1.0, 1.08))
S(T('माधव हैरान रह गया') - .2, khet('dawn', 'dry'), C1(MADHAV, 960, face=0, eyes='wide', mouth='o', brow=1, shiver=True), after=qm(960, 300, '#D94F4A'))
S(T('पर गोवर्धन जी, ये कुआँ तो') - .2, khet('dawn', 'dry'), X(MADHAV, 1000, G, .95, face=.4, mouth=None, arms=('down', 'gesture'), talk=[sp('पर गोवर्धन जी, ये कुआँ', 'आपसे ख़रीदा है')]),
  X(GOVARDHAN, 1620, G, .95, face=-.4, eyes='half', mouth='smirk'), bubbles=[B('ये कुआँ तो मैंने ख़रीदा है!', 900, 220, (0, 1), 'पर गोवर्धन जी, ये कुआँ', 'आपसे ख़रीदा है')])
S(T('गोवर्धन ने मूँछ पर ताव') - .2, khet('dawn', 'dry'), C1(GOVARDHAN, 960, face=.1, eyes='half', mouth=None, arms=('chin', 'down'), talk=[sp('कुआँ बेचा था भाई', 'पानी नहीं')]),
  bubbles=[B('कुआँ बेचा था, पानी नहीं!', 960, 160, (0, 1), 'कुआँ बेचा था भाई', 'पानी नहीं')])
S(T('कुआँ बेचा था भाई') - .1, khet('dawn', 'dry'), X(GOVARDHAN, 1720, G, .98, face=-.4, eyes='half', mouth=None, arms=('chin', 'down'), talk=[sp('कुआँ बेचा था भाई', 'पानी नहीं')]),
  X(MADHAV, 880, G, .92, face=.4, eyes='wide', mouth='o', brow=1), bubbles=[B('पानी नहीं!', 1700, 220, (0, 1), 'कुआँ बेचा था भाई', 'पानी नहीं')], push=(1.0, 1.06))
tb = T('अब बताओ बच्चो')
S(tb - .2, khet('day', 'dry', .6), after=many(pop(tb + .2, 'कुआँ किसका?', 600, 330, 96, '#2E6E4A', 2.6), pop(tb + 2.0, 'पानी किसका?', 600, 520, 96, '#7A3E8E', 2.8), qm(1300, 200)),
  push=(1.0, 1.12), focus=(WX, 700))
S(T('ऐसा भी होता है क्या') - .2, khet('day', 'dry', .4), X(MADHAV, 900, G, .9, face=.4, eyes='wide', mouth='o', arms=('down', 'present')), X(GOVARDHAN, 1700, G, .95, face=-.4, eyes='half', mouth='smirk', arms=('chin', 'down')),
  after=qm(1300, 250, '#D94F4A'), push=(1.0, 1.06), focus=(1300, 600))
S(T('ये उलझन सुलझाई') - .2, court, C1(BIRBAL, 960, face=.1, eyes='half', mouth='smirk', arms=('chin', 'down')), after=many(bulb(1350, 280), sparkle(1350, 280, 160, 120)))
S(T('तो चलो सुनते हैं') - .2, khet('day', 'green', 1.0), X(AKBAR, 700, G, .9, face=.4, mouth='smile', arms=('down', 'gesture')),
  X(BIRBAL, 1650, G, .9, face=-.4, mouth='smile', arms=('chin', 'down')), push=(1.0, 1.04))

# =================================================================== 1. the magic sweet well
t1 = CH('जादुई मीठा कुआँ') + 1.4
S(t1, khet('day', 'dry'), after=many(lambda c, t: crow_flock(c, t, 7, 120, 380), lambda c, t: cow(c, 700, 1010, .6, t), lambda c, t: actor(c, 420, 1010, .55, MADHAV, t, face=.4, mouth='smile')), push=(1.25, 1.0), focus=(960, 560))
S(T('अकबर बीरबल के ये किस्से') - .2, court, X(AKBAR, 1510, 760, .62, face=-.4, mouth='smile'), X(BIRBAL, 760, G, .86, face=.3, mouth='smile', arms=('chin', 'down')),
  X(COURTIER, 300, G, .78, face=.3), X(COURTIER2, 1180, G, .78, face=-.3))
th = T('आगरा के पास एक छोटा')
S(th - .2, gaon, X(GAON1, 0, G, .78, face=.5, move=(th, th + 3, -150, 760)), X(GAON2, 1500, G, .78, face=-.4, mouth='smile'),
  after=tag('हरिपुर', 1150, 300, T('हरिपुर') - .1, T('हरिपुर') + 3.0, '#2E6E4A'))
tm = T('वहाँ एक सीधा सादा किसान')
S(tm - .2, khet('day', 'dry'), X(MADHAV, 0, G, .9, face=.5, mouth='smile', move=(tm, tm + 2.6, -200, 820)), after=tag('माधव', 820, 300, tm + 2.0, tm + 5.5, '#3A7EC8'))
tsun = T('माधव के खेत बहुत सुंदर')
S(tsun - .2, khet('day', 'dry'), C1(MADHAV, 700, face=.5, mouth='smile', arms=('down', 'present')),
  after=lambda c, t: None, push=(1.0, 1.04))
S(T('पर उनमें पानी की बड़ी कमी') - .2, khet('day', 'dry'), C1(MADHAV, 960, face=.1, eyes='half', mouth='flat', brow_tilt=1), after=pop(T('पानी की बड़ी कमी') + .2, 'पानी कम!', 1400, 300, 90, '#E8602A', 2.0))
tn = T('हर सुबह वो दूर नदी')
S(tn - .2, nadi_, X(MADHAV, 0, G, .82, face=.5, carry='ghada', move=(tn, tn + 5.0, -100, 1900)), push=(1.0, 1.03))
S(T('और थक कर चूर हो जाता') - .2, khet('day', 'dry'), C1(MADHAV, 960, face=.1, eyes='half', mouth='open', brow_tilt=1, carry='ghada'), after=sweat_drops(960, 1300, 1.6, 4))
tb2 = T('माधव के खेत के ठीक बगल')
S(tb2 - .2, khet('day', 'dry'), X(MADHAV, 700, G, .86, face=.5, eyes='wide', mouth='smile', arms=('down', 'present')), push=(1.0, 1.25), focus=(WX, 640))
tj = T('गाँव वाले उसे जादुई मीठा')
S(tj - .2, khet('day', 'dry', 1.0), after=many(burst(T('जादुई मीठा कुआँ', 1) + .1, WX, 620, 700, '#BFF0FF'), pop(T('जादुई मीठा कुआँ') + .3, 'जादुई मीठा कुआँ!', 960, 200, 96, '#3A7EC8', 2.6)),
  push=(1.35, 1.45), focus=(WX, 640))
tp = T('उसका पानी इतना ठंडा')
S(tp - .2, khet('day', 'dry', .7), X(GAON1, 980, G, .9, face=.4, eyes='closed', mouth='smile', arms=('down', 'chin')),
  after=many(lambda c, t: lota(c, hand_xy(980, G, .9, 'chin', 1)[0] + 10, hand_xy(980, G, .9, 'chin', 1)[1] + 20, .6, t), pop(tp + 1.0, 'ठंडा!', 640, 330, 90, '#3A7EC8', 1.6), pop(tp + 2.6, 'मीठा!', 640, 330, 90, '#E86AB0', 1.6)),
  push=(1.0, 1.06), focus=(1100, 600))
S(T('कि जो पीता, बस मुस्कुरा') - .2, khet('day', 'dry', .7), C1(GAON2, 960, face=0, eyes='closed', mouth='open'), after=many(sparkle(960, 520, 360, 220, 10), hearts(960, 300)))
tg = T('और लोग कहते थे, जिस खेत')
def gold_turn(t0):
    def f(c, t):
        haripur_khet(c, t, 'day', 'gold' if t > t0 else 'dry', WX, WS, 1.0)
        magic_burst(c, t, t0 - .3, 600, 820, 1.8, 900, '#FFE08A')
    return f
S(tg - .2, khet('day', 'dry', .8), X(GAON1, 760, G, .9, face=.4, mouth='smile', arms=('down', 'present')), after=lambda c, t: lota(c, hand_xy(760, G, .9, 'present', 1)[0] + 30, hand_xy(760, G, .9, 'present', 1)[1] + 10, .8, t, pour=True),
  push=(1.0, 1.06), focus=(800, 700))
S(T('वहाँ फ़सल सोने') - .2, gold_turn(T('सोने जैसी चमकने') - .2), after=pop(T('सोने जैसी चमकने') + .2, 'सोने जैसी!', 600, 330, 110, '#C88A10', 2.4), push=(1.0, 1.08), focus=(600, 700))
tgo = T('पर वो कुआँ था गोवर्धन')
S(tgo - .2, khet('day', 'dry', .5), X(GOVARDHAN, 0, G, .95, face=-.4, eyes='half', mouth='smirk', move=(tgo, tgo + 2.2, 2200, 1650)),
  after=tag('गोवर्धन', 1650, 280, tgo + 1.4, tgo + 4.5, '#7A3E8E'))
S(T('गोवर्धन बहुत अमीर था') - .2, haveli, C1(GOVARDHAN, 760, face=.4, eyes='half', mouth='smirk', arms=('chin', 'down')), after=many(coins_heap(1450, 1020, 1.6), sparkle(1450, 900, 200, 100, 7)))

# =================================================================== 2. the deal
t2 = CH('सौ अशर्फ़ियों का सौदा') + 1.4
S(t2, haveli, X(MADHAV, 0, G, .86, face=.5, move=(t2 + .2, t2 + 3.0, -200, 760), mouth='flat', arms=('present', 'present')), X(GOVARDHAN, 1350, G, .92, face=-.4, mouth='smirk'))
S(T('गोवर्धन जी, आप तो अपना') - .2, haveli, X(MADHAV, 760, G, .92, face=.4, mouth=None, arms=('present', 'present'), talk=[sp('गोवर्धन जी, आप तो अपना', 'मुझे बेचेंगे')]),
  X(GOVARDHAN, 1350, G, .92, face=-.4, eyes='half', mouth='flat'), bubbles=[B('क्या आप कुआँ बेचेंगे?', 760, 230, (0, 1), 'क्या आप उसे मुझे बेचेंगे')])
S(T('क्या आप उसे मुझे बेचेंगे') - .2, haveli, C1(MADHAV, 960, face=.1, mouth=None, eyes='wide', arms=('present', 'present'), talk=[sp('क्या आप उसे मुझे बेचेंगे')]),
  bubbles=[B('कुआँ मुझे बेचेंगे?', 960, 160, (0, 1), 'क्या आप उसे मुझे बेचेंगे')])
tcm = T('गोवर्धन की आँखें चमक')
S(tcm - .2, haveli, C1(GOVARDHAN, 960, face=0, eyes='wide', mouth='smile', brow=1),
  after=many(lambda c, t: (twinkle(c, 920, HEAD(1300, 1.6) - 10, 40 + 10 * math.sin(t * 8), '#FFF6C8'), twinkle(c, 1010, HEAD(1300, 1.6) - 10, 40 + 10 * math.sin(t * 8 + 1), '#FFF6C8')),
             pop(tcm + .4, 'चमक!', 1350, 300, 90, '#F2C84A', 1.6)))
S(T('उसने मन में सोचा') - .2, haveli, X(GOVARDHAN, 560, 1300, 1.5, face=.3, eyes='half', mouth='smirk', arms=('chin', 'down')), after=thought(1360, 430, 300, coins_dream))
tbo = T('वो बोला, हाँ हाँ')
S(tbo - .2, haveli, X(GOVARDHAN, 1300, G, .95, face=-.4, mouth=None, arms=('gesture', 'down'), talk=[sp('हाँ हाँ, क्यों नहीं', 'पूरी सौ अशर्फ़ियाँ')]),
  X(MADHAV, 700, G, .92, face=.4, mouth='smile'), bubbles=[B('पूरी सौ अशर्फ़ियाँ!', 1250, 220, (0, 1), 'पर दाम लगेगा', 'पूरी सौ अशर्फ़ियाँ')],
  after=pop(T('पूरी सौ अशर्फ़ियाँ') + .3, '१००', 600, 300, 140, '#C88A10', 2.0))
S(T('सौ अशर्फ़ियाँ! माधव ने') - .2, haveli, C1(MADHAV, 960, face=0, eyes='wide', mouth='o', brow=1), after=pop(T('सौ अशर्फ़ियाँ! माधव ने') + .1, 'सौ?!', 1400, 300, 110, '#D94F4A', 1.6))
S(T('माधव ने बरसों से थोड़ा') - .2, raat, X(MADHAV, 960, G, .9, face=.2, eyes='half', mouth='smile', arms=('present', 'present')),
  after=many(lambda c, t: gullak(c, 1250, 1000, .9), AR(T('थोड़ा थोड़ा करके') - .2, 1250, 600, 900, 6, 2.0, 120)))
tpo = T('उसने अपनी पोटली खोली')
S(tpo - .2, haveli, X(MADHAV, 760, G, .95, face=.4, mouth='smile', arms=('down', 'present'), carry='thaili'), X(GOVARDHAN, 1250, G, .95, face=-.4, eyes='wide', mouth='smile', arms=('present', 'down')),
  after=many(AR(T('गिन कर गोवर्धन') - .2, 1080, 500, 760, 16, 2.4, 160), sparkle(1080, 600, 200, 160, 8)), push=(1.0, 1.1), focus=(1000, 620))
S(T('गिन कर गोवर्धन') - .2, haveli, C1(GOVARDHAN, 960, face=0, eyes='wide', mouth='open', arms=('present', 'present')),
  after=many(AR(T('गिन कर गोवर्धन'), 1290, 200, 760, 18, 2.2, 120), sparkle(960, 700, 280, 140, 10), pop(T('हाथ पर रख दीं'), 'खन खन!', 1400, 300, 90, '#C88A10', 1.4)))
tmk = T('गाँव के मुखिया के सामने')
S(tmk - .2, gaon, X(SARPANCH, 340, G, .85, face=.3, mouth=None, carry='patta', arms=('down', 'present'), talk=[sp('गाँव के मुखिया के सामने', 'पट्टा लिखा गया')]),
  X(MADHAV, 760, G, .85, face=-.2, mouth='smile'), X(GOVARDHAN, 1150, G, .88, face=-.3, mouth='smirk'), push=(1.0, 1.05))
S(T('उस पर लिखा था') - .2, gaon, after=lambda c, t: patta(c, 960, 560, 1.6, t, glow=True), push=(1.0, 1.06))
tag_ = T('दोनों ने पट्टे पर अँगूठा')
S(tag_ - .2, gaon, after=lambda c, t: patta(c, 960, 560, 1.6, t, thumbs=(t > tag_ + .8) + (t > tag_ + 1.8), glow=True), push=(1.06, 1.12))
tna = T('माधव ख़ुशी से नाच उठा')
S(tna - .2, gaon, C1(MADHAV, 960, face=0, mouth='open', eyes='closed', arms=('hat', 'hat'), bounce=(tna, tna + 4)),
  after=many(lambda c, t: phool_barsat(c, t, tna, 30, 4), pop(tna + .3, 'वाह!', 1400, 300, 110, '#2E8A3E', 1.6)))
tr = T('रात को उसने एक सपना')
def sleeping(c, t):
    hut_night(c, t); khaat(c, 1000, 1010, 1.3); leti(c, 1000, 1010 - 135 * 1.3, .8, MADHAV, t, 0.0, eyes='closed', mouth='smile'); chadar(c, 1000, 1010 - 135 * 1.3, .8, '#5A8EC8')
S(tr - .2, sleeping, after=lambda c, t: zzz(c, 900, 520, t), push=(1.0, 1.06), focus=(960, 700))
S(T('उसके खेत हरे भरे हैं') - .2, sleeping, after=thought(1360, 380, 300, gold_dream, tail=(-1, 1)))
S(T('और गेहूँ की बालियाँ सोने की तरह चमक रही') - .2, gold_dream, after=sparkle(960, 500, 700, 300, 12), push=(1.0, 1.1), focus=(700, 640))

# =================================================================== 3. "the water is mine!"
t3 = CH('पानी मेरा है!') + 1.4
S(t3, khet('dawn', 'dry'), after=lambda c, t: murga(c, 760, 1000, 1.3, t, crow=t > t3 + .8), push=(1.0, 1.08), focus=(800, 700))
tbr = T('माधव बाल्टी और रस्सी')
S(tbr - .2, khet('dawn', 'dry'), X(MADHAV, 0, G, .9, face=.5, mouth='smile', arms=('down', 'down'), carry='balti', move=(tbr, tbr + 2.8, -200, 1000)))
tnd = T('उसने बाल्टी नीचे डाली')
S(tnd - .2, neeche(1.0, lambda t: K(t, tnd, 1.6)), after=many(splash_at(T('छपाक') - .1, 960, 540, 2.0), pop(T('छपाक'), 'छपाक!', 960, 200, 120, '#3A7EC8', 1.4)))
tbh = T('बाल्टी पानी से भर गई')
S(tbh - .2, khet('dawn', 'dry', .5), X(MADHAV, 1040, G, .9, face=.4, eyes='happy' if False else 'dot', mouth='smile', arms=('down', 'present')),
  after=bucket(lambda t: K(t, tbh, 2.4) * .8), push=(1.1, 1.2), focus=(1180, 640))
tjs = T('पर जैसे ही उसने रस्सी')
S(tjs - .2, khet('dawn', 'dry'), X(MADHAV, 1040, G, .9, face=.4, mouth='smile', arms=('down', 'present')), after=bucket(lambda t: .8), push=(1.1, 1.25), focus=(1150, 600))
tdr = T('गोवर्धन दौड़ता')
S(tdr - .2, khet('dawn', 'dry'), X(MADHAV, 1040, G, .9, face=.4, eyes='wide', mouth='o', arms=('down', 'present')),
  X(GOVARDHAN, 0, G, .95, face=-.5, eyes='wide', mouth='open', brow=1, arms=('gesture', 'gesture'), move=(tdr, tdr + 1.8, 2200, 1620)), after=bucket(lambda t: .8))
S(T('रुको, रुको') - .2, khet('dawn', 'dry'), C1(GOVARDHAN, 960, face=-.1, brow=1, mouth=None, arms=('gesture', 'gesture'), talk=[sp('रुको, रुको', 'पानी मेरा है', 1)]),
  bubbles=[('ये पानी मेरा है!', 960, 160, (0, 1), T('रुको, रुको'), E('रुको, रुको') + 2.4)], after=lambda c, t: roar_lines(c, 960, 620, t, -1, .9), push=(1.0, 1.08))
S(T('माधव बोला, गोवर्धन जी, आपने') - .2, khet('dawn', 'dry'), C1(MADHAV, 960, face=.1, mouth=None, brow_tilt=1, arms=('present', 'down'), talk=[sp('गोवर्धन जी, आपने कल', 'मुझे बेचा है')]),
  bubbles=[B('कल ही तो बेचा है!', 960, 160, (0, 1), 'गोवर्धन जी, आपने कल', 'मुझे बेचा है')])
S(T('ये कुआँ मुझे बेचा') - .2, khet('dawn', 'dry'), X(MADHAV, 760, G, .92, face=.4, mouth=None, brow_tilt=1, arms=('down', 'gesture'), talk=[sp('ये कुआँ मुझे बेचा')]),
  X(GOVARDHAN, 1450, G, .95, face=-.4, eyes='half', mouth='smirk', arms=('chin', 'down')), push=(1.0, 1.05), focus=(1100, 600))
tth = T('गोवर्धन ठहाका मार कर')
S(tth - .2, khet('dawn', 'dry'), C1(GOVARDHAN, 960, face=0, laugh=True, arms=('hat', 'down')), after=pop(tth + .5, 'हा हा हा!', 1400, 300, 100, '#7A3E8E', 2.0))
S(T('हाँ, कुआँ बेचा था') - .2, khet('dawn', 'dry'), X(GOVARDHAN, 1500, G, .98, face=-.4, mouth=None, eyes='half', arms=('down', 'present'), carry='patta', talk=[sp('हाँ, कुआँ बेचा था')]),
  X(MADHAV, 1020, G, .9, face=.4, eyes='wide', mouth='o'), bubbles=[B('हाँ, कुआँ बेचा था.', 1450, 220, (0, 1), 'हाँ, कुआँ बेचा था')], push=(1.0, 1.06), focus=(1250, 600))
S(T('पर पट्टे में पानी का नाम') - .2, khet('dawn', 'dry'), after=lambda c, t: patta(c, 960, 540, 1.7, t, thumbs=2, water=t > T('पानी का नाम कहाँ'), rot=-3), push=(1.0, 1.1))
S(T('पानी तो मेरा है! पानी चाहिए') - .2, khet('dawn', 'dry'), C1(GOVARDHAN, 960, face=.1, mouth=None, eyes='half', arms=('gesture', 'down'), talk=[sp('पानी तो मेरा है', 'अलग पैसे दो')]),
  bubbles=[B('पानी के अलग पैसे दो!', 960, 160, (0, 1), 'पानी चाहिए, तो उसके', 'अलग पैसे दो')], after=coins_heap(1500, 1000, 1.2))
trc = T('माधव के हाथ से रस्सी छूट')
S(trc - .2, khet('dawn', 'dry'), X(MADHAV, 1040, G, .9, face=.4, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat')), X(GOVARDHAN, 1640, G, .95, face=-.4, mouth='smirk'),
  after=bucket(lambda t: .8 * (1 - K(t, trc + .8, .5))), push=(1.0, 1.08), focus=(1250, 600))
tdh = T('बाल्टी धड़ाम से वापस')
S(tdh - .2, neeche(1.0, lambda t: K(t, tdh, .9) if t < tdh + .9 else 1.0), after=many(splash_at(tdh + .9, 960, 540, 2.4), pop(tdh + .9, 'धड़ाम!', 960, 200, 130, '#D94F4A', 1.6)))
tss = T('शोर सुन कर गाँव वाले')
S(tss - .2, khet('day', 'dry'), *[X(sp_, 0, G, .72, face=.3 if x < 960 else -.3, eyes='wide', mouth='o', move=(tss + .2 * i, tss + 2.4 + .2 * i, -250 if x < 960 else 2200, x))
                                  for i, (sp_, x) in enumerate(zip((GAON1, GAON2, DADI, OLD_MAN), (240, 470, 1640, 1830)))],
  X(MADHAV, 900, G, .82, face=.3, eyes='half', mouth='flat'), X(GOVARDHAN, 1600 - 220, G, .86, face=-.3, mouth='smirk'))
S(T('एक ने कहा, ये तो धोखा') - .2, gaon, C1(GAON2, 960, face=.1, brow=1, mouth=None, arms=('gesture', 'down'), talk=[sp('ये तो धोखा है')]),
  bubbles=[B('ये तो धोखा है!', 960, 160, (0, 1), 'ये तो धोखा है')])
S(T('दूसरे ने कहा, पर पट्टे में') - .2, gaon, C1(GAON1, 960, face=-.1, eyes='half', mouth=None, arms=('chin', 'down'), talk=[sp('पर पट्टे में तो सच में', 'पानी नहीं लिखा')]),
  bubbles=[B('पर पानी तो नहीं लिखा...', 960, 160, (0, 1), 'पर पट्टे में तो सच में', 'पानी नहीं लिखा')])
S(T('बेचारा माधव उदास हो कर') - .2, khet('eve', 'dry'), X(MADHAV, 760, G + 20, .9, face=.2, eyes='half', mouth='flat', brow_tilt=1), push=(1.0, 1.15), focus=(760, 640))
S(T('उसकी आँखों में आँसू') - .2, khet('eve', 'dry'), C1(MADHAV, 960, face=0, eyes='half', mouth='flat', brow_tilt=1), after=tear(960, 1300, 1.6))
tdd = T('तभी गाँव की दादी बोलीं')
S(tdd - .2, khet('eve', 'dry'), X(MADHAV, 1100, G, .9, face=-.3, eyes='half', mouth='flat', brow_tilt=1),
  X(DADI, 0, G, .82, face=.4, mouth=None, talk=[sp('बेटा, रो मत')], move=(tdd, tdd + 1.6, -150, 700)), bubbles=[B('बेटा, रो मत.', 700, 270, (0, 1), 'बेटा, रो मत')])
S(T('आगरा जाओ') - .2, khet('eve', 'dry'), C1(DADI, 960, face=.1, mouth=None, arms=('gesture', 'down'), talk=[sp('आगरा जाओ', 'ज़रूर मिलेगा')]),
  bubbles=[B('बादशाह इंसाफ़ करेंगे!', 960, 160, (0, 1), 'बादशाह अकबर के दरबार', 'ज़रूर मिलेगा')], after=sparkle(960, 500, 380, 220, 8))

# =================================================================== 4. the court
t4 = CH('बादशाह का दरबार') + 1.4
S(t4, raasta, X(MADHAV, 0, G, .82, face=.5, mouth='flat', move=(t4, t4 + 5.5, -150, 2050)), after=tag('आगरा की ओर', 1500, 300, t4 + .5, t4 + 5.0, '#B3262A'))
tdb = T('बादशाह का दरबार बहुत बड़ा')
S(tdb - .2, court, X(AKBAR, 1510, 760, .62, face=-.4), X(COURTIER, 260, G, .78, face=.3), X(COURTIER2, 560, G, .78, face=.3), X(HUKUMCHAND, 1200, G, .8, face=-.3),
  X(SOLDIER, 1800, G, .8, face=-.4), after=sparkle(1510, 520, 300, 200, 10), push=(1.0, 1.12), focus=(1200, 560))
tmj = T('माधव ने हाथ जोड़ कर')
S(tmj - .2, court, X(AKBAR, 1510, 760, .62, face=-.4, eyes='wide'), X(MADHAV, 800, G, .9, face=.4, mouth=None, arms=('present', 'present'), talk=[(tmj, tmj + 4.5)]),
  X(COURTIER, 300, G, .78, face=.3))
tbg = T('बादशाह ने गोवर्धन को भी')
S(tbg - .2, court, C1(AKBAR, 960, face=.1, brow=1, mouth=None, arms=('gesture', 'down'), talk=[(tbg + .2, tbg + 2.6)]),
  bubbles=[('गोवर्धन को बुलाओ!', 960, 160, (0, 1), tbg + .2, tbg + 3.0)])
tst = T('गोवर्धन सीना तान कर आया')
S(tst - .2, court, X(AKBAR, 1510, 760, .62, face=-.4), X(MADHAV, 500, G, .86, face=.4, eyes='half', mouth='flat'),
  X(GOVARDHAN, 0, G, .95, face=-.4, mouth='smirk', eyes='half', move=(tst, tst + 2.4, 2200, 1150)))
S(T('और पट्टा दिखा कर बोला') - .2, court, C1(GOVARDHAN, 960, face=.1, mouth=None, eyes='half', arms=('down', 'present'), carry='patta', talk=[sp('जहाँपनाह, देख लीजिए', 'पानी नहीं', 1)]),
  bubbles=[B('सिर्फ़ कुआँ लिखा है!', 900, 160, (.1, 1), 'इसमें सिर्फ़ कुआँ', 'पानी नहीं')])
S(T('इसमें सिर्फ़ कुआँ') - .2, court, after=lambda c, t: patta(c, 960, 540, 1.7, t, thumbs=2, water=t > T('पानी नहीं', 1, after=T('इसमें सिर्फ़ कुआँ')), rot=3), push=(1.0, 1.1))
tfs = T('दरबारी आपस में फुसफुसाने')
S(tfs - .2, court, X(COURTIER, 560, G, .9, face=.5, mouth=None, talk=[(tfs, tfs + 3)], arms=('chin', 'down')), X(HUKUMCHAND, 900, G, .92, face=-.5, mouth=None, talk=[(tfs + .4, tfs + 3)]),
  X(COURTIER2, 1300, G, .9, face=-.4, eyes='wide'), after=many(pop(tfs + .3, 'फुस फुस...', 730, 300, 80, '#7A3E8E', 2.4)), push=(1.0, 1.06), focus=(900, 600))
S(T('बात तो सही है') - .2, court, C1(HUKUMCHAND, 960, face=-.1, eyes='half', mouth=None, arms=('chin', 'down'), talk=[sp('बात तो सही है', 'कहाँ लिखा है', 1)]),
  bubbles=[B('पानी कहाँ लिखा है?', 960, 160, (0, 1), 'बात तो सही है')])
S(T('बादशाह भी सोच में पड़') - .2, court, C1(AKBAR, 960, face=.1, eyes='half', mouth='flat', arms=('chin', 'down')), after=qm(960, 280))
tbt = T('फिर उन्होंने बीरबल की तरफ़')
S(tbt - .2, court, X(AKBAR, 1250, G, .92, face=-.4, eyes='wide', arms=('down', 'gesture')), X(BIRBAL, 0, G, .9, face=.4, mouth='smile', move=(tbt, tbt + 1.6, -150, 700)))
S(T('बीरबल, अब तुम ही बताओ') - .2, court, C1(AKBAR, 960, face=.1, mouth=None, arms=('gesture', 'down'), talk=[sp('बीरबल, अब तुम ही बताओ', 'पानी किसका', 1)]),
  bubbles=[B('कुएँ का पानी किसका?', 960, 160, (0, 1), 'बीरबल, अब तुम ही बताओ')])
tbm = T('बीरबल ने मूँछों में मुस्कुरा')
S(tbm - .2, court, C1(BIRBAL, 960, face=.1, eyes='half', mouth=None, arms=('chin', 'down'), talk=[sp('जहाँपनाह, ये मामला', 'ही सुलझेगा')]),
  after=many(bulb(1380, 280), burst(tbm + .2, 1380, 280, 500, '#FFE08A'), sparkle(1380, 300, 200, 150)), bubbles=[B('मामला कुएँ पर सुलझेगा!', 900, 160, (0, 1), 'जहाँपनाह, ये मामला', 'ही सुलझेगा')])
S(T('ये मामला कुएँ पर') - .2, court, X(BIRBAL, 760, G, .95, face=.4, mouth=None, eyes='half', arms=('down', 'gesture'), talk=[sp('ये मामला कुएँ पर', 'ही सुलझेगा')]),
  X(AKBAR, 1250, G, .95, face=-.4, eyes='wide', mouth='o'), bubbles=[B('मामला कुएँ पर सुलझेगा!', 760, 230, (0, 1), 'ये मामला कुएँ पर', 'ही सुलझेगा')])
S(T('कल सुबह हम सब हरिपुर') - .2, court, X(BIRBAL, 760, G, .92, face=.4, mouth=None, arms=('down', 'gesture'), talk=[sp('कल सुबह हम सब', 'हरिपुर चलेंगे')]),
  X(AKBAR, 1250, G, .92, face=-.4, mouth='smile'), X(MADHAV, 300, G, .84, face=.4, eyes='wide', mouth='smile'), bubbles=[B('कल हरिपुर चलेंगे!', 760, 230, (0, 1), 'कल सुबह हम सब', 'हरिपुर चलेंगे')])

# =================================================================== 5. Birbal's judgement
t5 = CH('बीरबल का फ़ैसला') + 1.4
S(t5, lambda c, t: (haripur_khet(c, t, 'day', 'dry', WX, WS, .4), toran(c, 70, '#F2C84A')), *villagers(), X(BOY, 700, G, .55, face=.3, mouth='open', bounce=(0, 99)),
  X(GIRL, 880, G, .55, face=.2, mouth='smile', bounce=(0, 99)), push=(1.0, 1.05))
tsw = T('बादशाह की सवारी आई')
S(tsw - .2, lambda c, t: (chaupal_peepal(c, t), toran(c, 70, '#F2C84A')), after=many(elephant_ride(tsw - .1, tsw + 2.0, 2300, 1350), pop(tsw + 2.0, 'वाह!', 600, 300, 110, '#B3262A', 1.4)), *villagers(xs=(200, 420, 640, 800), laugh=False, eyes='wide', mouth='o'))
tch = T('बीरबल आए, और सारा गाँव')
S(tch - .2, khet('day', 'dry', .5), X(AKBAR, 1660, G, .8, face=-.4, mouth='smile'), X(BIRBAL, 0, G, .82, face=.4, mouth='smile', move=(tch, tch + 1.8, -150, 800)),
  X(GOVARDHAN, 520, G, .84, face=.3, mouth='smirk'), X(MADHAV, 280, G, .8, face=.3, eyes='half'), *villagers(s=.6, xs=(90, 1840, 1960, -300)), push=(1.06, 1.0))
S(T('बीरबल ने गोवर्धन से पूछा') - .2, khet('day', 'dry', .5), X(BIRBAL, 1000, G, .95, face=-.4, mouth=None, arms=('down', 'gesture'), talk=[sp('तो गोवर्धन जी, आपने', 'बेच दिया है')]),
  X(GOVARDHAN, 560, G, .98, face=.4, mouth='smirk', eyes='half'), bubbles=[B('कुआँ बेच दिया है?', 1000, 230, (0, 1), 'तो गोवर्धन जी, आपने', 'बेच दिया है')], push=(1.0, 1.06), focus=(800, 600))
S(T('आपने कुआँ माधव को बेच') - .2, khet('day', 'dry', .5), C1(GOVARDHAN, 960, face=.1, eyes='half', mouth='smirk', arms=('chin', 'down')), after=pop(T('आपने कुआँ माधव को बेच') + .2, '?', 1350, 300, 150, '#3A7EC8', 1.8))
S(T('गोवर्धन बोला, जी हाँ हुज़ूर') - .2, khet('day', 'dry', .5), C1(GOVARDHAN, 960, face=.1, mouth=None, eyes='half', arms=('chin', 'down'), talk=[sp('गोवर्धन बोला, जी हाँ हुज़ूर')]),
  bubbles=[B('जी हाँ हुज़ूर.', 960, 160, (0, 1), 'गोवर्धन बोला, जी हाँ हुज़ूर')])
S(T('बीरबल ने फिर पूछा') - .2, khet('day', 'dry', .5), C1(BIRBAL, 960, face=-.1, eyes='half', mouth=None, arms=('down', 'gesture'), talk=[sp('और इस कुएँ का पानी', 'आपका है')]),
  bubbles=[B('और पानी आपका है?', 960, 160, (0, 1), 'और इस कुएँ का पानी', 'आपका है')])
tzk = T('गोवर्धन ने ज़ोर से कहा')
S(tzk - .2, khet('day', 'dry', .5), C1(GOVARDHAN, 960, face=0, mouth=None, brow=1, arms=('hat', 'gesture'), talk=[sp('जी हाँ हुज़ूर, एक एक', 'बूँद मेरी है')]),
  bubbles=[B('एक एक बूँद मेरी है!', 960, 160, (0, 1), 'जी हाँ हुज़ूर, एक एक', 'बूँद मेरी है')], after=lambda c, t: roar_lines(c, 960, 620, t, -1, .7), push=(1.0, 1.1))
ttl = T('बीरबल ने ताली बजाई')
S(ttl - .2, khet('day', 'dry', .5), C1(BIRBAL, 960, face=.1, mouth=None, eyes='half', arms=('gesture', 'gesture'), talk=[sp('बहुत ख़ूब')]),
  after=pop(ttl + .3, 'ताली!', 960, 380, 80, '#9A6A10', 1.0), bubbles=[B('बहुत ख़ूब!', 960, 160, (0, 1), 'बहुत ख़ूब')])
S(T('तब तो बात बिल्कुल साफ़') - .2, khet('day', 'dry', .8), X(BIRBAL, 880, G, .95, face=.5, mouth=None, arms=('down', 'present'), talk=[sp('तब तो बात बिल्कुल साफ़')]),
  X(GOVARDHAN, 400, G, .9, face=.4, eyes='half', mouth='smirk'), push=(1.0, 1.08), focus=(1000, 600))
tkm = T('कुआँ माधव का है, और उसमें')
S(tkm - .2, khet('day', 'dry', 1.0), X(BIRBAL, 760, G, .92, face=.5, mouth=None, arms=('down', 'present'), talk=[sp('कुआँ माधव का है, और', 'पानी रखा है')]),
  after=labels(tkm + .2), push=(1.0, 1.04), focus=(1100, 600))
S(T('तो आप माधव के कुएँ में') - .2, khet('day', 'dry', .5), C1(BIRBAL, 960, face=.1, mouth=None, arms=('chin', 'down'), talk=[sp('तो आप माधव के कुएँ', 'क्यों रख रहे हैं')]),
  bubbles=[B('पानी मुफ़्त में क्यों रखा है?', 960, 160, (0, 1), 'तो आप माधव के कुएँ', 'क्यों रख रहे हैं')])
tys = T('या तो आज शाम तक')
S(tys - .2, khet('day', 'dry', 1.0), C1(BIRBAL, 960, face=.1, mouth=None, brow=1, arms=('down', 'gesture'), talk=[sp('या तो आज शाम तक', 'निकाल लीजिए')]),
  after=burst(tys + .1, 960, 500, 800, '#FFE08A'), bubbles=[B('शाम तक पानी निकालो!', 960, 160, (0, 1), 'या तो आज शाम तक', 'निकाल लीजिए')], push=(1.0, 1.08))
tkr = T('या फिर हर दिन माधव को')
S(tkr - .2, khet('day', 'dry', .6), X(BIRBAL, 760, G, .95, face=.4, mouth=None, arms=('down', 'gesture'), talk=[sp('या फिर हर दिन', 'किराया दीजिए')]),
  X(MADHAV, 1650, G, .86, face=-.4, eyes='wide', mouth='smile'), after=many(pop(T('कुएँ का किराया') + .2, 'किराया!', 1150, 300, 110, '#C88A10', 2.0), AR(T('कुएँ का किराया'), 1500, 300, 700, 8, 1.6, 200)))
S(T('गोवर्धन का मुँह खुला') - .2, khet('day', 'dry', .5), C1(GOVARDHAN, 960, face=0, eyes='wide', mouth='o', brow=1, shiver=True), after=many(sweat_drops(960, 1300, 1.6), pop(T('खुला का खुला') + .1, '?!', 1380, 300, 140, '#D94F4A', 1.8)))
S(T('उसने कुएँ में झाँका') - .2, neeche(1.0, None, GOVARDHAN), push=(1.0, 1.15))
S(T('इतना सारा पानी, एक शाम') - .2, khet('day', 'dry', .5), C1(GOVARDHAN, 960, face=.1, eyes='wide', mouth='flat', brow_tilt=1, arms=('hat', 'down')), after=qm(960, 280, '#7A3E8E'))
tdo = T('उसने दो बाल्टी खींचीं')
def pulls(c, t):
    k = .5 + .5 * math.sin((t - tdo) * 5); kuan_balti(c, WX, 1000, WS, k)
    n = min(9, max(0, int((t - tdo) * 1.3) + 1)); dtext(c, ''.join('०१२३४५६७८९'[int(ch)] for ch in str(n)) + ' बाल्टी', 600, 300, 90, SERIF, '#3A7EC8', 'center', 255, wght=700)
S(tdo - .2, khet('day', 'dry', .5), X(GOVARDHAN, 1060, G, .92, face=.4, eyes='wide', mouth='open', arms=('present', 'gesture'), shiver=True), after=many(pulls, sweat_drops(1060, G, .92, 4)),
  push=(1.0, 1.08), focus=(1150, 600))
S(T('पसीने से तर हो गया') - .2, khet('day', 'dry', .5), C1(GOVARDHAN, 960, face=0, eyes='half', mouth='open', brow_tilt=1), after=sweat_drops(960, 1300, 1.6, 6))
tzr = T('पर पानी ज़रा भी कम')
S(tzr - .2, neeche(1.0, None), after=pop(tzr + .4, 'ज़रा भी कम नहीं!', 960, 190, 96, '#D94F4A', 2.4))
thp = T('सारा गाँव हँस पड़ा')
S(thp - .2, khet('day', 'dry', .5), *villagers(laugh=True, s=.78, xs=(240, 470, 700, 1700)), X(BOY, 900, G, .55, laugh=True), X(GOVARDHAN, 1420, G, .9, face=-.2, eyes='half', mouth='flat', brow_tilt=1),
  after=pop(thp + .3, 'हा हा हा!', 960, 280, 110, '#2E8A3E', 2.2))
S(T('आख़िर गोवर्धन ने हाथ जोड़') - .2, khet('day', 'dry', .5), C1(GOVARDHAN, 960, face=0, eyes='half', mouth=None, brow_tilt=1, arms=('present', 'present'), talk=[sp('माफ़ कर दीजिए हुज़ूर', 'ग़लती हो गई')]),
  after=tear(960, 1300, 1.6), bubbles=[B('माफ़ कर दीजिए हुज़ूर!', 960, 160, (0, 1), 'माफ़ कर दीजिए हुज़ूर', 'ग़लती हो गई')])
S(T('कुआँ भी माधव का, और पानी') - .2, khet('day', 'dry', .9), X(GOVARDHAN, 700, G, .95, face=.4, mouth=None, eyes='half', arms=('present', 'present'), talk=[sp('कुआँ भी माधव का', 'पानी भी माधव का')]),
  X(MADHAV, 1650, G, .9, face=-.4, mouth='smile', eyes='wide'), bubbles=[B('पानी भी माधव का!', 760, 230, (0, 1), 'कुआँ भी माधव का', 'पानी भी माधव का')])
tjr = T('बादशाह ने कहा, गोवर्धन, धोखे')
S(tjr - .2, khet('day', 'dry', .5), C1(AKBAR, 960, face=.1, mouth=None, brow=1, arms=('gesture', 'down'), talk=[sp('गोवर्धन, धोखे की सज़ा', 'जुर्माना दोगे')]),
  bubbles=[B('सौ अशर्फ़ियाँ जुर्माना!', 960, 160, (0, 1), 'गोवर्धन, धोखे की सज़ा', 'जुर्माना दोगे')], after=coins_heap(1550, 1060, 1.4))

# =================================================================== 6. sweet water for all + lessons
t6 = CH('सबका मीठा पानी') + 1.4
S(t6, khet('day', 'dry', .6), X(MADHAV, 760, G, .92, face=.4, mouth='smile', arms=('present', 'present')), X(AKBAR, 1250, G, .92, face=-.4, mouth='smile'),
  X(BIRBAL, 1650, G, .88, face=-.4, mouth='smile', arms=('chin', 'down')))
S(T('और फिर एक बहुत प्यारी') - .2, khet('day', 'dry', .6), C1(MADHAV, 960, face=.1, mouth='smile', eyes='half', arms=('present', 'present')), after=hearts(960, 300))
S(T('जहाँपनाह, मुझे जुर्माने की') - .2, khet('day', 'dry', .6), C1(MADHAV, 960, face=.1, mouth=None, arms=('present', 'present'), talk=[sp('जहाँपनाह, मुझे जुर्माने', 'नहीं चाहिए')]),
  bubbles=[B('मुझे अशर्फ़ियाँ नहीं चाहिए.', 960, 160, (0, 1), 'जहाँपनाह, मुझे जुर्माने', 'नहीं चाहिए')])
tpy = T('इनसे गाँव में एक प्याऊ')
S(tpy - .2, pyaau_set, X(BOY, 600, G, .6, face=.4, mouth='smile', bounce=(tpy + 1, tpy + 4)), X(GIRL, 1320, G, .6, face=-.4, mouth='smile', eyes='closed'),
  X(OLD_MAN, 1650, G, .78, face=-.4, mouth='smile'), after=many(burst(tpy + .4, 960, 700, 700, '#BFF0FF'), sparkle(960, 700, 360, 160)))
tgy = T('और गोवर्धन जी, आपकी गाय')
S(tgy - .2, khet('day', 'dry', .8), X(MADHAV, 760, G, .9, face=.4, mouth=None, arms=('down', 'present'), talk=[sp('और गोवर्धन जी, आपकी गाय', 'पी सकती है')]),
  after=many(lambda c, t: cow(c, 1000 + 40 * math.sin(t * .5), 1010, .9, t), lambda c, t: balti(c, 1180, 1010, .6, t), hearts(1000, 600)), push=(1.0, 1.06), focus=(960, 640))
S(T('इस कुएँ का पानी पी') - .2, khet('day', 'dry', .8), after=many(lambda c, t: cow(c, 960, 1180, 1.6, t), lambda c, t: balti(c, 1240, 1180, 1.0, t), sparkle(1100, 800, 300, 160, 8)), push=(1.0, 1.06), focus=(1000, 700))
S(T('ये सुन कर गोवर्धन की') - .2, khet('day', 'dry', .5), C1(GOVARDHAN, 960, face=0, eyes='half', mouth='smile', brow_tilt=1), after=tear(960, 1300, 1.6))
tbd = T('उस दिन उसने सच में बदलना')
S(tbd - .2, pyaau_set, X(GOVARDHAN_KIND, 760, G, .95, face=.4, mouth='smile', arms=('down', 'present')), X(BOY, 1150, G, .6, face=-.4, mouth='smile', eyes='closed'),
  after=lambda c, t: lota(c, hand_xy(760, G, .95, 'present', 1)[0] + 20, hand_xy(760, G, .95, 'present', 1)[1] + 10, .7, t, pour=True))
tus = T('उस साल माधव के खेत')
S(tus - .2, gold_turn(tus + 2.0), X(MADHAV, 700, G, .9, face=.4, eyes='wide', mouth='o', arms=('down', 'present')), after=pop(tus + 2.2, 'जादू!', 600, 300, 120, '#C88A10', 2.0), push=(1.0, 1.06), focus=(700, 700))
tbs = T('और गेहूँ की बालियाँ सोने की तरह चमक उठीं')
S(tbs - .2, khet('day', 'gold', 1.0), C1(MADHAV, 700, face=.3, laugh=True, arms=('hat', 'hat')), after=sparkle(1300, 700, 500, 200, 12))
tut = T('गाँव में बड़ा सा उत्सव')
S(tut - .2, utsav, *villagers(s=.72, xs=(200, 400, 1640, 1830), laugh=True), X(MADHAV, 620, G, .82, laugh=True, arms=('hat', 'hat')), X(BOY, 860, G, .55, laugh=True, bounce=(0, 99)),
  after=many(lambda c, t: dhol(c, 990, 860, .55, t), lambda c, t: phool_barsat(c, t, tut, 50, 6)))
S(T('बादशाह ने बीरबल की पीठ') - .2, utsav, X(AKBAR, 760, G, .95, face=.4, laugh=True, arms=('down', 'gesture')), X(BIRBAL, 1200, G, .95, face=-.4, mouth='smile', arms=('chin', 'down')),
  after=lambda c, t: phool_barsat(c, t, tut, 30, 8), push=(1.0, 1.08), focus=(980, 600))
S(T('बीरबल, आज तो तुमने') - .2, utsav, C1(AKBAR, 960, face=.1, mouth=None, eyes='half', arms=('gesture', 'down'), talk=[sp('बीरबल, आज तो तुमने', 'अक़्ल घोल दी')]),
  bubbles=[B('पानी में भी अक़्ल घोल दी!', 960, 160, (0, 1), 'बीरबल, आज तो तुमने', 'अक़्ल घोल दी')])
ts1 = T('तो बच्चो, इस कहानी की पहली')
S(ts1 - .2, khet('day', 'dry', .5), X(GOVARDHAN, 1060, G, .92, face=.4, eyes='wide', mouth='open', arms=('present', 'gesture'), shiver=True),
  after=many(lambda c, t: kuan_balti(c, WX, 1000, WS, .5 + .5 * math.sin(t * 5)), sweat_drops(1060, G, .92, 4)))
S(T('आख़िर में ख़ुद अपनी चाल') - .2, khet('day', 'dry', .5), C1(GOVARDHAN, 960, face=0, eyes='wide', mouth='open', brow_tilt=1), after=sweat_drops(960, 1300, 1.6, 6))
S(T('दूसरी सीख') - .2, court, C1(BIRBAL, 960, face=.1, eyes='half', mouth='smirk', arms=('chin', 'down')), after=many(bulb(1350, 300), sparkle(1350, 300, 160, 120)))
S(T('ठंडे दिमाग़ से सोचो') - .2, utsav, X(AKBAR, 760, G, .95, face=.4, laugh=True), X(BIRBAL, 1200, G, .95, face=-.4, eyes='half', mouth='smirk', arms=('chin', 'down')), after=bulb(1200, 380))
S(T('और तीसरी सीख') - .2, pyaau_set, X(BOY, 600, G, .6, face=.4, mouth='smile'), X(GIRL, 1320, G, .6, face=-.4, eyes='closed', mouth='smile'),
  after=lambda c, t: cow(c, 1650, 1010, .7, t))
S(T('किसी प्यासे को') - .2, pyaau_set, X(GOVARDHAN_KIND, 700, G, .92, face=.4, mouth='smile', arms=('down', 'present')), X(GIRL, 1150, G, .6, face=-.4, mouth='smile'),
  after=lambda c, t: lota(c, hand_xy(700, G, .92, 'present', 1)[0] + 20, hand_xy(700, G, .92, 'present', 1)[1] + 10, .7, t, pour=True))
S(T('अब तुम बताओ') - .2, khet('day', 'gold', 1.0), X(BIRBAL, 860, G, .95, face=.3, mouth=None, arms=('down', 'present'), talk=[sp('अब तुम बताओ', 'ज़रूर बताना')]),
  after=sparkle(1100, 500, 260, 260, 10))
S(T('कमेंट में ज़रूर बताना') - .2, khet('day', 'gold', 1.0), C1(BIRBAL, 960, face=.1, mouth='smile', eyes='half', arms=('down', 'gesture')), after=sparkle(960, 500, 360, 220, 10))
S(T('ऐसी ही और कहानियों') - .2, khet('eve', 'gold', 1.0), X(AKBAR, 560, G, .9, face=.45, mouth='smile', arms=('down', 'gesture')),
  X(BIRBAL, 900, G, .9, face=.3, mouth='smile', arms=('chin', 'down')), X(MADHAV, 1700, G, .86, face=-.45, mouth='smile'), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('तो चलो सुनते हैं') + .8, CH('जादुई मीठा कुआँ') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#DDF2FF', 170 * a, blur=80))
        dtext(c, 'अकबर-बीरबल', 960, 360, 56, SERIF, '#2E6E9E', 'center', 255 * a, wght=700)
        dtext(c, 'कुएँ का पानी', 960, 560, 150, SERIF, '#2A1D12', 'center', 255 * a, wght=700)
        dtext(c, 'किसका?', 960, 750, 170, SERIF, '#B3262A', 'center', 255 * a, wght=700)
    statement(c, t, T('अकबर बीरबल के ये किस्से') + .3, T('आगरा के पास एक छोटा') - .3, 'लोककथा, इतिहास नहीं', y=200, size=70)
    statement(c, t, ts1 + .2, T('दूसरी सीख') - .3, 'धोखा देने वाला ख़ुद फँसता है', y=200, size=60)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'ठंडे दिमाग़ से सोचो', y=200, size=64)
    statement(c, t, T('और तीसरी सीख') + .2, T('अब तुम बताओ') - .3, 'पानी सबका है', y=200, size=66)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'तुम बीरबल होते तो?', sub='कमेंट में बताओ', y=200, size=64)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('तो चलो सुनते हैं'))],
                  pulse=[(T('उसने दो बाल्टी खींचीं'), T('सारा गाँव हँस पड़ा'))],
                  hits=[T('रुको! ये पानी मेरा है') + .1, T('बाल्टी धड़ाम से वापस') + .9, T('या तो आज शाम तक') + .1],
                  drops=[(T('गाँव वाले उसे जादुई मीठा') - .2, T('गाँव वाले उसे जादुई मीठा') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
