"""लालची गुब्बारेवाला — original kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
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
    'सुंदरपुर का मेला': 'सर्दियों का मेला', 'मीकू की गुल्लक': 'एक भाई, एक बहन', 'लालच का गुब्बारा': 'सौ गुब्बारे',
    'आसमान में लालचंद': 'उड़ने वाले काका', 'मीकू की तरकीब': 'एक एक गुब्बारा', 'सबसे बड़ा लाल गुब्बारा': 'जन्मदिन का तोहफ़ा',
    'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
G = 1010

# ---------------------------------------------------------------- scene builder (from the 2026-12-10 template)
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
        if self.kw.get('_back'): self.kw['_back'](c, x, y, self.s, t)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking or self.kw.get('_kick', False), phase=self.x * .01,
              **{k: v for k, v in self.kw.items() if k not in ('_kick', '_back')})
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
def sparkles(x, y, r=150):
    def f(c, t):
        for k in range(7):
            a = t * 1.4 + k * .9; sx_, sy_ = x + r * math.cos(a), y + r * .6 * math.sin(a * 1.3)
            c.drawLine(sx_ - 12, sy_, sx_ + 12, sy_, ink(3.5, '#FFF2A0')); c.drawLine(sx_, sy_ - 12, sx_, sy_ + 12, ink(3.5, '#FFF2A0'))
    return f
def thought(fn, x=1450, y=300):
    def f(c, t):
        circ(c, x, y, 190, '#FFFDF6', 5); circ(c, x - 220, y + 170, 26, '#FFFDF6', 3); circ(c, x - 270, y + 240, 16, '#FFFDF6', 3); fn(c, t)
    return f

# ---------------------------------------------------------------- sets
BOARD = 'गुब्बारा ₹10'
def MELA(c, t): mela(c, t); sign_board(c, 1560, 600, BOARD, s=.7)
def MELA_NEW(c, t): mela(c, t); sign_board(c, 1560, 600, 'बच्चों के लिए गुब्बारा ₹5', sub='हर रविवार एक मुफ़्त!', s=.6, col='#9FD88A')
def MELA_PLAIN(c, t): mela(c, t)
def EVE(c, t): mela_eve(c, t); sign_board(c, 1560, 600, BOARD, s=.7)
def HOME(c, t): hut_yard(c, t, hay=True, peg=False)
def NIGHT(c, t): hut_room_night(c, t)
def SKY(c, t): sky_over(c, t, 'fields', scroll=t * 160)
def POND(c, t): talab(c, t)
TX = 1250                                   # tall peepal x; its branch tip is at (TX + 330, G - 790)
TIPX, TIPY = TX + 330, G - 790
def TREE(c, t): village(c, t); tall_peepal(c, TX, G, 1.0)
def TREE_R(c, t): TREE(c, t); razai_stack(c, TIPX, G, 1.0, n=6)

# ---------------------------------------------------------------- cast helpers
SL = .85
def pole_fx(n=14):
    return lambda c, x, y, s, t: balloon_pole(c, x + 152 * s, y, 1.0, t, n)
def lal(x=1150, pole=True, n=14, arms=('down', 'gesture'), **kw):
    return X(LALCHAND, x, G, SL, arms=arms, fx=pole_fx(n) if pole else kw.pop('fx', None), **kw)
def miku(x=760, **kw): return X(MIKU, x, G, .6, **kw)
def guddi(x=620, **kw): return X(GUDDI, x, G, .5, **kw)
def held(col='#E8343A', r=40, face=False, up=130, side=1):
    """a balloon on a string in the actor's right ('gesture') hand"""
    def f(c, x, y, s, t):
        hx_, hy_ = x + side * 152 * s, y - 352 * s
        balloon(c, hx_ + 10 * side, hy_ - up * s / .6, r * s / .6, col, t, face=face, to=(hx_, hy_))
    return f
def two_held(c, x, y, s, t):
    held('#E8343A', 62)(c, x, y, s, t); held('#F2C84A', 30, face=True, up=90, side=-1)(c, x, y, s, t)
def bunch_fx(n=40, r=38, wob=8.0, waist=False):
    def f(c, x, y, s, t):
        hy_ = y - (250 if waist else 482) * s
        balloon_bunch(c, x, hy_, t, n=n, r=r * s / .85, up=(260 if waist else 170) * s / .85, spread=1.1, wob=wob)
    return f
def flying(x, y, s, n=40, **kw):
    """Lalchand hanging from his balloon bunch, legs kicking (x,y = feet)"""
    kw.setdefault('eyes', 'wide'); kw.setdefault('mouth', 'o'); kw.setdefault('brow', 1)
    return X(LALCHAND, x, y, s, arms=('hat', 'hat'), _kick=True, fx=bunch_fx(n, 38, 10), **kw)
KIDS = ((GOLU, .6), (PINKI, .6), (TINKU, .6), (RANI, .6), (MUNNI, .6))
CROWD = ((SARPANCH, 130, .85), (FARMER, 270, .85), (WOMAN, 410, .85))
KX = (760, 880, 1000, 1120)
def crowd(face=.4, mouth='o', eyes='wide', hop=False, kids=True, adults=True):
    out = []
    if adults: out += [X(sp_, x, G, s_, face=face, eyes=eyes, mouth=mouth, hop=hop) for sp_, x, s_ in CROWD]
    if kids: out += [X(sp_, x, G, s_, face=face, eyes=eyes, mouth=mouth, hop=hop) for (sp_, s_), x in zip(KIDS, KX)]
    return out

def big_q(c, t):
    c.drawCircle(960, 560, 260, fp('#FFE08A', 70, blur=40))
    balloon(c, 960, 520 - 30 * abs(math.sin(t * 3)), 190, '#E8343A', t, wob=0)
    c.drawLine(960, 760, 960 - 20 * math.sin(t * 2), 1080, ink(5, '#5A4A3A'))
    dtext(c, '?', 1300, 380 + 10 * math.sin(t * 5), 180, SERIF, '#3A7EC8', 'center', 255, wght=700)

# =================================================================== cold open (a man flying under a hundred balloons)
S(0, SKY, flying(960, 1060, .9, n=46), push=(1.0, 1.08), focus=(960, 500))
S(T('उसके हाथ में सौ रंग') - .2, SKY, flying(960, 1500, 1.2, n=46), push=(1.0, 1.1), focus=(960, 300))
tv = T('नीचे से पूरा गाँव')
S(tv - .2, MELA_PLAIN, *crowd(face=.2), X(LALCHAND, 0, 0, .001),
  after=lambda c, t: flying(lerp(1900, 1300, K(t, tv - .2, 6)), 470, .38, n=30).draw(c, t),
  bubbles=[B('अरे! लालचंद उड़ गया!', 700, 330, T('अरे! लालचंद उड़ गया'), E('लालचंद उड़ गया') + .8, (-.2, 1))])
S(T('और लालचंद ऊपर से') - .2, SKY, flying(960, 1350, 1.4, n=40, mouth=None, talk=[sp('बचाओ! कोई मुझे', 'नीचे उतारो')]), focus=(960, 400),
  bubbles=[B('बचाओ! कोई मुझे नीचे उतारो!', 960, 960, T('बचाओ! कोई मुझे'), E('नीचे उतारो') + .9, (0, -1))])
