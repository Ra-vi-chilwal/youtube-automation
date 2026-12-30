"""विक्रम-बेताल | कहानी 3: सिपाही पत्थर क्यों बना? — बैताल पच्चीसी (वीरवर, राजा रूपसेन; whose sacrifice is greater?), told
family-friendly: no sacrifice of anyone's child, nobody dies — a fading magic lamp, a fairy, a soldier who turns to stone for his king,
and a king who offers himself for his soldier. Narrated by the magic lamp (भाग्य-दीप) itself. 100% cartoon (tools/cartoon.py)."""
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
    'फिर वही पुराना पेड़': 'बेताल फिर पकड़ा गया', 'हज़ार सोने के सिक्के': 'अनोखा पहरेदार', 'बारिश की रात में रोना': 'कौन रो रहा है?',
    'भाग्य-दीप का राज़': 'सुबह से पहले', 'वीरवर का फ़ैसला': 'सबसे बड़ा त्याग', 'राजा का फ़ैसला': 'सच्चा राजा', 'बेताल का सवाल': 'किसका त्याग बड़ा?'})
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
        for a in cast: a.draw(c, t)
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
    if a[0] in HILLS and not any(isinstance(m, Deep) for m in a[1:]):
        a.insert(1, Deep(LX, LY, .9, flame=lamp_flame(t), gold=lamp_gold(t), eyes='half' if t < TH_ else 'dot'))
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

# ---------------------------------------------------------------- today's sets
LX, LY = 1180, 760          # lamp on the hill pedestal
def hill(c, t): deep_pahadi(c, t, 'night')
TH_ = T('और अपना हाथ, मेरी लौ पर')
def lamp_flame(t): return .4 if t < T('वीरवर पहाड़ी पर लौटा') else (.2 if t < TH_ else 1.5)
def lamp_gold(t): return 0.0 if t < TH_ else 1.0
def hill_dry(c, t): deep_pahadi(c, t, 'night', rain=False)
def hill_dawn(c, t): deep_pahadi(c, t, 'dawn', rain=False)
def hill_gold(c, t): deep_pahadi(c, t, 'gold', rain=False)
def storm(t0):
    return lambda c, t: (deep_pahadi(c, t, 'night'), bijli(c, t, t0, x=700), bijli(c, t, t0 + 2.6, x=1500))
def chhat(c, t, storm_=False):
    palace_terrace(c, t, mode='night'); c.drawRect(skia.Rect(0, 640, 1920, 1080), fp('#0E1430', 120)); _moon(c, 1650, 160) if not storm_ else None
    if storm_:
        for k in range(4): cloud(c, 200 + k * 480 + 20 * math.sin(t + k), 120 + (k % 2) * 40, 1.6, '#2A2A3A', 255)
        rain(c, t, 150, 110)
def chhat_storm(c, t): chhat(c, t, True)
def chhat_storm_b(t0): return lambda c, t: (chhat(c, t, True), bijli(c, t, t0, x=1400))
def court(c, t): darbar(c, t)
def gate(c, t): mahal_bahar(c, t, lamps=True)
def gate_rain(c, t): mahal_bahar(c, t, lamps=True, moon=False); rain(c, t, 150, 110)
def ghar(c, t): hut_room_night(c, t)
def hut_in(c, t): jhopdi_andar(c, t, glow=.6)
def gaon(c, t): village(c, t)
def black(c, t): _grad(c, '#05060C', '#0E1222', 0, 1080)
HILLS.update([hill, hill_dry, hill_dawn, hill_gold])
def gold_sky(c, t): _grad(c, '#FFE8A0', '#F6C86A', 0, 1080); sparkles_around(c, t, 960, 540, 800, 420, 14, '#FFFFFF', 18)
def coin_hold(c, x, y, s, t): sikka_dher(c, x, y + 10 * s, .45 * s, t, n=8)
def thaili_hold(c, x, y, s, t): thaili(c, x, y, .9 * s) if 'thaili' in globals() else coin_hold(c, x, y, s, t)
def burst(t0, x, y, col='#FFE08A'): return lambda c, t: magic_burst(c, t, t0, x, y, 2.2, 700, col)
def ring_sparkle(x, y, r, col='#F2C84A'): return lambda c, t: sparkles_around(c, t, x, y, r, r * .7, 9, col, 16)
def rain_on(c, t): rain(c, t, 150, 110)
def drops_sound(x, y, txt='ऊँ... ऊँ...'):
    return lambda c, t: dtext(c, txt, x + 10 * math.sin(t * 3), y, 70, SERIF, '#CFE0FF', 'center', 160 + 80 * math.sin(t * 4), wght=700)
def bush_front(c, t): jhaadi(c, 1700, 1040, 1.1)
def clock_badge(txt):
    def f(c, t):
        circ(c, 1720, 170, 110, '#FFF6E0', 6); c.drawLine(1720, 170, 1720, 100, ink(8)); c.drawLine(1720, 170, 1720 + 50 * math.cos(t), 170 + 50 * math.sin(t), ink(6, '#B3262A'))
        dtext(c, txt, 1720, 340, 56, SERIF, '#FFE08A', 'center', 255, wght=700)
    return f

