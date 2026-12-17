"""बर्फ़ की परी — Kissa-Kothri's own परी कथा (first fairy-tale day), kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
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
    'बर्फ़ीला गाँव': 'हिमगाँव की मुनिया', 'ठिठुरती चिड़िया': 'आधी रोटी, एक शॉल', 'बर्फ़ की परी': 'छम छम छम!',
    'परीलोक की सैर': 'बादलों के ऊपर', 'घमंडी सेठानी की चाल': 'सोने का महल?', 'सबसे गरम दिल': 'दिल पिघल गया'})

def sp(a, b=None, n=1): return (T(a), E(b or a, n))
GROUND = 1010
HEAD = lambda y, s: y - 419 * s

# ---------------------------------------------------------------- scene builder
class X:
    """one actor: talk=[(a,b)], move=(t0,t1,x0,x1), shiver, laugh; icicle / haar = frozen Ratna; locket = glowing snowflake on the chest;
    hold = a white bird in both hands ('present' arms)"""
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, laugh=False, icicle=False, haar=False, locket=None, hold=None, tear=False,
                 drop=None, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.shiver, self.laugh = spec, x, y, s, talk, move, shiver, laugh
        self.icicle, self.haar, self.locket, self.hold, self.tear, self.drop, self.kw = icicle, haar, locket, hold, tear, drop, kw
    def draw(self, c, t):
        x = self.x; walking = False; kw = dict(self.kw); y = self.y
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.drop: y += self.drop[1] * ease(K(t, self.drop[0], .35))       # sits down with a thump
        if self.shiver: x += 3.5 * math.sin(t * 47)
        if self.laugh:
            kw.setdefault('eyes', 'closed'); kw.setdefault('mouth', 'open'); y -= 8 * self.s * abs(math.sin(t * 9))
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **kw)
        f = kw.get('face', 0)
        if self.icicle: nose_icicle(c, x, y, self.s, f)
        if self.haar: barf_haar(c, x, y, self.s)
        if self.tear: tears(c, x, y, self.s, t, f)
        if self.locket is not None:
            g = self.locket(t) if callable(self.locket) else self.locket
            him_locket(c, x, y + (BODY_TOP + 130) * self.s, .5 * self.s, t, min(g, 1.0))
        if self.hold: chidiya(c, x, y - 205 * self.s, .55 * self.s, t, white=True, shiver=self.hold == 'shiver', face=1)

class P:
    """the fairy"""
    def __init__(self, x, y, s, talk=(), appear=None, **kw): self.x, self.y, self.s, self.talk, self.appear, self.kw = x, y, s, talk, appear, kw
    def draw(self, c, t):
        if self.appear is not None and t < self.appear: return
        talking = any(a <= t <= b for a, b in self.talk)
        pari(c, self.x, self.y, self.s, t, talk=talking, **self.kw)

class Bd:
    """the little white bird"""
    def __init__(self, x, y, s=.8, talk=(), until=None, **kw): self.x, self.y, self.s, self.talk, self.until, self.kw = x, y, s, talk, until, kw
    def draw(self, c, t):
        if self.until is not None and t >= self.until: return
        chidiya(c, self.x, self.y, self.s, t, white=True, talk=any(a <= t <= b for a, b in self.talk), **self.kw)

class Fn:
    def __init__(self, f): self.f = f
    def draw(self, c, t): self.f(c, t)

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
def hut(c, t): jhopdi_andar(c, t)
def hut_glow(t0, dur=2.0):
    return lambda c, t: jhopdi_andar(c, t, glow=min(1.0, max(0.0, (t - t0) / dur)))
def gaon(c, t): barf_gaon(c, t, 'day')
def gaon_eve(c, t): barf_gaon(c, t, 'eve')
def gaon_night(c, t): barf_gaon(c, t, 'night')
def palace_night(c, t): barf_gaon(c, t, 'night', home='palace')
def palace_day(c, t): barf_gaon(c, t, 'day', home='palace')
def palace_grow(t0, dur=2.4):
    return lambda c, t: barf_gaon(c, t, 'night', home='palace' if t > t0 else 'hut', palace_k=ease(K(t, t0, dur)))
def haveli_snow(c, t, frozen=0.0, mode='day'):
    haveli_front(c, t, night=mode == 'night')
    rect(c, 0, 760, 1920, 1080, '#EEF5FC', 0); c.drawLine(0, 760, 1920, 760, ink(4, INK, 120))
    for px in (180, 1760): pine(c, px, 790, .9)
    rect(c, 960 - 450, 780 - 500, 960 + 450, 780 - 478, '#FFFFFF', 3, r=8)
    if frozen > 0:
        icicles(c, 960 - 450, 960 + 450, 780 - 478, n=22, s=1.2, t=t); frozen_overlay(c, t, frozen)
    snowfall(c, t, n=40, a=210)
def hv(c, t): haveli_snow(c, t)
def hv_frozen(c, t): haveli_snow(c, t, 1.0)
def hv_eve(c, t): haveli_snow(c, t, 0, 'night')
def hin(c, t): haveli_andar(c, t)
def hin_frozen(c, t): haveli_andar(c, t, 1.0)
def hin_night(c, t): haveli_andar(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 90))
def hin_frozen_night(c, t): haveli_andar(c, t, 1.0); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 90))
def mahal(c, t): mahal_andar(c, t)
def lok(c, t): pari_lok(c, t)
def sky_ride(mode='night', rainbow_=False):
    def f(c, t):
        if mode == 'night': _grad(c, '#0E1838', '#5A5AA8', 0, 1080); _stars(c, t, n=60, y1=900)
        elif mode == 'dawn': _grad(c, '#5A6AB8', '#FFC8A8', 0, 1080)
        else: _grad(c, '#9A8AE8', '#FCE0F0', 0, 1080)
        if rainbow_: rainbow(c, 960, 1100, 900, a=170)
        for k in range(6):
            x = (k * 420 - t * 160) % 2600 - 300; cloud(c, x, 300 + 520 * (k % 3) / 2, 1.2 + .3 * (k % 2), '#FFFFFF', 200)
        for (mx, mh, mw) in ((300, 160, 260), (900, 200, 300), (1500, 170, 260)):
            poly(c, [(mx - mw, 1080), (mx, 1080 - mh), (mx + mw, 1080)], '#8A9AC8', 3)
            poly(c, [(mx - mw * .3, 1080 - mh * .7), (mx, 1080 - mh), (mx + mw * .3, 1080 - mh * .7)], '#FFFFFF', 2)
    return f

def pop(t0, txt, x, y, size=90, col='#D94F4A', dur=1.0):
    def f(c, t):
        if t0 <= t <= t0 + dur: dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
    return f
def many(*fs):
    def f(c, t):
        for g in fs: g(c, t)
    return f
def burst(t0, x, y, dur=1.6, r=600): return lambda c, t: magic_burst(c, t, t0, x, y, dur, r)
def thought(x, y, r, inner, tail=(-1, 1)):
    def f(c, t):
        circ(c, x, y, r, '#FFFDF6', 6); circ(c, x + tail[0] * (r + 40), y + tail[1] * (r + 30), 26, '#FFFDF6', 4); circ(c, x + tail[0] * (r + 80), y + tail[1] * (r + 70), 15, '#FFFDF6', 3)
        c.save(); c.clipPath(skia.Path().addCircle(x, y, r - 6), doAntiAlias=True); inner(c, t); c.restore()
    return f
def gold_palace(x, y):
    def f(c, t):
        c.drawRect(skia.Rect(x - 300, y - 300, x + 300, y + 300), fp('#FFF2C0'))
        haveli(c, x, y + 170, .5, t, lit=True); c.drawRect(skia.Rect(x - 300, y - 300, x + 300, y + 300), fp('#F2C84A', 90))
        sparkles_around(c, t, x, y, 200, 150, n=8, col='#FFFFFF', size=16)
    return f
def ice_heart(x, y, s=2.0): return lambda c, t: (heart_icon(c, x, y, s, '#9AD4F0'), icicles(c, x - 40 * s, x + 40 * s, y + 8 * s, n=4, s=.4 * s))
def zz(x, y): return lambda c, t: zzz(c, x, y, t)
def mat_bird(x=1060, y=985, s=.9, glow=False, until=None): return Bd(x, y, s, wrap='#D94F4A', glow=glow, until=until)
def snow_close(c, t):
    _grad(c, '#5A6AA8', '#C8D4EC', 0, 760); rect(c, 0, 760, 1920, 1080, '#EEF5FC', 0); c.drawLine(0, 760, 1920, 760, ink(4, INK, 100))
    snowfall(c, t, n=90, a=230, big=1.6)

# =================================================================== cold open
tb0 = T('चमक इतनी तेज़ हुई, कि पूरी')
S(0, hut, X(MUNIYA_NOSHAWL, 700, GROUND, .62, face=.5, eyes='wide', mouth='o'), mat_bird(glow=True), push=(1.0, 1.1), focus=(900, 800))
S(tb0 - .2, hut_glow(tb0, 2.2), X(MUNIYA_NOSHAWL, 700, GROUND, .62, face=.5, eyes='wide', mouth='o', arms=('hat', 'hat')), mat_bird(glow=True),
  after=burst(tb0 + .6, 1060, 900, 2.2, 700))
tp0 = T('और चिड़िया की जगह खड़ी')
S(tp0 - .2, hut, X(MUNIYA_NOSHAWL, 620, GROUND, .62, face=.5, eyes='wide', mouth='o'), P(1150, GROUND, .82, face=-.3, arms=('down', 'hat')),
  after=burst(tp0 - .2, 1150, 650, 1.2, 500))
S(T('मुनिया की आँखें फटी') - .2, hut, X(MUNIYA_NOSHAWL, 960, 1250, 1.45, face=.1, eyes='wide', mouth='o', brow=1), push=(1.0, 1.05))
S(T('परी मुस्कुराई और बोली, डरो') - .2, hut, P(960, 1300, 1.35, face=0, talk=[sp('डरो मत मुनिया', 'बर्फ़ की परी हूँ')], arms=('down', 'gesture')),
  bubbles=[B('डरो मत मुनिया!', 960, 140, (0, 1), 'डरो मत मुनिया', 'बर्फ़ की परी हूँ')], push=(1.0, 1.04))
S(T('आज की कहानी है') - .2, palace_night, X(MUNIYA_NEW, 820, GROUND, .62, face=.4, mouth='smile'), P(1180, GROUND, .8, face=-.3), push=(1.0, 1.04))

# =================================================================== 1. the snowy village
t1 = CH('बर्फ़ीला गाँव') + 1.4
S(t1, gaon, push=(1.0, 1.1), focus=(960, 400))
S(T('सर्दी आते ही, वहाँ') - .2, lambda c, t: (barf_gaon(c, t, 'day'), snowfall(c, t, n=80, a=240, seed=3, big=1.4)), push=(1.0, 1.15), focus=(1400, 500))
tw = T('उसी गाँव के किनारे')
S(tw - .2, gaon, X(SARLA, 820, GROUND, .82, face=-.4, move=(tw, tw + 3.5, 1500, 820)), X(MUNIYA, 1000, GROUND, .6, face=-.4, move=(tw + .2, tw + 3.7, 1700, 1000)))
S(T('मुनिया के पास बस एक') - .2, hut, X(MUNIYA, 700, GROUND, .62, face=.4, shiver=True, arms=('chin', 'chin')),
  X(SARLA, 1200, GROUND, .85, face=-.4, shiver=True), after=lambda c, t: razai(c, 1200, GROUND - 300 * .85, w=300, h=180, col='#8A7A6A', patched=True))
S(T('पर मुनिया हमेशा हँसती') - .2, gaon, X(MUNIYA, 960, 1250, 1.45, face=.1, eyes='closed', mouth='open', arms=('gesture', 'down')),
  after=lambda c, t: singing_notes(c, t, 1240, 520, n=4, col='#D94F4A'), push=(1.0, 1.05))
S(T('ये कहानी किस्सा-कोठरी') - .2, palace_night, X(MUNIYA_NEW, 820, GROUND, .62, face=.4, mouth='smile'), P(1180, GROUND, .8, face=-.3), push=(1.06, 1.0))
S(T('गाँव के ऊपर, एक बहुत') - .2, hv, X(RATNA, 960, GROUND, .9, face=.1, mouth='smirk', eyes='half', arms=('hip', 'hip')), push=(1.0, 1.08), focus=(960, 500))
S(T('उसके पास सोने के गहने') - .2, hv, X(RATNA, 760, 1330, 1.4, face=.3, mouth='smirk', eyes='half', arms=('chin', 'hip')),
  after=many(lambda c, t: gold_haar(c, 1350, 760, 1.2, t), lambda c, t: wood_pile(c, 1600, 1000, 1.2)))
S(T('पर उसका दिल, बर्फ़ से') - .2, hv, X(RATNA, 960, 1330, 1.4, face=.1, mouth='flat', eyes='half', brow=-1, arms=('hip', 'hip')),
  after=ice_heart(960, 900, 2.4), push=(1.0, 1.05))
S(T('एक दिन मुनिया ने हिम्मत') - .2, hv, X(MUNIYA, 700, GROUND, .64, face=.4, arms=('present', 'present'), talk=[sp('सेठानी जी, दादी को', 'लकड़ी दे दीजिए')], shiver=True),
  X(RATNA, 1250, GROUND, .92, face=-.4, mouth='flat', eyes='half', arms=('hip', 'hip')),
  bubbles=[B('थोड़ी सी लकड़ी दे दीजिए.', 700, 300, (0, 1), 'सेठानी जी, दादी को', 'लकड़ी दे दीजिए')])
S(T('रत्ना सेठानी ने नाक सिकोड़ी') - .2, hv, X(RATNA, 960, 1330, 1.4, face=-.2, brow=-1, brow_tilt=1, arms=('hip', 'gesture'), talk=[sp('जाओ जाओ', 'फ़ालतू कुछ नहीं है')]),
  bubbles=[B('जाओ जाओ!', 960, 140, (0, 1), 'जाओ जाओ', 'फ़ालतू कुछ नहीं है')], push=(1.0, 1.04))

# =================================================================== 2. the shivering bird
t2 = CH('ठिठुरती चिड़िया') + 1.4
S(t2, lambda c, t: (barf_gaon(c, t, 'eve'), snowfall(c, t, n=110, a=240, seed=6, big=1.3)), X(MUNIYA, 760, 860, .5, face=-.3, shiver=True), push=(1.0, 1.08), focus=(600, 700))
S(T('मुनिया दरवाज़ा बंद कर') - .2, gaon_eve, X(MUNIYA, 700, GROUND, .62, face=.5, eyes='wide', mouth='o'), Bd(1100, GROUND - 10, .7, shiver=True), push=(1.0, 1.1), focus=(900, 800))
S(T('वो एक नन्ही सफ़ेद चिड़िया') - .2, snow_close, Bd(960, 960, 2.4, shiver=True), after=lambda c, t: [circ(c, 900 + k * 60, 820 - (k % 2) * 30, 12, '#FFFFFF', 2) for k in range(3)],
  push=(1.0, 1.06))
S(T('मुनिया ने उसे हथेलियों') - .2, gaon_eve, X(MUNIYA, 960, 1250, 1.45, face=.1, arms=('hold', 'hold'), hold='shiver', mouth=None,
  talk=[sp('अरे, तुम तो बर्फ़', 'जैसी ठंडी हो')]), bubbles=[B('तुम तो बर्फ़ जैसी ठंडी हो!', 960, 130, (0, 1), 'अरे, तुम तो बर्फ़', 'जैसी ठंडी हो')], push=(1.0, 1.04))
S(T('वो उसे अंदर ले आई') - .2, hut, X(MUNIYA_NOSHAWL, 760, GROUND, .62, face=.5, mouth='smile', arms=('present', 'present')), mat_bird(), push=(1.0, 1.12), focus=(900, 800))
S(T('दादी बोलीं, मुनिया, तू') - .2, hut, X(MUNIYA_NOSHAWL, 760, GROUND, .62, face=.5, shiver=True), mat_bird(),
  X(SARLA, 1350, GROUND, .88, face=-.4, arms=('down', 'gesture'), talk=[sp('मुनिया, तू ख़ुद', 'कैसे सोएगी')]),
  bubbles=[B('तू ख़ुद ठंड में कैसे सोएगी?', 1250, 330, (.3, 1), 'मुनिया, तू ख़ुद', 'कैसे सोएगी')])
S(T('मुनिया बोली, दादी, मुझसे') - .2, hut, X(MUNIYA_NOSHAWL, 960, 1250, 1.45, face=.1, mouth=None, arms=('chin', 'down'), talk=[sp('दादी, मुझसे ज़्यादा', 'लग रही है')]),
  bubbles=[B('इसे ज़्यादा ठंड लग रही है!', 960, 140, (0, 1), 'दादी, मुझसे ज़्यादा', 'लग रही है')], push=(1.0, 1.04))
tr = T('फिर मुनिया ने अपनी आधी')
S(tr - .2, hut, X(MUNIYA_NOSHAWL, 820, GROUND, .62, face=.5, arms=('down', 'present'), mouth='smile'), mat_bird(),
  after=many(lambda c, t: roti(c, 945, GROUND - 330 * .62 + 10, .5),
             lambda c, t: [circ(c, 1000 + 12 * k, GROUND - 160 + ((t - tr) * 200 + k * 40) % 140, 9, '#E0B070', 2) for k in range(3)]), push=(1.0, 1.15), focus=(950, 820))
S(T('चिड़िया ने धीरे से आँखें') - .2, hut, Bd(960, 1000, 2.6, wrap='#D94F4A', talk=[sp('चीं चीं, धन्यवाद')], face=-1),
  bubbles=[B('चीं चीं, धन्यवाद!', 1000, 230, (0, 1), 'चीं चीं, धन्यवाद')])
S(T('मुनिया हैरान रह गई') - .2, hut, X(MUNIYA_NOSHAWL, 960, 1250, 1.45, face=.1, eyes='wide', mouth=None, brow=1, arms=('hat', 'hat'), talk=[sp('अरे, ये चिड़िया तो', 'तो बोलती है')]),
  bubbles=[B('ये चिड़िया तो बोलती है!', 960, 140, (0, 1), 'अरे, ये चिड़िया तो', 'तो बोलती है')])

# =================================================================== 3. the snow fairy
t3 = CH('बर्फ़ की परी') + 1.4
S(t3, hut, X(MUNIYA_NOSHAWL, 650, GROUND, .6, face=.3, eyes='closed'), X(SARLA, 1400, GROUND, .85, face=-.3, eyes='closed'), mat_bird(1060),
  after=many(zz(760, 600), zz(1500, 520)))
tg = T('चमक इतनी तेज़ हुई, कि दादी')
S(T('आधी रात हुई') + 1.0, hut_glow(tg - .8, 1.6), X(MUNIYA_NOSHAWL, 650, GROUND, .6, face=.3, eyes='wide', mouth='o'),
  X(SARLA, 1400, GROUND, .85, face=-.3, eyes='wide', mouth='o', brow=1), mat_bird(1060, glow=True, until=tg + 1.2), after=burst(tg + .2, 1060, 880, 1.8, 700))
tr3 = T('चिड़िया की जगह, अब एक सुंदर')
S(tr3 - .2, hut, X(MUNIYA_NOSHAWL, 560, GROUND, .6, face=.4, eyes='wide', mouth='o'), X(SARLA, 300, GROUND, .82, face=.4, eyes='wide', mouth='o'),
  P(1180, GROUND, .82, face=-.3), after=burst(tr3 - .4, 1180, 650, 1.0, 400))
S(T('उसके पंख बर्फ़ के फूलों') - .2, hut, P(960, 1300, 1.35, face=0, arms=('down', 'gesture')), push=(1.0, 1.1), focus=(960, 380))
S(T('परी बोली, मैं बर्फ़ की परी') - .2, hut, X(MUNIYA_NOSHAWL, 560, GROUND, .6, face=.4, eyes='wide'),
  P(1180, GROUND, .82, face=-.3, talk=[sp('मैं बर्फ़ की परी हूँ', 'मैं बर्फ़ की परी हूँ', 2)]), bubbles=[('मैं बर्फ़ की परी हूँ!', 1180, 200, (0, 1), T('मैं बर्फ़ की परी हूँ', 2), E('मैं बर्फ़ की परी हूँ', 2) + .6)])
S(T('हर सर्दी मैं चिड़िया') - .2, hut, P(700, 1300, 1.3, face=.3, talk=[sp('हर सर्दी मैं चिड़िया', 'सच में गरम है')]),
  after=thought(1420, 420, 240, lambda c, t: (c.drawRect(skia.Rect(1150, 150, 1700, 700), fp('#2A3A6A')), snowfall(c, t, n=20, seed=2, y0=150, y1=700),
        chidiya(c, 1420, 520, 1.1, t, white=True, fly=True), heart_icon(c, 1420, 300, 1.4))))
S(T('तुमने अपनी इकलौती शॉल') - .2, hut, X(MUNIYA_NOSHAWL, 620, GROUND, .62, face=.4, mouth='smile'), mat_bird(860, until=1e9),
  P(1250, GROUND, .82, face=-.3, talk=[sp('तुमने अपनी इकलौती शॉल', 'दे दी', 2)]))
tpass = T('मुनिया, तुम इम्तिहान में')
S(tpass - .2, hut, X(MUNIYA_NOSHAWL, 620, GROUND, .62, face=.4, eyes='closed', mouth='open', arms=('hat', 'hat')),
  P(1250, GROUND, .82, face=-.3, talk=[sp('मुनिया, तुम इम्तिहान में', 'पास हो गईं')]),
  bubbles=[B('तुम इम्तिहान में पास!', 1180, 200, (.2, 1), 'मुनिया, तुम इम्तिहान में', 'पास हो गईं')],
  after=lambda c, t: [twinkle(c, 620 + 150 * math.cos(k * 1.3 + t), 420 + 60 * math.sin(k * 2 + t), 22, '#FFE45A') for k in range(6)])
tw3 = T('परी ने छड़ी घुमाई')
S(tw3 - .2, hut, P(960, 1300, 1.3, face=0, arms=('down', ('gesture', 'hat', .5 + .5 * math.sin(0))), talk=[sp('छम छम छम')]),
  after=many(pop(T('छम छम छम'), 'छम छम छम!', 960, 180, 110, '#3A8ADA', 1.8), burst(T('छम छम छम') + .3, 1180, 300, 1.4, 500)))
tj = T('टूटी झोपड़ी जगमगाने लगी')
S(tj - .2, gaon_night, after=burst(tj + .2, 520, 600, 2.4, 700), push=(1.0, 1.1), focus=(600, 650))
tgr = T('देखते ही देखते')
S(tgr - .2, palace_grow(tgr + .2, 2.6), after=burst(tgr + .2, 520, 600, 2.6, 800), push=(1.0, 1.04), focus=(700, 600))
S(T('बाहर से बर्फ़ जैसा चमकीला') - .2, palace_night, push=(1.0, 1.35), focus=(520, 600))
S(T('नरम नरम रज़ाइयाँ') - .2, mahal, X(MUNIYA_NEW, 760, GROUND, .62, face=.4, mouth='open', eyes='closed', arms=('hat', 'hat')),
  after=many(lambda c, t: razai_stack(c, 300, 1010, .9, n=6), lambda c, t: kheer_katora(c, 1050, 1000, 1.0, t), lambda c, t: jhula(c, 1520, 820, 1.0, t, 1.0)))
S(T('दादी की आँखों में ख़ुशी') - .2, mahal, X(SARLA, 960, 1330, 1.4, face=.1, mouth='smile', tear=True, arms=('chin', 'chin')), push=(1.0, 1.05))

# =================================================================== 4. a trip to fairyland
t4 = CH('परीलोक की सैर') + 1.4
S(T('परी बोली, चलो, आज तुम्हें') - .2, mahal, X(MUNIYA_NEW, 620, GROUND, .62, face=.4, eyes='wide'), X(SARLA, 380, GROUND, .85, face=.4),
  P(1250, GROUND, .82, face=-.3, talk=[sp('चलो, आज तुम्हें', 'परीलोक घुमाती हूँ')], arms=('down', 'hat')),
  bubbles=[B('चलो, परीलोक!', 1200, 200, (.2, 1), 'चलो, आज तुम्हें', 'परीलोक घुमाती हूँ')])
th = T('उसने एक बड़ा सा हिमकण')
S(th - .2, mahal, P(1350, GROUND, .82, face=-.4, arms=('down', 'hat')),
  after=lambda c, t: snowflake(c, lerp(1420, 820, ease(K(t, th, 1.2))), lerp(500, 600, ease(K(t, th, 1.2))), 30 + 160 * ease(K(t, th + .4, 2.0)), '#FFFFFF', 9, rot=t * 60, glow=200))
tpk = T('हिमकण एक उड़ने वाली पालकी')
def palki_shot(bg, y0, y1, t0, dur, x=960, s=.8, riders=True, fairy=True):
    def f(c, t):
        bg(c, t); k = ease(K(t, t0, dur)); y = lerp(y0, y1, k) + 12 * math.sin(t * 2)
        udti_palki(c, x, y, s, t, 'back')
        if riders:
            actor(c, x - 110 * s, y, .55 * s / .8, MUNIYA_NEW, t, face=.3, mouth='open' if k > 0 else 'smile', arms=('hat', 'down'))
            actor(c, x + 120 * s, y, .72 * s / .8, SARLA, t, face=-.2, eyes='wide' if k < .5 else 'dot', mouth='o' if k < .5 else 'smile')
        udti_palki(c, x, y, s, t, 'front')
        if fairy: pari(c, x + 520 * s, y - 120 * s, .6 * s / .8, t, face=-.3, arms=('down', 'hat'))
    return f
S(tpk - .2, palace_night, Fn(palki_shot(lambda c, t: None, 930, 930, 0, 1, riders=False, fairy=False)), after=burst(tpk + .1, 960, 900, 1.4, 600))
tb4 = T('मुनिया और दादी उस पर')
S(tb4 - .2, Fn(palki_shot(palace_night, 930, 520, tb4 + 1.0, 4.0)).draw)
S(T('नीचे पहाड़ छोटे होते') - .2, Fn(palki_shot(sky_ride('sky', rainbow_=True), 640, 600, 0, 1)).draw, push=(1.0, 1.06))
S(T('परीलोक में बादलों के महल') - .2, lok, push=(1.0, 1.08), focus=(960, 500))
S(T('सबने मुनिया का स्वागत') - .2, lok, X(MUNIYA_NEW, 760, 1000, .62, face=.4, mouth='open', eyes='closed'), X(SARLA, 520, 1000, .85, face=.4),
  P(1250, 1000, .8, face=-.3, arms=('present', 'gesture')), after=lambda c, t: tara_mithai(c, 1000, 960, 1.0))
tl = T('जाते जाते परी ने मुनिया')
S(tl - .2, lok, X(MUNIYA_NEW, 760, 1000, .66, face=.4, eyes='wide', mouth='o', arms=('present', 'present')), P(1180, 1000, .82, face=-.3, arms=('present', 'gesture')),
  after=lambda c, t: him_locket(c, lerp(1020, 880, ease(K(t, tl + .8, 1.5))), 640, 1.4, t, .8), push=(1.0, 1.15), focus=(960, 620))
S(T('परी बोली, जब भी तुम किसी') - .2, lok, P(960, 1300, 1.3, face=0, talk=[sp('जब भी तुम किसी', 'हिमकण चमकेगा')]),
  after=lambda c, t: him_locket(c, 1350, 360, 2.2, t, .6 + .4 * math.sin(t * 3)),
  bubbles=[B('मदद करोगी, तो ये चमकेगा!', 900, 140, (0, 1), 'जब भी तुम किसी', 'हिमकण चमकेगा')])
tsb = T('सुबह होने से पहले')
S(tsb - .2, Fn(palki_shot(lambda c, t: barf_gaon(c, t, 'eve', home='palace'), 420, 930, tsb, 3.6, fairy=False)).draw)

# =================================================================== 5. the proud sethani's trick
VILL = lambda c, t: [actor(c, x, 1010, s_, sp_, t, face=f_, eyes='wide', mouth='o', phase=x * .01) for x, s_, sp_, f_ in
                     ((1150, .85, FARMER, -.4), (1380, .82, WOMAN, -.4), (1600, .6, BOY, -.4), (1780, .86, OLD_MAN, -.5))]
t5 = CH('घमंडी सेठानी की चाल') + 1.4
S(t5, palace_day, after=VILL)
S(T('ये ख़बर रत्ना सेठानी तक') - .2, hv, X(RATNA, 960, 1330, 1.4, face=.1, brow=-1, brow_tilt=1, mouth='flat', arms=('hip', 'hip')),
  after=many(lambda c, t: smoke_ears(c, 960, 1330, 1.4, t, .1), lambda c, t: red_face(c, 960, 1330, 1.4, .8, .1)))
S(T('उसने मुनिया से पूरी बात') - .2, hv, X(MUNIYA_NEW, 720, GROUND, .64, face=.4, talk=[sp('उसने मुनिया से पूरी बात', 'उगलवा ली')], locket=.4),
  X(RATNA, 1230, GROUND, .92, face=-.4, mouth='smirk', arms=('chin', 'hip')))
S(T('और सोचा, अगर एक शॉल') - .2, hv, X(RATNA, 620, 1330, 1.35, face=.3, mouth=None, eyes='half', arms=('chin', 'hip'), talk=[sp('अगर एक शॉल से', 'सोने का महल मिलेगा')]),
  after=thought(1400, 420, 260, gold_palace(1400, 420)), bubbles=[B('मुझे सोने का महल!', 620, 140, (0, 1), 'तो मुझे तो सोने', 'सोने का महल मिलेगा')])
tsh = T('उसी शाम, सेठानी की खिड़की')
S(tsh - .2, hin, X(RATNA, 700, GROUND, .9, face=.4, eyes='wide', mouth='smirk'), Bd(1520, 620, .8, face=-1), push=(1.0, 1.08))
tc = T('पर सेठानी ने उसे शॉल')
S(tc - .2, hin, X(RATNA, 760, GROUND, .9, face=.4, mouth='smirk', arms=('down', 'present')), Fn(lambda c, t: pinjra(c, 1180, 1000, .9, t)), push=(1.0, 1.08))
S(T('और बोली, चल चिड़िया') - .2, hin, X(RATNA, 700, 1330, 1.35, face=.3, brow=-1, arms=('hip', 'gesture'), talk=[sp('चल चिड़िया, जल्दी', 'सोने का महल दे')]),
  Fn(lambda c, t: pinjra(c, 1400, 1000, 1.3, t)), bubbles=[B('जल्दी सोने का महल दे!', 760, 140, (0, 1), 'चल चिड़िया, जल्दी', 'सोने का महल दे')])
tch = T('चिड़िया चमकी, और बर्फ़')
S(tch - .2, hin, X(RATNA, 600, GROUND, .9, face=.4, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat')),
  Fn(lambda c, t: pinjra(c, 1250, 1000, .9, t, bird=t < tch + .9, glow=True)), P(1250, GROUND, .82, face=-.3, appear=tch + .9), after=burst(tch + .2, 1250, 800, 1.6, 600))
S(T('परी ने गंभीर हो कर कहा') - .2, hin, P(1100, 1300, 1.3, face=-.2, mouth=None, brow=-1, talk=[sp('सेठानी, जिसका दिल', 'घर भी ठंडा हो जाता है')], arms=('down', 'hat')),
  bubbles=[B('जिसका दिल ठंडा, उसका घर भी ठंडा!', 960, 140, (0, 1), 'सेठानी, जिसका दिल', 'घर भी ठंडा हो जाता है')])
tf = T('अगले ही पल, सेठानी की')
S(tf - .2, lambda c, t: haveli_snow(c, t, ease(K(t, tf, 1.4))), after=burst(tf, 960, 450, 1.6, 900), push=(1.0, 1.06))
S(T('सोने का हार बर्फ़ की माला') - .2, hin_frozen, X(RATNA, 960, 1330, 1.4, face=.1, eyes='wide', mouth='o', brow=1, arms=('chin', 'chin'), haar=True, shiver=True))
S(T('लड्डू बर्फ़ के गोले') - .2, hin_frozen, X(RATNA, 700, GROUND, .9, face=.4, eyes='wide', mouth='o', haar=True, shiver=True),
  after=lambda c, t: (oval(c, 1080, 940, 1380, 990, '#D8D8DE', 4), [barf_gola(c, 1170 + 60 * (k % 3), 930 - 50 * (k // 3), 1.2) for k in range(5)]))
S(T('सेठानी की नाक पर एक') - .2, hin_frozen, X(RATNA, 960, 1330, 1.4, face=0, eyes='closed', mouth='flat', haar=True, icicle=True, shiver=True), push=(1.0, 1.06), focus=(960, 650))
tsn = T('वो आ आ आ छी')
S(tsn - .2, hin_frozen, X(RATNA, 960, GROUND, .95, face=0, eyes='closed', mouth='open', haar=True, icicle=True, drop=(T('धप्प से बैठ गई') - .2, 140), arms=('hat', 'hat')),
  after=many(lambda c, t: sneeze_burst(c, 960, GROUND, .95, t, T('छी करके छींकी')), pop(T('छी करके छींकी'), 'आ...छी!', 960, 200, 110, '#3A8ADA', 1.4),
             pop(T('धप्प से बैठ गई'), 'धप्प!', 1300, 700, 110, '#D94F4A', 1.6)))

# =================================================================== 6. the warmest heart
t6 = CH('सबसे गरम दिल') + 1.4
S(t6, hin_frozen_night, X(RATNA, 960, GROUND, .95, face=0, eyes='half', mouth='flat', icicle=True, shiver=True, arms=('chin', 'chin')), push=(1.0, 1.08))
tm = T('सुबह, वो सिर झुकाए')
S(tm - .2, palace_day, X(RATNA, 900, GROUND, .9, face=-.4, eyes='half', mouth='flat', icicle=True, shiver=True, move=(tm, tm + 4, 1700, 900), arms=('chin', 'chin')))
S(T('मुनिया ने उसे देखा') - .2, palace_day, X(MUNIYA_NEW, 640, GROUND, .64, face=.4, mouth=None, arms=('down', 'present'), locket=.4,
  talk=[sp('आइए सेठानी जी', 'यहाँ गरम है')]), X(RATNA, 1050, GROUND, .9, face=-.4, eyes='half', icicle=True, shiver=True), push=(1.0, 1.15), focus=(800, 650),
  bubbles=[B('आइए, अंदर आइए!', 760, 220, (-.1, 1), 'आइए सेठानी जी', 'यहाँ गरम है')])
S(T('मुनिया ने उसे नरम रज़ाई') - .2, mahal, X(MUNIYA_NEW, 620, GROUND, .62, face=.4, arms=('present', 'present'), mouth='smile', locket=.4),
  Fn(lambda c, t: wrapped(c, 1150, GROUND, .9, RATNA, t, n=3, face=-.3, eyes='half')), after=lambda c, t: kheer_katora(c, 860, 1000, 1.0, t))
S(T('सेठानी की आँखों में आँसू') - .2, mahal, X(RATNA, 960, 1330, 1.4, face=0, tear=True, mouth=None, talk=[sp('मुनिया, मैंने तुम्हें', 'मुझे माफ़ कर दो')], arms=('chin', 'chin')),
  bubbles=[B('मुझे माफ़ कर दो.', 960, 140, (0, 1), 'मुनिया, मैंने तुम्हें', 'मुझे माफ़ कर दो')])
tlk = T('तभी मुनिया का हिमकण')
S(tlk - .2, mahal, X(MUNIYA_NEW, 960, 1250, 1.45, face=.1, eyes='wide', mouth='o', locket=lambda t: min(1.0, .3 + .7 * K(t, tlk + .3, 2.0))), push=(1.0, 1.05),
  after=burst(tlk + 1.2, 960, 650, 1.6, 600))
tpa = T('बर्फ़ की परी फिर से आई')
S(tpa - .2, mahal, X(MUNIYA_NEW, 540, GROUND, .62, face=.4, locket=1.0), X(RATNA, 820, GROUND, .9, face=.4, eyes='wide', mouth='o'),
  P(1320, GROUND, .82, face=-.3, appear=tpa + .3, mouth='smile'), after=burst(tpa, 1320, 650, 1.2, 400))
S(T('आज तुम्हारा दिल पिघल') - .2, mahal, P(960, 1300, 1.3, face=0, talk=[sp('आज तुम्हारा दिल पिघल', 'भी पिघल जाएगी')], arms=('down', 'hat')),
  after=lambda c, t: heart_icon(c, 1380, 400, 3.0 + .2 * math.sin(t * 6)), bubbles=[B('दिल पिघला, तो हवेली भी!', 900, 140, (0, 1), 'आज तुम्हारा दिल पिघल', 'भी पिघल जाएगी')])
tun = T('सेठानी की हवेली फिर से')
S(tun - .2, lambda c, t: haveli_snow(c, t, 1 - ease(K(t, tun + .2, 2.0))), after=burst(tun, 960, 450, 1.8, 900), push=(1.0, 1.05))
S(T('पर अब सेठानी पहले जैसी') - .2, hv, X(RATNA_KIND, 960, 1330, 1.4, face=.1, mouth='smile', eyes='closed', arms=('present', 'present')),
  after=lambda c, t: heart_icon(c, 1350, 420, 2.4 + .2 * math.sin(t * 6)))
S(T('उस सर्दी उसने, गाँव के') - .2, hv, X(RATNA_KIND, 700, GROUND, .9, face=.4, mouth='smile', arms=('present', 'present')),
  X(BOY, 1150, GROUND, .6, face=-.4, mouth='open', eyes='closed'), X(WOMAN, 1400, GROUND, .86, face=-.4, mouth='smile'), X(GIRL, 1620, GROUND, .58, face=-.4, mouth='smile'),
  after=many(lambda c, t: razai_stack(c, 380, 1010, .8, n=7), lambda c, t: razai(c, 920, 700, w=200, h=120, col='#5AB4E8')))
S(T('और हर शाम, उसकी हवेली') - .2, hin, X(RATNA_KIND, 1350, GROUND, .9, face=-.4, mouth='smile', arms=('down', 'present')),
  X(BOY, 560, GROUND, .6, face=.4, mouth='open', eyes='closed'), X(MUNIYA_NEW, 800, GROUND, .6, face=.4, mouth='smile'), X(GIRL, 1040, GROUND, .58, face=.3, mouth='smile'),
  after=many(*[(lambda xx: (lambda c, t: kheer_katora(c, xx, GROUND - 190, .55, t)))(xx) for xx in (630, 870, 1110)]))
S(T('तो बच्चो, इस कहानी की सीख') - .2, palace_night, X(MUNIYA_NEW, 820, GROUND, .62, face=.4, mouth='smile', locket=1.0), P(1180, GROUND, .8, face=-.3),
  after=lambda c, t: heart_icon(c, 1000, 400, 2.6 + .2 * math.sin(t * 6)))
S(T('जो दूसरों के साथ बाँटता') - .2, mahal, X(MUNIYA_NEW, 800, GROUND, .62, face=.5, arms=('down', 'present'), mouth='smile'), Bd(1060, 990, .9),
  after=lambda c, t: (roti(c, 925, GROUND - 330 * .62 + 10, .5), sparkles_around(c, t, 960, 700, 300, 200, n=10, col='#FFE45A', size=18)))
S(T('अब तुम बताओ') - .2, palace_night, P(960, 1300, 1.3, face=0, talk=[sp('अब तुम बताओ', 'ज़रूर बताना')], arms=('down', 'gesture')))
S(T('ऐसी ही और कहानियों') - .2, palace_night, X(SARLA, 560, GROUND, .82, face=.4, mouth='smile'), X(MUNIYA_NEW, 820, GROUND, .62, face=.4, mouth='smile', arms=('down', 'hat')),
  P(1180, GROUND, .8, face=-.3, arms=('down', 'hat')), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('आज की कहानी है') + .6, CH('बर्फ़ीला गाँव') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#0E1838', 150 * a, blur=80))
        dtext(c, 'जादुई परी कथा', 960, 360, 56, SERIF, '#BFEFFF', 'center', 255 * a, wght=700)
        dtext(c, 'बर्फ़ की', 960, 545, 150, SERIF, '#FFFFFF', 'center', 255 * a, wght=700)
        dtext(c, 'परी', 960, 735, 200, SERIF, '#7AD0FF', 'center', 255 * a, wght=700)
    statement(c, t, T('ये कहानी किस्सा-कोठरी') + .3, T('गाँव के ऊपर, एक बहुत') - .3, 'किस्सा-कोठरी की अपनी परी कथा', y=200, size=64)
    statement(c, t, T('गाँव के ऊपर, एक बहुत') + 1.0, T('उसके पास सोने के गहने') - .3, 'रत्ना सेठानी', y=200, size=70)
    statement(c, t, T('तो बच्चो, इस कहानी की सीख') + .2, T('जो दूसरों के साथ बाँटता') - .3, 'सच्ची गर्मी दयालु दिल में होती है', y=200, size=60)
    statement(c, t, T('जो दूसरों के साथ बाँटता') + .2, T('अब तुम बताओ') - .3, 'जो बाँटता है, जादू उसी के घर आता है', y=200, size=58)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'तुम कौन सा वरदान माँगोगे?', sub='कमेंट में बताना', y=200, size=64)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('मुनिया और दादी उस पर'), T('परीलोक में बादलों के महल'))],
                  hits=[T('और चिड़िया की जगह खड़ी') + .1, T('देखते ही देखते') + .3, T('अगले ही पल, सेठानी की') + .1],
                  drops=[(T('परी मुस्कुराई और बोली, डरो') - .2, T('परी मुस्कुराई और बोली, डरो') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