S(T('पर एक गुब्बारेवाला आसमान') - .2, SKY, after=big_q, push=(1.0, 1.04))
S(T('आज की कहानी है') - .2, MELA, lal(face=-.3, mouth='smirk'), miku(face=.3), guddi(face=.3), push=(1.0, 1.04))

# =================================================================== 1. the Sundarpur fair
S(CH('सुंदरपुर का मेला') + 1.4, MELA, lal(1300, face=-.2), *[X(sp_, x, G, s_, face=.3, mouth='smile', move=(CH('सुंदरपुर का मेला') + 2 + i * .3, CH('सुंदरपुर का मेला') + 5 + i * .3, x - 500, x))
  for i, ((sp_, s_), x) in enumerate(zip(KIDS, (500, 640, 780, 920)))], push=(1.0, 1.06))
S(T('झूले थे, जलेबी थी') - .2, MELA, lal(1300, face=-.2), after=lambda c, t: jalebi_tray(c, 900, 770, 1.2), push=(1.0, 1.35), focus=(500, 520))
S(T('पर बच्चों की सबसे प्यारी') - .2, MELA, lal(1150, face=-.2, mouth='smile'), push=(1.2, 1.5), focus=(1280, 330))
tw = T('मेले के बीच में खड़ा')
S(tw - .2, MELA, lal(1150, face=-.3, mouth='smile', move=(tw, tw + 2.5, 1900, 1150)), push=(1.0, 1.06))
S(T('बड़ी बड़ी मूँछें') - .2, MELA, X(LALCHAND, 900, 1330, 1.6, face=.1, mouth='smirk', arms=('hip', 'gesture'), fx=lambda c, x, y, s, t: balloon_pole(c, x + 152 * s, y, 1.7, t, 14)),
  focus=(900, 540))
S(T('लालचंद आवाज़ लगाता') - .2, MELA, lal(1150, face=-.3, mouth='open', talk=[sp('गुब्बारे ले लो, गुब्बारे')]),
  *[X(sp_, x, G, s_, face=.4, mouth='smile') for (sp_, s_), x in zip(KIDS[:3], (700, 820, 940))],
  bubbles=[B('गुब्बारे ले लो, गुब्बारे!', 1150, 300, T('गुब्बारे ले लो, गुब्बारे'), E('गुब्बारे ले लो, गुब्बारे') + .8, (0, 1))])
S(T('पर लालचंद का दिल गुब्बारों') - .2, MELA, X(LALCHAND, 760, 1330, 1.6, face=.2, eyes='half', mouth='smirk', brow_tilt=-1, arms=('chin', 'down')), focus=(760, 540),
  after=thought(lambda c, t: coin_pile(c, 1450, 360, 1.3)))
S(T('बोर्ड पर लिखा था') - .2, MELA, lal(1150, face=-.3, mouth='smirk'), push=(1.3, 1.5), focus=(1560, 620))
tg = T('बच्चे पैसे देते')
S(tg - .2, MELA, lal(1150, face=-.4, mouth='smirk', arms=('present', 'gesture')),
  *[X(sp_, x, G, s_, face=.4, eyes='half', mouth='flat', arms=('down', 'gesture'), fx=held(KITE_COLS[i], 16, up=90)) for i, ((sp_, s_), x) in enumerate(zip(KIDS[:3], (640, 780, 920)))],
  push=(1.0, 1.1), focus=(900, 600))
S(T('और बड़े, चमकीले गुब्बारे') - .2, MELA, lal(1150, face=-.4, mouth='open', arms=('present', 'gesture'), talk=[sp('ये तो बड़े लोगों', 'बीस रुपये वाले')]),
  *[X(sp_, x, G, s_, face=.4, eyes='wide', mouth='o') for (sp_, s_), x in zip(KIDS[:3], (640, 780, 920))],
  bubbles=[B('ये तो बीस रुपये वाले!', 1150, 300, T('ये तो बड़े लोगों'), E('बीस रुपये वाले') + .9)])
S(T('एक बच्ची ने कहा') - .2, MELA, X(PINKI, 900, 1250, 1.25, face=.3, eyes='half', mouth='flat', brow_tilt=1, arms=('down', 'gesture'),
  talk=[sp('काका, मेरा गुब्बारा', 'बहुत छोटा है')], fx=held('#E05A8E', 18, up=110)), focus=(900, 600),
  bubbles=[B('मेरा गुब्बारा तो बहुत छोटा है.', 960, 150, T('काका, मेरा गुब्बारा'), E('बहुत छोटा है') + .6)])
S(T('लालचंद हँसा') - .2, MELA, X(LALCHAND, 1100, 1330, 1.6, face=-.1, eyes='closed', mouth='open', arms=('hip', 'gesture'), talk=[sp('छोटे पैसे, छोटा', 'चलो, अगला')],
  fx=lambda c, x, y, s, t: balloon_pole(c, x + 152 * s, y, 1.7, t, 14)), focus=(1100, 540),
  bubbles=[B('छोटे पैसे, छोटा गुब्बारा!', 760, 150, T('छोटे पैसे, छोटा'), E('छोटा गुब्बारा') + .4), B('चलो, अगला!', 760, 150, T('चलो, अगला'), E('चलो, अगला') + .8)])

# =================================================================== 2. Miku's gullak
S(CH('मीकू की गुल्लक') + 1.4, HOME, miku(860, face=.2), guddi(1060, face=-.2), push=(1.0, 1.06))
S(T('मीकू नौ साल का था') - .2, HOME, X(MIKU, 960, 1250, 1.25, face=.1, mouth='smile'), focus=(960, 600))
tgd = T('उसकी एक छोटी बहन')
S(tgd - .2, HOME, miku(860, face=.3), guddi(1060, face=-.3, mouth='smile', move=(tgd, tgd + 2, 1500, 1060)), push=(1.0, 1.1), focus=(960, 650))
S(T('और कल गुड़िया का जन्मदिन') - .2, HOME, miku(860, face=.3), guddi(1060, face=-.3, mouth='smile', sparkle=1),
  after=pop(T('जन्मदिन था') + .1, 'जन्मदिन!', 960, 300, 100, '#E8602A', 1.6), push=(1.0, 1.1), focus=(960, 650))
S(T('गुड़िया ने एक ही चीज़') - .2, HOME, X(GUDDI, 760, 1200, 1.1, face=.2, mouth='open', arms=('chin', 'gesture'), talk=[sp('भैया, मुझे एक', 'गुब्बारा चाहिए')]),
  focus=(760, 600), after=thought(lambda c, t: balloon(c, 1450, 280, 110, '#E8343A', t)),
  bubbles=[B('बड़ा सा लाल गुब्बारा!', 760, 150, T('भैया, मुझे एक'), E('गुब्बारा चाहिए') + .6)])