GROUND = 1010
V_RIDE = lambda **k: X(VIKRAM, k.pop('x', 960), k.pop('y', GROUND), k.pop('s', .9), ride=k.pop('ride', ()), **{'face': .3, **k})
VEER = lambda x, y=GROUND, s=.72, **k: X(VEERVAR, x, y, s, **k)
RAJA = lambda x, y=GROUND, s=.72, **k: X(ROOPSEN, x, y, s, **k)
CU = 1330; CS = 1.42           # close-up: feet below the frame
deep_cu = lambda **k: Deep(960, 1240, 2.0, **k)

# =================================================================== 0. cold open (present tense) + title
S(0, chhat_storm_b(1.2), Deep(960, 760, 1.15, flame=(0, 6, 1.0, .45), eyes='wide', mouth='o'), push=(1.0, 1.1), focus=(960, 450))
S(T('मैं एक दीया हूँ') - .2, chhat_storm, deep_cu(talk=[sp('मैं एक दीया हूँ', 'बुझने वाली है')], flame=(T('मेरी लौ, बुझने'), T('मेरी लौ, बुझने') + 3, .8, .4), eyes='wide'),
  push=(1.0, 1.06), focus=(960, 500))
S(T('मेरे सामने खड़ा है') - .2, hill, Deep(LX, LY, 1.0, flame=.35, eyes='wide', mouth='o'), VEER(700, eyes='closed', mouth='flat', stone=(T('धीरे धीरे पत्थर') - .5, T('धीरे धीरे पत्थर') + 3.5)), push=(1.05, 1.2), focus=(900, 620))
S(T('पर क्यों') - .2, hill, VEER(960, CU, CS, eyes='closed', mouth='flat', stone=.6), after=qmarks(960, 330, 430))
S(T('और उसी रात राजा ने') - .2, hill, RAJA(960, CU, CS, eyes='wide', mouth='o', arms=('present', 'gesture')), push=(1.0, 1.08))
S(T('इस रात का सच') - .2, black, Deep(960, 900, 1.2, flame=.5, mouth='smile'), push=(1.0, 1.04), focus=(960, 520))
S(T('मैं हूँ भाग्य') - .2, chhat, Deep(960, 760, 1.1, talk=[sp('मैं हूँ भाग्य', 'जादुई दीया')], gold=.6), after=ring_sparkle(960, 330, 300), push=(1.0, 1.08), focus=(960, 450))
S(T('ये कहानी, बेताल ने') - .2, jungle, V_RIDE(x=0, ride=[sp('ये कहानी, बेताल ने', 'विक्रम को सुनाई थी')], move=(T('ये कहानी, बेताल ने'), T('ये कहानी, बेताल ने') + 5, 400, 1100)))
S(T('तो सुनो, विक्रम बेताल') - .2, tree, push=(1.0, 1.08), focus=BETAAL_BRANCH)

# =================================================================== 1. the old tree again
t1 = CH('फिर वही पुराना पेड़') + 1.4
S(t1 - .2, jungle, X(VIKRAM, 0, GROUND, .85, face=.4, move=(t1, t1 + 5, 200, 800)), push=(1.0, 1.05))
S(T('राजा विक्रम, फिर उसी') - .2, tree, X(VIKRAM, 0, GROUND, .85, face=.4, move=(T('राजा विक्रम, फिर उसी'), T('राजा विक्रम, फिर उसी') + 3.5, 200, 900)))
S(T('बेताल, डाल पर उल्टा') - .2, tree, push=(1.3, 1.45), focus=BETAAL_BRANCH)
S(T('बोला, आ गए राजा') - .2, jungle, Bt(960, 1000, 1.5, talk=[sp('बोला, आ गए राजा', 'हार ही नहीं मानते')]),
  bubbles=[B('आ गए राजा?', 960, 150, (0, 1), 'बोला, आ गए राजा')])
S(T('विक्रम ने कुछ नहीं कहा') - .2, tree, X(VIKRAM, 900, CU, 1.5, face=.4, mouth='flat', brow=-.3), push=(1.0, 1.05))
tc = T('उन्होंने बेताल को उतारा')
S(tc - .2, tree_empty, V_RIDE(x=0, move=(tc + 1.5, tc + 5.5, 900, 1500)), push=(1.0, 1.04))
S(T('बेताल हँसा. शर्त याद') - .2, jungle, V_RIDE(x=960, ride=[sp('बेताल हँसा. शर्त याद', 'मैं उड़ जाऊँगा')], mouth='flat'),
  bubbles=[B('शर्त याद है ना?', 700, 180, (-.1, 1), 'शर्त याद है ना')])
S(T('रास्ता लंबा है') - .2, jungle, Bt(960, 1000, 1.5, talk=[sp('रास्ता लंबा है', 'एक दीये की कहानी')]), after=qmarks(960, 380, 380))
S(T('ये कहानी बैताल पच्चीसी') - .2, night_sky, Bt(1500, 980, 1.0), X(VIKRAM, 500, GROUND, .85, face=.4, mouth='smile'))
S(T('बेताल ने कहा, बहुत पहले') - .2, gate, push=(1.0, 1.1), focus=(960, 500))
S(T('राजा रूपसेन राज करते') - .2, court, RAJA(1510, 760, .62, face=-.3, arms=('down', 'gesture')), X(MANTRI, 600, GROUND, .72, face=.4), push=(1.0, 1.06), focus=(1300, 600))
S(T('और उनके महल की छत') - .2, chhat, Deep(960, 760, 1.0, talk=[sp('और उनके महल की छत', 'मैं, भाग्य')], mouth='smile'), push=(1.0, 1.12), focus=(960, 420))
S(T('जब तक मेरी लौ जलती') - .2, gaon, Deep(1500, 900, .7, gold=.4), after=ring_sparkle(960, 500, 700, '#FFF2A0'))

