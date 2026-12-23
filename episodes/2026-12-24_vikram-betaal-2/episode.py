"""विक्रम-बेताल | कहानी 2: किसकी दुल्हन? — बैताल पच्चीसी tale 2 (मधुमालती और तीन वर), told family-friendly:
the girl falls into a magic sleep (not death), one stays by her side, one prays at the Ganga, one learns a waking mantra.
Narrated by मधुमालती herself (first person). Kids' cartoon kahani, 100% cartoon (tools/cartoon.py)."""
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
    'फिर वही पुराना पेड़': 'बेताल फिर पकड़ा गया', 'तीन रिश्ते एक साथ': 'तीन तीन दूल्हे!', 'नींद वाला नीला फूल': 'जादुई नींद',
    'तीन अलग रास्ते': 'कौन क्या करेगा?', 'जगाने वाला मंत्र': 'पहाड़ के ऋषि', 'बेताल का दूसरा सवाल': 'शादी किससे?'})
def sp(a, b=None, n=1): return (T(a), E(b or a, n))
GROUND = 1010
HEAD = lambda y, s: y - 419 * s
THRONE = (1510, 760, .62)

# ---------------------------------------------------------------- scene builder
class X:
    """one actor: talk=[(a,b)], move=(t0,t1,x0,x1), laugh, tear; ride = Betaal on the shoulder (talk ranges for him);
    hold(c, hx, hy, s, t) draws a prop in the right hand; chandan = sandal dots on the cheeks; smoke = angry ears"""
    def __init__(self, spec, x, y, s, talk=(), move=None, laugh=False, tear=False, ride=None, hold=None, arm='present', chandan=None,
                 smoke=False, garland=False, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.laugh, self.tear = spec, x, y, s, talk, move, laugh, tear
        self.ride, self.hold, self.arm, self.chandan, self.smoke, self.garland, self.kw = ride, hold, arm, chandan, smoke, garland, kw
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
def fruit_hold(c, x, y, s, t): jadui_phal(c, x, y - 20 * s, .8 * s, t)
def fruit_bitten(c, x, y, s, t): jadui_phal(c, x, y - 20 * s, .8 * s, t, bitten=True)
def lotus_hold(c, x, y, s, t): lotus(c, x, y - 10 * s, .55 * s, t)
def haar_hold(c, x, y, s, t): gold_haar(c, x, y + 20 * s, .45 * s, t)
def sparkle_burst(x, y, r=170):
    def f(c, t): sparkles_around(c, t, x, y, r, r * .7, 8, '#FFF6C8', 16)
    return f

# ---------------------------------------------------------------- today's sets / props / helpers
class F:
    """any drawing as a cast member: fn(c, t)"""
    def __init__(self, fn): self.fn = fn
    def draw(self, c, t): self.fn(c, t)

def ghar(c, t): dharmpur(c, t)
def baag(c, t): bagicha(c, t)
def kinara(c, t): jungle_kinara(c, t)
def jhopdi(c, t): vaman_jhopdi(c, t)
def jhopdi_rain(c, t): vaman_jhopdi(c, t, weather='rain')
def ghat(c, t): ganga_ghat(c, t)
def parvat(c, t): pahad(c, t)
def parvat_far(c, t): pahad(c, t, hut=False, tree=False)
def raah(c, t): jungle_path(c, t, 'day')
def kamra(c, t): house_inside(c, t)
def mandap(c, t): vivah_mandap(c, t)

def paudha(c, x, y, s, t):          # little sapling in a clay pot (Vaman's gift)
    poly(c, [(x - 34 * s, y - 40 * s), (x + 34 * s, y - 40 * s), (x + 24 * s, y + 20 * s), (x - 24 * s, y + 20 * s)], '#C8703A', 3)
    c.drawLine(x, y - 40 * s, x, y - 120 * s, ink(4, '#3E8A44'))
    for k, (dx, dy) in enumerate(((-30, -80), (30, -95), (-20, -120), (24, -130))): circ(c, x + dx * s, y + dy * s, 16 * s, '#4EA84E', 2.4)
def kitab(c, x, y, s, t):           # Madhusudan's book
    rect(c, x - 40 * s, y - 70 * s, x + 40 * s, y + 30 * s, '#B3262A', 3.4, r=4); rect(c, x - 30 * s, y - 60 * s, x + 30 * s, y - 40 * s, '#F2C84A', 2)
def mala(c, x, y, s, t):            # marigold garland in the hand
    for k in range(12):
        a = math.pi * 2 * k / 12; circ(c, x + 44 * s * math.cos(a), y + 50 * s + 60 * s * math.sin(a), 11 * s, '#F28A1A' if k % 2 else '#F2C21A', 1.6)
def diya_hold(c, x, y, s, t): diya(c, x, y, s * .9, t)
def lota_pour(c, x, y, s, t): lota(c, x, y, s * 1.0, t, pour=True)
def lota_hold(c, x, y, s, t): lota(c, x, y, s * 1.0, t)
def jadi(c, x, y, s, t):            # vaidya's herbs
    for k in range(4): c.drawLine(x, y, x + (k - 1.5) * 18 * s, y - 70 * s, ink(4, '#4E8E3A')); circ(c, x + (k - 1.5) * 18 * s, y - 74 * s, 9 * s, '#6EB84A', 2)

def sleeping(x=960, y=1000, s=1.2, k=None, **kw):
    """Madhu asleep on the flower cot; k = (t0, t1) animates waking up"""
    def f(c, t):
        kk = 0.0 if k is None else (K(t, k[0], k[1] - k[0]) if isinstance(k, tuple) else k)
        palang(c, x, y, s, t, k=kk, **kw)
        if kk < .3: neend_jadu(c, t, x - 120 * s, y - 230 * s)
    return F(f)
def on_grass(x, y, s=.62):
    return F(lambda c, t: (leti(c, x, y - 60 * s, s, MADHU, t, 0, eyes='closed'), neend_jadu(c, t, x - 150 * s, y - 200 * s)))
def notes(x, y, col='#3A7EC8'): return lambda c, t: singing_notes(c, t, x, y, 3, col)
def ring_sparkle(x, y, r, col='#F2C84A'): return lambda c, t: sparkles_around(c, t, x, y, r, r * .7, 9, col, 16)
def burst(t0, x, y, col='#FFE08A'): return lambda c, t: magic_burst(c, t, t0, x, y, 2.2, 700, col)

def boys_line(c, t, hl=None, q=True, bg=None):
    (bg or (lambda c, t: _grad(c, '#2A2A5A', '#4A3A7A', 0, 1080)))(c, t)
    _stars(c, t, n=50, y1=900)
    for k, sp_ in enumerate((MADHUSUDAN, GOVIND, VAMAN)):
        x = 480 + k * 480
        if hl == k: c.drawCircle(x, 760, 280, fp('#FFE08A', 130, blur=50))
        actor(c, x, 1010, .72, sp_, t, face=0, eyes='wide' if hl == k else 'dot', phase=k)
        if q: dtext(c, '?', x, 400 + 10 * math.sin(t * 3 + k), 110, SERIF, '#F2C84A', 'center', 255, wght=700)

V_RIDE = lambda **k: X(VIKRAM, k.pop('x', 960), k.pop('y', GROUND), k.pop('s', .9), ride=k.pop('ride', ()), **{'face': .3, **k})
BOYS = lambda **k: [X(VAMAN, k.get('x0', 520), GROUND, .62, **{'face': .3, **k.get('a', {})}),
                    X(GOVIND, k.get('x0', 520) + 230, GROUND, .62, **{'face': .3, **k.get('b', {})}),
                    X(MADHUSUDAN, k.get('x0', 520) + 460, GROUND, .62, **{'face': .3, **k.get('m', {})})]

# =================================================================== cold open
S(0, jhopdi, sleeping(1000), X(VAMAN, 1500, GROUND, .62, face=-.4, mouth='flat'), push=(1.0, 1.06), focus=(1000, 700))
S(T('और उसके पास तीन लड़के') - .2, jhopdi, sleeping(760), X(VAMAN, 1150, GROUND, .62, face=-.4), X(GOVIND, 1400, GROUND, .62, face=-.4), X(MADHUSUDAN, 1650, GROUND, .62, face=-.4, hold=kitab, arm='hold'))
S(T('तीनों एक साथ बोले, ये मुझसे') - .2, jhopdi, sleeping(560, s=1.0),
  X(VAMAN, 1000, GROUND, .62, face=-.2, talk=[sp('तीनों एक साथ बोले, ये मुझसे', 'शादी करेगी')], arms=('down', 'gesture')),
  X(GOVIND, 1300, GROUND, .62, face=-.2, talk=[sp('तीनों एक साथ बोले, ये मुझसे', 'शादी करेगी')], arms=('gesture', 'down')),
  X(MADHUSUDAN, 1600, GROUND, .62, face=-.2, talk=[sp('तीनों एक साथ बोले, ये मुझसे', 'शादी करेगी')], arms=('down', 'gesture')),
  bubbles=[B('ये मुझसे शादी करेगी!', 1300, 200, (0, 1), 'ये मुझसे शादी करेगी')])
S(T('वो लड़की मैं थी') - .2, baag, X(MADHU, 960, 1330, 1.4, face=.1, talk=[sp('वो लड़की मैं थी', 'मेरा नाम है मधुमालती')], arms=('down', 'chin')),
  push=(1.0, 1.04), after=sparkle_burst(960, 600, 380))
S(T('मेरी ये अनोखी कहानी') - .2, jungle, V_RIDE(x=0, move=(T('मेरी ये अनोखी कहानी'), T('मेरी ये अनोखी कहानी') + 6, 500, 1100)))
S(T('तो सुनो, विक्रम बेताल') - .2, tree, push=(1.0, 1.08), focus=BETAAL_BRANCH)

# =================================================================== 1. the old tree again
t1 = CH('फिर वही पुराना पेड़') + 1.4
S(t1 - .2, jungle, X(VIKRAM, 0, GROUND, .85, face=.4, move=(t1, t1 + 5, 200, 800)), push=(1.0, 1.05))
S(T('राजा विक्रम, फिर से उसी') - .2, tree, X(VIKRAM, 0, GROUND, .85, face=.4, move=(T('राजा विक्रम, फिर से उसी'), T('राजा विक्रम, फिर से उसी') + 3.5, 200, 900)))
S(T('बेताल डाल पर उल्टा') - .2, tree, push=(1.3, 1.45), focus=BETAAL_BRANCH)
S(T('बोला, अरे राजा, तुम फिर') - .2, jungle, Bt(960, 1000, 1.5, talk=[sp('बोला, अरे राजा, तुम फिर', 'तुम फिर आ गए')]),
  bubbles=[B('अरे राजा, फिर आ गए?', 960, 150, (0, 1), 'अरे राजा, तुम फिर', 'तुम फिर आ गए')])
S(T('राजा ने कुछ नहीं कहा') - .2, tree, X(VIKRAM, 900, 1330, 1.5, face=.4, mouth='flat', brow=-.3), push=(1.0, 1.05))
tc = T('वो पेड़ पर चढ़े')
S(tc - .2, tree_empty, V_RIDE(x=0, move=(tc + 2.0, tc + 6, 900, 1500), ride=()), push=(1.0, 1.04))
S(T('बेताल हँसा. ठीक है राजा') - .2, jungle, V_RIDE(x=960, ride=[sp('बेताल हँसा. ठीक है राजा', 'मैं उड़ जाऊँगा')], mouth='flat'),
  bubbles=[B('शर्त वही है!', 700, 180, (-.1, 1), 'ठीक है राजा, शर्त', 'शर्त वही है')])
S(T('पिछली बार भी तुम बोल') - .2, jungle, Bt(960, 1000, 1.5, laugh=True), after=pop(T('याद है? हा हा') + .3, 'हा हा!', 960, 200, 120, '#E4F3EC', 1.6),
  bubbles=[B('पिछली बार भी बोले थे!', 960, 150, (0, 1), 'पिछली बार भी तुम बोल', 'याद है')])
S(T('अब सुनो एक नई कहानी') - .2, jungle, Bt(960, 1000, 1.5, talk=[sp('अब सुनो एक नई कहानी')]), after=qmarks(960, 380, 380))
S(T('विक्रम और बेताल की ये') - .2, night_sky, Bt(1500, 980, 1.0), X(VIKRAM, 500, GROUND, .85, face=.4, mouth='smile'))
S(T('और उस रात बेताल ने जो') - .2, baag, X(MADHU, 960, 1330, 1.4, face=.2, talk=[sp('और उस रात बेताल ने जो', 'वो कहानी मेरी थी')], arms=('down', 'gesture')))

# =================================================================== 2. three proposals at once
t2 = CH('तीन रिश्ते एक साथ') + 1.4
S(t2 - .2, ghar, push=(1.0, 1.08), focus=(1300, 600))
S(T('वहाँ मेरे पिताजी, पंडित केशव') - .2, ghar, X(KESHAV, 1540, GROUND, .7, face=-.3, arms=('down', 'gesture')))
S(T('मैं उनकी इकलौती बेटी') - .2, ghar, X(KESHAV, 1240, GROUND, .7, face=-.3, laugh=False), X(MADHU, 960, GROUND, .58, face=.4, mouth='smile'), after=heart(1100, 380))
S(T('मुझे फूलों से बहुत प्यार') - .2, baag, X(MADHU, 1180, GROUND, .6, face=-.2, talk=[sp('मैं सारा दिन बगीचे में गाती')], hold=lotus_hold, arm='present'),
  after=notes(1260, 520, '#E8508A'))
S(T('जब मैं बड़ी हुई') - .2, ghar, X(KESHAV, 960, 1330, 1.45, face=0, arms=('down', 'chin'), brow=.4, mouth='flat'), after=qmarks(960, 330, 420))
tb = T('और फिर एक दिन, बड़ी मज़ेदार')
S(tb - .2, ghar, X(KESHAV, 1560, GROUND, .7, face=-.4, eyes='wide', mouth='o'),
  X(VAMAN, 0, GROUND, .62, face=.4, move=(tb + .3, tb + 4, -100, 600)), X(GOVIND, 0, GROUND, .62, face=.4, move=(tb + .5, tb + 4.2, -300, 850)),
  X(MADHUSUDAN, 0, GROUND, .62, face=.4, move=(tb + .7, tb + 4.4, -500, 1100)))
S(T('पहला था वामन') - .2, ghar, X(VAMAN, 960, 1330, 1.4, face=.1, hold=paudha, arm='present', mouth='smile'), after=pop(T('पहला था वामन'), 'वामन', 960, 200, 110, '#3E9A4A', 3.0))
S(T('दूसरा था गोविंद') - .2, ghar, X(GOVIND, 960, 1330, 1.4, face=.1, hold=diya_hold, arm='present', eyes='closed'), after=pop(T('दूसरा था गोविंद'), 'गोविंद', 960, 200, 110, '#E8802A', 3.0))
S(T('और तीसरा था मधुसूदन') - .2, ghar, X(MADHUSUDAN, 960, 1330, 1.4, face=.1, hold=kitab, arm='present'), after=pop(T('और तीसरा था मधुसूदन'), 'मधुसूदन', 960, 200, 110, '#3A6EC8', 3.0))
tk = sp('तीनों ने एक साथ कहा', 'शादी करना चाहते हैं')
S(T('तीनों ने एक साथ कहा') - .2, ghar, *BOYS(x0=420, a=dict(talk=[tk], arms=('down', 'gesture')), b=dict(talk=[tk]), m=dict(talk=[tk], hold=kitab, arm='hold')),
  X(KESHAV, 1500, GROUND, .7, face=-.4, eyes='wide'), bubbles=[B('हम शादी करना चाहते हैं!', 700, 200, (0, 1), 'पंडित जी, हम मधुमालती', 'शादी करना चाहते हैं')])
S(T('पिताजी ने सिर पकड़ लिया') - .2, ghar, X(KESHAV, 960, GROUND, .8, face=0, arms=('hat', 'hat'), eyes='wide', mouth='o'), push=(1.0, 1.12), focus=(960, 650))
S(T('बोले, अरे बाप रे') - .2, ghar, X(KESHAV, 960, 1330, 1.45, face=0, arms=('hat', 'hat'), eyes='wide', talk=[sp('बोले, अरे बाप रे', 'किसे ना')]),
  bubbles=[B('तीन तीन दूल्हे!', 960, 150, (0, 1), 'तीन तीन दूल्हे')], after=qmarks(960, 400, 460))
S(T('तीनों तो अच्छे हैं') - .2, lambda c, t: boys_line(c, t, q=True))
S(T('पिताजी ने तीनों से पूछा') - .2, ghar, *BOYS(x0=420), X(KESHAV, 1500, GROUND, .7, face=-.4, arms=('down', 'chin'), talk=[sp('अच्छा बताओ, तुम मेरी', 'ख़ुश कैसे रखोगे')]),
  bubbles=[B('ख़ुश कैसे रखोगे?', 1500, 230, (0, 1), 'ख़ुश कैसे रखोगे')])
S(T('वामन बोला, मैं उसके बगीचे') - .2, baag, X(VAMAN, 960, 1330, 1.4, face=.1, hold=paudha, arm='present', talk=[sp('वामन बोला, मैं उसके बगीचे', 'सूखने नहीं दूँगा')]))
S(T('गोविंद बोला, मैं रोज़ उसके') - .2, ghar, X(GOVIND, 960, 1330, 1.4, face=.1, hold=diya_hold, arm='present', talk=[sp('गोविंद बोला, मैं रोज़ उसके', 'प्रार्थना करूँगा')]))
S(T('मधुसूदन बोला, मैं उसे दुनिया') - .2, ghar, X(MADHUSUDAN, 960, 1330, 1.4, face=.1, hold=kitab, arm='present', talk=[sp('मधुसूदन बोला, मैं उसे दुनिया', 'कहानी सुनाऊँगा')]))
S(T('पिताजी और उलझ गए') - .2, ghar, X(KESHAV, 960, 1330, 1.45, face=0, arms=('hat', 'chin'), eyes='wide', mouth='o'), after=qmarks(960, 380, 460))
S(T('फिर पिताजी बोले, मुझे सोचने') - .2, ghar, *BOYS(x0=420), X(KESHAV, 1500, GROUND, .7, face=-.4, arms=('down', 'gesture'), talk=[sp('मुझे सोचने के लिए कुछ दिन दो')]),
  bubbles=[B('सोचने दो!', 1500, 230, (0, 1), 'मुझे सोचने के लिए कुछ दिन दो')])

# =================================================================== 3. the blue sleep-flower
t3 = CH('नींद वाला नीला फूल') + 1.4
S(t3 - .2, kinara, X(MADHU, 0, GROUND, .6, face=.4, move=(t3, t3 + 4.5, 200, 800), hold=lotus_hold, arm='hold'))
S(T('वहाँ मुझे एक अनोखा फूल') - .2, kinara, F(lambda c, t: neela_phool(c, 1200, 950, 1.6, t)), X(MADHU, 700, GROUND, .6, face=.4, eyes='wide', mouth='o'),
  push=(1.0, 1.15), focus=(1100, 600))
S(T('नीला, चमकता हुआ') - .2, kinara, F(lambda c, t: neela_phool(c, 960, 1100, 2.6, t)), push=(1.0, 1.06), focus=(960, 560))
S(T('मैंने झुक कर उसे सूँघा') - .2, kinara, F(lambda c, t: neela_phool(c, 1080, 950, 1.5, t)), X(MADHU, 900, GROUND, .6, face=.5, eyes='closed', mouth='smile', arms=('down', 'present')),
  after=ring_sparkle(1040, 640, 140, '#9AB8FF'))
S(T('पर मुझे नहीं पता था') - .2, kinara, F(lambda c, t: neela_phool(c, 1080, 950, 1.5, t)), X(MADHU, 900, GROUND, .6, face=.5, eyes='half', mouth='smile'),
  after=many(ring_sparkle(900, 620, 220, '#7AA8FF'), pop(T('जादुई नींद वाला फूल'), 'जादुई नींद!', 960, 170, 100, '#4A6AE8', 2.4)))
S(T('मेरी आँखें भारी होने') - .2, kinara, F(lambda c, t: neela_phool(c, 1300, 950, 1.3, t)), on_grass(860, GROUND, .62), push=(1.0, 1.1), focus=(800, 800))
tp = T('पिताजी मुझे ढूँढते हुए')
S(tp - .2, kinara, on_grass(700, GROUND, .62), X(KESHAV, 0, GROUND, .7, face=-.4, move=(tp, tp + 2.5, 1900, 1200), talk=[sp('मधु, उठो बेटी')], eyes='wide'),
  bubbles=[B('मधु, उठो बेटी!', 1200, 200, (0, 1), 'मधु, उठो बेटी')])
S(T('पर मैं नहीं उठी') - .2, kinara, on_grass(960, 1200, 1.1), push=(1.0, 1.06), focus=(900, 800))
S(T('वैद्य जी आए') - .2, kamra, sleeping(760, s=1.1), X(VAIDYA, 1300, GROUND, .68, face=-.4, hold=jadi, arm='present'), X(KESHAV, 1650, GROUND, .7, face=-.4, mouth='flat'))
S(T('उन्होंने दवाइयाँ दीं') - .2, kamra, sleeping(760, s=1.1), X(VAIDYA, 1100, GROUND, .68, face=-.5, hold=lota_pour, arm='present', brow=.3))
S(T('वैद्य जी बोले, पंडित जी') - .2, kamra, X(VAIDYA, 800, GROUND, .72, face=.4, talk=[sp('वैद्य जी बोले, पंडित जी', 'ज्ञानी ही तोड़ सकता है')], arms=('down', 'gesture')),
  X(KESHAV, 1250, GROUND, .72, face=-.4, eyes='wide', mouth='o'), bubbles=[B('ये जादुई नींद है!', 800, 200, (0, 1), 'ये जादुई नींद है')])
S(T('पिताजी की आँखों में आँसू') - .2, kamra, X(KESHAV, 960, 1330, 1.45, face=0, tear=True, eyes='closed', mouth='flat'))
S(T('और तीनों लड़के भी बहुत') - .2, ghar, *BOYS(x0=600, a=dict(mouth='flat', brow=-.4, face=0), b=dict(mouth='flat', brow=-.4, face=0, tear=True), m=dict(mouth='flat', brow=-.4, face=0)))

# =================================================================== 4. three different paths
t4 = CH('तीन अलग रास्ते') + 1.4
S(t4 - .2, ghar, *BOYS(x0=600, a=dict(arms=('hip', 'hip')), b=dict(arms=('hip', 'hip')), m=dict(arms=('hip', 'hip'))), push=(1.0, 1.08), focus=(830, 700))
S(T('वामन बोला, मैं मधुमालती') - .2, jhopdi, X(VAMAN, 960, 1330, 1.4, face=.1, talk=[sp('वामन बोला, मैं मधुमालती', 'अकेला नहीं छोड़ूँगा')], arms=('down', 'gesture')),
  bubbles=[B('मैं साथ नहीं छोड़ूँगा!', 960, 150, (0, 1), 'मैं मधुमालती को अकेला', 'अकेला नहीं छोड़ूँगा')])
S(T('उसने उसी बगीचे में') - .2, jhopdi, sleeping(1100), X(VAMAN, 560, GROUND - 40, .62, face=.4, mouth='smile'), push=(1.0, 1.06))
S(T('वो रोज़ मेरे पास बैठता') - .2, jhopdi, sleeping(1100), X(VAMAN, 1500, GROUND, .62, face=-.4, hold=lota_pour, arm='present'), F(lambda c, t: phool_kyari(c, 1380, 1650, 1020, 0, t, True)))
tm = T('शरारती बंदरों को भगाता')
S(tm - .2, jhopdi, sleeping(800), F(lambda c, t: monkey(c, lerp(1300, 2100, K(t, tm + .3, 2.5)), GROUND, .55, t, face=1, walk=True, mouth='open')),
  X(VAMAN, 1100, GROUND, .62, face=.5, arms=('gesture', 'gesture'), mouth='open'), after=pop(tm + .2, 'भागो!', 1500, 300, 90, '#D94F4A', 1.6))
S(T('और मेरा मनपसंद गाना') - .2, jhopdi, sleeping(800), X(VAMAN, 1350, GROUND, .62, face=-.4, talk=[sp('और मेरा मनपसंद गाना', 'गाना गाता')]), after=notes(1250, 520))
S(T('धूप हो या बारिश') - .2, jhopdi_rain, sleeping(800), X(VAMAN, 1350, GROUND, .62, face=-.4, mouth='smile', arms=('hat', 'down')))
S(T('गोविंद बोला, मैं काशी') - .2, ghar, X(GOVIND, 960, 1330, 1.4, face=.1, talk=[sp('गोविंद बोला, मैं काशी', 'पूजा करूँगा')], arms=('down', 'gesture')),
  bubbles=[B('मैं काशी जाऊँगा!', 960, 150, (0, 1), 'मैं काशी जाऊँगा')])
tg = T('वो मेरी फूलों वाली माला')
S(tg - .2, raah, X(GOVIND, 0, GROUND, .62, face=.4, move=(tg, tg + 5, 100, 1300), hold=mala, arm='hold'))
S(T('गंगा के घाट पर बैठ कर') - .2, ghat, X(GOVIND, 900, 840, .66, face=.3, eyes='closed', hold=diya_hold, arm='present', talk=[sp('और प्रार्थना करता')]), push=(1.0, 1.07), focus=(900, 600))
S(T('हे गंगा मैया') - .2, ghat, X(GOVIND, 960, 1300, 1.4, face=.2, eyes='closed', hold=diya_hold, arm='present', talk=[sp('हे गंगा मैया', 'मधुमालती को जगा दो')]),
  bubbles=[B('हे गंगा मैया, जगा दो!', 960, 150, (0, 1), 'हे गंगा मैया', 'मधुमालती को जगा दो')])
S(T('और मधुसूदन बोला, मैं वो') - .2, ghar, X(MADHUSUDAN, 960, 1330, 1.4, face=.1, talk=[sp('और मधुसूदन बोला, मैं वो', 'नींद तोड़ना जानता हो')], hold=kitab, arm='present'),
  bubbles=[B('मैं ज्ञानी ढूँढूँगा!', 960, 150, (0, 1), 'मैं वो ज्ञानी ढूँढूँगा')])
tw_ = T('वो अपनी किताब उठा कर')
S(tw_ - .2, parvat_far, X(MADHUSUDAN, 0, GROUND, .62, face=.4, move=(tw_, tw_ + 6, 100, 1500), hold=kitab, arm='hold'))

# =================================================================== 5. the waking mantra
t5 = CH('जगाने वाला मंत्र') + 1.4
S(T('वो जिस गाँव में जाता') - .2, gaon, X(MADHUSUDAN, 760, GROUND, .62, face=.4, hold=kitab, arm='hold', talk=[sp('क्या कोई जादुई नींद तोड़ना')]),
  X(FARMER, 1200, GROUND, .68, face=-.4), bubbles=[B('जादुई नींद तोड़ सकते हो?', 760, 220, (0, 1), 'क्या कोई जादुई नींद तोड़ना')])
S(T('लोग हँस देते') - .2, gaon, X(MADHUSUDAN, 760, GROUND, .62, face=.4, hold=kitab, arm='hold', mouth='flat'),
  X(FARMER, 1200, GROUND, .68, face=-.4, laugh=True, talk=[sp('कोई कहता, अरे भाई', 'ऐसा कोई नहीं होता')]), X(WOMAN, 1450, GROUND, .64, face=-.4, laugh=True),
  bubbles=[B('ऐसा कोई नहीं होता!', 1250, 220, (0, 1), 'अरे भाई, ऐसा कोई नहीं', 'ऐसा कोई नहीं होता')])
tcr = T('पर मधुसूदन चलता रहा')
S(tcr - .2, parvat_far, X(MADHUSUDAN, 0, GROUND, .62, face=.4, move=(tcr, tcr + 4, 300, 1500), hold=kitab, arm='hold'))
S(t5 - .2, parvat, X(MADHUSUDAN, 0, GROUND, .62, face=.4, move=(t5, t5 + 4, 300, 900), hold=kitab, arm='hold'))
S(T('वहाँ एक बूढ़े ऋषि की') - .2, parvat, push=(1.0, 1.15), focus=(1480, 600))
S(T('और कुटिया के बाहर, एक') - .2, parvat, F(lambda c, t: tota(c, *PAHAD_PERCH, 1.0, t)), push=(1.5, 1.6), focus=(420, 420))
S(T('तोता चिल्लाया') - .2, parvat, F(lambda c, t: tota(c, *PAHAD_PERCH, 1.0, t, talk=T('कौन आया') <= t <= E('कौन आया', 2), flap=True)), push=(1.5, 1.55), focus=(420, 420),
  bubbles=[B('कौन आया? कौन आया?', 980, 220, (-.6, .8), 'कौन आया', 'कौन आया')])
tr = T('ऋषि बाहर आए')
S(tr - .2, parvat, F(lambda c, t: tota(c, *PAHAD_PERCH, 1.0, t)), X(RISHI, 0, GROUND, .66, face=-.4, move=(tr, tr + 2, 1480, 1150)), X(MADHUSUDAN, 750, GROUND, .62, face=.4))
S(T('मधुसूदन ने हाथ जोड़ कर') - .2, parvat, X(RISHI, 1150, GROUND, .66, face=-.4), X(MADHUSUDAN, 750, GROUND, .62, face=.4, talk=[sp('अपनी पूरी कहानी सुनाई')], arms=('chin', 'chin')))
S(T('ऋषि मुस्कुराए') - .2, parvat, X(RISHI, 960, 1330, 1.4, face=-.1, talk=[sp('बोले, बेटा, तुम सच्चे', 'सच्चे दिल से आए हो')]),
  bubbles=[B('तुम सच्चे दिल से आए हो', 960, 150, (0, 1), 'तुम सच्चे दिल से आए हो')])
S(T('तोता भी पंख फड़फड़ा') - .2, parvat, F(lambda c, t: tota(c, *PAHAD_PERCH, 1.0, t, talk=T('सच्चा दिल! सच्चा दिल') <= t <= E('सच्चा दिल! सच्चा दिल') + .3, flap=True)),
  push=(1.5, 1.55), focus=(420, 420), bubbles=[B('सच्चा दिल!', 980, 220, (-.6, .8), 'सच्चा दिल! सच्चा दिल')])
S(T('मैं तुम्हें जगाने वाला') - .2, parvat, X(RISHI, 1150, GROUND, .66, face=-.4, talk=[sp('मैं तुम्हें जगाने वाला', 'मंत्र सिखाता हूँ')], arms=('down', 'gesture')),
  X(MADHUSUDAN, 750, GROUND, .62, face=.4, eyes='wide', mouth='o'), after=ring_sparkle(1050, 450, 240))
S(T('पर याद रखना, इसे सिर्फ़') - .2, parvat, X(RISHI, 960, 1330, 1.4, face=-.1, talk=[sp('पर याद रखना, इसे सिर्फ़', 'भलाई के लिए पढ़ना')], arms=('down', 'gesture'), brow=.3),
  bubbles=[B('सिर्फ़ भलाई के लिए!', 960, 150, (0, 1), 'सिर्फ़ भलाई के लिए')])
tq = T('मधुसूदन ने मंत्र याद किया')
S(tq - .2, raah, X(MADHUSUDAN, 0, GROUND, .62, face=.4, move=(tq + 1, tq + 4, 100, 1800), hold=kitab, arm='hold', mouth='open'))
tgv = T('उसी दिन, गोविंद भी')
S(tgv - .2, jhopdi, sleeping(900), X(GOVIND, 0, GROUND, .62, face=.4, move=(tgv, tgv + 3, -100, 400), hold=mala, arm='hold'))
S(T('और वामन तो वहीं बैठा') - .2, jhopdi, sleeping(800), X(VAMAN, 1300, GROUND, .62, face=-.4, mouth='smile', arms=('down', 'chin')))
tmn = T('मधुसूदन ने मेरे पास बैठ')
S(tmn - .2, jhopdi, sleeping(760), X(MADHUSUDAN, 1150, GROUND, .62, face=-.4, hold=lota_pour, arm='present', talk=[sp('मधुसूदन ने मेरे पास बैठ', 'मंत्र पढ़ा')]),
  X(VAMAN, 1450, GROUND, .62, face=-.4), X(GOVIND, 1700, GROUND, .62, face=-.4))
tch = T('चारों तरफ़ सुनहरी चमक')
S(tch - .2, jhopdi, sleeping(760), X(MADHUSUDAN, 1150, GROUND, .62, face=-.4, eyes='wide'), X(VAMAN, 1450, GROUND, .62, face=-.4, eyes='wide'),
  X(GOVIND, 1700, GROUND, .62, face=-.4, eyes='wide'), after=burst(tch, 700, 760))
tak = T('और मैंने आँखें खोल दीं')
S(tak - .2, jhopdi, sleeping(900, s=1.3, k=(tak + .2, tak + 1.6)), push=(1.0, 1.1), focus=(860, 700), after=ring_sparkle(860, 700, 260))
S(T('मैं उठ कर बैठ गई') - .2, jhopdi, sleeping(760, k=1.0, talk=False, mouth='o'), X(KESHAV, 1200, GROUND, .7, face=-.4, eyes='wide', mouth='o'),
  bubbles=[B('मैं कितनी देर सोई?', 700, 220, (0, 1), 'अरे, मैं कितनी देर सोई')])
S(T('पिताजी ख़ुशी से नाचने') - .2, jhopdi, sleeping(760, k=1.0), X(KESHAV, 1200, GROUND, .7, face=-.4, laugh=True, arms=('hat', 'hat')), after=notes(1300, 400, '#E8602A'))
S(T('पर तभी, तीनों लड़के फिर से') - .2, jhopdi, *BOYS(x0=700, a=dict(smoke=True, brow=-.5, face=.6), b=dict(smoke=True, brow=-.5, face=-.6), m=dict(smoke=True, brow=-.5, face=-.6)))
S(T('मधुसूदन बोला, मैंने इसे') - .2, jhopdi, X(MADHUSUDAN, 960, 1330, 1.4, face=.1, talk=[sp('मधुसूदन बोला, मैंने इसे', 'शादी मुझसे होगी')], hold=kitab, arm='present', brow=-.3),
  bubbles=[B('मैंने जगाया है!', 960, 150, (0, 1), 'मैंने इसे जगाया है')])
S(T('गोविंद बोला, मैंने गंगा') - .2, jhopdi, X(GOVIND, 960, 1330, 1.4, face=.1, talk=[sp('गोविंद बोला, मैंने गंगा', 'शादी मुझसे होगी', 2)], hold=mala, arm='present', brow=-.3),
  bubbles=[B('मैंने पूजा की है!', 960, 150, (0, 1), 'मैंने गंगा जी पर')])
S(T('वामन बोला, मैं तो एक पल') - .2, jhopdi, X(VAMAN, 960, 1330, 1.4, face=.1, talk=[sp('वामन बोला, मैं तो एक पल', 'शादी मुझसे होगी', 3)], arms=('down', 'gesture'), brow=-.3),
  bubbles=[B('मैं हमेशा साथ रहा!', 960, 150, (0, 1), 'मैं तो एक पल भी')])
S(T('और पिताजी ने फिर से सिर') - .2, jhopdi, sleeping(560, k=1.0, mouth='smile'), X(KESHAV, 1000, GROUND, .7, face=0, arms=('hat', 'hat'), eyes='wide', mouth='o'),
  *BOYS(x0=1250, a=dict(face=-.4), b=dict(face=-.4), m=dict(face=-.4)), after=qmarks(1000, 380, 200))

# =================================================================== 6. Betaal's second question
t6 = CH('बेताल का दूसरा सवाल') + 1.4
S(t6 - .2, jungle, V_RIDE(x=960, ride=[sp('कहानी यहीं रोक कर बेताल')], mouth='flat'))
S(T('बताओ राजा विक्रम, मधुमालती') - .2, jungle, Bt(960, 1000, 1.5, talk=[sp('बताओ राजा विक्रम, मधुमालती', 'तो बोलो')]), after=qmarks(960, 380, 380),
  bubbles=[B('शादी किससे?', 960, 150, (0, 1), 'किससे होनी चाहिए')])
S(T('जवाब जानते हो, तो बोलो') - .2, lambda c, t: boys_line(c, t, q=True))
S(T('राजा विक्रम मुस्कुराए') - .2, jungle, X(VIKRAM, 960, 1330, 1.5, face=.1, mouth='smile', talk=[sp('और बोले, सुनो बेताल')], arms=('down', 'gesture')))
def thought_boy(spec, word):
    def inner(c, t): actor(c, 1300, 650, .5, spec, t, face=0, mouth='smile')
    return many(thought(1300, 420, 260, inner, tail=(-1, 1)), lambda c, t: dtext(c, word, 1300, 790, 70, SERIF, '#B3262A', 'center', 255, wght=700))
S(T('मधुसूदन ने उसे नई ज़िंदगी') - .2, jungle, X(VIKRAM, 600, 1300, 1.4, face=.3, talk=[sp('मधुसूदन ने उसे नई ज़िंदगी', 'पिता जैसा होता है')], arms=('down', 'gesture')),
  after=thought_boy(MADHUSUDAN, 'पिता जैसा'))
S(T('गोविंद ने दूर जा कर') - .2, jungle, X(VIKRAM, 600, 1300, 1.4, face=.3, talk=[sp('गोविंद ने दूर जा कर', 'वो भाई जैसा है')], arms=('down', 'gesture')),
  after=thought_boy(GOVIND, 'भाई जैसा'))
S(T('पर वामन हर दिन') - .2, jungle, X(VIKRAM, 600, 1300, 1.4, face=.3, talk=[sp('पर वामन हर दिन', 'सच्चा जीवन साथी होता है')], arms=('down', 'gesture')),
  after=many(thought_boy(VAMAN, 'सच्चा साथी'), heart(1500, 230)))
S(T('इसलिए शादी वामन से') - .2, lambda c, t: boys_line(c, t, hl=2, q=False), bubbles=[B('वामन से!', 1440, 200, (0, 1), 'इसलिए शादी वामन से')])
S(T('बेताल ठहाका मार कर') - .2, jungle, Bt(960, 1000, 1.5, laugh=True), after=pop(T('बेताल ठहाका मार कर'), 'हा हा हा!', 960, 200, 120, '#E4F3EC', 2.0))
S(T('वाह राजा, बिल्कुल सही') - .2, jungle, V_RIDE(x=960, ride=[sp('वाह राजा, बिल्कुल सही', 'फिर बोल पड़े')], eyes='wide', mouth='o'),
  bubbles=[B('तुम फिर बोल पड़े!', 700, 180, (-.1, 1), 'पर तुम फिर बोल पड़े')])
tf = T('ये ले, मैं चला')
S(tf - .2, tree_empty, X(VIKRAM, 650, GROUND, .85, face=.4, eyes='wide', mouth='o', arms=('down', 'hat')),
  Bt(0, 0, .6, talk=[sp('ये ले, मैं चला')], path=(tf, tf + 3.0, (650 - 165 * .85, GROUND - 262 * .85), (BETAAL_BRANCH[0], 520), 260)),
  after=pop(tf, 'मैं चला!', 960, 180, 90, '#E4F3EC', 1.6))
S(T('और वो उड़ कर, फिर से') - .2, tree, X(VIKRAM, 650, GROUND, .85, face=.5, mouth='smile', arms=('down', 'hip')), push=(1.0, 1.08), focus=(1000, 500))
S(T('और मेरी शादी?') - .2, mandap, X(VAMAN, 1100, GROUND, .64, face=-.3, garland=True), X(MADHU, 820, GROUND, .6, face=.3, garland=True, talk=[sp('वो सच में वामन से ही हुई')]),
  after=many(heart(960, 330), ring_sparkle(960, 600, 300)))
S(T('मधुसूदन और गोविंद, हमारी') - .2, mandap, X(VAMAN, 960, GROUND, .64, face=-.2, garland=True), X(MADHU, 760, GROUND, .6, face=.2, garland=True),
  X(MADHUSUDAN, 1350, GROUND, .62, face=-.3, laugh=True, arms=('hat', 'gesture')), X(GOVIND, 400, GROUND, .62, face=.3, laugh=True, arms=('gesture', 'hat')),
  X(KESHAV, 1650, GROUND, .7, face=-.4, mouth='smile'), after=notes(960, 300, '#E8602A'))
S(T('तो बच्चो, इस कहानी की सीख') - .2, mandap, X(MADHU, 960, 1330, 1.4, face=.1, talk=[sp('तो बच्चो, इस कहानी की सीख', 'साथ न छोड़े')], arms=('down', 'gesture')), after=bulb(1350, 300))
S(T('अब तुम बताओ, तुम होते') - .2, lambda c, t: boys_line(c, t, q=True))
S(T('अगली कहानी में') - .2, tree, push=(1.35, 1.5), focus=BETAAL_BRANCH)
S(T('ऐसी ही और कहानियों') - .2, jungle, X(VIKRAM, 960, GROUND + 30, 1.0, face=.3, ride=(), mouth='smile'), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('तो सुनो, विक्रम बेताल') + .6, CH('फिर वही पुराना पेड़') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#0E1A22', 170 * a, blur=80))
        dtext(c, 'विक्रम-बेताल · कहानी 2', 960, 360, 60, SERIF, '#9FE0C8', 'center', 255 * a, wght=700)
        dtext(c, 'किसकी', 960, 545, 150, SERIF, '#FFFFFF', 'center', 255 * a, wght=700)
        dtext(c, 'दुल्हन?', 960, 735, 170, SERIF, '#F2C84A', 'center', 255 * a, wght=700)
    statement(c, t, T('मेरा नाम है मधुमालती') + .3, T('मेरी ये अनोखी कहानी') - .3, 'मधुमालती', sub='कहानी सुनाने वाली', y=200, size=80)
    statement(c, t, T('विक्रम और बेताल की ये') + .3, T('और उस रात बेताल ने जो') - .3, 'बैताल पच्चीसी', sub='पुरानी लोक कथाएँ', y=200, size=80)
    statement(c, t, T('वहाँ मेरे पिताजी, पंडित केशव') + .3, T('मैं उनकी इकलौती बेटी') - .3, 'पंडित केशव', sub='मधुमालती के पिताजी', y=200, size=70)
    statement(c, t, T('वैद्य जी बोले, पंडित जी') + 4.5, T('पिताजी की आँखों में आँसू') - .3, 'कौन तोड़ेगा ये नींद?', y=170, size=64)
    statement(c, t, T('तो बच्चो, इस कहानी की सीख') + .2, T('अब तुम बताओ, तुम होते') - .3, 'सच्चा साथी, जो साथ न छोड़े', y=200, size=64)
    statement(c, t, T('अब तुम बताओ, तुम होते') + .3, T('अगली कहानी में') - .3, 'तुम किसे चुनते?', sub='कमेंट में बताओ', y=200, size=80)
    statement(c, t, T('अगली कहानी में') + .2, T('ऐसी ही और कहानियों') - .3, 'अगली कहानी: बेताल का नया सवाल', y=200, size=60)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('तो सुनो, विक्रम बेताल'))],
                  pulse=[(T('मेरी आँखें भारी होने'), T('पर मैं नहीं उठी')), (T('पर तभी, तीनों लड़के फिर से'), T('और पिताजी ने फिर से सिर'))],
                  hits=[T('जादुई नींद वाला फूल') + .3, T('चारों तरफ़ सुनहरी चमक') + .3, T('इसलिए शादी वामन से') + .3],
                  drops=[(T('बेताल ठहाका मार कर') - .2, T('बेताल ठहाका मार कर') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