def gul(c, x, y, s, t): gullak(c, x - 208 * s, y - 338 * s + 60, .9)
S(T('मीकू के पास मिट्टी की') - .2, HOME, X(MIKU, 960, 1250, 1.25, face=.1, mouth='smile', arms=('present', 'down'), carry=gul), focus=(960, 600))
th = T('उसने गुल्लक हिलाई')
def gul_shake(c, x, y, s, t): gullak(c, x - 208 * s + 14 * math.sin(t * 30), y - 338 * s + 60, .9)
S(th - .2, HOME, X(MIKU, 960, 1250, 1.25, face=.1, eyes='closed', mouth='open', arms=('present', 'down'), carry=gul_shake), focus=(960, 600),
  after=pop(T('छन छन छन') + .1, 'छन छन छन!', 1350, 300, 90, '#E8602A', 1.4))
tb = T('फिर उसे तोड़ा')
def broken(c, t):
    if t > tb + .4: gullak(c, 960, 1000, 1.6, broken=True)
    else: gullak(c, 960, 1000, 1.6)
    if t > T('अंदर निकले पूरे'): coin_pile(c, 960, 1010, 1.1, n=10)
S(tb - .2, HOME, miku(700, face=.4, eyes='wide', mouth='o'), guddi(1250, face=-.4, eyes='wide', mouth='o'),
  after=many(broken, flash(tb + .4, .4), pop(T('पूरे दस रुपये') + .1, '₹10', 960, 640, 130, '#F2C84A', 1.6)), push=(1.0, 1.1), focus=(960, 800))
S(T('मीकू खुश हो गया') - .2, HOME, miku(860, face=.3, eyes='closed', mouth='open', arms=('hat', 'present'), hop=True, talk=[sp('गुड़िया, चलो, तुम्हारा', 'लेने चलते हैं')]),
  guddi(1060, face=-.3, eyes='closed', mouth='open', hop=True),
  bubbles=[B('चलो, गुब्बारा लेने!', 860, 300, T('गुड़िया, चलो, तुम्हारा'), E('लेने चलते हैं') + .6)])
tr = T('दोनों भाई बहन भागते')
S(tr - .2, MELA, lal(1300, face=-.3, mouth='smirk'), miku(800, face=.5, mouth='open', move=(tr, tr + 2.4, -100, 800)),
  guddi(660, face=.5, mouth='open', move=(tr, tr + 2.4, -240, 660)))
S(T('काका, एक बड़ा लाल गुब्बारा') - .2, MELA, lal(1300, face=-.3, mouth='smirk'), miku(940, face=.5, mouth='open', arms=('down', 'present'),
  talk=[sp('काका, एक बड़ा लाल गुब्बारा', 'दीजिए')]), guddi(780, face=.5, mouth='smile'),
  bubbles=[B('काका, बड़ा लाल गुब्बारा दीजिए.', 900, 300, T('काका, एक बड़ा लाल गुब्बारा'), E('गुब्बारा दीजिए') + .6)])
S(T('लालचंद ने सिक्के गिने') - .2, MELA, X(LALCHAND, 1100, 1330, 1.6, face=-.1, eyes='half', mouth='flat', brow=1, brow_tilt=-1, arms=('present', 'gesture'),
  talk=[sp('बस दस रुपये', 'बीस का है')], fx=lambda c, x, y, s, t: (balloon_pole(c, x + 152 * s, y, 1.7, t, 14), coin_pile(c, x - 208 * s, y - 338 * s + 30, .6, n=5))),
  focus=(1100, 540),
  bubbles=[B('बस दस रुपये?', 700, 150, T('बस दस रुपये'), E('बस दस रुपये') + .3), B('बड़ा गुब्बारा बीस का है!', 700, 150, T('बड़ा गुब्बारा बीस'), E('बीस का है') + .8)])
S(T('मीकू ने धीरे से कहा') - .2, MELA, X(MIKU, 900, 1250, 1.25, face=.3, eyes='half', mouth='flat', brow_tilt=1, arms=('hold', 'hold'),
  talk=[sp('काका, कल मेरी बहन', 'बस इतने ही हैं')]), focus=(900, 600),
  bubbles=[B('कल मेरी बहन का जन्मदिन है.', 960, 150, T('काका, कल मेरी बहन'), E('बहन का जन्मदिन है') + .3),
           B('मेरे पास बस इतने ही हैं.', 960, 150, T('मेरे पास बस इतने'), E('बस इतने ही हैं') + .8)])
tgv = T('लालचंद ने मुँह बनाया')
S(tgv - .2, MELA, lal(1300, face=-.4, mouth='flat', brow_tilt=-1, arms=('present', 'gesture'),
  carry=lambda c, x, y, s, t: balloon(c, x - 208 * s, y - 338 * s - 70, 22, '#9A5AC8', t, to=(x - 208 * s, y - 338 * s)) if t < tgv + 2.4 else None),
  miku(940, face=.5, eyes='half', mouth='flat'), guddi(780, face=.5, mouth='o', arms=('down', 'gesture'),
  fx=lambda c, x, y, s, t: held('#9A5AC8', 22, up=120)(c, x, y, s, t) if t >= tgv + 2.4 else None), push=(1.0, 1.1), focus=(1000, 650))
tf = T('कि फुस्स')
def deflate(c, x, y, s, t):
    k = K(t, tf, .6); hx_, hy_ = x + 152 * s, y - 352 * s
    if k < 1: balloon(c, hx_ + 10 + 30 * k * math.sin(t * 40), hy_ - 120 * (1 - .6 * k), 40 * (1 - .8 * k) + 4, '#9A5AC8', t, to=(hx_, hy_))
    else: poly(c, [(hx_ - 6, hy_), (hx_ + 14, hy_ + 30), (hx_ + 24, hy_ + 10)], '#9A5AC8', 3)
S(T('गुड़िया ने गुब्बारा पकड़ा ही') - .2, MELA, X(GUDDI, 900, 1200, 1.1, face=.2, mouth='smile', arms=('down', 'gesture'), fx=deflate),
  focus=(900, 600), after=pop(tf + .1, 'फुस्स!', 1350, 300, 120, '#9A5AC8', 1.4))
S(T('गुड़िया की आँखों में आँसू') - .2, MELA,
  X(GUDDI, 900, 1200, 1.1, face=.1, eyes='half', mouth='flat', brow_tilt=1, arms=('down', 'hold'), cry=T('गुड़िया की आँखों में आँसू') + .3), focus=(900, 600))
S(T('मीकू बोला, काका, ये तो') - .2, MELA, lal(1300, face=-.4, mouth='flat', brow_tilt=-1), miku(940, face=.5, mouth='open', brow_tilt=1, arms=('down', 'present'),
  talk=[sp('काका, ये तो फट गया')]), guddi(780, face=.5, eyes='half', mouth='flat', cry=0),
  bubbles=[B('ये तो फट गया!', 940, 300, T('काका, ये तो फट गया'), E('काका, ये तो फट गया') + .6)])