# =================================================================== 2. a thousand gold coins
t2 = CH('हज़ार सोने के सिक्के') + 1.4
S(t2 - .2, court, RAJA(1510, 760, .62, face=-.3), VEER(0, move=(t2 + .3, t2 + 4, -100, 700), face=.4), push=(1.0, 1.05))
S(T('उसकी कमर पर तलवार') - .2, court, VEER(960, CU, CS, face=.2, mouth='smile', brow=-.2), after=sparkle_burst(1080, 560, 90))
S(T('बोला, महाराज, मेरा नाम वीरवर') - .2, court, VEER(700, face=.4, talk=[sp('बोला, महाराज, मेरा नाम वीरवर', 'पहरेदार रख लीजिए')], arms=('down', 'present')),
  RAJA(1510, 760, .62, face=-.3), bubbles=[B('मुझे पहरेदार रख लीजिए!', 700, 190, (0, 1), 'मुझे पहरेदार रख लीजिए')],
  after=pop(T('मेरा नाम वीरवर'), 'वीरवर', 700, 120, 100, '#F2C84A', 2.4))
S(T('राजा ने पूछा, कितनी') - .2, court, RAJA(960, CU, CS, face=0, talk=[sp('राजा ने पूछा, कितनी', 'तनख़्वाह लोगे')], arms=('down', 'chin')),
  bubbles=[B('कितनी तनख़्वाह?', 960, 150, (0, 1), 'कितनी तनख़्वाह लोगे')])
S(T('वीरवर बोला, रोज़ के') - .2, court, VEER(800, face=.3, talk=[sp('वीरवर बोला, रोज़ के', 'सोने के सिक्के')], arms=('gesture', 'down')),
  F(lambda c, t: sikka_dher(c, 1300, 1000, 1.2, t, n=24)), after=pop(T('एक हज़ार सोने') + .2, '1000 सिक्के', 1300, 600, 130, '#F2C84A', 2.4))
S(T('पूरा दरबार हँस पड़ा') - .2, court, X(MANTRI, 500, GROUND, .72, face=.3, laugh=True), X(COURTIER, 800, GROUND, .72, face=.3, laugh=True),
  X(COURTIER2, 1150, GROUND, .72, face=-.3, laugh=True), X(SOLDIER, 1450, GROUND, .72, face=-.3, laugh=True), after=pop(T('पूरा दरबार हँस पड़ा') + .3, 'हा हा हा!', 960, 200, 110, '#E8602A', 2.0))
S(T('मंत्री बोले, हज़ार सिक्के') - .2, court, X(MANTRI, 960, CU, CS, face=0, talk=[sp('मंत्री बोले, हज़ार सिक्के', 'सौ पहरेदार आ जाएँ')], eyes='wide', arms=('hat', 'gesture')),
  bubbles=[B('हज़ार सिक्के?!', 960, 150, (0, 1), 'मंत्री बोले, हज़ार सिक्के')])
S(T('पर राजा को कुछ अलग') - .2, court, RAJA(960, CU, CS, face=.1, arms=('down', 'chin'), brow=.4, mouth='smile'), after=bulb(1350, 300))
S(T('बोले, ठीक है. पर हम') - .2, court, RAJA(1510, 760, .62, face=-.3, talk=[sp('बोले, ठीक है. पर हम', 'करते क्या हो')], arms=('down', 'gesture')),
  VEER(700, face=.4, mouth='smile'), bubbles=[B('ठीक है!', 1450, 220, (0, 1), 'बोले, ठीक है')])
tj = T('उस रात राजा ने, एक जासूस')
S(tj - .2, gate, X(JASOOS, 0, GROUND, .7, face=.4, move=(tj, tj + 4, 1500, 900)), VEER(500, face=.4, move=(tj, tj + 4, 900, 200)), push=(1.0, 1.05))
S(T('जासूस ने देखा') - .2, gaon, X(JASOOS, 1650, GROUND, .7, face=-.4, eyes='wide'), F(lambda c, t: jhaadi(c, 1650, 1060, .8)))
S(T('वीरवर ने आधे सिक्के') - .2, gaon, VEER(700, face=.4, arms=('down', 'present'), hold=coin_hold, mouth='smile'),
  X(POOR_MAN, 1050, GROUND, .7, face=-.4, mouth='smile', arms=('present', 'down')), X(BUDHIYA if 'BUDHIYA' in globals() else OLD_MAN, 1300, GROUND, .66, face=-.4, mouth='smile'),
  after=many(coin_fly := (lambda c, t: coins_out(c, 880, 700, .6, n=5)), heart(1150, 380)))
S(T('बाक़ी से अपने घर का') - .2, gaon, VEER(0, face=.4, move=(T('बाक़ी से अपने घर का'), T('बाक़ी से अपने घर का') + 3.5, 300, 1100)), push=(1.0, 1.05))
S(T('घर में उसकी पत्नी') - .2, ghar, X(DHARMAVATI, 800, GROUND, .7, face=.3, mouth='smile'), X(SATYAVEER, 1100, GROUND, .48, face=-.3, laugh=True),
  after=many(pop(T('पत्नी धर्मवती') , 'धर्मवती', 800, 180, 80, '#F28AC8', 2.4), pop(T('छोटा बेटा सत्यवीर'), 'सत्यवीर', 1100, 260, 80, '#F2A040', 2.4)))
