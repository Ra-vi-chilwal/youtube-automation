"""गरीब का अलाव और कंजूस सेठ — original kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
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
    'सर्दी आ गई': 'रामपुर गाँव', 'एक रज़ाई, चार लोग': 'मुन्नी की तरकीब', 'सेठ की जलन': 'शाही अलाव',
    'दस रज़ाइयों वाला सेठ': 'शीत लहर', 'अलाव की गर्मी': 'एक, दो, तीन...', 'सेठ जी बदल गए': 'खुला गोदाम', 'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
G = 1010

# ---------------------------------------------------------------- scene builder (from the 2026-12-05 template)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, carry=None, hop=False, wrap=0, cry=None, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.shiver, self.carry, self.hop, self.wrap, self.cry, self.kw = \
            spec, x, y, s, talk, move, shiver, carry, hop, wrap, cry, kw
    def draw(self, c, t):
        x = self.x; y = self.y; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.shiver: x += 3.5 * math.sin(t * 47)
        if self.hop: y -= 40 * self.s * abs(math.sin(t * 6))
        talking = any(a <= t <= b for a, b in self.talk)
        n = self.wrap(t) if callable(self.wrap) else self.wrap
        if n: wrapped(c, x, y, self.s, self.spec, t, n=n, talk=talking, walk=walking, phase=self.x * .01, **self.kw)
        else: actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **self.kw)
        if self.carry: self.carry(c, x, y, self.s, t)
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

# ---------------------------------------------------------------- sets and carried props
def village_cold(c, t): village(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#C8D8E8', 50)); from cartoon import _mist; _mist(c, t, 760, 45)
def pond_cold(c, t): talab(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#C8D8E8', 60)); from cartoon import _mist; _mist(c, t, 780, 55)
def hut(c, t): house_inside(c, t, rich=False)
def hill_day(c, t): hill(c, t, night=False)
def front_day(c, t): haveli_front(c, t, night=False)
def fire(x=480, s=1.0): return lambda c, t: alav(c, x, G, s, t)
def board_rates(c, t): sign_board(c, 560, 300, 'एक रज़ाई ₹100', sub='लकड़ी का गट्ठर ₹50', s=.9)
def board_ticket(c, t): sign_board(c, 1500, 260, 'सेठ जी का शाही अलाव', sub='टिकट सिर्फ़ ₹10', s=.8)
def board_free(c, t): sign_board(c, 560, 300, 'सबके लिए अलाव', sub='हर शाम, चौपाल पर', s=.9, col='#9FD88A')
def royal_fire(c, t): royal_chair(c, 700, G, 1.0); alav(c, 1250, G, 1.5, t)

def hold_stick(c, x, y, s, t): c.drawLine(x - 230 * s, y - 380 * s, x - 70 * s, y - 280 * s, ink(16 * s, '#7A4A22'))
def hold_upla(c, x, y, s, t): circ(c, x - 150 * s, y - 330 * s, 50 * s, '#8A6A4A', 4)
def hold_cup(c, x, y, s, t): kulhad(c, x - 150 * s, y - 290 * s, s * 1.1, t)
def hold_razai(col='#3A7EC8'):
    return lambda c, x, y, s, t: razai(c, x - 160 * s, y - 420 * s, 260 * s, 180 * s, col)
def shawl(c, x, y, s, t): razai(c, x, y - 305 * s, 270 * s, 265 * s, '#B8863E', patched=True)
def sweet(c, x, y, s, t):
    oval(c, x - 230 * s, y - 360 * s, x - 70 * s, y - 310 * s, '#B8863E', 4)
    for k in range(3): oval(c, x - (215 - k * 45) * s, y - 385 * s, x - (175 - k * 45) * s, y - 355 * s, '#9A4A3A', 3)

def roll(t0, t1, x0, x1, r=150, night=True):
    """quilt ball rolling down the hill (hill set), from x0 to x1"""
    def f(c, t):
        k = K(t, t0, t1 - t0); x = lerp(x0, x1, k * k); y = slope_y(x) - r
        razai_ball(c, x, y, r, t, rot=(x - x0) / r * 57.3)
    return f
def roll_flat(t0, t1, x0, x1, r=235):
    def f(c, t):
        k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); hop = 30 * abs(math.sin(k * 9)) * (1 - k)
        razai_ball(c, x, G - r - hop, r, t, rot=(x - x0) / r * 57.3)
    return f
def ball_close(c, t): razai_ball(c, 960 + 10 * math.sin(t * 25), 560, 330, t, rot=8 * math.sin(t * 3))

def under(xs, s, shifts=()):
    """quilt over the family; shifts = [(t, px)] steps"""
    def f(c, t):
        sh = 0
        for (ts, px) in shifts:
            if t >= ts: sh = px
        under_razai(c, xs, G, s, shift=sh)
    return f

def counting(t0, t1, x=1250):
    """kids peel the quilts one by one while counting 1..10"""
    def n_at(t): return max(0, 10 - int(10 * K(t, t0, t1 - t0) + .001))
    def f(c, t):
        n = n_at(t)
        razai_stack(c, 620, G, .9, 10 - n)
        if n > 0: dtext(c, ('एक', 'दो', 'तीन', 'चार', 'पाँच', 'छह', 'सात', 'आठ', 'नौ', 'दस')[min(9, 10 - n)] if t >= t0 else '', 960, 200, 120, SERIF, '#FFD86A', 'center', 255, wght=700)
    return f, n_at

# =================================================================== cold open
S(0, hill, after=roll(.4, T('लुढ़कता गया, लुढ़कता गया') + 2.6, 1500, -200), push=(1.0, 1.04))
S(T('और उस गोले के अंदर से') - .2, hill, after=ball_close, push=(1.0, 1.06),
  bubbles=[B('बचाओ! कोई रोको मुझे!', 960, 150, T('बचाओ, बचाओ, कोई'), E('कोई रोको मुझे') + .8)])
S(T('ये गोला कोई गेंद नहीं') - .2, aangan_night, X(KARODIMAL, 960, 1250, 1.3, wrap=10, eyes='wide', mouth='o', brow=1), push=(1.0, 1.08), focus=(960, 500))
S(T('पर सेठ जी इस हाल में') - .2, aangan_night, X(RAMU, 300, G, .85, face=.4, eyes='wide', mouth='o'), X(MUNNI, 540, G, .6, face=.3, eyes='wide', mouth='o'),
  X(CHHOTU, 700, G, .6, face=.3, eyes='wide', mouth='o'), X(KARODIMAL, 1350, G, .85, wrap=10, face=-.3, eyes='wide', mouth='o'), before=fire(950, .8))
S(T('आज की कहानी है') - .2, aangan_night, X(RAMU, 260, G, .85, face=.4, mouth='smile'), X(MUNNI, 480, G, .6, face=.3, mouth='smile'),
  X(CHHOTU, 640, G, .6, face=.3, mouth='open'), X(KARODIMAL, 1450, 1200, 1.15, wrap=10, face=-.3, eyes='half', mouth='flat'), before=fire(950, .8), push=(1.0, 1.04))

# =================================================================== 1. winter comes
S(CH('सर्दी आ गई') + 1.4, village_cold, push=(1.0, 1.08))
S(T('उस साल ऐसी सर्दी पड़ी') - .2, pond_cold, X(FARMER, 1600, G, .85, face=-.3, eyes='wide', mouth='flat', shiver=True, arms=('hold', 'hold')), push=(1.0, 1.06))
S(T('गाँव के एक कोने में रहता') - .2, village_cold, X(RAMU, 760, G, .85, face=.4, move=(T('गाँव के एक कोने में रहता'), T('गाँव के एक कोने में रहता') + 4, -200, 760)),
  X(SITA, 980, G, .85, face=.4, move=(T('गाँव के एक कोने में रहता') + .3, T('गाँव के एक कोने में रहता') + 4.3, -100, 980)),
  X(CHHOTU, 1180, G, .6, face=.4, move=(T('गाँव के एक कोने में रहता') + .5, T('गाँव के एक कोने में रहता') + 4.5, 0, 1180)),
  X(MUNNI, 1330, G, .6, face=.4, move=(T('गाँव के एक कोने में रहता') + .7, T('गाँव के एक कोने में रहता') + 4.7, 100, 1330)))
S(T('उनके छोटे से घर में बस') - .2, hut, X(RAMU, 520, G, .85, face=.4, eyes='half', mouth='flat', shiver=True), X(SITA, 1400, G, .85, face=-.4, eyes='half', mouth='flat'),
  X(CHHOTU, 1620, G, .6, face=-.4, shiver=True), after=lambda c, t: razai(c, 960, 520, 420, 300, '#B8863E', patched=True), push=(1.0, 1.1), focus=(960, 650))
S(T('और पहाड़ी के ऊपर थी') - .2, hill_day, push=(1.0, 1.3), focus=(1660, 560))
S(T('वहाँ रहते थे सेठ करोड़ीमल') - .2, front_day, X(KARODIMAL, 760, G, .9, face=.3, mouth='smirk', arms=('hip', 'hip')), X(SETHANI, 1180, G, .85, face=-.3, mouth='smile'))
S(T('सेठ के गोदाम में भरी') - .2, godown, X(KARODIMAL, 760, G, .9, face=.4, mouth='smirk', arms=('present', 'down'), sparkle=1), push=(1.0, 1.08), focus=(1300, 600))
S(T('पर सेठ जी थे पक्के कंजूस') - .2, godown, X(KARODIMAL, 960, 1300, 1.6, face=-.1, eyes='half', mouth='smirk', arms=('chin', 'down')), focus=(960, 540))
S(T('सर्दी आते ही उन्होंने बोर्ड') - .2, godown, X(KARODIMAL, 960, G, .9, face=-.2, mouth='smirk', arms=('gesture', 'hip')), after=appear(T('सर्दी आते ही उन्होंने बोर्ड') + 1.4, board_rates))
S(T('गाँव वाले बोले, सेठ जी') - .2, godown, X(FARMER, 300, G, .85, face=.4, shiver=True, arms=('gesture', 'down'), talk=[sp('गाँव वाले बोले, सेठ जी', 'बहुत ज़्यादा है')]),
  X(WOMAN, 520, G, .85, face=.4, shiver=True, eyes='wide'), X(OLD_MAN, 730, G, .85, face=.4, shiver=True, mouth='flat'),
  X(KARODIMAL, 1000, G, .9, face=-.4, eyes='half', mouth='smirk', arms=('hip', 'hip')),
  bubbles=[B('ये तो बहुत ज़्यादा है!', 520, 300, T('ये तो बहुत ज़्यादा'), E('बहुत ज़्यादा है') + .8)])
S(T('सेठ ने मूँछों पर ताव') - .2, godown, X(KARODIMAL, 960, 1300, 1.6, face=-.1, eyes='half', mouth='smirk', arms=('chin', 'hip'), talk=[sp('सर्दी मेरी नहीं है', 'वरना ठिठुरते रहो')]),
  bubbles=[B('लेना है तो लो!', 960, 160, T('लेना है तो लो'), E('वरना ठिठुरते रहो') + .6)], focus=(960, 540))

# =================================================================== 2. one quilt, four people
FAM = [600, 820, 1020, 1180]
def family(s=.85, **kw):
    return [X(RAMU, FAM[0], G, s, face=.2, **kw), X(SITA, FAM[1], G, s, face=.1, **kw), X(CHHOTU, FAM[2], G, .6, face=-.1, **kw), X(MUNNI, FAM[3], G, .6, face=-.2, **kw)]
S(CH('एक रज़ाई, चार लोग') + 1.4, hut_night, *family(eyes='half'), after=under(FAM, .8), push=(1.0, 1.08), focus=(900, 750))
S(T('उस रात रामू के घर में') - .2, hut_night,
  X(RAMU, FAM[0], G, .85, face=.2, eyes='wide', shiver=False), X(SITA, FAM[1], G, .85, face=.1), X(CHHOTU, FAM[2], G, .6, face=-.1, mouth='smirk'), X(MUNNI, FAM[3], G, .6, face=-.2, eyes='wide'),
  after=many(under(FAM, .8, [(T('छोटू ने रज़ाई खींची'), -170), (T('मुन्नी ने खींची'), 170), (T('सब हँस पड़े'), 0)]),
             lambda c, t: dtext(c, 'ठंड!', 1330, 600, 70, SERIF, '#BEE4F4', 'center', 255 if T('छोटू ने रज़ाई खींची') + .8 < t < T('मुन्नी ने खींची') else 0, wght=700),
             lambda c, t: dtext(c, 'ठंड!', 450, 600, 70, SERIF, '#BEE4F4', 'center', 255 if T('मुन्नी ने खींची') + .8 < t < T('सब हँस पड़े') else 0, wght=700)),
  push=(1.0, 1.06), focus=(900, 750))
S(T('सब हँस पड़े') - .2, hut_night, *family(eyes='closed', mouth='open'), after=under(FAM, .8), push=(1.0, 1.04), focus=(900, 750))
S(T('तभी मुन्नी को एक तरकीब') - .2, hut_night, X(MUNNI, 960, 1200, 1.3, face=.1, eyes='wide', mouth='open', sparkle=1, arms=('gesture', 'down'), talk=[sp('पापा, क्यों न हम', 'पूरे गाँव को बुलाएँ')]),
  bubbles=[B('चलो, अलाव जलाएँ!', 960, 170, T('पापा, क्यों न हम'), E('पूरे गाँव को बुलाएँ') + .6)])
S(T('रामू बोला, पर बेटा') - .2, hut_night, X(RAMU, 960, 1300, 1.6, face=-.1, eyes='half', mouth='flat', arms=('chin', 'down'), talk=[sp('पर बेटा, हमारे पास', 'चार लकड़ियाँ हैं')]),
  bubbles=[B('बस चार लकड़ियाँ हैं, बेटा.', 960, 160, T('पर बेटा, हमारे पास'), E('चार लकड़ियाँ हैं') + .6)])
S(T('मुन्नी मुस्कुराई') - .2, hut_night, X(MUNNI, 960, 1200, 1.3, face=.1, mouth='smile', arms=('present', 'down'), talk=[sp('अगर हर घर एक लकड़ी', 'आग बड़ी हो जाएगी')]),
  bubbles=[B('हर घर से एक लकड़ी!', 960, 170, T('अगर हर घर एक लकड़ी'), E('आग बड़ी हो जाएगी') + .6)])
S(T('अगले दिन छोटू और मुन्नी घर') - .2, village_cold, X(FARMER, 1450, G, .85, face=-.4, mouth='smile', arms=('present', 'down'), carry=hold_stick),
  X(CHHOTU, 900, G, .6, face=.4, talk=[sp('काका, एक लकड़ी आपकी')], move=(T('अगले दिन छोटू और मुन्नी घर'), T('अगले दिन छोटू और मुन्नी घर') + 2.5, -100, 900)),
  X(MUNNI, 1080, G, .6, face=.4, move=(T('अगले दिन छोटू और मुन्नी घर') + .2, T('अगले दिन छोटू और मुन्नी घर') + 2.7, 0, 1080)),
  bubbles=[B('काका, एक लकड़ी आपकी!', 900, 520, T('काका, एक लकड़ी आपकी'), E('काका, एक लकड़ी आपकी') + .8)])
S(T('मौसी, एक उपला आपका') - .2, village_cold, X(WOMAN, 1300, G, .85, face=-.4, mouth='smile', arms=('present', 'down'), carry=hold_upla),
  X(CHHOTU, 700, G, .6, face=.4, carry=hold_stick, arms=('hold', 'hold')), X(MUNNI, 880, G, .6, face=.4, talk=[sp('मौसी, एक उपला आपका')]), before=lambda c, t: cow(c, 1650, G, .8, t),
  bubbles=[B('मौसी, एक उपला आपका!', 880, 520, T('मौसी, एक उपला आपका'), E('मौसी, एक उपला आपका') + .8)])
S(T('शाम होते ही रामू के आँगन') - .2, aangan_night, X(RAMU, 760, G, .85, face=-.3, mouth='smile', arms=('present', 'down')),
  X(FARMER, 1200, G, .85, face=-.4, eyes='wide', mouth='o'), X(WOMAN, 1420, G, .85, face=-.4, eyes='wide', mouth='smile'), X(CHHOTU, 1620, G, .6, face=-.4, eyes='wide', hop=True),
  X(MUNNI, 1760, G, .6, face=-.4, eyes='wide', hop=True),
  before=lambda c, t: alav(c, 480, G, 1.0, t, lit=t > T('अलाव जल उठा')), after=flash(T('अलाव जल उठा'), .5), push=(1.0, 1.06))
S(T('रामू ने बच्चों से कहा') - .2, aangan_night, X(RAMU, 820, G, .85, face=.3, arms=('gesture', 'down'), talk=[sp('आग से थोड़ा दूर', 'बड़े ही संभालेंगे')]),
  X(CHHOTU, 1350, G, .6, face=-.4, mouth='smile'), X(MUNNI, 1520, G, .6, face=-.4, mouth='smile'), before=fire(420),
  bubbles=[B('आग से थोड़ा दूर बैठना!', 900, 300, T('आग से थोड़ा दूर'), E('बड़े ही संभालेंगे') + .6)])
S(T('सीता ने गुड़ वाली') - .2, aangan_night, X(SITA, 1000, G, .85, face=-.3, mouth='smile', arms=('present', 'down'), carry=hold_cup),
  X(OLD_MAN, 1400, G, .85, face=-.4, eyes='closed', mouth='smile', carry=hold_cup, arms=('present', 'down')), before=fire(480), push=(1.0, 1.08), focus=(1000, 700))
S(T('किसी ने शकरकंदी भूनी') - .2, aangan_night, X(FARMER, 860, G, .85, face=-.3, mouth='open', arms=('present', 'down'), carry=sweet),
  X(WOMAN, 1120, G, .85, face=-.3, mouth='smile', arms=('present', 'down'), carry=sweet), X(CHHOTU, 1380, G, .6, face=-.3, mouth='open'), X(MUNNI, 1540, G, .6, face=-.3, mouth='open'),
  before=fire(480))
S(T('दादा जी ने कहानियाँ सुनाईं') - .2, aangan_night, X(DADAJI, 860, G, .85, face=.3, arms=('gesture', 'down'), talk=[sp('दादा जी ने कहानियाँ सुनाईं')]),
  X(CHHOTU, 1250, G, .6, face=-.4, eyes='closed', mouth='open', hop=True), X(MUNNI, 1420, G, .6, face=-.4, eyes='closed', mouth='open', hop=True),
  X(GIRL, 1600, G, .55, face=-.4, mouth='open', hop=True), before=fire(480),
  after=lambda c, t: [dtext(c, '♪', 1300 + k * 160, 520 - 30 * math.sin(t * 3 + k), 60, SERIF, '#FFD86A', 'center', 220) for k in range(3)])
S(T('गरीब के छोटे से आँगन में') - .2, aangan_night, X(RAMU, 180, G, .85, face=.4, mouth='smile'), X(SITA, 360, G, .85, face=.4, mouth='smile'),
  X(FARMER, 1200, G, .85, face=-.4, mouth='smile'), X(WOMAN, 1380, G, .85, face=-.4, mouth='smile'), X(DADAJI, 1560, G, .85, face=-.4, mouth='smile'),
  X(CHHOTU, 560, G, .6, face=.3, eyes='closed', mouth='open'), X(MUNNI, 1020, G, .6, face=-.3, eyes='closed', mouth='open'), before=fire(790, 1.0), push=(1.0, 1.08), focus=(790, 700))

# =================================================================== 3. the seth's jealousy
S(CH('सेठ की जलन') + 1.4, haveli_front, push=(1.0, 1.08))
S(T('उधर पहाड़ी वाली हवेली में') - .2, haveli_inside, X(KARODIMAL, 1150, G, .9, face=.6, eyes='half', mouth='flat'), push=(1.0, 1.12), focus=(1400, 520))
S(T('सेठानी बोलीं, सुनिए जी') - .2, haveli_inside, X(SETHANI, 600, G, .85, face=.4, arms=('gesture', 'down'), talk=[sp('सुनिए जी, चलिए ना', 'अलाव पर चलते हैं')]),
  X(KARODIMAL, 1050, G, .9, face=.5, eyes='half', mouth='flat'),
  bubbles=[B('चलिए ना, हम भी अलाव पर!', 650, 300, T('सुनिए जी, चलिए ना'), E('अलाव पर चलते हैं') + .6)])
S(T('सेठ ने नाक सिकोड़ी') - .2, haveli_inside, X(KARODIMAL, 960, 1300, 1.6, face=-.1, eyes='half', mouth='flat', brow=-1, brow_tilt=-.8, arms=('hip', 'gesture'), talk=[sp('मैं? करोड़ीमल', 'कभी नहीं')]),
  bubbles=[B('उन गरीबों के बीच? कभी नहीं!', 960, 160, T('उन गरीबों के बीच'), E('कभी नहीं') + .6)], focus=(960, 540))
S(T('मैं अपना अलाव जलाऊँगा') - .2, haveli_inside, X(KARODIMAL, 960, 1300, 1.6, face=-.1, eyes='wide', mouth='smirk', sparkle=1, arms=('chin', 'down'), talk=[sp('मैं अपना अलाव जलाऊँगा', 'दस गुना बड़ा')]),
  bubbles=[B('दस गुना बड़ा अलाव!', 960, 160, T('मैं अपना अलाव जलाऊँगा'), E('दस गुना बड़ा') + .6)], focus=(960, 540))
S(T('अगले दिन हवेली के बाहर') - .2, front_day, X(KARODIMAL, 1500, G, .9, face=-.4, mouth='smirk', arms=('hip', 'hip')), X(SERVANT, 300, G, .85, face=.4, carry=hold_stick),
  before=lambda c, t: wood_pile(c, 800, G, lerp(.4, 1.3, ease(K(t, T('अगले दिन हवेली के बाहर') + .4, 2.5))), 5),
  after=appear(T('और लगा एक नया बोर्ड') - .1, board_ticket))
S(T('शाम हुई. आग जली') - .2, haveli_front, X(KARODIMAL, 700, G, .9, face=.4, mouth='smirk', arms=('hip', 'hip')), before=royal_fire, after=board_ticket)
S(T('सेठ जी कुर्सी पर बैठकर') - .2, haveli_front, X(KARODIMAL, 700, G, .9, face=.4, eyes='half', mouth='flat', arms=('chin', 'down')), before=royal_fire, push=(1.0, 1.1), focus=(800, 600))
S(T('एक घंटा बीता') - .2, haveli_front, X(KARODIMAL, 700, G, .9, face=.3, eyes='half', mouth='flat', arms=('chin', 'chin')), before=royal_fire,
  after=lambda c, t: dtext(c, 'ज़्ज़्ज़...', 760, 380, 60, SERIF, '#FFFFFF', 'center', 160 + 80 * math.sin(t * 3)))
S(T('बस एक बिल्ली आई') - .2, haveli_front, X(KARODIMAL, 700, G, .9, face=.4, eyes='wide', mouth='o', brow=1), before=royal_fire,
  after=lambda c, t: cat(c, (lerp(2050, 1520, ease(K(t, T('बस एक बिल्ली आई'), 2))) if t < T('और बिना टिकट के') else lerp(1520, 2150, ease(K(t, T('और बिना टिकट के'), 1.2)))),
                         G, .9, t, walk=not (T('बस एक बिल्ली आई') + 2 < t < T('और बिना टिकट के'))),
  bubbles=[B('अरे! टिकट?', 700, 300, T('और बिना टिकट के') + .3, T('और बिना टिकट के') + 2.2)])

# =================================================================== 4. ten quilts
S(CH('दस रज़ाइयों वाला सेठ') + 1.4, hill, push=(1.0, 1.08), focus=(1500, 500))
S(T('शीत लहर चली') - .2, hill, push=(1.0, 1.15), focus=(1600, 450), after=lambda c, t: [c.drawLine((k * 260 + t * 900) % 2200 - 200, 200 + k * 90, (k * 260 + t * 900) % 2200 - 40, 200 + k * 90, ink(4, '#DDE6F0', 150)) for k in range(7)])
S(T('सेठ जी ने सोचा, आज सबको') - .2, haveli_inside, X(KARODIMAL, 960, 1300, 1.6, face=-.1, mouth='smirk', sparkle=1, arms=('chin', 'down'), talk=[sp('आज सबको दिखाऊँगा', 'अमीरी क्या होती है')]),
  bubbles=[B('असली अमीरी दिखाऊँगा!', 960, 160, T('आज सबको दिखाऊँगा'), E('अमीरी क्या होती है') + .6)], focus=(960, 540))
S(T('उन्होंने गोदाम से निकालीं') - .2, haveli_inside, X(KARODIMAL, 1100, G, .9, face=-.4, mouth='smile', arms=('present', 'down')),
  before=lambda c, t: (razai_stack(c, 650, G, .9, 5), razai_stack(c, 400, G, .9, 5, k0=5)), push=(1.0, 1.06))
S(T('और एक के ऊपर एक, सब') - .2, haveli_inside, X(KARODIMAL, 960, G, .9, face=0, eyes='wide', mouth='smile',
  wrap=lambda t: int(min(10, max(0, 11 * K(t, T('और एक के ऊपर एक, सब'), 3.2))))), push=(1.0, 1.08), focus=(960, 700))
S(T('अब सेठ जी आदमी कम') - .2, haveli_inside, X(KARODIMAL, 960, 1250, 1.3, wrap=10, face=0, eyes='half', mouth='smirk'), focus=(960, 520))
S(T('सेठानी हँसते हँसते बोलीं') - .2, haveli_inside, X(SETHANI, 600, G, .85, face=.4, eyes='closed', mouth='open', talk=[sp('अरे, आप चल भी पाएँगे')]),
  X(KARODIMAL, 1150, G, .9, wrap=10, face=-.3, eyes='half', mouth='smirk'),
  bubbles=[B('आप चल भी पाएँगे?', 600, 300, T('अरे, आप चल भी पाएँगे'), E('अरे, आप चल भी पाएँगे') + .8)])
S(T('सेठ बोले, चलूँगा नहीं') - .2, haveli_inside, X(KARODIMAL, 960, 1250, 1.3, wrap=10, face=-.1, eyes='half', talk=[sp('चलूँगा नहीं, शान से उतरूँगा')]),
  bubbles=[B('चलूँगा नहीं, शान से उतरूँगा!', 960, 160, T('चलूँगा नहीं, शान से उतरूँगा'), E('चलूँगा नहीं, शान से उतरूँगा') + .8)], focus=(960, 520))
def steps(c, t):
    t1, t2, t3 = T('पहला कदम ठीक'), T('दूसरा कदम ठीक'), T('और तीसरे कदम पर')
    x = 1380 - 70 * ease(K(t, t1, .6)) - 70 * ease(K(t, t2, .6)) - 70 * ease(K(t, t3, .6))
    if t < T('फिसल गए'):
        wrapped(c, x, slope_y(x) + 10, .55, KARODIMAL, t, n=10, face=-.4, eyes='wide' if t > t3 else 'half', mouth='smirk' if t < t3 else 'o', walk=True)
    else:
        k = K(t, T('फिसल गए'), 1.2); r = 130
        razai_ball(c, x - 300 * k * k, slope_y(x - 300 * k * k) - r, r, t, rot=-(300 * k * k) / r * 57.3)
S(T('वो गाँव की तरफ़ चले') - .2, hill, after=steps, push=(1.0, 1.1), focus=(1300, 500))
S(T('और फिर पहाड़ी से नीचे') - .2, hill, after=roll(T('और फिर पहाड़ी से नीचे'), E('बचाओ, बचाओ, कोई रोको मुझे', 2), 1100, -300, r=140),
  bubbles=[B('बचाओ! बचाओ!', 960, 200, T('बचाओ, बचाओ, कोई रोको मुझे', 2), E('बचाओ, बचाओ, कोई रोको मुझे', 2) + .8)])

# =================================================================== 5. the warmth of the alav
def gather(**kw):
    return [X(RAMU, 180, G, .85, face=.4, **kw), X(SITA, 360, G, .85, face=.4, **kw), X(DADAJI, 1700, G, .85, face=-.4, **kw)]
S(CH('अलाव की गर्मी') + 1.4, aangan_night, *gather(mouth='smile'), X(CHHOTU, 520, G, .6, face=.3), X(MUNNI, 1550, G, .6, face=-.3), before=fire(1000))
S(T('रज़ाइयों का गोला लुढ़कता हुआ') - .2, aangan_night, X(RAMU, 180, G, .85, face=.4, eyes='wide', mouth='o'), X(MUNNI, 400, G, .6, face=.4, eyes='wide', mouth='o'),
  before=many(fire(560, .8), lambda c, t: haystack(c, 1020, G, .9)),
  after=roll_flat(T('रज़ाइयों का गोला लुढ़कता हुआ'), T('ठीक रामू के आँगन में') + .5, 2200, 1440), push=(1.0, 1.04))
S(T('सब हैरान') - .2, aangan_night, X(RAMU, 200, G, .85, face=.4, eyes='wide', mouth='o', brow=1), X(SITA, 400, G, .85, face=.4, eyes='wide', mouth='o'),
  X(CHHOTU, 640, G, .6, face=.4, eyes='wide', mouth='o'), X(MUNNI, 800, G, .6, face=.4, eyes='wide', mouth='o'),
  before=lambda c, t: haystack(c, 1020, G, .9), after=lambda c, t: razai_ball(c, 1440, G - 235, 235, t, rot=4 * math.sin(t * 6)),
  bubbles=[B('ये क्या है?', 400, 330, T('ये क्या है'), E('ये क्या है') + 1.0)])
S(T('छोटू बोला, ये तो चलता') - .2, aangan_night, X(CHHOTU, 960, 1200, 1.3, face=.2, eyes='wide', mouth='open', arms=('gesture', 'down'), talk=[sp('ये तो चलता फिरता बिस्तर है')]),
  bubbles=[B('ये तो चलता फिरता बिस्तर है!', 960, 170, T('ये तो चलता फिरता बिस्तर'), E('चलता फिरता बिस्तर है') + .8)])
S(T('अंदर से आवाज़ आई') - .2, aangan_night, after=ball_close,
  bubbles=[B('मुझे बाहर निकालो!', 960, 150, T('मुझे बाहर निकालो'), E('मुझे बाहर निकालो') + .8)])
_cf, _cn = counting(T('एक, दो, तीन, चार'), E('आठ, नौ, दस'))
S(T('बच्चों ने गिनती गिनते') - .2, aangan_night, X(KARODIMAL, 1100, G, .9, face=-.2, eyes='wide', mouth='o', wrap=_cn),
  X(CHHOTU, 820, G, .6, face=.4, mouth='open', arms=('hold', 'hold')), X(MUNNI, 1420, G, .6, face=-.4, mouth='open', arms=('hold', 'hold')),
  X(SITA, 260, G, .85, face=.4, mouth='smile'), after=_cf)
S(T('और अंदर से निकले सेठ') - .2, aangan_night, X(KARODIMAL, 1100, G, .9, face=-.2, eyes='wide', mouth='flat', shiver=True),
  X(CHHOTU, 820, G, .6, face=.4, eyes='wide', mouth='o'), X(MUNNI, 1420, G, .6, face=-.4, eyes='wide', mouth='o'), before=lambda c, t: razai_stack(c, 400, G, .9, 10))
S(T('दस रज़ाइयों के अंदर भी') - .2, aangan_night, X(KARODIMAL, 960, 1300, 1.6, face=-.1, eyes='wide', mouth='flat', brow=1, shiver=True), focus=(960, 540),
  after=lambda c, t: dtext(c, 'किट किट किट', 960, 170, 80, SERIF, '#BEE4F4', 'center', 255, wght=700))
S(T('मुन्नी तुरंत उठी') - .2, aangan_night, X(MUNNI, 700, G, .6, face=.4, mouth='smile', arms=('present', 'down'), talk=[sp('सेठ जी, आप मेरी जगह', 'सबसे अच्छी गर्मी है')]),
  X(KARODIMAL, 1250, G, .9, face=-.4, eyes='wide', mouth='flat', shiver=True), before=fire(400, .8),
  bubbles=[B('सेठ जी, मेरी जगह बैठिए.', 800, 420, T('सेठ जी, आप मेरी जगह'), E('सबसे अच्छी गर्मी है') + .6)])
S(T('सीता ने गरम चाय का') - .2, aangan_night, X(SITA, 1500, G, .85, face=-.4, mouth='smile', arms=('present', 'down')),
  X(KARODIMAL, 1000, G, .9, face=.3, eyes='wide', mouth='o', arms=('present', 'down'), carry=hold_cup), before=fire(400, .8))
S(T('रामू ने अपनी फटी हुई') - .2, aangan_night, X(RAMU, 1450, G, .85, face=-.4, mouth='smile', arms=('gesture', 'down')),
  X(KARODIMAL, 1000, G, .9, face=.3, eyes='wide', mouth='o', carry=lambda c, x, y, s, t: shawl(c, x, y, s, t) if t > T('सेठ जी के कंधों पर') else None),
  before=fire(400, .8))
S(T('सेठ जी ने चाय की चुस्की') - .2, aangan_night, X(KARODIMAL, 960, 1300, 1.6, face=-.1, eyes='closed', mouth='smile', arms=('present', 'down'),
  carry=lambda c, x, y, s, t: (shawl(c, x, y, s, t), hold_cup(c, x, y, s, t)), cry=T('धीरे से उनकी आँखों')), focus=(960, 540))
S(T('मेरे पास दस रज़ाइयाँ थीं') - .2, aangan_night, X(KARODIMAL, 960, 1300, 1.6, face=-.1, eyes='half', brow_tilt=1, carry=shawl, cry=0,
  talk=[sp('मेरे पास दस रज़ाइयाँ', 'ऐसा क्यों')]),
  bubbles=[B('दस रज़ाई, फिर भी ठंडा!', 960, 160, T('मेरे पास दस रज़ाइयाँ'), E('फिर भी मैं ठंडा था') + .4),
           B('तुम सब गर्म कैसे?', 960, 160, T('तुम्हारे पास एक ही'), E('ऐसा क्यों') + .6)], focus=(960, 540))
S(T('दादा जी मुस्कुराए') - .2, aangan_night, X(DADAJI, 960, 1300, 1.6, face=-.1, mouth='smile', arms=('gesture', 'down'), talk=[sp('सेठ जी, गर्मी रज़ाई से', 'दिल भी गर्म होता है')]),
  bubbles=[B('गर्मी साथ से आती है.', 960, 160, T('सेठ जी, गर्मी रज़ाई से'), E('दिल भी गर्म होता है') + .6)], focus=(960, 540))

# =================================================================== 6. the seth changes
S(CH('सेठ जी बदल गए') + 1.4, godown, push=(1.0, 1.08), focus=(1400, 600))
S(T('अगली सुबह, गाँव वालों ने') - .2, godown, X(FARMER, 250, G, .85, face=.4, eyes='wide', mouth='o'), X(WOMAN, 470, G, .85, face=.4, eyes='wide', mouth='o'),
  X(OLD_MAN, 690, G, .85, face=.4, eyes='wide', mouth='o'))
S(T('सेठ जी ख़ुद खड़े थे') - .2, godown, X(KARODIMAL, 1000, G, .9, face=-.4, mouth='open', arms=('present', 'down'), carry=hold_razai('#D94F4A')),
  X(FARMER, 600, G, .85, face=.4, mouth='open', carry=hold_razai('#5AA84A'), arms=('present', 'down')),
  X(WOMAN, 300, G, .85, face=-.4, mouth='smile', carry=hold_razai('#F2C84A'), arms=('present', 'down'), move=(T('सेठ जी ख़ुद खड़े थे') + 1, T('सेठ जी ख़ुद खड़े थे') + 5, 300, -300)))
S(T('पुराना बोर्ड हटा') - .2, godown, X(KARODIMAL, 1000, G, .9, face=-.4, mouth='smile', arms=('gesture', 'down')),
  after=many(until(T('और नया बोर्ड लगा'), board_rates), appear(T('और नया बोर्ड लगा'), board_free), flash(T('और नया बोर्ड लगा'), .4)))
S(T('सेठ जी ने छोटू और मुन्नी') - .2, godown, X(KARODIMAL, 1000, G, .9, face=-.4, mouth='smile', arms=('present', 'down'), carry=hold_razai('#9A5AC8')),
  X(CHHOTU, 520, G, .6, face=.4, mouth='open', hop=True, carry=hold_razai('#2AA8A0'), arms=('present', 'down')), X(MUNNI, 700, G, .6, face=.4, mouth='open'), after=board_free)
S(T('पर मुन्नी बोली, सेठ जी') - .2, godown, X(MUNNI, 960, 1200, 1.3, face=.1, mouth='smile', arms=('gesture', 'down'), talk=[sp('सेठ जी, अब हमारे पास', 'दादी को दे दें')]),
  bubbles=[B('एक, दादी को दे दें?', 960, 170, T('एक हम पड़ोस वाली'), E('दादी को दे दें') + .8)])
S(T('सेठ जी हँस पड़े') - .2, godown, X(KARODIMAL, 1000, G, .9, face=-.3, eyes='closed', mouth='open', arms=('hip', 'hip'), talk=[sp('देखा सेठानी', 'बच्चों से सीखो')]),
  X(SETHANI, 1350, G, .85, face=-.4, mouth='smile'), X(MUNNI, 640, G, .6, face=.4, mouth='smile'), after=board_free,
  bubbles=[B('बाँटना इन बच्चों से सीखो!', 1000, 320, T('देखा सेठानी'), E('बच्चों से सीखो') + .8)])
S(T('उस सर्दी के बाद, रामपुर') - .2, chaupal_night, X(RAMU, 300, G, .85, face=.4, mouth='smile'), X(SITA, 480, G, .85, face=.4, mouth='smile'),
  X(CHHOTU, 660, G, .6, face=.3, mouth='open'), X(MUNNI, 1260, G, .6, face=-.3, mouth='open'), X(DADAJI, 1440, G, .85, face=-.4, mouth='smile'),
  X(KARODIMAL, 1640, G, .9, face=-.4, mouth='smile', talk=[sp('सबसे मज़ेदार किस्सा', 'लुढ़के थे')], carry=shawl), before=fire(960, 1.0))
S(T('वो किस्सा, जब वो') - .2, chaupal_night, X(KARODIMAL, 1300, G, .9, face=-.4, arms=('gesture', 'hat'), talk=[sp('वो किस्सा, जब वो', 'लुढ़के थे')], carry=shawl),
  X(CHHOTU, 520, G, .6, face=.4, eyes='closed', mouth='open', hop=True), X(MUNNI, 700, G, .6, face=.4, eyes='closed', mouth='open', hop=True), before=fire(960, 1.0),
  after=lambda c, t: (circ(c, 1300, 330, 140, '#FFFDF6', 5), circ(c, 1230, 470, 18, '#FFFDF6', 3), razai_ball(c, 1300, 330, 100, t, rot=t * 200)))

# =================================================================== 7. lessons
S(CH('कहानी की सीख') + 1.4, chaupal_night, X(KARODIMAL, 1500, G, .9, face=-.4, mouth='smile', carry=shawl), X(MUNNI, 600, G, .6, face=.3), X(CHHOTU, 420, G, .6, face=.3), before=fire(960))
S(T('इस कहानी की पहली सीख') - .2, aangan_night, *gather(mouth='smile'), X(KARODIMAL, 1450, G, .9, face=-.4, mouth='smile', carry=shawl), X(MUNNI, 600, G, .6, face=.3, mouth='smile'),
  before=fire(1000))
S(T('दूसरी सीख') - .2, village_cold, X(CHHOTU, 700, G, .6, face=.4, carry=hold_stick, arms=('hold', 'hold')), X(MUNNI, 900, G, .6, face=.4, carry=hold_stick, arms=('hold', 'hold')),
  X(FARMER, 1250, G, .85, face=-.4, carry=hold_stick, mouth='smile'), X(WOMAN, 1480, G, .85, face=-.4, carry=hold_upla, mouth='smile'))
S(T('और तीसरी सीख') - .2, godown, X(KARODIMAL, 1000, G, .9, face=-.4, mouth='smile', arms=('present', 'down'), carry=hold_razai('#D94F4A')),
  X(RAMU, 600, G, .85, face=.4, mouth='smile', carry=hold_razai('#3A7EC8'), arms=('present', 'down')), after=board_free)
S(T('ये एक नई कहानी है') - .2, village_cold, X(RAMU, 360, G, .85, face=.3, mouth='smile'), X(SITA, 560, G, .85, face=.3, mouth='smile'), X(CHHOTU, 760, G, .6, face=.3),
  X(MUNNI, 920, G, .6, face=.2), X(KARODIMAL, 1200, G, .9, face=-.3, mouth='smile', carry=shawl), X(SETHANI, 1450, G, .85, face=-.3, mouth='smile'))
S(T('अब तुम बताओ') - .2, aangan_night, X(MUNNI, 960, 1200, 1.3, face=.1, arms=('present', 'down'), talk=[sp('अब तुम बताओ', 'ज़रूर बताना')]), before=fire(400, .9), push=(1.0, 1.05))
S(T('ऐसी ही और कहानियों') - .2, aangan_night, X(RAMU, 1050, G, .85, face=-.2, mouth='smile'), X(MUNNI, 1250, G, .6, face=-.2, mouth='smile'), X(CHHOTU, 1400, G, .6, face=-.3, mouth='smile'),
  X(KARODIMAL, 1620, G, .9, face=-.3, mouth='smile', carry=shawl), before=fire(600, 1.0), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    note(c, t, .5, T('और उस गोले के अंदर से') - .3, 'एक नई कहानी')
    title_card(c, t, T('आज की कहानी है') + .6, CH('सर्दी आ गई') - .2, 'आज की कहानी', 'गरीब का अलाव')
    statement(c, t, T('गाँव के एक कोने में रहता') + 4.8, T('उनके छोटे से घर में बस') - .3, 'रामू, सीता, छोटू और मुन्नी', y=200, size=80)
    statement(c, t, T('उनके छोटे से घर में बस') + 1.5, T('और पहाड़ी के ऊपर थी') - .3, 'बस एक फटी रज़ाई', y=H - 140, size=84)
    statement(c, t, T('पर सेठ जी थे पक्के कंजूस') + .3, T('सर्दी आते ही उन्होंने बोर्ड') - .3, 'पक्के कंजूस!', y=150, size=96)
    statement(c, t, T('गरीब के छोटे से आँगन में') + .3, CH('सेठ की जलन') - .3, 'पूरे गाँव की गर्मी', y=200, size=84)
    statement(c, t, T('एक घंटा बीता') + .2, T('बस एक बिल्ली आई') - .3, 'एक घंटा... दो घंटे...', y=200, size=84)
    statement(c, t, T('दस रज़ाइयों के अंदर भी') + 2.5, T('मुन्नी तुरंत उठी') - .3, 'दस रज़ाइयाँ, फिर भी ठंड!', y=H - 140, size=80)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'गर्मी रज़ाई से नहीं', sub='अपनों के साथ से आती है', y=200)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'बाँटने से सुख बढ़ता है', y=200)
    statement(c, t, T('और तीसरी सीख') + .2, T('ये एक नई कहानी है') - .3, 'अमीर वो, जिसका दिल बड़ा', y=200)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'आप किसके साथ बाँटोगे?', sub='मम्मी पापा को बताइए', y=200)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('और फिर पहाड़ी से नीचे'), T('रज़ाइयों का गोला लुढ़कता हुआ') + 3)],
                  hits=[T('फिसल गए') + .1, T('अलाव जल उठा') + .05, T('और अंदर से निकले सेठ') + .1],
                  drops=[(T('मेरे पास दस रज़ाइयाँ थीं') - .2, T('मेरे पास दस रज़ाइयाँ थीं') + 1.5)])
doc.render(6)
film.main()