S(T('लालचंद बोला, बिका हुआ') - .2, MELA, X(LALCHAND, 1100, 1330, 1.6, face=-.2, eyes='half', mouth='open', brow=1, brow_tilt=-1, arms=('gesture', 'gesture'),
  talk=[sp('बिका हुआ माल', 'जाओ जाओ')], fx=lambda c, x, y, s, t: balloon_pole(c, x + 152 * s, y, 1.7, t, 14)), focus=(1100, 540),
  bubbles=[B('बिका माल वापस नहीं होता!', 700, 150, T('बिका हुआ माल'), E('वापस नहीं होता') + .3), B('जाओ जाओ!', 700, 150, T('जाओ जाओ'), E('जाओ जाओ') + .8)])
def blow(t0, r0=8, r1=46):
    def f(c, x, y, s, t):
        k = K(t, t0, 2.4); r = lerp(r0, r1, ease(k)) * (1 + .05 * math.sin(t * 9))
        hy_ = y - 419 * s; balloon(c, x - 105 * s - r * .9, hy_ + 10 * s, r * s / .6, '#9A5AC8', t, wob=0, face=t > T('मीकू ने कोयले से') + 1.0)
    return f
S(T('मीकू ने बहन के आँसू') - .2, MELA_PLAIN, miku(860, face=-.3, mouth='smile', arms=('present', 'down')), guddi(700, face=.3, eyes='half', mouth='flat', cry=0),
  push=(1.0, 1.15), focus=(780, 700))
S(T('उसने छेद वाला हिस्सा') - .2, MELA_PLAIN, X(MIKU, 960, 1250, 1.25, face=-.2, eyes='half', mouth='flat', arms=('hold', 'chin'),
  carry=lambda c, x, y, s, t: balloon(c, x - 30 * s, y - 230 * s, 14, '#9A5AC8', t, wob=0)), focus=(960, 600))
S(T('फू, फू, फू') - .2, MELA_PLAIN, X(MIKU, 1060, 1250, 1.25, face=-.4, eyes='closed', mouth='o', arms=('chin', 'down'), fx=blow(T('फू, फू, फू'))), focus=(960, 600),
  after=many(*[pop(T('फू, फू, फू') + .5 * i, 'फू!', 600 + 120 * i, 250 - 30 * i, 80, '#3A7EC8', .8) for i in range(3)]))
S(T('मीकू ने कोयले से') - .2, MELA_PLAIN, X(MIKU, 1060, 1250, 1.25, face=-.4, mouth='smile', arms=('chin', 'present'), fx=blow(-100)), focus=(960, 600),
  after=sparkles(760, 560, 120))
S(T('देखो गुड़िया, ये है') - .2, MELA_PLAIN, miku(860, face=-.3, mouth='open', arms=('down', 'gesture'), fx=held('#9A5AC8', 34, face=True, up=110),
  talk=[sp('देखो गुड़िया', 'मुस्कुराता गुब्बारा')]), guddi(700, face=.3, eyes='closed', mouth='open', hop=True),
  bubbles=[B('ये है मुस्कुराता गुब्बारा!', 800, 330, T('देखो गुड़िया'), E('मुस्कुराता गुब्बारा') + .6)], push=(1.0, 1.12), focus=(780, 650))

# =================================================================== 3. the balloon of greed
tc = CH('लालच का गुब्बारा') + 1.4
S(tc, EVE, lal(1300, face=-.4, mouth='smile'), X(CHAMAN, 700, G, .85, face=.4, mouth='smile', move=(tc + .5, tc + 3, -200, 700)))
S(T('उन्होंने कहा, कल शहर') - .2, EVE, lal(1300, face=-.4, eyes='wide', mouth='o'), X(CHAMAN, 800, G, .85, face=.4, mouth='smile', arms=('down', 'gesture'),
  talk=[sp('कल शहर में', 'पचास रुपये दूँगा')]),
  bubbles=[B('सौ गुब्बारे चाहिए!', 800, 300, T('मुझे सौ गुब्बारे'), E('मुझे सौ गुब्बारे चाहिए') + .3),
           B('एक के पचास रुपये!', 800, 300, T('एक गुब्बारे के पचास'), E('पचास रुपये दूँगा') + .8)])
S(T('लालचंद की आँखें चमक') - .2, EVE, X(LALCHAND, 960, 1330, 1.6, face=0, eyes='wide', mouth='o', brow=1, sparkle=1, arms=('chin', 'chin')), focus=(960, 540))
S(T('सौ गुब्बारे, पचास रुपये के एक') - .2, EVE, X(LALCHAND, 700, 1330, 1.6, face=.3, mouth='smirk', brow_tilt=-1, arms=('chin', 'hip'), sparkle=1,
  talk=[sp('सौ गुब्बारे, पचास रुपये के एक', 'पाँच हज़ार रुपये')]), focus=(700, 540),
  after=thought(lambda c, t: (coin_pile(c, 1450, 380, 1.3), dtext(c, '₹5000', 1450, 250, 80, SERIF, '#7A1E12', 'center', 255, wght=700))),
  bubbles=[B('पाँच हज़ार रुपये!', 700, 150, T('पाँच हज़ार रुपये'), E('पाँच हज़ार रुपये') + .9)])
tn = T('रात भर लालचंद ने')
def night_bunch(c, t):
    n = min(30, 4 + int(max(0, t - tn) * 3)); balloon_bunch(c, 1450, 1000, t, n=n, r=44, up=260, spread=1.2, seed=8)
S(tn - .2, NIGHT, X(LALCHAND, 760, G, SL, face=.2, eyes='closed', mouth='o', arms=('chin', 'down'), fx=blow(tn, 10, 70)), before=night_bunch, push=(1.0, 1.06))
S(T('बड़े, और बड़े') - .2, NIGHT, X(LALCHAND, 760, G, SL, face=.2, eyes='closed', mouth='o', arms=('chin', 'down'), fx=blow(T('बड़े, और बड़े'), 30, 95)),
  before=lambda c, t: balloon_bunch(c, 1450, 1000, t, n=34, r=48, up=260, spread=1.2, seed=8), push=(1.1, 1.3), focus=(700, 500))
S(T('सुबह तक उसके पास') - .2, MELA, X(LALCHAND, 1150, G, SL, face=-.2, mouth='smirk', arms=('hat', 'hat'), fx=bunch_fx(46)), push=(1.0, 1.05), focus=(1100, 500))
tk = T('मेले में बच्चे आए')
S(tk - .2, MELA, X(LALCHAND, 1250, G, SL, face=-.3, mouth='smirk', arms=('hat', 'hat'), fx=bunch_fx(46)),
  *[X(sp_, x, G, s_, face=.4, mouth='open', arms=('down', 'present'), move=(tk + i * .2, tk + 2 + i * .2, x - 600, x), talk=[sp('काका, एक गुब्बारा दे दो', 'हम पैसे देंगे')])
    for i, ((sp_, s_), x) in enumerate(zip(KIDS[:4], (560, 680, 800, 920)))],
  bubbles=[B('एक गुब्बारा दे दो!', 700, 330, T('काका, एक गुब्बारा दे दो'), E('हम पैसे देंगे') + .5)])