S(T('और फिर, सारी रात') - .2, gate_rain, X(VEERVAR_PAHRA, 960, GROUND, .8, face=0, mouth='flat', brow=-.3), push=(1.0, 1.1), focus=(960, 650))
S(T('न सोया, न बैठा') - .2, gate, X(VEERVAR_PAHRA, 960, CU, CS, face=0, mouth='flat', brow=-.3), after=pop(T('न सोया, न बैठा'), 'चौकस!', 960, 160, 90, '#F2C84A', 2.0))
S(T('राजा ख़ुश हो गए') - .2, chhat, RAJA(960, CU, CS, face=0, talk=[sp('बोले, ये आदमी', 'ज़्यादा क़ीमती है')], laugh=False, mouth='smile'), after=heart(1300, 330))
S(T('सोचिए, आप राजा होते') - .2, gold_sky, VEER(960, CU, CS, face=.1, mouth='smile'), after=qmarks(960, 330, 420, '#B3262A'))

# =================================================================== 3. crying in the storm
t3 = CH('बारिश की रात में रोना') + 1.4
S(t3 - .2, chhat_storm_b(t3 + 1.6), Deep(960, 760, 1.0, flame=.9, eyes='wide'), push=(1.0, 1.06), focus=(960, 450))
S(T('मूसलाधार बारिश हो रही') - .2, gate_rain, X(VEERVAR_PAHRA, 960, GROUND, .8, face=0, mouth='flat'))
S(T('और मेरी लौ, पहली बार') - .2, chhat_storm, deep_cu(flame=(T('छोटी होने लगी') - .3, T('छोटी होने लगी') + 2, .9, .4), eyes='wide', mouth='sad'), focus=(960, 500))
S(T('तभी, दूर से') - .2, gate_rain, X(VEERVAR_PAHRA, 960, GROUND, .8, face=-.5, eyes='wide', mouth='o'), after=drops_sound(450, 300))
S(T('राजा जाग गए') - .2, chhat_storm, RAJA(960, GROUND, .8, face=.2, eyes='wide', talk=[sp('बोले, वीरवर, ये कौन', 'पता लगाओ')], arms=('gesture', 'down')),
  bubbles=[B('जाओ, पता लगाओ!', 960, 180, (0, 1), 'जाओ, पता लगाओ')])
tg = T('वीरवर बारिश में ही')
S(tg - .2, gate_rain, VEER(0, face=.4, move=(tg, tg + 3.5, 700, 1700)))
S(T('और राजा? राजा भी') - .2, gate_rain, X(ROOPSEN_CHADAR, 0, GROUND, .72, face=.4, move=(T('चुपके से'), T('चुपके से') + 4.5, 300, 1500), eyes='half', mouth='flat'),
  after=pop(T('चुपके से'), 'श्श्श...', 960, 200, 90, '#CFE0FF', 2.0))
tp = T('वीरवर नगर के बाहर')
S(tp - .2, hill, VEER(0, face=.4, move=(tp, tp + 4, 100, 800)), Deep(LX, LY, .9, flame=.45, eyes='closed'))
S(T('वहाँ, एक पत्थर पर') - .2, hill, Pari(510, 860, .62, dim=True, eyes='closed', mouth='sad'), after=drops_sound(510, 300), push=(1.0, 1.1), focus=(510, 600))
S(T('उसके पंख थे') - .2, hill, Pari(960, 1250, 1.3, dim=True, eyes='half', mouth='sad', hover=False), push=(1.0, 1.06))
S(T('वीरवर ने पूछा, माँ') - .2, hill, VEER(900, face=-.4, talk=[sp('वीरवर ने पूछा, माँ', 'क्यों रो रही हैं')], arms=('present', 'down')),
  Pari(510, 860, .62, dim=True, eyes='half', mouth='sad'), bubbles=[B('आप कौन हैं?', 900, 220, (0, 1), 'माँ, आप कौन हैं')])
S(T('वो बोली… मैं इस नगर') - .2, hill, Pari(960, 1250, 1.3, dim=True, eyes='half', hover=False, talk=[sp('मैं इस नगर की भाग्य', 'बुझने वाला है')]), push=(1.0, 1.1), focus=(960, 450),
  after=pop(T('भाग्य-परी हूँ') + .3, 'भाग्य-परी', 960, 170, 100, '#FFE08A', 2.2))
S(T('और मेरा दीया') - .2, hill, Deep(LX, LY, 1.3, flame=(T('बुझने वाला है') - .5, T('बुझने वाला है') + 1.5, .45, .2), eyes='wide', mouth='o'), push=(1.0, 1.2), focus=(LX, 450))

# =================================================================== 4. the lamp's secret
t4 = CH('भाग्य-दीप का राज़') + 1.4
S(t4 - .2, hill, Pari(560, 860, .62, dim=True, talk=[sp('परी ने कहा, सुनो वीरवर', 'दीया थक जाता है')], arms=('down', 'gesture')), VEER(900, face=-.4), Deep(LX, LY, .9, flame=.35, eyes='half'))
S(T('सौ साल में एक बार') - .2, hill, Deep(LX, LY, 1.3, flame=.3, eyes='half', mouth='sad'), push=(1.0, 1.15), focus=(LX, 450), after=pop(T('सौ साल में') + .2, '100 साल!', 700, 260, 110, '#FFE08A', 2.2))
S(T('अगर सुबह से पहले') - .2, court, X(ROOPSEN, 960, GROUND, .8, face=0, eyes='closed', mouth='flat', stone=(T('हमेशा के लिए, पत्थर'), T('हमेशा के लिए, पत्थर') + 2.5)),
  push=(1.0, 1.1), focus=(960, 600))
