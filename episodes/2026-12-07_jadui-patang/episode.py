"""जादुई पतंग और लालची सेठ — original kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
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
    'अख़बार की पतंग': 'सोनपुर गाँव', 'बाबा का सुनहरा धागा': 'पीपल के नीचे', 'पतंग के कमाल': 'चश्मा, बिल्ली, बाल्टी',
    'सेठ का लालच': 'खोया ख़ज़ाना', 'सेठ जी उड़ चले': 'आसमान की सैर', 'सबकी संक्रांति': 'मुफ़्त पतंगें', 'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
G = 1010

# ---------------------------------------------------------------- scene builder (from the 2026-12-06 template)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, carry=None, hop=False, cry=None, lift=None, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.shiver, self.carry, self.hop, self.cry, self.lift, self.kw = \
            spec, x, y, s, talk, move, shiver, carry, hop, cry, lift, kw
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
def go(t0, t1, a, b):
    """value moving from a to b between t0 and t1 (eased); a, b can be tuples"""
    def f(t):
        k = ease(K(t, t0, t1 - t0))
        return tuple(lerp(p, q, k) for p, q in zip(a, b)) if isinstance(a, tuple) else lerp(a, b, k)
    return f
def at(v, t): return v(t) if callable(v) else v

# ---------------------------------------------------------------- sets, props, carries
def yard(c, t): hut_yard(c, t)
def yard_hay(c, t): hut_yard(c, t); haystack(c, 1450, G, 1.4)
def yard_night(c, t): hut_yard(c, t, night=True)
def hill_day(c, t): hill(c, t, night=False)
def pond(c, t): talab(c, t)
def maidan_full(c, t): maidan(c, t); sky_kites(c, t, 16, 60, 420, seed=21, s=.5)
def maidan_empty(c, t): maidan(c, t, kites=False)
def village_kites(c, t): village(c, t); sky_kites(c, t, 10, 70, 330, seed=7, s=.4)
def well_set(c, t): village(c, t); kuan(c, 1150, G, 1.0)
def sky_f(c, t): sky_over(c, t, 'fields', t * 160)
def sky_p(c, t): sky_over(c, t, 'pond', t * 160)

def fly(kx, ky, ks=.7, gold=False, paper=False, col='#D94F4A', glow=False):
    """carry: the actor (right arm 'hat') holds a kite string up to a kite at (kx, ky); kx/ky may be functions of t"""
    def f(c, x, y, s, t):
        X_, Y_ = at(kx, t), at(ky, t); hx_, hy_ = x + 104 * s, y - 482 * s
        kite_string(c, hx_, hy_, X_, Y_ + 110 * ks, gold=gold, sag=50)
        kite(c, X_, Y_, ks, t, col=col, paper=paper, glow=glow)
    return f
def hold_kite(paper=True, glow=False, col='#D94F4A', rot=0):
    return lambda c, x, y, s, t: kite(c, x - 200 * s, y - 470 * s, .55 * s / .6, t, col=col, paper=paper, glow=glow, rot=rot, tail=False)
def hold_paper(c, x, y, s, t): akhbar(c, x - 200 * s, y - 360 * s, .9 * s / .85)
def hold_sticks(c, x, y, s, t):
    for k in (-1, 1): c.drawLine(x + 150 * s, y - 470 * s, x + (190 + 25 * k) * s, y - 220 * s, ink(9 * s, '#C8A060'))
def hold_lota(c, x, y, s, t): lota(c, x - 170 * s, y - 320 * s, s, t)
def hold_topi(c, x, y, s, t): topi(c, x - 210 * s, y - 360 * s, s)
def wear_topi(c, x, y, s, t): topi(c, x, y - 528 * s, s * 1.15)
def hold_charkhi(c, x, y, s, t): charkhi(c, x - 215 * s, y - 330 * s, s * .9, t)
def hold_kites_stack(c, x, y, s, t):
    for k in range(5): kite(c, x - 200 * s + k * 8, y - 470 * s - k * 14, .55 * s, 0, KITE_COLS[k], tail=False)
def hold_laddoo(c, x, y, s, t): laddoo_plate(c, x - 200 * s, y - 330 * s, .8 * s)
def hold_shawl(c, x, y, s, t): razai(c, x - 200 * s, y - 470 * s, 200 * s, 160 * s, '#D94F4A')
def shawl_on(c, x, y, s, t): razai(c, x, y - 330 * s, 250 * s, 210 * s, '#D94F4A')
def hold_balti(c, x, y, s, t): balti(c, x - 200 * s, y - 220 * s, .8 * s)
def treasure_dream(c, t):
    circ(c, 1450, 300, 190, '#FFFDF6', 5); circ(c, 1230, 470, 26, '#FFFDF6', 3); circ(c, 1180, 540, 16, '#FFFDF6', 3)
    treasure_box(c, 1450, 390, .9); coin_pile(c, 1450, 420, .6)
def board_rate(c, t): sign_board(c, 1360, 170, 'एक पतंग ₹20', s=.9)
def board_free(c, t): sign_board(c, 1360, 170, 'आज हर बच्चे के लिए', sub='पतंग मुफ़्त!', s=.85, col='#9FD88A')

def falling_topi(t0, t1, x0=470, y0=440, x1=640, y1=G - 20):
    def f(c, t):
        k = K(t, t0, t1 - t0); x = lerp(x0, x1, k); y = lerp(y0, y1, k * k) + 20 * math.sin(k * 9)
        if t < t1 + 0.5: topi(c, x, y, 1.0)
    return f
def kite_path(t0, t1, a, b, ks=.6, glow=True, paper=True, item=None, string_from=None):
    """a magic kite flying from a to b; item = fn(c, x, y) drawn hanging under it; string_from=(x,y) draws its golden string"""
    def f(c, t):
        x, y = go(t0, t1, a, b)(t)
        if string_from: kite_string(c, string_from[0], string_from[1], x, y + 100 * ks, gold=True, sag=40)
        kite(c, x, y, ks, t, paper=paper, glow=glow)
        if item: c.drawLine(x, y + 60 * ks, x, y + 150, ink(4, '#E8B020')); item(c, x, y + 170)
    return f

# =================================================================== cold open
def open_fly(bg):
    def f(c, t):
        kx, ky = 1250 + 60 * math.sin(t * .9), 230 + 30 * math.sin(t * 1.3)
        flyer(c, 760 + 40 * math.sin(t * .7), 820, .75, DHANIRAM, t, kx, ky + 100)
        kite(c, kx, ky, 1.0, t, paper=True, glow=True)
    return f
S(0, sky_f, after=open_fly(None), push=(1.0, 1.04))
S(T('तालाब के ऊपर') - .2, sky_p, after=open_fly(None), push=(1.0, 1.06))
S(T('सेठ जी चिल्लाए, बचाओ') - .2, sky_f, push=(1.0, 1.05), focus=(960, 700),
  after=lambda c, t: (flyer(c, 900, 1250, 1.35, DHANIRAM, t, 1450, 120, brow=1), kite(c, 1450, 20, 1.0, t, paper=True, glow=True)),
  bubbles=[B('बचाओ! नीचे उतारो!', 1350, 330, T('बचाओ, बचाओ'), E('मुझे नीचे उतारो') + .8, tail=(-.6, 1))])
S(T('नीचे खड़े बच्चे हैरान') - .2, maidan_empty, X(BHOLU, 620, G, .6, face=.3, eyes='wide', mouth='o', arms=('chin', 'down')),
  X(GUDIYA, 800, G, .6, face=.3, eyes='wide', mouth='o', arms=('hat', 'down')), X(GOLU, 1080, G, .6, face=-.2, eyes='wide', mouth='o'),
  X(PINKI, 1250, G, .6, face=-.3, eyes='wide', mouth='o', arms=('down', 'hat')),
  after=lambda c, t: (flyer(c, 1100 + 120 * math.sin(t * .5), 330, .22, DHANIRAM, t, 1300 + 120 * math.sin(t * .5), 140, gold=True),
                      kite(c, 1300 + 120 * math.sin(t * .5), 110, .35, t, paper=True, glow=True)))
S(T('पर ये पतंग कोई मामूली') - .2, maidan_empty, push=(1.0, 1.1), focus=(960, 520), after=lambda c, t: kite(c, 960, 480, 2.4, t, paper=True, glow=True))
S(T('आज की कहानी है') - .2, maidan, X(BHOLU, 760, G, .6, face=.3, mouth='smile', arms=('down', 'hat'), carry=fly(1150, 360, .8, gold=True, paper=True, glow=True)),
  X(GUDIYA, 560, G, .6, face=.3, mouth='open', hop=True), push=(1.0, 1.04))

# =================================================================== 1. newspaper kite
S(CH('अख़बार की पतंग') + 1.4, village_kites, push=(1.0, 1.08))
S(T('जल्दी ही आसमान रंग बिरंगी') - .2, maidan_full, X(GOLU, 820, G, .6, face=.3, mouth='open', arms=('down', 'hat'), carry=fly(1150, 420, .7, col='#3A7EC8')),
  X(PINKI, 1250, G, .6, face=-.3, mouth='open', arms=('down', 'hat'), carry=fly(1500, 330, .7, col='#E05A8E')), push=(1.0, 1.06))
S(T('गाँव में पतंगों की एक ही') - .2, kite_shop, X(DHANIRAM, 1350, G, .9, face=-.3, mouth='smirk', arms=('hip', 'hip')), push=(1.0, 1.05), focus=(1300, 600))
S(T('सेठ जी हर साल पतंगें') - .2, kite_shop, X(DHANIRAM, 1300, 1300, 1.55, face=-.1, eyes='half', mouth='smirk', arms=('chin', 'down')), focus=(1300, 540))
S(T('इस बार बोर्ड पर लिखा') - .2, kite_shop, X(DHANIRAM, 1500, G, .9, face=-.3, mouth='smirk', arms=('gesture', 'hip')), after=appear(T('इस बार बोर्ड पर लिखा') + .8, board_rate))
S(T('गाँव के छोर पर एक छोटी') - .2, yard,
  X(BHOLU, 640, G, .6, face=.4, move=(T('गाँव के छोर पर एक छोटी'), T('गाँव के छोर पर एक छोटी') + 4, -150, 640)),
  X(GUDIYA, 820, G, .6, face=.4, move=(T('गाँव के छोर पर एक छोटी') + .3, T('गाँव के छोर पर एक छोटी') + 4.3, -50, 820)),
  X(DADI_NOSPECS, 1250, G, .85, face=-.4, mouth='smile'))
S(T('भोलू ने अपनी गुल्लक') - .2, yard, X(BHOLU, 760, 1250, 1.2, face=.3, eyes='wide', mouth='o', arms=('present', 'down')), focus=(960, 650),
  after=many(until(T('भोलू ने अपनी गुल्लक तोड़ी') + 1.2, lambda c, t: gullak(c, 1150, 1000, 1.6)),
             appear(T('भोलू ने अपनी गुल्लक तोड़ी') + 1.2, lambda c, t: gullak(c, 1150, 1000, 1.6, broken=True)), flash(T('भोलू ने अपनी गुल्लक तोड़ी') + 1.2, .3)))
S(T('भोलू दुकान पर गया') - .2, kite_shop, X(BHOLU, 760, G, .6, face=.4, arms=('present', 'down'), move=(T('भोलू दुकान पर गया'), T('भोलू दुकान पर गया') + 2.5, 200, 760),
  talk=[sp('सेठ जी, पाँच रुपये में', 'दे दो ना')]), X(DHANIRAM, 1350, G, .9, face=-.3, eyes='half', mouth='smirk', arms=('hip', 'hip')), after=board_rate,
  bubbles=[B('पाँच रुपये में एक पतंग?', 760, 380, T('सेठ जी, पाँच रुपये में'), E('दे दो ना') + .6)])
S(T('सेठ जी हँसे और बोले') - .2, kite_shop, X(DHANIRAM, 1200, 1300, 1.5, face=-.2, eyes='closed', mouth='open', arms=('hip', 'hip'),
  talk=[sp('पाँच रुपये में तो पतंग', 'भागो यहाँ से')]), after=board_rate, focus=(1200, 540),
  bubbles=[B('पूँछ भी नहीं मिलेगी!', 1150, 330, T('पाँच रुपये में तो पतंग'), E('भी नहीं मिलेगी') + .4)])
S(T('भोलू उदास होकर घर') - .2, yard, X(BHOLU, 900, G, .6, face=.2, eyes='half', mouth='flat', brow_tilt=1, cry=T('भोलू उदास होकर घर') + .5,
  move=(T('भोलू उदास होकर घर'), T('भोलू उदास होकर घर') + 2.5, 200, 900)), X(DADI_NOSPECS, 1250, G, .85, face=-.4, mouth='flat'))
S(T('तब गुड़िया बोली, भैया') - .2, yard, X(GUDIYA, 960, 1250, 1.25, face=.1, eyes='wide', mouth='open', arms=('gesture', 'down'), sparkle=1,
  talk=[sp('भैया, हम अपनी पतंग', 'ख़ुद बनाएँगे')]), focus=(960, 600),
  bubbles=[B('हम ख़ुद बनाएँगे!', 960, 170, T('भैया, हम अपनी पतंग'), E('ख़ुद बनाएँगे') + .8)])
S(T('दादी ने पुराना अख़बार') - .2, yard, X(DADI_NOSPECS, 1250, G, .85, face=-.4, mouth='smile', arms=('present', 'down'), carry=hold_paper),
  X(BHOLU, 640, G, .6, face=.4, mouth='open', arms=('down', 'hat'), carry=lambda c, x, y, s, t: hold_sticks(c, x, y, s, t) if t > T('दो पतली बाँस') else None),
  X(GUDIYA, 840, G, .6, face=.4, mouth='smile'), after=appear(T('और आटे की लेई'), lambda c, t: (oval(c, 980, 960, 1100, 1000, '#D8D8DE', 4), oval(c, 995, 948, 1085, 975, '#F7F2E6', 3))))
S(T('दोनों ने मिलकर एक पतंग') - .2, yard, X(BHOLU, 700, G, .6, face=.4, mouth='open', arms=('present', 'down')), X(GUDIYA, 1220, G, .6, face=-.4, mouth='open', arms=('present', 'down')),
  after=lambda c, t: kite(c, 960, 700, 1.3, t, paper=True, rot=14 if t > T('थोड़ी टेढ़ी थी') else 0), push=(1.0, 1.1), focus=(960, 700))

# =================================================================== 2. baba's golden thread
S(CH('बाबा का सुनहरा धागा') + 1.4, maidan, X(BHOLU, 900, G, .6, face=.4, carry=hold_kite(), move=(CH('बाबा का सुनहरा धागा') + 1.4, CH('बाबा का सुनहरा धागा') + 4.4, 1700, 900)),
  X(GUDIYA, 1100, G, .6, face=.4, move=(CH('बाबा का सुनहरा धागा') + 1.6, CH('बाबा का सुनहरा धागा') + 4.6, 1900, 1100)))
S(T('वहाँ पीपल के पेड़ के नीचे') - .2, maidan, X(KITE_BABA, 560, G, .85, face=.3, eyes='half', mouth='smile'), push=(1.0, 1.12), focus=(500, 600))
S(T('बाबा की टोपी हवा में') - .2, maidan, X(KITE_BABA, 560, G, .85, face=.2, eyes='wide', mouth='o', arms=('hat', 'down'), talk=[sp('अरे, मेरी टोपी')]),
  after=lambda c, t: topi(c, lerp(700, 470, ease(K(t, T('बाबा की टोपी हवा में'), 2))), lerp(700, 440, ease(K(t, T('बाबा की टोपी हवा में'), 2))), 1.0),
  bubbles=[B('अरे, मेरी टोपी!', 900, 330, T('अरे, मेरी टोपी'), E('अरे, मेरी टोपी') + 1.0, tail=(-.6, 1))], push=(1.0, 1.05), focus=(500, 600))
S(T('भोलू ने तुरंत अपनी पतंग') - .2, maidan, X(KITE_BABA, 560, G, .85, face=.3, eyes='wide', mouth='o', arms=('hat', 'down')),
  X(BHOLU, 1000, G, .6, face=-.3, mouth='open', arms=('down', 'hat'), carry=fly(go(T('भोलू ने तुरंत अपनी पतंग'), T('पतंग धीरे से डाल तक') + 2, 1250, 560),
                                                                            go(T('भोलू ने तुरंत अपनी पतंग'), T('पतंग धीरे से डाल तक') + 2, 500, 330), .6, paper=True)),
  X(GUDIYA, 1250, G, .6, face=-.3, eyes='wide', mouth='o'),
  after=many(until(T('और टोपी को छूकर'), lambda c, t: topi(c, 470, 440, 1.0)), appear(T('और टोपी को छूकर'), falling_topi(T('और टोपी को छूकर'), T('और टोपी को छूकर') + 1.6))))
S(T('गुड़िया ने टोपी उठाकर') - .2, maidan, X(KITE_BABA, 560, G, .85, face=.3, mouth='smile', carry=lambda c, x, y, s, t: wear_topi(c, x, y, s, t) if t > T('बाबा मुस्कुराए') - .3 else None),
  X(GUDIYA, 860, G, .6, face=-.4, mouth='smile', arms=('present', 'down'), carry=lambda c, x, y, s, t: (topi(c, x - 200 * s, y - 360 * s, s) if t < T('बाबा मुस्कुराए') - .3 else None)),
  X(BHOLU, 1060, G, .6, face=-.3, mouth='smile', carry=hold_kite()))
S(T('फिर उन्होंने अपनी झोली से') - .2, maidan, X(KITE_BABA, 760, 1300, 1.5, face=.2, mouth='smile', arms=('present', 'down'), carry=wear_topi),
  after=appear(T('एक चमकती हुई चरखी') - .2, lambda c, t: (charkhi(c, 1150, 560, 1.6, t), flash(T('एक चमकती हुई चरखी') - .2, .4)(c, t))), focus=(960, 540))
S(T('बाबा बोले, बच्चों, ये धागा') - .2, maidan, X(KITE_BABA, 560, G, .85, face=.3, arms=('down', 'present'), carry=lambda c, x, y, s, t: (wear_topi(c, x, y, s, t), charkhi(c, x + 230 * s, y - 330 * s, s * .9, t)),
  talk=[sp('बच्चों, ये धागा', 'उसकी मदद करेगी')]), X(BHOLU, 1050, G, .6, face=-.3, eyes='wide', mouth='o', carry=hold_kite()), X(GUDIYA, 1250, G, .6, face=-.3, eyes='wide', mouth='o'),
  bubbles=[B('अब ये पतंग जादुई है!', 700, 330, T('अब ये पतंग जादुई है'), E('उसकी मदद करेगी') + .5, tail=(-.3, 1))])
S(T('पर याद रखना, जो इसे लालच') - .2, maidan, X(KITE_BABA, 760, 1300, 1.5, face=.2, eyes='half', mouth='flat', brow=1, arms=('gesture', 'down'), carry=wear_topi,
  talk=[sp('पर याद रखना, जो इसे', 'उड़ा ले जाएगी')]), focus=(960, 540),
  bubbles=[B('लालच किया, तो उड़ जाओगे!', 1150, 170, T('जो इसे लालच से'), E('उड़ा ले जाएगी') + .7)])
def baba_fade(c, t):
    a = 1 - K(t, T('और इतना कहकर बाबा') + 1.0, 1.6)
    if a > 0:
        c.saveLayerAlpha(None, int(255 * a)); actor(c, 560, G, .85, KITE_BABA, t, face=.3, mouth='smile'); wear_topi(c, 560, G, .85, t); c.restore()
    if 0 < a < 1:
        for k in range(8):
            ang = k * .8 + t * 2; c.drawLine(560 + 140 * math.cos(ang) - 10, 700 + 200 * math.sin(ang), 560 + 140 * math.cos(ang) + 10, 700 + 200 * math.sin(ang), ink(4, '#FFE08A'))
S(T('और इतना कहकर बाबा') - .2, maidan, X(BHOLU, 1000, G, .6, face=-.3, eyes='wide', mouth='o', carry=hold_kite()), X(GUDIYA, 1200, G, .6, face=-.3, eyes='wide', mouth='o'),
  after=lambda c, t: (baba_fade(c, t), charkhi(c, 860, 900, .8, t)))

# =================================================================== 3. the kite's wonders
S(CH('पतंग के कमाल') + 1.4, maidan, X(BHOLU, 760, G, .6, face=.3, eyes='wide', mouth='open', arms=('down', 'hat'),
  carry=fly(1150, go(CH('पतंग के कमाल') + 1.4, T('पतंग अपने आप उड़ने लगी') + 2.5, 760, 330), .8, gold=True, paper=True, glow=True)),
  X(GUDIYA, 560, G, .6, face=.3, eyes='wide', mouth='o', hop=True), push=(1.0, 1.05))
S(T('सबसे पहले पतंग उड़ी') - .2, yard, X(DADI_NOSPECS, 1250, G, .85, face=-.3, eyes='half', mouth='flat', arms=('chin', 'down')),
  X(BHOLU, 450, G, .6, face=.3, arms=('down', 'hat')),
  after=many(until(T('पतंग चश्मा लेकर') + .3, lambda c, t: chashma(c, 1000, 280, 1.0)),
             kite_path(T('सबसे पहले पतंग उड़ी'), T('सबसे पहले पतंग उड़ी') + 3, (500, 300), (1000, 150), .55, string_from=(450 + 62, G - 290)),
             ))
S(T('पतंग चश्मा लेकर नीचे') - .2, yard, X(DADI_NOSPECS, 1250, G, .85, face=-.3, eyes='wide', mouth='o', arms=('present', 'down')), X(BHOLU, 450, G, .6, face=.3, arms=('down', 'hat')),
  after=kite_path(T('पतंग चश्मा लेकर नीचे'), T('पतंग चश्मा लेकर नीचे') + 2.4, (1000, 150), (1100, 380), .55, item=lambda c, x, y: chashma(c, x, y, .9), string_from=(512, G - 290)))
S(T('दादी हँस पड़ीं') - .2, yard, X(DADI, 960, 1300, 1.5, face=0, eyes='closed', mouth='open', arms=('hat', 'down'), talk=[sp('अरे वाह, अब तो', 'साफ़ दिखेगा')]), focus=(960, 560),
  bubbles=[B('अब सब साफ़ दिखेगा!', 960, 160, T('अरे वाह, अब तो'), E('साफ़ दिखेगा') + .8)])
def cat_down(c, t):
    t0 = T('सुनहरी डोर पकड़कर वो'); k = ease(K(t, t0, 3))
    cx_, cy_ = lerp(1690, 1500, k), lerp(430, G, k)
    kite(c, 1600, 180, .55, t, paper=True, glow=True); kite_string(c, 1600, 240, 1690, 430, gold=True, sag=10)
    if t >= t0: kite_string(c, 1690, 430, cx_, cy_ - 100, gold=True, sag=0)
    cat(c, cx_, cy_, 1.0, t, walk=k >= 1)
S(T('फिर पतंग उड़ी नीम के पेड़') - .2, yard, X(BHOLU, 900, G, .6, face=.4, eyes='wide', mouth='o'), X(GUDIYA, 1100, G, .6, face=.4, eyes='wide', mouth='o', arms=('chin', 'down')),
  after=cat_down, push=(1.0, 1.08), focus=(1400, 600),
  bubbles=[B('म्याऊँ!', 1500, 260, T('म्याऊँ म्याऊँ'), E('म्याऊँ म्याऊँ') + .8, tail=(.6, 1))])
S(T('फिर पतंग उड़ी कुएँ की') - .2, well_set, X(KAMLA, 800, G, .85, face=.4, eyes='wide', mouth='o', arms=('chin', 'down')), X(BHOLU, 460, G, .6, face=.4, arms=('down', 'hat')),
  after=lambda c, t: (kite(c, 1150, 260, .55, t, paper=True, glow=True), kite_string(c, 522, G - 290, 1150, 320, gold=True)))
def bucket_up(c, t):
    t0 = T('सुनहरी डोर नीचे गई'); kite(c, 1150, 200, .55, t, paper=True, glow=True)
    y = G - 120 if t < T('और बाल्टी पानी समेत') else lerp(G - 120, 560, ease(K(t, T('और बाल्टी पानी समेत'), 2.2)))
    kite_string(c, 1150, 260, 1150, y - 180, gold=True, sag=0)
    kuan(c, 1150, G, 1.0)
    if t > T('और बाल्टी पानी समेत'): balti(c, 1150, y, .9)
S(T('सुनहरी डोर नीचे गई') - .2, village, X(KAMLA, 760, G, .85, face=.4, eyes='wide', mouth='open', arms=('present', 'down')), after=bucket_up, push=(1.0, 1.05), focus=(1100, 600))
S(T('पूरा गाँव ताली बजाने') - .2, village, X(FARMER, 260, G, .85, face=.4, mouth='open', arms=('present', 'present')), X(KAMLA, 460, G, .85, face=.4, mouth='open', carry=hold_balti),
  X(OLD_MAN, 1700, G, .85, face=-.4, mouth='open', arms=('present', 'present')), X(DADI, 1500, G, .85, face=-.4, mouth='open'),
  X(BHOLU, 860, G, .6, face=.2, mouth='open', hop=True, arms=('down', 'hat'), carry=fly(1000, 300, .6, gold=True, paper=True, glow=True)),
  X(GUDIYA, 1060, G, .6, face=-.2, mouth='open', hop=True), X(GOLU, 680, G, .6, face=.3, mouth='open', hop=True), X(PINKI, 1250, G, .6, face=-.3, mouth='open', hop=True),
  bubbles=[B('वाह भोलू, वाह गुड़िया!', 960, 160, T('वाह भोलू, वाह गुड़िया'), E('कमाल की है') + .6)])

# =================================================================== 4. the seth's greed
S(CH('सेठ का लालच') + 1.4, kite_shop, X(DHANIRAM, 1350, G, .9, face=-.3, mouth='flat', arms=('hip', 'chin')), X(FARMER, 700, G, .85, face=.4, mouth='open', arms=('gesture', 'down'),
  talk=[(CH('सेठ का लालच') + 1.4, T('सेठ जी की आँखें चमक'))]), after=board_rate)
S(T('सेठ जी की आँखें चमक उठीं') - .2, kite_shop, X(DHANIRAM, 1200, 1300, 1.55, face=-.1, eyes='wide', mouth='smirk', arms=('chin', 'down'), sparkle=1), focus=(1200, 540))
S(T('बोले, ये पतंग खोई चीज़ें') - .2, kite_shop, X(DHANIRAM, 700, G, .9, face=.3, eyes='wide', mouth='open', arms=('gesture', 'hip'), sparkle=1,
  talk=[sp('ये पतंग खोई चीज़ें', 'ख़ज़ाना भी ढूँढ देगी')]), after=appear(T('तो ये मुझे पहाड़ी वाले'), treasure_dream))
S(T('सेठ जी भोलू के घर पहुँचे') - .2, yard, X(DHANIRAM, 1300, G, .9, face=-.4, mouth='smile', move=(T('सेठ जी भोलू के घर पहुँचे'), T('सेठ जी भोलू के घर पहुँचे') + 2.5, 2100, 1300)),
  X(BHOLU, 700, G, .6, face=.4, eyes='wide', mouth='o', carry=hold_kite(glow=True)), X(GUDIYA, 520, G, .6, face=.4, eyes='wide'))
S(T('बोले, भोलू बेटा') - .2, yard, X(DHANIRAM, 1200, G, .9, face=-.4, mouth='smile', arms=('present', 'hip'), carry=lambda c, x, y, s, t: hold_kites_stack(c, x, y, s, t) if t > T('बदले में ले लो') else None,
  talk=[sp('भोलू बेटा, ये पतंग', 'सौ पतंगें')]), X(BHOLU, 700, G, .6, face=.4, eyes='wide', mouth='o', carry=hold_kite(glow=True)),
  bubbles=[B('पूरी सौ पतंगें ले लो!', 1200, 320, T('बदले में ले लो'), E('सौ पतंगें') + .8)])
S(T('भोलू ने कहा, नहीं सेठ जी') - .2, yard, X(BHOLU, 900, 1250, 1.25, face=.2, mouth='flat', brow=1, arms=('down', 'down'), carry=hold_kite(glow=True),
  talk=[sp('नहीं सेठ जी, ये पतंग', 'मदद के लिए है')]), focus=(960, 600),
  bubbles=[B('ये बेचने के लिए नहीं है!', 1050, 170, T('नहीं सेठ जी, ये पतंग'), E('बेचने के लिए नहीं है') + 1.4)])
S(T('सेठ जी को ग़ुस्सा आया') - .2, yard, X(DHANIRAM, 960, 1300, 1.55, face=0, eyes='half', mouth='flat', brow=1, brow_tilt=-1, arms=('hip', 'hip')), focus=(960, 540))
def stolen_kite(c, t):
    if t < T('खूँटी पर टँगी जादुई पतंग') + 1.5: kite(c, 1160, 470, .45, t, paper=True, glow=True, tail=False)
S(T('उस रात, जब सब सो रहे') - .2, yard_night, after=stolen_kite, push=(1.0, 1.1), focus=(1100, 520))
# (the theft is acted below with a two-part walk: in, grab, out)
def thief(c, t):
    t0, t1, t2 = T('सेठ जी चुपके से भोलू के'), T('खूँटी पर टँगी जादुई पतंग') + 1.2, T('और दबे पाँव भाग गए')
    if t < t1: x = lerp(150, 1060, ease(K(t, t0, t1 - t0 - .4))); f = .4; walking = t < t1 - .4
    else: x = lerp(1060, 2100, ease(K(t, t2, 2.4))); f = -.4; walking = t2 < t < t2 + 2.4
    stolen_kite(c, t)
    actor(c, x, G, .9, DHANIRAM, t, face=f, eyes='half', mouth='flat', arms=('down', 'hat') if t > T('खूँटी पर टँगी जादुई पतंग') else ('chin', 'down'), walk=walking, phase=1)
    if t > T('खूँटी पर टँगी जादुई पतंग') + 1.5: kite(c, x + 100, G - 520, .45, t, paper=True, glow=True, tail=False)
S(T('सेठ जी चुपके से भोलू के') - .2, yard_night, after=thief)

# =================================================================== 5. the seth flies
S(CH('सेठ जी उड़ चले') + 1.4, hill_day, push=(1.0, 1.05),
  after=lambda c, t: (lambda x: (actor(c, x, slope_y(x) + 40, .8, DHANIRAM, t, face=.4, mouth='smirk', walk=True, phase=1),
                                 kite(c, x - 160, slope_y(x) + 40 - 380, .4, t, paper=True, glow=True, tail=False)))(lerp(500, 1250, ease(K(t, CH('सेठ जी उड़ चले') + 1.4, 4)))))
def hill_fly(c, t):
    t_up = T('और ऊपर, और ऊपर'); t_jerk = T('फिर अचानक डोर ने'); t_lift = T('सेठ जी के पैर ज़मीन से')
    ky = lerp(560, 180, ease(K(t, T('पतंग उड़ाई और बोले'), (t_up + 2) - T('पतंग उड़ाई और बोले'))))
    kx = 1500 + 40 * math.sin(t)
    x = 1150; y0 = slope_y(x) + 40; y = y0 - (0 if t < t_lift else 260 * ease(K(t, t_lift, 1.5)))
    if t < t_lift:
        actor(c, x, y, .8, DHANIRAM, t, face=.3, eyes='wide' if t > t_jerk else 'dot', mouth='open' if t < t_jerk else 'o', arms=('down', 'hat'),
              talk=any(a <= t <= b for a, b in [sp('ओ जादुई पतंग', 'ख़ज़ाने तक ले चल')]))
        kite_string(c, x + 83, y - 386, kx, ky + 90, gold=True, sag=40)
    else: flyer(c, x, y, .8, DHANIRAM, t, kx, ky + 90)
    kite(c, kx, ky, .8, t, paper=True, glow=True)
S(T('पतंग उड़ाई और बोले') - .2, hill_day, after=many(hill_fly, flash(T('सेठ जी के पैर ज़मीन से'), .4)),
  bubbles=[B('मुझे ख़ज़ाने तक ले चल!', 800, 200, T('ओ जादुई पतंग'), E('ख़ज़ाने तक ले चल') + .7, tail=(.5, 1))])
S(T('सेठ जी हवा में') - .2, sky_f, push=(1.0, 1.06), focus=(960, 700),
  after=lambda c, t: (flyer(c, 900, 1250, 1.35, DHANIRAM, t, 1450, 120, mouth='o'), kite(c, 1450, 20, 1.0, t, paper=True, glow=True)))
S(T('पतंग उन्हें खेतों के ऊपर') - .2, sky_f, after=open_fly(None))
S(T('नीचे गाँव के बच्चे बिना पतंग') - .2, maidan_empty, X(GOLU, 620, G, .6, face=.3, eyes='half', mouth='flat'), X(PINKI, 800, G, .6, face=.3, eyes='half', mouth='flat'),
  X(CHHOTU, 1000, G, .6, face=-.2, eyes='half', mouth='flat'), X(MUNNI, 1180, G, .6, face=-.3, eyes='half', mouth='flat'),
  after=lambda c, t: (flyer(c, 1400 - 30 * t % 400, 330, .22, DHANIRAM, t, 1560 - 30 * t % 400, 140), kite(c, 1560 - 30 * t % 400, 110, .35, t, paper=True, glow=True)))
S(T('फिर तालाब के ऊपर ले गई') - .2, sky_p, after=open_fly(None))
S(T('किनारे पर एक बूढ़ी अम्मा') - .2, pond, X(AMMA, 760, G, .85, face=.3, eyes='half', mouth='flat', shiver=True, arms=('hold', 'hold')),
  after=lambda c, t: (flyer(c, 1300, 360, .22, DHANIRAM, t, 1460, 170), kite(c, 1460, 140, .35, t, paper=True, glow=True)))
S(T('सेठ जी चिल्लाए, मुझे ख़ज़ाना') - .2, sky_p, push=(1.0, 1.05), focus=(960, 700),
  after=lambda c, t: (flyer(c, 900, 1250, 1.35, DHANIRAM, t, 1450, 120, brow=1, talk=any(a <= t <= b for a, b in [sp('मुझे ख़ज़ाना नहीं चाहिए', 'नीचे उतार दो')])),
                      kite(c, 1450, 20, 1.0, t, paper=True, glow=True)),
  bubbles=[B('ख़ज़ाना नहीं चाहिए!', 1350, 330, T('मुझे ख़ज़ाना नहीं चाहिए'), E('बस नीचे उतार दो') + .8, tail=(-.6, 1))])
def landing(c, t):
    t0, t1 = T('आख़िर पतंग धीरे धीरे नीचे'), T('धप्प से गिरा दिया')
    if t < t1:
        k = ease(K(t, t0, t1 - t0)); x, y = lerp(500, 1450, k), lerp(380, 860, k)
        kite(c, x + 220, y - 520, .5, t, paper=True, glow=True); flyer(c, x, y, .7, DHANIRAM, t, x + 220, y - 440)
    else:
        actor(c, 1450, G - 40, .9, DHANIRAM, t, eyes='wide', mouth='o', arms=('hat', 'hat')); haystack(c, 1450, G, 1.4)
        hay_on(c, 1450, G - 40, .9, t); kite(c, 1150, 400, .5, t, paper=True, glow=True)
S(T('आख़िर पतंग धीरे धीरे नीचे') - .2, yard, after=many(lambda c, t: haystack(c, 1450, G, 1.4) if t < T('धप्प से गिरा दिया') else None, landing, flash(T('धप्प से गिरा दिया'), .35)))
S(T('सेठ जी के बालों में भूसा') - .2, yard, push=(1.0, 1.08), focus=(960, 520),
  after=lambda c, t: (actor(c, 960, 1350, 1.6, DHANIRAM, t, eyes='half', mouth='flat', brow_tilt=1), hay_on(c, 960, 1350, 1.6, t), haystack(c, 960, 1500, 3.0)))
S(T('भोलू और गुड़िया दौड़कर आए') - .2, yard,
  X(BHOLU, 1150, G, .6, face=.4, mouth='open', arms=('present', 'present'), move=(T('भोलू और गुड़िया दौड़कर आए'), T('भोलू और गुड़िया दौड़कर आए') + 2, 300, 1150)),
  X(GUDIYA, 960, G, .6, face=.4, mouth='open', arms=('present', 'down'), move=(T('भोलू और गुड़िया दौड़कर आए') + .2, T('भोलू और गुड़िया दौड़कर आए') + 2.2, 150, 960)),
  after=lambda c, t: (lambda pulled: (actor(c, 1450 if not pulled else 1400, G - (40 if not pulled else 0), .9, DHANIRAM, t, eyes='wide', mouth='o', face=-.3, arms=('hat', 'present')),
                                      None if pulled else haystack(c, 1450, G, 1.4), haystack(c, 1650, G, 1.0) if pulled else None,
                                      hay_on(c, 1450 if not pulled else 1400, G - (40 if not pulled else 0), .9, t)))(t > T('उन्हें बाहर निकाला') - .5))
S(T('दादी पानी ले आईं') - .2, yard, X(DADI, 1050, G, .85, face=.4, mouth='smile', arms=('present', 'down'), carry=hold_lota),
  X(BHOLU, 700, G, .6, face=.3), X(GUDIYA, 520, G, .6, face=.3),
  after=lambda c, t: (actor(c, 1400, G, .9, DHANIRAM, t, face=-.4, eyes='half', mouth='flat'), hay_on(c, 1400, G, .9, t), haystack(c, 1700, G, 1.0)))
S(T('सेठ जी शर्म से बोले') - .2, yard, X(DHANIRAM, 960, 1300, 1.55, face=0, eyes='half', mouth='flat', brow_tilt=1, arms=('chin', 'down'),
  talk=[sp('मैंने तुम्हारी पतंग चुराई', 'मेरी मदद कर रहे हो')], carry=lambda c, x, y, s, t: hay_on(c, x, y, s, t)), focus=(960, 540),
  bubbles=[B('फिर भी मेरी मदद?', 960, 150, T('फिर भी तुम मेरी मदद'), E('मेरी मदद कर रहे हो') + .8)])
S(T('गुड़िया बोली, दादी कहती हैं') - .2, yard, X(GUDIYA, 900, 1250, 1.25, face=.2, mouth='smile', arms=('gesture', 'down'), talk=[sp('दादी कहती हैं', 'उसकी मदद करो')]),
  focus=(960, 600), bubbles=[B('मुश्किल में हो, तो मदद करो!', 960, 170, T('जो मुश्किल में हो, उसकी'), E('उसकी मदद करो') + .8)])
S(T('और जादुई पतंग चुपचाप उड़कर') - .2, yard, X(BHOLU, 760, G, .6, face=.3, eyes='wide', mouth='open', arms=('down', 'hat')), X(GUDIYA, 560, G, .6, face=.3, mouth='open', hop=True),
  X(DHANIRAM, 1350, G, .9, face=-.4, eyes='half', mouth='smile'),
  after=kite_path(T('और जादुई पतंग चुपचाप उड़कर'), T('और जादुई पतंग चुपचाप उड़कर') + 2.8, (1500, 200), (880, 430), .6))

# =================================================================== 6. everyone's sankranti
S(T('सेठ जी की आँखें खुल गई') - .2, kite_shop, X(DHANIRAM, 1200, 1300, 1.55, face=-.1, eyes='wide', mouth='smile', arms=('chin', 'down'), sparkle=1), focus=(1200, 540))
S(T('संक्रांति की सुबह, सेठ जी ने') - .2, kite_shop, X(DHANIRAM, 1600, G, .9, face=-.3, mouth='smile', arms=('gesture', 'down')),
  after=many(until(T('नए बोर्ड पर लिखा था'), board_rate), appear(T('नए बोर्ड पर लिखा था'), board_free), flash(T('नए बोर्ड पर लिखा था'), .4)))
S(T('गाँव के सारे बच्चे दौड़कर') - .2, kite_shop, X(DHANIRAM, 1650, G, .9, face=-.4, mouth='open', arms=('present', 'down'), carry=hold_kites_stack), after=board_free,
  *[X(sp_, x, G, .6, face=.4, mouth='open', move=(T('गाँव के सारे बच्चे दौड़कर') + d, T('गाँव के सारे बच्चे दौड़कर') + d + 2.5, x - 1100, x))
    for sp_, x, d in ((GOLU, 1350, 0), (PINKI, 1150, .2), (CHHOTU, 950, .4), (MUNNI, 750, .6), (BHOLU, 550, .8), (GUDIYA, 350, 1.0))])
S(T('किसी ने लाल पतंग ली') - .2, kite_shop, X(DHANIRAM, 1650, G, .9, face=-.4, mouth='open', arms=('present', 'down')), after=board_free,
  *[X(sp_, x, G, .6, face=.3, mouth='open', hop=True, carry=hold_kite(paper=False, col=col)) for sp_, x, col in
    ((GOLU, 1400, '#D94F4A'), (PINKI, 1200, '#F2C84A'), (CHHOTU, 1000, '#5AA84A'), (MUNNI, 800, '#3A7EC8'))])
S(T('सेठ जी ने तिल के लड्डू') - .2, pond, X(DHANIRAM, 1150, G, .9, face=-.4, mouth='smile', arms=('present', 'down'),
  carry=lambda c, x, y, s, t: hold_laddoo(c, x, y, s, t) if t < T('और तालाब वाली अम्मा') else None),
  X(AMMA, 760, G, .85, face=.4, carry=lambda c, x, y, s, t: shawl_on(c, x, y, s, t) if t > T('गरम शॉल ओढ़ाई') - .3 else None),
  X(GOLU, 1450, G, .6, face=-.3, mouth='open', carry=hold_laddoo))
S(T('फिर पूरा गाँव खुले मैदान') - .2, maidan_full, *[X(sp_, x, G, s_, face=f_, mouth='open', arms=('down', 'hat') if s_ < .7 else ('present', 'down')) for sp_, x, s_, f_ in
    ((FARMER, 200, .85, .3), (KAMLA, 400, .85, .3), (GOLU, 620, .6, .3), (PINKI, 780, .6, .2), (DADI, 1500, .85, -.3), (DHANIRAM, 1720, .9, -.4))],
  X(BHOLU, 980, G, .6, face=.1, mouth='open', arms=('down', 'hat'), carry=fly(1150, 140, .55, gold=True, paper=True, glow=True)), X(GUDIYA, 1180, G, .6, face=-.2, mouth='open', hop=True))
S(T('आसमान में सैकड़ों पतंगें') - .2, lambda c, t: (maidan(c, t), sky_kites(c, t, 30, 40, 600, seed=33, s=.55)), push=(1.0, 1.1), focus=(960, 300))
S(T('और सबसे ऊपर उड़ रही थी') - .2, lambda c, t: (maidan(c, t), sky_kites(c, t, 14, 360, 640, seed=34, s=.45)), push=(1.0, 1.08), focus=(960, 300),
  after=lambda c, t: kite(c, 960, 220, 1.4, t, paper=True, glow=True))
S(T('पीपल के पेड़ के पीछे से वही') - .2, maidan, push=(1.0, 1.12), focus=(450, 600),
  after=lambda c, t: (actor(c, 540, G, .85, KITE_BABA, t, face=.3, eyes='closed' if t > T('और मुस्कुरा रहे थे') else 'dot', mouth='smile'), wear_topi(c, 540, G, .85, t)))

# =================================================================== 7. lessons
S(CH('कहानी की सीख') + 1.4, maidan, X(BHOLU, 760, G, .6, face=.3, mouth='smile', arms=('down', 'hat'), carry=fly(1150, 300, .7, gold=True, paper=True, glow=True)),
  X(GUDIYA, 560, G, .6, face=.3, mouth='smile'), X(DHANIRAM, 1400, G, .9, face=-.4, mouth='smile'))
S(T('इस कहानी की पहली सीख') - .2, sky_f, after=open_fly(None))
S(T('दूसरी सीख') - .2, yard, X(BHOLU, 760, G, .6, face=.3, mouth='smile', carry=hold_kite(glow=True)), X(DADI, 1200, G, .85, face=-.3, mouth='smile'),
  after=lambda c, t: gullak(c, 1000, G, 1.0, broken=True))
S(T('और तीसरी सीख') - .2, kite_shop, X(DHANIRAM, 1500, G, .9, face=-.4, mouth='smile', arms=('present', 'down'), carry=hold_kites_stack),
  *[X(sp_, x, G, .6, face=.3, mouth='open', carry=hold_kite(paper=False, col=col)) for sp_, x, col in ((PINKI, 1100, '#E05A8E'), (CHHOTU, 900, '#2AA8A0'))])
S(T('और हाँ, पतंग हमेशा खुले') - .2, maidan, X(DADI, 1250, G, .85, face=-.3, mouth='smile'),
  X(BHOLU, 760, G, .6, face=.3, mouth='smile', arms=('down', 'hat'), carry=fly(1050, 260, .6, col='#3A7EC8')),
  X(GUDIYA, 960, G, .6, face=.2, mouth='smile', arms=('down', 'hat'), carry=fly(1400, 330, .6, col='#F2C84A')))
S(T('ये एक नई कहानी है') - .2, village_kites, X(BHOLU, 560, G, .6, face=.3, mouth='smile'), X(GUDIYA, 740, G, .6, face=.3, mouth='smile'), X(DADI, 960, G, .85, face=.1, mouth='smile'),
  X(DHANIRAM, 1220, G, .9, face=-.3, mouth='smile'), X(KITE_BABA, 1470, G, .85, face=-.3, mouth='smile', carry=wear_topi))
S(T('अब तुम बताओ') - .2, maidan, X(GUDIYA, 960, 1250, 1.25, face=.1, arms=('present', 'down'), talk=[sp('अब तुम बताओ', 'ज़रूर बताना')]), push=(1.0, 1.05))
S(T('ऐसी ही और कहानियों') - .2, maidan, X(BHOLU, 1050, G, .6, face=-.2, mouth='smile', arms=('down', 'hat'), carry=fly(1350, 260, .7, gold=True, paper=True, glow=True)),
  X(GUDIYA, 1250, G, .6, face=-.2, mouth='smile'), X(DHANIRAM, 1600, G, .9, face=-.3, mouth='smile'), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    note(c, t, .5, T('नीचे खड़े बच्चे हैरान') - .3, 'एक नई कहानी')
    title_card(c, t, T('आज की कहानी है') + .6, CH('अख़बार की पतंग') - .2, 'आज की कहानी', 'जादुई पतंग')
    statement(c, t, T('गाँव के छोर पर एक छोटी') + 4.6, T('भोलू ने अपनी गुल्लक') - .3, 'भोलू, गुड़िया और दादी', y=200, size=84)
    statement(c, t, T('उसमें निकले बस पाँच') + .2, T('भोलू दुकान पर गया') - .3, 'बस ₹5', y=200, size=110)
    statement(c, t, T('थोड़ी टेढ़ी थी') + .2, CH('बाबा का सुनहरा धागा') - .3, 'थोड़ी टेढ़ी, पर अपनी!', y=H - 140, size=84)
    statement(c, t, T('पूरा गाँव ताली बजाने') + 3.2, CH('सेठ का लालच') - .3, 'जादुई पतंग!', y=H - 140, size=90)
    statement(c, t, T('उस रात, जब सब सो रहे') + .3, T('सेठ जी चुपके से भोलू के') - .3, 'उस रात...', y=200, size=96)
    statement(c, t, T('सेठ जी हवा में') + .3, T('पतंग उन्हें खेतों के ऊपर') - .3, 'सेठ जी हवा में!', y=H - 140, size=96)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'लालच हमेशा उल्टा पड़ता है', y=200, size=80)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'मदद के लिए अच्छा दिल चाहिए', y=200, size=80)
    statement(c, t, T('और तीसरी सीख') + .2, T('और हाँ, पतंग हमेशा खुले') - .3, 'असली ख़ज़ाना बाँटने में है', y=200, size=80)
    statement(c, t, T('और हाँ, पतंग हमेशा खुले') + .2, T('ये एक नई कहानी है') - .3, 'खुले मैदान में, बड़ों के साथ', sub='छत पर नहीं', y=200, size=76)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'तुम किसकी मदद करते?', sub='मम्मी पापा को बताइए', y=200)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('फिर अचानक डोर ने'), T('धप्प से गिरा दिया') + 1)],
                  hits=[T('गुल्लक तोड़ी') + .1, T('एक चमकती हुई चरखी'), T('सेठ जी के पैर ज़मीन से') + .1, T('धप्प से गिरा दिया') + .1, T('नए बोर्ड पर लिखा था')],
                  drops=[(T('उस रात, जब सब सो रहे') - .2, T('उस रात, जब सब सो रहे') + 1.5)])
doc.render(6)
film.main()