S(T('लालचंद ने सारे गुब्बारों की डोर') - .2, MELA, X(LALCHAND, 1250, G, SL, face=-.3, mouth='flat', brow_tilt=-1, arms=('hold', 'hold'), _back=bunch_fx(46, waist=True)),
  *[X(sp_, x, G, s_, face=.4, eyes='wide', mouth='o') for (sp_, s_), x in zip(KIDS[:4], (560, 680, 800, 920))], push=(1.0, 1.1), focus=(1100, 600))
S(T('नहीं! एक भी गुब्बारा') - .2, MELA, X(LALCHAND, 1100, 1330, 1.6, face=-.1, eyes='half', mouth='open', brow=1, brow_tilt=-1, arms=('gesture', 'hold'),
  talk=[sp('नहीं! एक भी गुब्बारा', 'सब के सब')]), focus=(1100, 540),
  bubbles=[B('एक भी नहीं मिलेगा!', 700, 150, T('नहीं! एक भी गुब्बारा'), E('किसी को नहीं मिलेगा') + .3), B('सब मेरे हैं!', 700, 150, T('ये सब मेरे हैं'), E('सब के सब') + .8)])
twd = T('तभी पहाड़ों की तरफ़')
S(twd - .2, MELA, X(LALCHAND, 1250, G, SL, face=-.3, eyes='wide', mouth='o', arms=('hold', 'hold'), _back=bunch_fx(46, waist=True, wob=26)),
  after=many(lambda c, t: wind(c, t, min(1, max(0, t - twd))), pop(T('सूँ सूँ सूँ') + .1, 'सूँ... सूँ...', 500, 300, 100, '#3A7EC8', 1.6)))
tu = T('गुब्बारे ऊपर खिंचे')
def rise(t0, h=60, d=3.0):
    return lambda t: G - h * ease(K(t, t0, d))
S(tu - .2, MELA, X(LALCHAND, 1250, G, SL, face=-.3, eyes='wide', mouth='o', brow=1, arms=('hold', 'hold'), _back=bunch_fx(46, waist=True, wob=26), lift=rise(T('लालचंद के पैर ज़मीन'), 40, 2.0)),
  after=many(lambda c, t: wind(c, t), pop(T('एक इंच') + .1, 'एक इंच!', 600, 300, 90, '#D94F4A', 1.0), pop(T('फिर एक फ़ुट') + .1, 'एक फ़ुट!', 600, 300, 90, '#D94F4A', 1.2)),
  push=(1.0, 1.1), focus=(1250, 800))
S(T('अरे! अरे! ये क्या') - .2, MELA, X(LALCHAND, 960, 1180, 1.6, face=0, eyes='wide', mouth='open', brow=1, arms=('hat', 'hat'), _kick=True,
  talk=[sp('अरे! अरे! ये क्या', 'हो रहा है')]), focus=(960, 400), after=lambda c, t: wind(c, t),
  bubbles=[B('अरे! अरे! ये क्या हो रहा है?', 960, 1000, T('अरे! अरे! ये क्या'), E('हो रहा है') + .6, (0, -1))])
tup = T('और देखते ही देखते')
S(tup - .2, MELA, flying(1250, G, SL, n=46, lift=lambda t: G - 1400 * ease(K(t, tup + .4, 2.6))), *crowd(face=.3, kids=True, adults=False),
  after=lambda c, t: wind(c, t), push=(1.0, 1.06))

# =================================================================== 4. Lalchand in the sky
tfl = CH('आसमान में लालचंद') + 1.4
S(tfl, MELA_PLAIN, *crowd(face=-.3), after=lambda c, t: flying(lerp(-100, 900, K(t, tfl, 7)), 520, .38, n=30).draw(c, t))
S(T('नीचे खड़े बच्चे हैरान') - .2, MELA_PLAIN, *crowd(face=-.3, eyes='wide', mouth='open', hop=True, adults=False),
  after=lambda c, t: flying(lerp(600, 1300, K(t, T('नीचे खड़े बच्चे हैरान'), 6)), 440, .38, n=30).draw(c, t),
  bubbles=[B('देखो, उड़ने वाले काका!', 940, 330, T('देखो, उड़ने वाले काका'), E('उड़ने वाले काका') + .9)])
S(T('फिर वो जलेबी की दुकान') - .2, MELA_PLAIN, after=many(lambda c, t: jalebi_tray(c, 1300, 760, 1.4),
  lambda c, t: flying(lerp(900, 2100, K(t, T('फिर वो जलेबी की दुकान'), 4)), 460, .4, n=30).draw(c, t)))
tpd = T('फिर गाँव के तालाब')
S(tpd - .2, POND, after=lambda c, t: flying(lerp(-100, 1200, K(t, tpd, 5)), 520, .42, n=30).draw(c, t))
def fishes(c, t):
    for i, x in enumerate((520, 760, 1000)):
        k = abs(math.sin(t * 2 + i)); c.save(); c.translate(x, 790 - 30 * k); c.rotate(-60); fish(c, 0, 0, 2.2, t); c.restore()
S(T('तालाब की मछलियाँ') - .2, POND, after=many(fishes, lambda c, t: flying(lerp(900, 1500, K(t, T('तालाब की मछलियाँ'), 5)), 480, .42, n=30).draw(c, t)))
S(T('लालचंद चिल्लाया') - .2, SKY, flying(960, 1350, 1.4, n=40, mouth=None, talk=[sp('मुझे नीचे उतारो! मैं', 'दे दूँगा')]), focus=(960, 400),
  bubbles=[B('मुझे नीचे उतारो!', 960, 960, T('मुझे नीचे उतारो! मैं'), E('मुझे नीचे उतारो! मैं') + .3, (0, -1)),
           B('मैं सारे पैसे दे दूँगा!', 960, 960, T('मैं सारे पैसे'), E('पैसे दे दूँगा') + .7, (0, -1))])
S(T('पर हवा को पैसे') - .2, SKY, flying(960, 1060, .9, n=46), after=lambda c, t: wind(c, t), push=(1.0, 1.06), focus=(960, 500))
tt_ = T('आख़िर में, गाँव के सबसे')
def drift_in(c, t):
    k = ease(K(t, tt_, 4.0)); x = lerp(2200, TIPX, k); yh = lerp(60, TIPY + 20, k)
    flying(x, yh + 482 * .5, .5, n=30).draw(c, t)
    if k >= 1: c.drawLine(TIPX, TIPY - 230, TIPX - 30, TIPY - 160, ink(3, '#5A4A3A'))
S(tt_ - .2, TREE, after=drift_in)
def hanging(yh_fn, n_fn, s=.5, **kw):
    """Lalchand hanging under his balloons, the bunch's strings caught on the branch tip; yh_fn(t) = y of his hands"""
    def f(c, t):
        yh = yh_fn(t); n = n_fn(t)
        c.drawLine(TIPX, TIPY - 10, TIPX + 10, yh - 160 * s / .5, ink(3, '#5A4A3A'))
        X(LALCHAND, TIPX, yh + 482 * s, s, arms=('hat', 'hat'), _kick=True, fx=bunch_fx(n, 38, 8),
          **dict(dict(eyes='wide', mouth='o', brow=1), **kw)).draw(c, t)
    return f