S(T('वीरवर का चेहरा') - .2, hill, VEER(960, CU, CS, face=0, eyes='wide', mouth='o', arms=('hat', 'hat')))
S(T('पूछा, कोई तो रास्ता') - .2, hill, VEER(900, face=-.4, talk=[sp('पूछा, कोई तो रास्ता')], arms=('present', 'down')), Pari(560, 860, .62, dim=True),
  bubbles=[B('कोई तो रास्ता होगा?', 900, 220, (0, 1), 'कोई तो रास्ता होगा')])
S(T('परी बोली, एक रास्ता है') - .2, hill, Pari(960, 1250, 1.3, dim=True, hover=False, talk=[sp('परी बोली, एक रास्ता है', 'इस लौ पर रख दे')]), after=sparkle_burst(960, 400, 260))
S(T('वो अपनी रोशनी') - .2, hill, Deep(LX, LY, 1.0, flame=(T('दीया फिर सौ साल'), T('दीया फिर सौ साल') + 2, .4, 1.6), gold=(T('दीया फिर सौ साल'), T('दीया फिर सौ साल') + 2, 0, 1), eyes='wide'),
  F(lambda c, t: (c.drawCircle(LX, 420, 60, fp('#FFE08A', 200, blur=20)))), push=(1.0, 1.1), focus=(LX, 500))
S(T('पर… वो इंसान ख़ुद') - .2, hill, X(POOR_MAN, 960, GROUND, .8, face=0, eyes='closed', mouth='flat', stone=(T('पत्थर बन जाएगा') - .3, T('पत्थर बन जाएगा') + 2.2)),
  push=(1.0, 1.08))
S(T('वीरवर कुछ पल चुप') - .2, hill_dry, VEER(960, CU, CS, face=.1, mouth='flat', brow=.3, eyes='half'), push=(1.0, 1.05))
S(T('फिर बोला, सुबह होने') - .2, hill, VEER(900, face=-.4, talk=[sp('फिर बोला, सुबह होने', 'कितना वक़्त है')]), Pari(560, 860, .62, dim=True),
  bubbles=[B('कितना वक़्त है?', 900, 220, (0, 1), 'कितना वक़्त है')])
S(T('परी बोली, बस तीन घंटे') - .2, hill, Pari(960, 1250, 1.3, dim=True, hover=False, talk=[sp('परी बोली, बस तीन घंटे')]), after=clock_badge('3 घंटे!'))
S(T('वीरवर ने कहा, मुझे एक बार') - .2, hill, VEER(900, face=-.4, talk=[sp('वीरवर ने कहा, मुझे एक बार', 'घर जाने दीजिए')], arms=('present', 'down')), Pari(560, 860, .62, dim=True, mouth='smile'))
S(T('और झाड़ी के पीछे') - .2, hill, X(ROOPSEN_CHADAR, 1700, 1000, .9, face=-.4, eyes='wide', mouth='o'), F(lambda c, t: jhaadi(c, 1700, 1100, 1.3)), push=(1.0, 1.15), focus=(1700, 600))

# =================================================================== 5. Veervar's decision
t5 = CH('वीरवर का फ़ैसला') + 1.4
S(t5 - .2, ghar, VEER(0, face=.4, move=(t5, t5 + 3, 200, 1100)), X(DHARMAVATI, 1450, GROUND, .7, face=-.4))
S(T('वीरवर ने सब बता दिया') - .2, ghar, VEER(800, face=.4, talk=[sp('वीरवर ने सब बता दिया')], arms=('down', 'gesture')), X(DHARMAVATI, 1150, GROUND, .7, face=-.4, eyes='wide', mouth='o'))
ts = T('छोटा सत्यवीर दौड़ कर')
S(ts - .2, ghar, VEER(700, face=.4), X(SATYAVEER, 0, GROUND, .48, face=-.4, move=(ts, ts + 2, 1600, 1050)), X(DHARMAVATI, 1400, GROUND, .7, face=-.4, mouth='flat'))
S(T('बोला, पिताजी, मैं भी चलूँ') - .2, hut_in, X(SATYAVEER, 960, 1250, 1.2, face=0, talk=[sp('बोला, पिताजी, मैं भी चलूँ', 'मैं भी बहादुर हूँ')], arms=('down', 'hip')),
  bubbles=[B('मैं भी चलूँ?', 960, 170, (0, 1), 'पिताजी, मैं भी चलूँ')])
S(T('वीरवर ने उसे गले') - .2, ghar, VEER(860, face=.3, talk=[sp('बोला, बेटा, बहादुर वो भी', 'ख़्याल रखे')], arms=('present', 'present')), X(SATYAVEER, 1060, GROUND, .48, face=-.4, mouth='smile'),
  after=heart(960, 360))
S(T('धर्मवती की आँखों में') - .2, hut_in, X(DHARMAVATI, 960, CU, CS, face=0, tear=True, mouth='flat'))
S(T('पर वो बोली, जाइए') - .2, hut_in, X(DHARMAVATI, 960, CU, CS, face=0, talk=[sp('पर वो बोली, जाइए', 'फ़र्ज़ भी निभाइए')], arms=('down', 'gesture')),
  bubbles=[B('जाइए!', 960, 150, (0, 1), 'पर वो बोली, जाइए')])
tr = T('वीरवर पहाड़ी पर लौटा')
S(tr - .2, hill_dawn, VEER(0, face=.4, move=(tr, tr + 3.5, 100, 820)), Deep(LX, LY, .9, flame=.2, eyes='half'))
S(T('मैं, भाग्य-दीप, अब बस') - .2, hill_dawn, deep_cu(flame=.15, eyes='half', mouth='sad', talk=[sp('अब बस एक नन्ही सी चिंगारी')]), focus=(960, 500))
S(T('वीरवर ने आँखें बंद') - .2, hill_dawn, VEER(960, CU, CS, face=0, eyes='closed', mouth='flat'), push=(1.0, 1.08))
th = T('और अपना हाथ, मेरी लौ पर')
S(th - .2, hill_dawn, Deep(LX, LY, .7, flame=(th + 1.2, th + 3.0, .15, 1.8), gold=(th + 1.2, th + 3.0, 0, 1)), VEER(LX - 125, s=1.0, face=.5, eyes='closed', arms=('down', 'hat')),
  F(lambda c, t: c.drawCircle(LX - 20, 520, 60, fp('#FFE08A', 200, blur=20))),
  after=burst(th + 1.2, LX, 400), push=(1.0, 1.1), focus=(LX, 550))
tst = T('पैरों से, घुटनों तक')
S(T('और वीरवर… पैरों से') - .2, hill_gold, Deep(LX, LY, .7, flame=1.6, gold=1), VEER(LX - 125, s=1.0, face=.5, eyes='closed', arms=('down', 'hat'), stone=(tst - .4, tst + 4.0)),
  push=(1.0, 1.12), focus=(LX - 125, 600))

# =================================================================== 6. the king's decision
t6 = CH('राजा का फ़ैसला') + 1.4
S(t6 - .2, hill_gold, X(ROOPSEN_CHADAR, 0, GROUND, .72, face=-.4, move=(t6, t6 + 3, 1750, 1150)), VEER(700, face=.5, eyes='closed', arms=('down', 'present'), stone=1.0), Deep(LX, LY, .9, flame=1.4, gold=.8))
S(T('वो पत्थर के वीरवर') - .2, hill_gold, VEER(820, face=.5, eyes='closed', arms=('down', 'present'), stone=1.0), X(ROOPSEN_CHADAR, 1120, GROUND, .72, face=-.5, tear=True, mouth='flat'))
S(T('बोले, जिसने मेरे लिए') - .2, hill_gold, X(ROOPSEN_CHADAR, 960, CU, CS, face=0, tear=True, talk=[sp('बोले, जिसने मेरे लिए', 'किस काम का')]))
S(T('उन्होंने परी से कहा') - .2, hill_gold, X(ROOPSEN_CHADAR, 1000, GROUND, .72, face=-.5, talk=[sp('मुझे पत्थर बना दो', 'लौटा दो')], arms=('present', 'down')),
  Pari(560, 860, .62, dim=True, eyes='wide', mouth='o'), bubbles=[B('मुझे पत्थर बना दो!', 1000, 220, (0, 1), 'मुझे पत्थर बना दो')])
tk = T('और राजा ने भी, अपना हाथ')
S(tk - .2, hill_gold, Deep(LX, LY, .7, flame=1.6, gold=1), X(ROOPSEN_CHADAR, LX + 125, GROUND, 1.0, face=-.5, eyes='closed', arms=('hat', 'down')),
  VEER(560, face=.5, eyes='closed', arms=('down', 'present'), stone=1.0), push=(1.0, 1.1), focus=(LX, 600))
tb = T('तभी… चारों तरफ़')
S(tb - .2, gold_sky, Deep(960, 900, 1.3, flame=(tb, tb + 2, 1.6, 2.3), gold=1, eyes='wide', mouth='o'), after=burst(tb + .2, 960, 400, '#FFF2A0'), push=(1.0, 1.08), focus=(960, 500))
S(T('भाग्य-परी, पूरी चमक') - .2, hill_gold, Pari(700, 900, .8, rise=(T('हवा में उठी') - .5, T('हवा में उठी') + 1.5, 160)), after=ring_sparkle(700, 450, 360, '#FFFFFF'), push=(1.0, 1.08), focus=(700, 500))
S(T('बोली, राजा, ये तुम दोनों') - .2, hill_gold, Pari(960, 1200, 1.3, hover=False, talk=[sp('बोली, राजा, ये तुम दोनों', 'सिपाही के लिए')]), push=(1.0, 1.05))
S(T('ऐसे सच्चे दिल') - .2, hill_gold, Pari(560, 760, .65, talk=[sp('ऐसे सच्चे दिल', 'एक बार मिलते हैं')]), X(ROOPSEN_CHADAR, 1250, GROUND, .72, face=-.5, eyes='wide'),
  VEER(900, face=.5, eyes='closed', arms=('down', 'present'), stone=1.0), after=heart(960, 300))
tw_ = T('परी ने छड़ी घुमाई')
S(tw_ - .2, hill_gold, Pari(560, 760, .65, arms=('down', 'hat')), VEER(960, face=.2, eyes='closed', arms=('down', 'present'), stone=1.0, crack=(tw_ + 1.5, tw_ + 4.5)),
  X(ROOPSEN_CHADAR, 1350, GROUND, .72, face=-.5, eyes='wide', mouth='o'), after=burst(tw_ + .8, 960, 600), push=(1.0, 1.08), focus=(960, 600))