HIGH = TIPY + 20
S(T('लालचंद एक डाल से') - .2, TREE, after=hanging(lambda t: HIGH, lambda t: 30), push=(1.25, 1.7), focus=(TIPX, 330))
S(T('नीचे सारा गाँव जमा') - .2, TREE, *crowd(face=.4), after=hanging(lambda t: HIGH, lambda t: 30))
tl = T('रामू काका ने लंबी सीढ़ी')
S(tl - .2, TREE, *crowd(face=.4, kids=False), X(FARMER, 1450, G, .85, face=.3, mouth='o', arms=('hat', 'hat')),
  after=many(lambda c, t: ladder(c, 1530, G, lerp(0, 430, ease(K(t, tl, 1.5)))), hanging(lambda t: HIGH, lambda t: 30),
             pop(T('पर सीढ़ी छोटी पड़') + .3, 'छोटी पड़ गई!', 1250, 160, 80, '#D94F4A', 1.6)))
trs = T('सरपंच जी ने रस्सी फेंकी')
def rope(c, t):
    k = K(t, trs + .3, 1.2); up = math.sin(math.pi * k)
    p = skia.Path(); p.moveTo(1380, G - 300); p.quadTo(1440, G - 300 - 420 * up, 1480 + 60 * k, G - 300 - 300 * up + 280 * k); c.drawPath(p, ink(6, '#C8A060'))
S(trs - .2, TREE, X(SARPANCH, 1380, G, .85, face=.4, mouth='open', arms=('down', 'hat')), *crowd(face=.4, adults=False),
  after=many(rope, hanging(lambda t: HIGH, lambda t: 30), pop(T('पर रस्सी वहाँ तक') + .3, 'नहीं पहुँची!', 1000, 160, 80, '#D94F4A', 1.6)))
S(T('लालचंद घबराकर बोला') - .2, TREE, after=hanging(lambda t: HIGH, lambda t: 30, mouth=None, talk=[sp('अब मेरा क्या होगा')], eyes='half', brow_tilt=1),
  push=(1.5, 1.7), focus=(TIPX, 330),
  bubbles=[B('अब मेरा क्या होगा?', 1100, 600, T('अब मेरा क्या होगा'), E('अब मेरा क्या होगा') + .9, (.9, -.8))])

# =================================================================== 5. Miku's idea
tm = CH('मीकू की तरकीब') + 1.4
S(tm, TREE, *crowd(face=.4), miku(650, face=.4, mouth='smile'), guddi(540, face=.4), after=hanging(lambda t: HIGH, lambda t: 30))
S(T('काका! मेरी बात सुनिए') - .2, TREE, X(MIKU, 800, 1250, 1.25, face=.4, mouth='open', arms=('down', 'hat'), talk=[sp('काका! मेरी बात सुनिए')]), focus=(800, 600),
  bubbles=[B('काका! मेरी बात सुनिए!', 900, 150, T('काका! मेरी बात सुनिए'), E('काका! मेरी बात सुनिए') + .8)])
S(T('ये मीकू था') - .2, TREE, *crowd(face=-.5, mouth='smile', eyes='dot'), miku(650, face=.4, mouth='smile', sparkle=1), guddi(540, face=.4),
  after=hanging(lambda t: HIGH, lambda t: 30), push=(1.0, 1.12), focus=(700, 700))
S(T('मीकू ने कहा, काका, आप ऊपर') - .2, TREE, miku(900, face=.5, mouth='open', arms=('down', 'hat'), talk=[sp('काका, आप ऊपर', 'नीचे आ जाएँगे')]),
  guddi(760, face=.4), after=hanging(lambda t: HIGH, lambda t: 30, eyes='dot', mouth='o'),
  bubbles=[B('सारे गुब्बारे अपने पास रखे हैं!', 900, 330, T('क्योंकि आपने सारे'), E('अपने पास रखे हैं') + .3),
           B('एक एक गुब्बारा बच्चों को दीजिए!', 900, 330, T('एक एक गुब्बारा नीचे'), E('देते जाइए') + .3),
           B('आप धीरे धीरे नीचे आ जाएँगे!', 900, 330, T('गुब्बारे कम होंगे'), E('नीचे आ जाएँगे') + .7)])
S(T('लालचंद ने सोचा') - .2, TREE, after=hanging(lambda t: HIGH, lambda t: 30, eyes='half', mouth=None, talk=[sp('अपने गुब्बारे? मुफ़्त', 'मुफ़्त में')], brow_tilt=1),
  push=(1.5, 1.7), focus=(TIPX, 330),
  bubbles=[B('अपने गुब्बारे? मुफ़्त में?', 1100, 600, T('अपने गुब्बारे? मुफ़्त'), E('मुफ़्त में') + .9, (.9, -.8))])
# releases: each one a balloon floats down to a child; he sinks a little each time
REL = [(T('उसने पहला गुब्बारा खोला'), '#E8343A', 1), (T('फिर उसने पीला'), '#F2C84A', 2), (T('फिर हरा'), '#4CB050', 3), (T('फिर नीला'), '#3A7EC8', 0)]
LOW = G - 360 - 482 * .5            # hands' y when his feet touch the quilt pile
def yh_of(t):
    n = sum(1 for (q, _, _) in REL if t > q + .3)
    y = HIGH + 30 * n
    th_ = T('हर गुब्बारा किसी बच्चे')
    y += 70 * ease(K(t, th_, 5.0)) + 50 * ease(K(t, T('नीचे बच्चे ताली'), 4.0)) + 40 * ease(K(t, T('अजीब बात ये थी'), 8.0))
    return min(y, HIGH + 300)
def n_of(t):
    n = 30 - 3 * sum(1 for (q, _, _) in REL if t > q + .3) - int(10 * K(t, T('हर गुब्बारा किसी बच्चे'), 6)) - int(5 * K(t, T('नीचे बच्चे ताली'), 6))
    return max(4, n)
KIDX = dict(zip(range(4), KX))
def kid_hand(i): return KX[i] + 152 * .6, G - 352 * .6
def floaters(c, t):
    for (q, col, i) in REL:
        k = K(t, q + .3, 2.6); hx_, hy_ = kid_hand(i)
        if t < q + .3: continue
        x = lerp(TIPX - 40, hx_ + 10, ease(k)) + 40 * math.sin(k * 6) * (1 - k); y = lerp(yh_of(q) - 200, hy_ - 130, ease(k))
        balloon(c, x, y, 40, col, t, to=(x, y + 140) if k < 1 else (hx_, hy_))
def kids_rel(hop_after=None):
    out = []
    for i, ((sp_, s_), x) in enumerate(zip(KIDS[:4], KX)):
        q = next((q for (q, _, j) in REL if j == i), 1e9)
        out.append(X(sp_, x, G, s_, face=.4, eyes='dot', mouth='open', arms=('down', 'gesture'),
                     hop=bool(hop_after)))
    return out