S(T('और वीरवर, हँसता हुआ') - .2, hill_gold, VEER(960, CU, CS, face=0, laugh=True), after=ring_sparkle(960, 450, 420))
S(T('सूरज निकल आया') - .2, hill_gold, F(lambda c, t: subah_kiran(c, t, 1.0, 400, 700)), VEER(800, face=.4, laugh=True), X(ROOPSEN_CHADAR, 1080, GROUND, .72, face=-.4, laugh=True),
  Deep(LX, LY, .9, flame=1.3, gold=.6))
S(T('राजा ने वीरवर को गले') - .2, court, RAJA(1050, GROUND, .78, face=-.3, arms=('present', 'present'), mouth='smile'), VEER(820, face=.4, laugh=True),
  X(DHARMAVATI, 450, GROUND, .7, face=.3, mouth='smile'), X(SATYAVEER, 620, GROUND, .48, face=.3, laugh=True), after=heart(940, 340))
S(T('और उसे, आधा राज्य') - .2, court, VEER(960, CU, CS, face=0, eyes='wide', mouth='o'), F(lambda c, t: sikka_dher(c, 1450, 1000, 1.3, t, n=26)),
  after=pop(T('आधा राज्य') + .2, 'आधा राज्य!', 960, 170, 110, '#F2C84A', 2.4))

# extra cuts (keep a new picture every ~4 s)
S(T('बोला, बेटा, बहादुर वो भी') - .2, ghar, VEER(960, CU, CS, face=.1, talk=[sp('बोला, बेटा, बहादुर वो भी', 'ख़्याल रखे')], mouth='smile'), after=heart(1300, 330))
S(T('हमें आप पर गर्व है') - .2, ghar, X(DHARMAVATI, 700, GROUND, .7, face=.3, mouth='smile', talk=[sp('हमें आप पर गर्व है')]), VEER(1000, face=-.3, mouth='smile'),
  X(SATYAVEER, 1250, GROUND, .48, face=-.3, mouth='smile', arms=('down', 'hip')), bubbles=[B('हमें आप पर गर्व है!', 700, 200, (0, 1), 'हमें आप पर गर्व है')], after=heart(960, 330))
S(T('एक ने राजा के लिए त्याग') - .2, hill_gold, VEER(700, face=.5, eyes='closed', arms=('down', 'present'), stone=1.0), X(ROOPSEN_CHADAR, 1250, GROUND, .72, face=-.5, eyes='closed', arms=('down', 'present')),
  after=many(pop(T('एक ने राजा के लिए त्याग'), 'सिपाही', 700, 200, 90, '#B3262A', 2.4), pop(T('और एक ने अपने सिपाही'), 'राजा', 1250, 200, 90, '#2E5AA8', 2.4)))
S(T('वीरवर ने अपना फ़र्ज़ निभाया') - .2, gate, X(VEERVAR_PAHRA, 960, CU, CS, face=0, mouth='smile'), after=pop(T('वीरवर ने अपना फ़र्ज़') + .3, 'फ़र्ज़ पूरा!', 1300, 300, 90, '#7EE08A', 2.0))

# =================================================================== 7. Betaal's question
t7 = CH('बेताल का सवाल') + 1.4
S(t7 - .2, jungle, V_RIDE(x=960, ride=[sp('कहानी ख़त्म करके, बेताल बोला', 'राजा विक्रम')], mouth='flat'), push=(1.0, 1.06))
S(T('किसका त्याग बड़ा था') - .2, jungle, Bt(960, 1000, 1.5, talk=[sp('किसका त्याग बड़ा था', 'या राजा का')]), after=qmarks(960, 380, 400),
  bubbles=[B('किसका त्याग बड़ा?', 960, 150, (0, 1), 'किसका त्याग बड़ा था')])
S(T('वीरवर का, जो राजा') - .2, lambda c, t: (_grad(c, '#2A2A5A', '#4A3A7A', 0, 1080)), X(VEERVAR, 600, GROUND, .78, face=.3, stone=.0), X(ROOPSEN, 1320, GROUND, .78, face=-.3),
  after=many(pop(T('वीरवर का, जो राजा'), 'वीरवर?', 600, 200, 100, '#F2C84A', 2.4), pop(T('या राजा का'), 'राजा?', 1320, 200, 100, '#8AD0FF', 2.0)))
S(T('जवाब जानते हो') - .2, jungle, Bt(960, 1000, 1.5, talk=[sp('जवाब जानते हो', 'तो बोलो')]), bubbles=[B('तो बोलो!', 960, 150, (0, 1), 'जवाब जानते हो')])
S(T('विक्रम मुस्कुराए. बोले, राजा का') - .2, jungle, X(VIKRAM, 960, CU, 1.5, face=.1, mouth='smile', talk=[sp('बोले, राजा का')]), after=pop(T('बोले, राजा का') + .2, 'राजा का!', 960, 170, 110, '#F2C84A', 2.0))
S(T('बेताल ने पूछा, क्यों') - .2, jungle, Bt(960, 1000, 1.5, talk=[sp('बेताल ने पूछा, क्यों')]), after=qmarks(960, 380, 300))
S(T('विक्रम बोले, राजा की रक्षा') - .2, gate, X(VEERVAR_PAHRA, 960, GROUND, .8, face=0, mouth='smile'), X(VIKRAM, 1500, GROUND, .75, face=-.4, talk=[sp('विक्रम बोले, राजा की रक्षा', 'फ़र्ज़ निभाया')]),
  after=pop(T('सिपाही का फ़र्ज़'), 'फ़र्ज़', 960, 180, 100, '#F2C84A', 2.2))