S(REL[0][0] - .2, TREE, *kids_rel(), *crowd(face=.4, kids=False, mouth='smile', eyes='dot'),
  after=many(hanging(yh_of, n_of, mouth='smile', eyes='dot', brow=0), floaters))
S(T('बच्ची खुशी से उछल') - .2, TREE, X(PINKI, 900, 1250, 1.25, face=.3, eyes='closed', mouth='open', arms=('hat', 'gesture'), hop=True, fx=held('#E8343A', 40)),
  focus=(900, 600))
S(T('और लालचंद थोड़ा सा') - .2, TREE, *kids_rel(), after=many(hanging(yh_of, n_of, mouth='smile', eyes='dot', brow=0), floaters), push=(1.0, 1.06))
S(T('हर गुब्बारा किसी बच्चे') - .2, TREE, *kids_rel(), *crowd(face=.4, kids=False, mouth='smile', eyes='dot'),
  after=many(hanging(yh_of, n_of, mouth='smile', eyes='dot', brow=0), floaters,
             lambda c, t: [balloon(c, lerp(TIPX, x, K(t, T('हर गुब्बारा किसी बच्चे') + j * .7, 2.5)), lerp(yh_of(t) - 200, 520, K(t, T('हर गुब्बारा किसी बच्चे') + j * .7, 2.5)),
                           34, BALLOON_COLS[(j + 4) % 8], t, wob=10) for j, x in enumerate((300, 450, 620, 1700, 1820))]))
S(T('नीचे बच्चे ताली') - .2, TREE, *[X(sp_, x, G, s_, face=.4, eyes='closed', mouth='open', arms=('hat', 'gesture'), hop=True) for (sp_, s_), x in zip(KIDS[:4], KX)],
  *crowd(face=.4, kids=False, mouth='open', eyes='closed'), after=many(hanging(yh_of, n_of, mouth='smile', eyes='dot', brow=0), floaters,
  lambda c, t: [balloon(c, x, 470, 34, BALLOON_COLS[(j + 4) % 8], t, wob=10) for j, x in enumerate((300, 450, 620, 1700, 1820))]),
  bubbles=[B('और एक, काका! और एक!', 900, 330, T('और एक, काका'), E('और एक', 2) + .7)])
S(T('अजीब बात ये थी') - .2, TREE, after=hanging(yh_of, n_of, mouth='smile', eyes='dot', brow=0, sparkle=1), push=(1.4, 1.6), focus=(TIPX, 480))
S(T('आख़िर में बस एक गुब्बारा') - .2, TREE, after=hanging(lambda t: HIGH + 300, lambda t: 1, mouth='smile', eyes='dot', brow=0), push=(1.3, 1.45), focus=(TIPX, 560))
tld = T('लालचंद धीरे से नीचे उतरा')
tdp = T('धप्प से बैठ')
def land(c, t):
    k = ease(K(t, tld, tdp - tld)); yh = lerp(HIGH + 300, LOW, k)
    sq = .25 * max(0, 1 - (t - tdp) / .4) if t > tdp else 0
    X(LALCHAND, TIPX, yh + 482 * .5, .5, arms=('hat', 'hat') if t < tdp else ('down', 'gesture'), _kick=t < tdp, squash=sq,
      eyes='wide' if t < tdp else 'closed', mouth='o' if t < tdp else 'open',
      fx=(lambda c_, x, y, s, t_: balloon(c_, x, y - 482 * s - 120, 46, '#E8343A', t_, to=(x, y - 482 * s))) if t < tdp else held('#E8343A', 46, up=200)).draw(c, t)
    soft_landing(c, TIPX, G, 1.0, t, puff=K(t, tdp, .8) if t > tdp else 0)
def land_draw(c, t):
    razai_stack(c, TIPX, G, 1.0, n=6); land(c, t)
S(tld - .2, TREE, *crowd(face=.4, mouth='o', eyes='wide', adults=False), after=many(lambda c, t: None, land_draw, pop(tdp + .1, 'धप्प!', TIPX, 250, 110, '#D94F4A', 1.4)),
  push=(1.0, 1.08), focus=(1300, 700))
S(T('सारा गाँव हँस पड़ा') - .2, TREE_R, *crowd(face=.4, eyes='closed', mouth='open', hop=True), miku(620, face=.4, eyes='closed', mouth='open', hop=True),
  X(LALCHAND, TIPX, LOW + 482 * .5, .5, face=-.3, eyes='closed', mouth='open', arms=('hold', 'gesture'), fx=held('#E8343A', 46, up=200)))

# =================================================================== 6. the biggest red balloon
tbg = CH('सबसे बड़ा लाल गुब्बारा') + 1.4
S(tbg, MELA_PLAIN, miku(760, face=.4, mouth='smile'), guddi(620, face=.4, mouth='smile', arms=('down', 'gesture'), fx=held('#9A5AC8', 28, face=True, up=100)),
  X(LALCHAND, 1000, G, SL, face=-.4, eyes='half', mouth='flat', brow_tilt=1, move=(tbg, tbg + 2.6, 1700, 1000), arms=('down', 'gesture'), fx=held('#E8343A', 50, up=180)))
S(T('मीकू बेटा, मैंने') - .2, MELA_PLAIN, X(LALCHAND, 1100, 1330, 1.6, face=-.2, eyes='half', mouth='flat', brow_tilt=1, arms=('hold', 'gesture'),
  talk=[sp('मीकू बेटा, मैंने', 'मेरी मदद की')], fx=held('#E8343A', 50, up=170)), focus=(1100, 540),
  bubbles=[B('मैंने तुम्हारे साथ बुरा किया.', 700, 150, T('मीकू बेटा, मैंने'), E('बहुत बुरा किया') + .3),
           B('फिर भी तुमने मदद की.', 700, 150, T('तुम्हें फटा गुब्बारा'), E('मेरी मदद की') + .8)])
tkn = T('फिर लालचंद घुटनों के बल')
S(tkn - .2, MELA_PLAIN, miku(700, face=.4, mouth='smile'), guddi(860, face=.4, eyes='wide', mouth='o'),
  X(LALCHAND, 1080, G + 70, SL, face=-.4, mouth='smile', arms=('down', 'present'), talk=[sp('जन्मदिन मुबारक हो', 'गुड़िया रानी')],
    carry=lambda c, x, y, s, t: balloon(c, x - 208 * s, y - 338 * s - 170, 58, '#E8343A', t, to=(x - 208 * s, y - 338 * s))),
  after=lambda c, t: rect(c, 900, G - 6, 1300, 1080, '#D8B47E', 0), push=(1.0, 1.12), focus=(900, 650),
  bubbles=[B('जन्मदिन मुबारक हो, गुड़िया रानी!', 960, 260, T('जन्मदिन मुबारक हो'), E('गुड़िया रानी') + .8)])
tgv2 = T('और वो बड़ा लाल गुब्बारा गुड़िया')
S(tgv2 - .2, MELA_PLAIN, X(GUDDI, 900, 1200, 1.1, face=.2, eyes='closed', mouth='open', arms=('down', 'gesture'), hop=True, fx=held('#E8343A', 64, up=140)),
  focus=(900, 560), after=sparkles(1100, 300, 160))
S(T('फिर उसने मीकू के दस') - .2, MELA_PLAIN, X(MIKU, 900, 1250, 1.25, face=.2, eyes='wide', mouth='o', arms=('present', 'down'),
  carry=lambda c, x, y, s, t: coin_pile(c, x - 208 * s, y - 338 * s + 20, .7, n=5)), focus=(900, 600),
  after=pop(T('लौटा दिए') + .1, '₹10', 600, 250, 110, '#F2C84A', 1.6))
S(T('गुड़िया के एक हाथ में') - .2, MELA_PLAIN, X(GUDDI, 960, 1200, 1.1, face=0, eyes='dot', mouth='smile', arms=('gesture', 'gesture'), sparkle=1, fx=two_held), focus=(960, 560))
S(T('वो बोली, अब मेरे पास') - .2, MELA_PLAIN, X(GUDDI, 960, 1200, 1.1, face=0, mouth='open', arms=('gesture', 'gesture'), fx=two_held,
  talk=[sp('अब मेरे पास दो', 'प्यार वाला')]), focus=(960, 560),
  bubbles=[B('एक बड़ा वाला...', 960, 1000, T('एक बड़ा वाला'), E('एक बड़ा वाला') + .3, (0, -1)),
           B('...और एक भैया के प्यार वाला!', 960, 1000, T('और एक भैया के'), E('प्यार वाला') + .9, (0, -1))])
tnb = T('उस दिन के बाद लालचंद')
S(tnb - .2, MELA_NEW, lal(1150, face=-.3, mouth='smile', arms=('down', 'gesture')),
  *[X(sp_, x, G, s_, face=.4, mouth='open', arms=('down', 'gesture'), fx=held(BALLOON_COLS[i], 40)) for i, ((sp_, s_), x) in enumerate(zip(KIDS[:4], (560, 680, 800, 920)))],
  push=(1.0, 1.05), focus=(1100, 600))
S(T('और हर रविवार') - .2, MELA_NEW, lal(1150, face=-.3, mouth='smile'), push=(1.25, 1.45), focus=(1560, 620))

# =================================================================== 7. lessons
S(CH('कहानी की सीख') + 1.4, MELA_NEW, lal(1150, face=-.3, mouth='smile'), miku(800, face=.3, mouth='smile', arms=('down', 'gesture'), fx=held('#9A5AC8', 30, face=True, up=100)),
  guddi(660, face=.3, mouth='smile', arms=('down', 'gesture'), fx=held('#E8343A', 50, up=150)))
S(T('इस कहानी की पहली सीख') - .2, SKY, flying(960, 1060, .9, n=46), push=(1.0, 1.06), focus=(960, 500))
S(T('दूसरी सीख') - .2, TREE, *[X(sp_, x, G, s_, face=.4, eyes='closed', mouth='open', arms=('down', 'gesture'), fx=held(BALLOON_COLS[i], 40)) for i, ((sp_, s_), x) in enumerate(zip(KIDS[:4], KX))],
  after=hanging(lambda t: HIGH + 200, lambda t: 10, mouth='smile', eyes='dot', brow=0))
S(T('और तीसरी सीख') - .2, MELA_PLAIN, X(GUDDI, 960, 1200, 1.1, face=0, eyes='closed', mouth='smile', arms=('gesture', 'gesture'), fx=two_held), focus=(960, 560))
S(T('और हाँ बच्चो, ये सिर्फ़') - .2, MELA_PLAIN, miku(860, face=-.2, mouth='smile', arms=('down', 'present')), guddi(700, face=.3, mouth='smile'),
  lal(1200, face=-.3, mouth='smile'))
S(T('ये एक नई कहानी है') - .2, MELA_NEW, lal(1150, face=-.3, mouth='smile'), miku(800, face=.3, mouth='smile'), guddi(660, face=.3, mouth='smile'))
S(T('अब तुम बताओ') - .2, MELA_PLAIN, X(MIKU, 960, 1250, 1.25, face=.1, arms=('down', 'gesture'), talk=[sp('अब तुम बताओ', 'ज़रूर बताना')], fx=held('#9A5AC8', 34, face=True, up=110)),
  push=(1.0, 1.05))
S(T('ऐसी ही और कहानियों') - .2, MELA_NEW, lal(1150, face=-.3, mouth='smile'), miku(800, face=.3, mouth='smile', arms=('down', 'gesture'), fx=held('#9A5AC8', 30, face=True, up=100)),
  guddi(660, face=.3, mouth='smile', arms=('down', 'gesture'), fx=held('#E8343A', 50, up=150)), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    note(c, t, .5, T('उसके हाथ में सौ रंग') + 2.5, 'एक नई कहानी')
    title_card(c, t, T('आज की कहानी है') + .6, CH('सुंदरपुर का मेला') - .2, 'आज की कहानी', 'लालची गुब्बारेवाला')
    statement(c, t, T('पर लालचंद का दिल गुब्बारों') + .2, T('वो बहुत लालची था') + 1.2, 'दिल हल्का नहीं था...', y=200, size=86)
    statement(c, t, T('गुड़िया की आँखों में आँसू') + .1, T('मीकू बोला, काका, ये तो') - .3, 'फटा गुब्बारा', y=200, size=96)
    statement(c, t, T('रात भर लालचंद ने') + .2, T('सुबह तक उसके पास') - .3, 'रात भर... फू फू फू!', y=200, size=86)
    statement(c, t, T('पर हवा को पैसे') + .2, T('आख़िर में, गाँव के सबसे') - .3, 'हवा को पैसे नहीं चाहिए!', y=200, size=80)
    statement(c, t, T('हर गुब्बारा किसी बच्चे') + .2, T('नीचे बच्चे ताली') - .3, 'जितना बाँटा, उतना नीचे आया', y=200, size=70)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'लालच हमें अपनों से दूर उड़ा देता है', y=200, size=60)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'जो बाँटता है, वो खुश रहता है', y=200, size=66)
    statement(c, t, T('और तीसरी सीख') + .2, T('और हाँ बच्चो, ये सिर्फ़') - .3, 'प्यार का तोहफ़ा सबसे बड़ा', y=200, size=72)
    statement(c, t, T('और हाँ बच्चो, ये सिर्फ़') + .2, T('ये एक नई कहानी है') - .3, 'ये सिर्फ़ कहानी है', sub='गुब्बारे बाँधकर उड़ना या ऊँचे पेड़ पर चढ़ना नहीं', y=200, size=76)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'पहला गुब्बारा किसे देते?', sub='मम्मी पापा को बताइए', y=200, size=76)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('तभी पहाड़ों की तरफ़'), T('लालचंद एक डाल से'))],
                  hits=[T('कि फुस्स'), T('फिर उसे तोड़ा'), T('और देखते ही देखते'), T('धप्प से बैठ'), T('लालचंद की आँखें चमक')],
                  drops=[(T('पर एक गुब्बारेवाला आसमान') - .2, T('पर एक गुब्बारेवाला आसमान') + 1.5)])
doc.render(6)
film.main()