S(T('पर अपने सिपाही के लिए') - .2, hill_gold, X(ROOPSEN_CHADAR, 960, CU, CS, face=0, eyes='closed', mouth='smile'), after=heart(1300, 330))
S(T('वो तो, सबसे बड़ा दिल') - .2, jungle, X(VIKRAM, 960, CU, 1.5, face=.1, talk=[sp('वो तो, सबसे बड़ा दिल')]), after=heart(1300, 330, 2.2))
S(T('बेताल ज़ोर से हँसा') - .2, jungle, Bt(960, 1000, 1.5, laugh=True), after=pop(T('बेताल ज़ोर से हँसा') + .3, 'हा हा हा!', 960, 200, 120, '#E4F3EC', 1.6),
  bubbles=[B('तुम बोले, मैं चला!', 960, 150, (0, 1), 'तुम बोले, और मैं चला')])
tf = T('और वो उड़ कर, फिर से')
S(tf - .2, tree_empty, X(VIKRAM, 650, GROUND, .85, face=.5, eyes='wide', mouth='o'),
  Bt(0, 0, .6, path=(tf, tf + 3.0, (650 - 165 * .85, GROUND - 262 * .85), (BETAAL_BRANCH[0], 520), 260)), push=(1.0, 1.05))
S(T('और मैं? मैं आज भी') - .2, chhat, Deep(960, 760, 1.1, flame=1.4, gold=.35, talk=[sp('मैं आज भी जल रहा हूँ', 'सुनहरी लौ के साथ')]), push=(1.0, 1.08), focus=(960, 450))
S(T('तो बच्चो, इस कहानी की सीख') - .2, gold_sky, Deep(960, 1000, 1.3, flame=1.2, gold=.25, talk=[sp('तो बच्चो, इस कहानी की सीख', 'सबसे बड़ा होता है')]), after=bulb(1450, 300))
S(T('अब आप बताइए') - .2, lambda c, t: (_grad(c, '#2A2A5A', '#4A3A7A', 0, 1080)), X(VEERVAR, 600, GROUND, .78, face=.3, mouth='smile'), X(ROOPSEN, 1320, GROUND, .78, face=-.3, mouth='smile'),
  after=qmarks(960, 400, 260))
S(T('अगली बार, बेताल लाएगा') - .2, tree, push=(1.35, 1.5), focus=BETAAL_BRANCH)
S(T('ऐसी ही और कहानियों') - .2, chhat, Deep(1300, 760, .9, flame=1.2, gold=.5, mouth='smile'), X(VIKRAM, 700, GROUND, .8, face=.3, mouth='smile'), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('तो सुनो, विक्रम बेताल') + .6, CH('फिर वही पुराना पेड़') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#0E1A22', 170 * a, blur=80))
        dtext(c, 'विक्रम-बेताल · कहानी 3', 960, 360, 60, SERIF, '#9FE0C8', 'center', 255 * a, wght=700)
        dtext(c, 'सिपाही पत्थर', 960, 545, 140, SERIF, '#FFFFFF', 'center', 255 * a, wght=700)
        dtext(c, 'क्यों बना?', 960, 735, 160, SERIF, '#F2C84A', 'center', 255 * a, wght=700)
    statement(c, t, T('मैं हूँ भाग्य') + 2.0, T('ये कहानी, बेताल ने') - .3, 'भाग्य-दीप', sub='कहानी सुनाने वाला दीया', y=200, size=80)
    statement(c, t, T('ये कहानी बैताल पच्चीसी') + .3, T('बेताल ने कहा, बहुत पहले') - .3, 'बैताल पच्चीसी', sub='पुरानी लोक कथाएँ', y=200, size=80)
    statement(c, t, T('राजा रूपसेन राज करते') + .3, T('और उनके महल की छत') - .3, 'राजा रूपसेन', sub='वर्धमान नगर', y=200, size=70)
    statement(c, t, T('कोई सच्चे दिल वाला') + .2, T('वो अपनी रोशनी') - .3, 'सच्चा दिल + लौ पर हाथ', y=170, size=60)
    statement(c, t, T('तो बच्चो, इस कहानी की सीख') + .2, T('अब आप बताइए') - .3, 'जो दूसरों के लिए जिए, वही बड़ा', y=200, size=60)
    statement(c, t, T('अब आप बताइए') + .3, T('अगली बार, बेताल लाएगा') - .3, 'आप किसे बड़ा कहते?', sub='कमेंट में बताओ', y=200, size=80)
    statement(c, t, T('अगली बार, बेताल लाएगा') + .2, T('ऐसी ही और कहानियों') - .3, 'अगली कहानी: बेताल का नया सवाल', y=200, size=60)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('तो सुनो, विक्रम बेताल'))],
                  pulse=[(T('फिर आई वो रात'), T('और मेरा दीया')), (T('वीरवर पहाड़ी पर लौटा'), T('पूरा, पत्थर का हो गया'))],
                  hits=[T('धीरे धीरे पत्थर') + .3, T('मैं इस नगर की भाग्य') + .3, T('पूरा, पत्थर का हो गया') + .3, T('तभी… चारों तरफ़') + .3],
                  drops=[(T('बेताल ज़ोर से हँसा') - .2, T('बेताल ज़ोर से हँसा') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
