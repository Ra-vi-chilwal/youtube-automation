"""तारों की सीढ़ी — Kissa-Kothri's own परी कथा (fairy-tale day 2), told by दादी to three kids (frame story). 100% cartoon (tools/cartoon.py)."""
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
    'तारे गिनने वाली गुनगुन': 'चाँदपुर की गुनगुन', 'टूटा हुआ तारा': 'एक दीया, एक लोरी', 'तारों की सीढ़ी': 'टिन! टन!',
    'दो पिटारे': 'बड़ा या छोटा?', 'चमेली चाची की नकल': 'ये मेरा है!', 'सबसे चमकीला दिल': 'टिम टिम'})

def sp(a, b=None, n=1): return (T(a), E(b or a, n))
GROUND = 1010
TP = dict(spec=TARA_PARI, tiara='star', glow_col='#FFF2A0', wing_col='#FFF6D0')
TPD = dict(spec=TARA_PARI_DIM, tiara='star', glow=False, wand=False, wing_col='#C8C8D0')
TR = dict(spec=TARA_RANI, tiara='star', glow_col='#E8D8FF', wing_col='#EEE6FF')

# ---------------------------------------------------------------- scene builder (as in 2026-12-18_barf-ki-pari)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, laugh=False, tear=False, stars=False, wet=False, hay=False, path=None, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.shiver, self.laugh = spec, x, y, s, talk, move, shiver, laugh
        self.tear, self.stars, self.wet, self.hay, self.path, self.kw = tear, stars, wet, hay, path, kw
    def draw(self, c, t):
        x, y = self.x, self.y; walking = False; kw = dict(self.kw)
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.path:      # (t0, t1, (x0,y0), (x1,y1)) climbing / sliding
            t0, t1, p0, p1 = self.path; k = K(t, t0, t1 - t0); x, y = lerp(p0[0], p1[0], ease(k)), lerp(p0[1], p1[1], ease(k)); walking = 0 < k < 1
        if self.shiver: x += 3.5 * math.sin(t * 47)
        if self.laugh:
            kw.setdefault('eyes', 'closed'); kw.setdefault('mouth', 'open'); y -= 8 * self.s * abs(math.sin(t * 9))
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **kw)
        f = kw.get('face', 0)
        if self.tear: tears(c, x, y, self.s, t, f)
        if self.stars: sticky_stars(c, x, y, self.s, t, f)
        if self.wet: drips(c, x, y - 300 * self.s, self.s, t, 6)
        if self.hay:
            hx_, hy_ = x, y + (HEAD_CY - 60) * self.s
            for k in range(5): c.drawLine(hx_ - 60 * self.s + k * 30 * self.s, hy_ - 110 * self.s, hx_ - 40 * self.s + k * 30 * self.s, hy_ - 150 * self.s, ink(5, '#E8C25A'))

class P:
    """a fairy: kind = TP (little star fairy) / TPD (dim) / TR (star queen)"""
    def __init__(self, x, y, s, kind=None, talk=(), appear=None, path=None, **kw):
        self.x, self.y, self.s, self.talk, self.appear, self.path = x, y, s, talk, appear, path; self.kw = dict(kind or TP); self.kw.update(kw)
    def draw(self, c, t):
        if self.appear is not None and t < self.appear: return
        x, y = self.x, self.y
        if self.path:
            t0, t1, p0, p1 = self.path; k = K(t, t0, t1 - t0); x, y = lerp(p0[0], p1[0], ease(k)), lerp(p0[1], p1[1], ease(k))
        pari(c, x, y, self.s, t, talk=any(a <= t <= b for a, b in self.talk), **self.kw)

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
def night(c, t): chandpur(c, t, 'night')
def night_palace(c, t): chandpur(c, t, 'night', home='palace')
def day_palace(c, t): chandpur(c, t, 'day', home='palace')
def dawn(c, t): chandpur(c, t, 'dawn', home='hut', hut_lit=False)
def day(c, t): chandpur(c, t, 'day')
def palace_grow(t0, dur=2.6):
    return lambda c, t: chandpur(c, t, 'dawn', home='palace' if t > t0 else 'hut', palace_k=ease(K(t, t0, dur)))
def nagar(c, t): tara_nagar(c, t)
def nagar_np(c, t): tara_nagar(c, t, palace=False)
def gold_room(c, t):
    mahal_andar(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFD86A', 40))
    for k in range(8): tara(c, 160 + k * 230, 80 + 30 * (k % 2), 18, '#FFE45A', glow=100, rot=t * 20 + k * 30)
def hut_in(diya_on=True, magic=False, dx=1100):
    def f(c, t):
        hut_room_night(c, t); rect(c, 240, 960, 940, 1000, '#C8A86A', 3, r=6)
        if diya_on: diya(c, dx, 1000, 1.0, t, magic=magic)
        else: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#060A20', 110))
    return f
HUT = hut_in(); HUT_DARK = hut_in(False)
def hut_glow(t0, dur=2.0):
    def f(c, t):
        hut_room_night(c, t); rect(c, 240, 960, 940, 1000, '#C8A86A', 3, r=6)
        c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFF2A0', 120 * min(1.0, max(0.0, (t - t0) / dur))))
    return f
def rich_room(c, t): house_inside(c, t, rich=True)
def sky_close(c, t):
    _grad(c, '#0E1440', '#4A4A9A', 0, 1080)
    r = random.Random(7)
    for k in range(120): c.drawCircle(r.uniform(0, 1920), r.uniform(0, 1080), r.uniform(2, 5), fp('#FFFBE0', 150 + 100 * math.sin(t * 2 + k)))
    for k in range(12): tara(c, r.uniform(80, 1840), r.uniform(60, 1000), r.uniform(14, 28), '#FFE45A', glow=120, rot=t * 15 + k * 20)
def field(c, t):
    chandpur(c, t, 'night', home=None, chameli=False)
    for k in range(14): c.drawLine(k * 140, 760 + (k % 3) * 70, k * 140 + 40, 720 + (k % 3) * 70, ink(5, '#6A8A4A'))
def falling_star(t0, x1=1150, y1=930, dur=1.6):
    def f(c, t):
        k = K(t, t0, dur)
        if 0 < k < 1:
            x, y = lerp(300, x1, k), lerp(-40, y1, k * k)
            for j in range(10): twinkle(c, x - j * 30, y - j * 26 * (1 + k), 18 * (1 - j / 10), '#FFF6C8', 255 * (1 - j / 10))
            tara(c, x, y, 34, '#FFE45A', glow=200, rot=t * 300)
    return f
def pop(t0, txt, x, y, size=90, col='#D94F4A', dur=1.0):
    def f(c, t):
        if t0 <= t <= t0 + dur: dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
    return f
def many(*fs):
    def f(c, t):
        for g in fs: g(c, t)
    return f
def burst(t0, x, y, dur=1.6, r=600): return lambda c, t: magic_burst(c, t, t0, x, y, dur, r, col='#FFE45A')
def stairs(k0=1.0, kt=None, dur=3.0, chime=None, slide=None, x0=760, y0=930, x1=1560, y1=60):
    def f(c, t):
        k = ease(K(t, kt, dur)) if kt is not None else k0
        ch = chime(t) if callable(chime) else chime
        sl = (ease(K(t, slide, .8)) if slide is not None else 0.0)
        taron_ki_seedhi(c, x0, y0, x1, y1, t, k=k, chime=ch, slide=sl)
    return f
def thought(x, y, r, inner, tail=(-1, 1)):
    def f(c, t):
        circ(c, x, y, r, '#FFFDF6', 6); circ(c, x + tail[0] * (r + 40), y + tail[1] * (r + 30), 26, '#FFFDF6', 4); circ(c, x + tail[0] * (r + 80), y + tail[1] * (r + 70), 15, '#FFFDF6', 3)
        c.save(); c.clipPath(skia.Path().addCircle(x, y, r - 6), doAntiAlias=True); c.translate(x, y); c.scale(r * 2.2 / 1920, r * 2.2 / 1920); c.translate(-960, -540); inner(c, t); c.restore()
    return f
def treasure(c, t):
    chandpur(c, t, 'night', home='palace')
    for k in range(8): coin(c, 700 + k * 70, 900 - 20 * (k % 3), 1.2) if 'coin' in globals() else None
def count_pops(t0):
    return many(pop(t0, 'एक!', 600, 260, 90, '#FFE45A', .9), pop(t0 + .6, 'दो!', 960, 200, 90, '#FFE45A', .9),
                pop(t0 + 1.2, 'तीन!', 1320, 260, 90, '#FFE45A', .9), pop(t0 + 2.2, 'हज़ार!', 960, 330, 120, '#FFFFFF', 1.4))
VILL = lambda c, t: [actor(c, x, 1010, s_, sp_, t, face=f_, eyes='wide', mouth='open', phase=x * .01) for x, s_, sp_, f_ in
                     ((1150, .85, FARMER, -.4), (1380, .82, WOMAN, -.4), (1600, .6, BOY, -.4), (1780, .86, OLD_MAN, -.5))]

# =================================================================== cold open (the most exciting moment) + दादी's frame
ts0 = T('अचानक आसमान से, चमकते')
S(0, night, push=(1.0, 1.08), focus=(960, 500))
S(ts0 - .2, night, Fn(stairs(kt=ts0 + .3, dur=4.5)), push=(1.0, 1.04))
tdoor = T('वो सीढ़ी सीधी, एक छोटी')
S(tdoor - .2, night, Fn(stairs()), push=(1.0, 1.25), focus=(620, 760))
tf0 = T('नन्ही गुनगुन ने डरते')
S(tf0 - .2, night, Fn(stairs(chime=lambda t: 0 if t > T('और सीढ़ी बजी, टिन') else None)),
  X(GUNGUN, 760, 1010, .6, face=.4, eyes='wide', mouth='o', path=(tf0 + .8, tf0 + 2.2, (640, 1010), (760, 930))),
  after=pop(T('और सीढ़ी बजी, टिन'), 'टिन!', 900, 650, 120, '#FFE45A', 1.4), push=(1.0, 1.12), focus=(760, 760))
tk = T('दादी के आँगन में बैठे')
S(T('सर्दी की उस रात') - .2, lambda c, t: dadi_frame(c, t, kids_talk=sp('एक साथ चिल्लाए, फिर', 'क्या हुआ दादी')[0] <= t <= E('क्या हुआ दादी')), push=(1.0, 1.06),
  bubbles=[B('फिर क्या हुआ दादी?', 700, 250, (0, 1), 'एक साथ चिल्लाए, फिर', 'क्या हुआ दादी')])
S(T('दादी मुस्कुराईं, और आसमान') - .2, lambda c, t: dadi_frame(c, t, talk=T('सुनो बच्चो, तारों') <= t <= E('सीढ़ी की कहानी'), point=True), push=(1.0, 1.1), focus=(1100, 500))

# =================================================================== 1. Gungun who counts stars
t1 = CH('तारे गिनने वाली गुनगुन') + 1.4
S(t1, lambda c, t: dadi_frame(c, t, talk=True), push=(1.06, 1.0), focus=(960, 600))
S(T('बहुत पुरानी बात है') - .2, night, push=(1.0, 1.1), focus=(960, 500))
tw = T('उस गाँव की एक टूटी')
S(tw - .2, night, X(GUNGUN_MAA, 760, GROUND, .86, face=-.4, move=(tw, tw + 3.5, 1300, 760)), X(GUNGUN, 950, GROUND, .6, face=-.4, move=(tw + .2, tw + 3.7, 1500, 950)))
S(T('माँ मिट्टी के दीये') - .2, HUT, X(GUNGUN_MAA, 760, GROUND, .86, face=.4, arms=('hold', 'hold'), mouth='smile'),
  after=lambda c, t: [diya(c, 840 + k * 120, 1000, .8, t, lit=False) for k in range(4)], push=(1.0, 1.08), focus=(900, 800))
S(T('घर में बस एक ही दीया') - .2, HUT, X(GUNGUN, 700, GROUND, .6, face=.4, mouth='flat'), X(GUNGUN_MAA, 1350, GROUND, .86, face=-.4, mouth='flat'),
  after=lambda c, t: (oval(c, 900, 985, 1020, 1005, '#D8D8DE', 3)), push=(1.0, 1.1), focus=(1000, 800))
S(T('पर गुनगुन कभी उदास') - .2, sky_close, X(GUNGUN, 960, 1250, 1.45, face=.1, mouth='open', eyes='wide', arms=('hat', 'down')), push=(1.0, 1.05))
tcount = T('एक, दो, तीन, सौ')
S(T('हर रात वो छत पर') - .2, sky_close, X(GUNGUN, 960, 1250, 1.45, face=.1, mouth=None, talk=[sp('एक, दो, तीन, सौ', 'हज़ार')], arms=('hat', 'down')),
  after=count_pops(tcount), push=(1.05, 1.0))
S(T('ये कहानी किस्सा-कोठरी') - .2, lambda c, t: dadi_frame(c, t, talk=True, point=True), push=(1.0, 1.04))
S(T('गुनगुन के पड़ोस में') - .2, night, X(CHAMELI, 1500, GROUND, .92, face=-.3, mouth='smirk', eyes='half', arms=('hip', 'hip')), push=(1.0, 1.2), focus=(1400, 650))
S(T('चाची के पास ढेर सारे') - .2, rich_room, X(CHAMELI, 960, 1330, 1.4, face=.1, mouth='smirk', eyes='half', arms=('chin', 'hip')),
  after=many(lambda c, t: gold_haar(c, 1420, 740, 1.2, t), lambda c, t: sparkles_around(c, t, 960, 600, 300, 200, n=8, col='#FFE45A', size=18)))
S(T('वो गुनगुन को देख कर') - .2, night, X(GUNGUN, 640, GROUND, .6, face=.4, mouth='flat', eyes='half'),
  X(CHAMELI, 1200, GROUND, .92, face=-.4, laugh=True, talk=[sp('अरे पगली, तारे', 'पेट नहीं भरता')], arms=('hip', 'gesture')),
  bubbles=[B('तारे गिनने से पेट नहीं भरता!', 1150, 250, (0, 1), 'अरे पगली, तारे', 'पेट नहीं भरता')])

# =================================================================== 2. the fallen star
t2 = CH('टूटा हुआ तारा') + 1.4
tfall = T('कि एक छोटा सा तारा')
S(t2, sky_close, X(GUNGUN, 960, 1250, 1.45, face=.1, mouth=None, talk=[(t2, tfall)], arms=('hat', 'down')), push=(1.0, 1.05))
S(tfall - .2, field, X(GUNGUN, 560, GROUND, .6, face=.4, eyes='wide', mouth='o'), after=falling_star(tfall + .3, 1250, 960, 2.2))
tg = T('गुनगुन दौड़ कर गई')
S(T('वो सीधा गुनगुन के खेत') - .2, field, X(GUNGUN, 560, GROUND, .6, face=.4, eyes='wide', mouth='o'),
  after=many(pop(T('धप्प से आ गिरा') + .1, 'धप्प!', 1250, 650, 110, '#FFE45A', 1.4), lambda c, t: tara(c, 1250, 960, 40, '#C8C090', glow=60)))
S(tg - .2, field, X(GUNGUN, 1000, GROUND, .6, face=.4, move=(tg, tg + 2.2, 560, 1000)), Fn(lambda c, t: tara(c, 1250, 960, 40, '#C8C090', glow=60)))
tsee = T('वहाँ एक नन्ही सी परी')
S(tsee - .2, field, P(960, 1300, 1.2, TPD, hover=False, eyes='closed', mouth='flat'), push=(1.0, 1.08), focus=(960, 500))
S(T('पर उसकी रोशनी बुझ गई') - .2, field, X(GUNGUN, 700, GROUND, .62, face=.4, mouth='o', eyes='wide'), X(TARA_PARI_DIM, 1080, GROUND, .5, face=-.3, eyes='closed', mouth='flat', tear=True))
S(T('गुनगुन ने पूछा, तुम कौन') - .2, field, X(GUNGUN, 700, GROUND, .62, face=.4, talk=[sp('तुम कौन हो, और', 'रो क्यों रही हो')], arms=('down', 'present')),
  X(TARA_PARI_DIM, 1080, GROUND, .5, face=-.3, eyes='closed', mouth='flat', tear=True),
  bubbles=[B('तुम कौन हो?', 700, 300, (0, 1), 'तुम कौन हो, और', 'रो क्यों रही हो')])
S(T('नन्ही परी बोली, मैं तारा') - .2, field, P(960, 1300, 1.2, TPD, hover=False, mouth=None, talk=[sp('मैं तारा परी हूँ', 'घर कैसे जाऊँगी')]),
  bubbles=[B('मैं तारा परी हूँ.', 960, 130, (0, 1), 'मैं तारा परी हूँ')])
S(T('खेलते खेलते आसमान से') - .2, field, P(700, 1300, 1.2, TPD, hover=False, mouth=None, talk=[sp('खेलते खेलते आसमान से', 'घर कैसे जाऊँगी')]),
  after=thought(1400, 380, 250, lambda c, t: (sky_close(c, t), pari(c, 960, 900 + ((t * 300) % 500), .9, t, **TP))))
tin = T('गुनगुन उसे झोपड़ी में')
S(tin - .2, HUT_DARK, X(GUNGUN, 800, GROUND, .62, face=.4, mouth='smile', arms=('hold', 'hold')), X(TARA_PARI_DIM, 1000, GROUND, .5, face=-.3, eyes='half', mouth='flat'))
tdiya = T('उसने अपना इकलौता दीया')
S(tdiya - .2, HUT, X(GUNGUN, 760, GROUND, .62, face=.4, arms=('down', 'present'), mouth='smile'), X(TARA_PARI_DIM, 1250, GROUND, .5, face=-.3, eyes='wide', mouth='o'),
  push=(1.0, 1.15), focus=(1050, 800))
S(T('और अपनी चुन्नी उसे') - .2, HUT, X(GUNGUN, 760, GROUND, .62, face=.4, mouth='smile'),
  Fn(lambda c, t: (actor(c, 1250, GROUND, .5, TARA_PARI_DIM, t, face=-.3, eyes='half', mouth='smile'),
                   razai(c, 1250, GROUND - 260 * .5, w=150, h=130, col='#E8A040'))), push=(1.0, 1.12), focus=(1050, 800))
S(T('माँ बोलीं, गुनगुन, दीया') - .2, HUT, X(GUNGUN, 760, GROUND, .62, face=.5), X(GUNGUN_MAA, 1500, GROUND, .86, face=-.4, arms=('down', 'gesture'),
  talk=[sp('गुनगुन, दीया दे दिया', 'अँधेरे में रहेंगे')]), bubbles=[B('हम अँधेरे में रहेंगे!', 1450, 300, (0, 1), 'गुनगुन, दीया दे दिया', 'अँधेरे में रहेंगे')])
S(T('गुनगुन बोली, माँ, हम') - .2, HUT, X(GUNGUN, 960, 1250, 1.45, face=.1, mouth=None, arms=('chin', 'down'), talk=[sp('माँ, हम तो अँधेरे', 'घर जाना है')]),
  bubbles=[B('इसे अपने घर जाना है.', 960, 140, (0, 1), 'माँ, हम तो अँधेरे', 'घर जाना है')], push=(1.0, 1.04))
tl = T('फिर गुनगुन ने एक प्यारी')
S(tl - .2, HUT, X(GUNGUN, 760, GROUND, .62, face=.4, eyes='closed', mouth='open'), X(TARA_PARI_DIM, 1250, GROUND, .5, face=-.3, eyes='closed', mouth='smile'),
  after=lambda c, t: singing_notes(c, t, 860, 560, n=4, col='#FFE45A'))
tlo = T('दीये की लौ धीरे धीरे')
def glowing_up(c, t):
    k = ease(K(t, tlo + .5, 4.0))
    for j in range(6):
        ph = (t * .8 + j / 6) % 1; twinkle(c, lerp(1160, 1250, ph), lerp(900, 760, ph), 16, '#FFE45A', 255 * (1 - ph))
    if k > .5: pari(c, 1250, GROUND, .5, t, a=1.0, **TP)
    else: actor(c, 1250, GROUND, .5, TARA_PARI_DIM, t, face=-.3, eyes='half')
    if .4 < k < .6: magic_burst(c, t, tlo + 2.2, 1250, 860, 1.0, 300)
S(tlo - .2, HUT, X(GUNGUN, 760, GROUND, .62, face=.4, eyes='wide', mouth='o'), Fn(glowing_up), push=(1.0, 1.1), focus=(1050, 750))

# =================================================================== 3. the staircase of stars
t3 = CH('तारों की सीढ़ी') + 1.4
S(T('आधी रात को, तारा परी') - .2, HUT, P(1450, GROUND, .5, talk=[sp('और ज़ोर से पुकारा, माँ')]), X(GUNGUN, 760, GROUND, .62, face=.4, eyes='closed'),
  after=pop(T('और ज़ोर से पुकारा, माँ') + .4, 'माँ!', 1450, 300, 120, '#FFE45A', 1.4))
tsd = T('तभी आसमान से, चमचमाते')
S(tsd - .2, night, Fn(stairs(kt=tsd + .2, dur=3.6)), push=(1.0, 1.05))
S(T('हर सीढ़ी एक तारा थी') - .2, sky_close, Fn(lambda c, t: [tara(c, 400 + k * 280, 900 - k * 160, 80, '#FFE45A', glow=160 + 60 * math.sin(t * 4 + k), face=True, t=t) for k in range(5)]),
  after=many(pop(T('घंटी जैसी आवाज़') , 'टिन!', 600, 420, 90, '#FFFFFF', .9), pop(T('घंटी जैसी आवाज़') + 1.0, 'टन!', 1200, 300, 90, '#FFFFFF', .9)))
S(T('तारा परी ने गुनगुन का हाथ') - .2, night, Fn(stairs()), X(GUNGUN, 560, GROUND, .6, face=.4, eyes='wide', mouth='smile'),
  P(760, GROUND, .5, talk=[sp('चलो गुनगुन, मेरे साथ', 'ऊपर चलो')], face=-.3, arms=('present', 'hat')),
  bubbles=[B('चलो, ऊपर चलो!', 760, 300, (0, 1), 'चलो गुनगुन, मेरे साथ', 'ऊपर चलो')], push=(1.0, 1.15), focus=(700, 700))
tc1 = T('गुनगुन ने पहली सीढ़ी पर पैर रखा, टिन')
p0 = step_xy(760, 930, 1560, 60, 0); p1 = step_xy(760, 930, 1560, 60, 1); p5 = step_xy(760, 930, 1560, 60, 6)
S(tc1 - .2, night, Fn(stairs(chime=lambda t: 1 if t > T('दूसरी पर, टन') else (0 if t > tc1 + .8 else None))),
  X(GUNGUN, 0, 0, .6, face=.4, mouth='open', path=(tc1 + .3, T('दूसरी पर, टन') + .3, (640, 1010), p1)),
  P(0, 0, .5, path=(tc1 + .3, T('दूसरी पर, टन') + .3, (820, 980), (p1[0] + 160, p1[1] - 40))),
  after=many(pop(tc1 + 1.0, 'टिन!', 980, 620, 100, '#FFE45A', 1.0), pop(T('दूसरी पर, टन'), 'टन!', 1080, 520, 100, '#FFE45A', 1.0)), push=(1.0, 1.08), focus=(800, 760))
tup = T('और देखते ही देखते, दोनों')
S(tup - .2, Fn(lambda c, t: (sky_close(c, t), taron_ki_seedhi(c, 300, 1200, 1700, -100, t, n=10))).draw,
  X(GUNGUN, 0, 0, .55, face=.4, mouth='open', path=(tup, tup + 4, (500, 1060), (1300, 260))), P(0, 0, .45, path=(tup, tup + 4, (640, 1020), (1440, 220))))
S(T('वहाँ तारों का एक नगर') - .2, nagar, push=(1.0, 1.08), focus=(960, 500))
S(T('चाँदी के रास्ते थे') - .2, nagar, X(GUNGUN, 760, 1010, .6, face=.4, eyes='wide', mouth='o'), P(1020, 1010, .5, face=-.2), push=(1.0, 1.05))
S(T('मुस्कुराता हुआ चाँद मामा') - .2, nagar, push=(1.0, 1.5), focus=(1600, 260))
tq = T('एक बड़े से महल में')
S(tq - .2, gold_room, P(1250, GROUND, .85, TR, face=-.3, arms=('down', 'down')), X(GUNGUN, 620, GROUND, .6, face=.4, eyes='wide', mouth='o'), P(850, GROUND, .5, face=.3))
S(T('उन्होंने अपनी बेटी को गले') - .2, gold_room, P(1100, GROUND, .85, TR, face=-.3, arms=('hold', 'hold'), mouth='smile', eyes='closed'), P(980, GROUND, .5, face=.3, eyes='closed'),
  after=lambda c, t: heart_icon(c, 1040, 420, 2.4 + .2 * math.sin(t * 6)))
S(T('और गुनगुन से बोलीं, तुमने') - .2, gold_room, X(GUNGUN, 640, GROUND, .62, face=.4, mouth='smile'),
  P(1250, GROUND, .85, TR, face=-.3, talk=[sp('तुमने अपना इकलौता दीया दे कर', 'क्या चाहिए')], arms=('down', 'gesture')),
  bubbles=[B('माँगो, क्या चाहिए?', 1200, 180, (.2, 1), 'माँगो, क्या चाहिए')])

# =================================================================== 4. two boxes
t4 = CH('दो पिटारे') + 1.4
BOXES = lambda big_lid=0, small_glow=False, taken=False: (lambda c, t: (pitara(c, 760, 1000, 1.0, t, 'big', lid=big_lid), None if taken else pitara(c, 1160, 1000, 1.0, t, 'small', glow=small_glow)))
S(T('तारा रानी ने दो पिटारे') - .2, gold_room, P(1550, GROUND, .82, TR, face=-.4, arms=('down', 'present')), Fn(BOXES()), push=(1.0, 1.05))
S(T('एक बहुत बड़ा, सोने जैसा') - .2, gold_room, Fn(BOXES()), push=(1.0, 1.3), focus=(760, 850))
S(T('और एक छोटा सा, सादा') - .2, gold_room, Fn(BOXES()), push=(1.0, 1.4), focus=(1160, 900))
S(T('रानी बोलीं, इनमें से') - .2, gold_room, X(GUNGUN, 460, GROUND, .62, face=.4, eyes='wide'), Fn(BOXES()),
  P(1550, GROUND, .82, TR, face=-.4, talk=[sp('इनमें से कोई एक', 'चुन लो')], arms=('down', 'gesture')),
  bubbles=[B('कोई एक चुन लो.', 1500, 200, (.2, 1), 'इनमें से कोई एक', 'चुन लो')])
tpick = T('गुनगुन ने थोड़ा सोचा')
S(tpick - .2, gold_room, X(GUNGUN, 1400, GROUND, .62, face=-.3, arms=('chin', 'down'), mouth='flat', move=(tpick + 1.2, tpick + 2.6, 1400, 1250)), Fn(BOXES(small_glow=True)),
  after=lambda c, t: (dtext(c, '?', 1440, 520, 120, SERIF, '#7A4AC8', 'center', 255 * (1 - K(t, tpick + 1.4, .4)), wght=700)))
S(T('रानी ने पूछा, बड़ा क्यों') - .2, gold_room, X(GUNGUN, 700, GROUND, .62, face=.4, mouth='smile', arms=('present', 'present')),
  Fn(lambda c, t: pitara(c, 700, GROUND - 120, .55, t, 'small', glow=True)),
  P(1300, GROUND, .82, TR, face=-.3, talk=[sp('बड़ा क्यों नहीं लिया')]), bubbles=[B('बड़ा क्यों नहीं लिया?', 1250, 200, (.2, 1), 'बड़ा क्यों नहीं लिया')])
S(T('गुनगुन बोली, मैं छोटी हूँ') - .2, gold_room, X(GUNGUN, 960, 1250, 1.45, face=.1, mouth=None, arms=('chin', 'down'), talk=[sp('मैं छोटी हूँ, और', 'अँधेरे में न रहना पड़े')]),
  after=thought(1500, 380, 230, lambda c, t: (hut_in(True)(c, t), actor(c, 960, 1010, .9, GUNGUN_MAA, t, mouth='smile'))),
  bubbles=[B('माँ अँधेरे में न रहें.', 760, 140, (0, 1), 'माँ को कभी अँधेरे', 'अँधेरे में न रहना पड़े')], push=(1.0, 1.04))
S(T('तारा रानी की आँखें चमक') - .2, gold_room, P(960, 1300, 1.25, TR, face=0, mouth=None, talk=[sp('जिसका मन बड़ा होता है', 'ज़रूरत नहीं होती')], arms=('down', 'gesture')),
  bubbles=[B('जिसका मन बड़ा, उसे बड़ा पिटारा नहीं चाहिए!', 960, 130, (0, 1), 'जिसका मन बड़ा होता है', 'ज़रूरत नहीं होती')])
tback = T('सुबह होने से पहले')
S(tback - .2, dawn, Fn(stairs(x0=760, y0=930)), X(GUNGUN, 0, 0, .6, face=-.3, mouth='smile', path=(tback, tback + 3.5, p5, (640, 1010))),
  P(0, 0, .5, path=(tback, tback + 3.5, (p5[0] + 160, p5[1] - 40), (860, 980))))
top = T('घर पहुँच कर गुनगुन ने')
def open_box(c, t):
    k = K(t, top + 1.4, .8); pitara(c, 960, 990, 1.4, t, 'small', lid=k, glow=True)
    if k > 0:
        r = random.Random(2)
        for j in range(16):
            ph = ((t - top - 1.4) * .5 + j / 16) % 1
            tara(c, 960 + r.uniform(-1, 1) * 900 * ph, 860 - r.uniform(.2, 1) * 760 * ph, 22 * (1 - ph * .4), '#FFE45A', glow=120, rot=t * 90)
S(top - .2, HUT, X(GUNGUN, 600, GROUND, .62, face=.4, eyes='wide', mouth='o'), X(GUNGUN_MAA, 1400, GROUND, .86, face=-.4, eyes='wide', mouth='o'), Fn(open_box))
tch = T('छम छम छम! टूटी झोपड़ी')
S(tch - .2, hut_glow(tch, 1.4), X(GUNGUN, 600, GROUND, .62, face=.4, eyes='closed', mouth='open', arms=('hat', 'hat')), after=burst(tch, 960, 600, 1.8, 900))
tgr = T('तारों की रोशनी वाला, एक')
S(tgr - 1.4, palace_grow(tgr - .8, 2.8), after=burst(tgr - .8, 470, 600, 2.6, 800), push=(1.0, 1.04), focus=(700, 600))
trs = T('रसोई में खाना भर गया')
S(trs - .2, gold_room, X(GUNGUN_NEW, 560, GROUND, .62, face=.4, mouth='open', eyes='closed', arms=('hat', 'hat')),
  after=many(lambda c, t: (rect(c, 820, 930, 1420, 960, '#B8863E', 3, r=6), kheer_katora(c, 900, 930, 1.0, t), laddoo_plate(c, 1100, 930, 1.0),
                           tara_mithai(c, 1320, 930, .9)), lambda c, t: diya(c, 1650, 1000, 1.3, t, magic=True)))
S(T('जो कभी नहीं बुझता था') - .5, gold_room, Fn(lambda c, t: diya(c, 960, 900, 3.0, t, magic=True)), push=(1.0, 1.08), focus=(960, 650))
S(T('माँ ख़ुशी से रो पड़ीं') - .2, gold_room, X(GUNGUN_MAA_NEW, 960, 1330, 1.4, face=.1, mouth='smile', tear=True, arms=('chin', 'chin')), push=(1.0, 1.05))

# =================================================================== 5. Chameli copies
t5 = CH('चमेली चाची की नकल') + 1.4
S(t5, day_palace, after=VILL)
S(T('वो जल भुन कर बोलीं') - .2, rich_room, X(CHAMELI, 700, 1330, 1.35, face=.3, brow=-1, brow_tilt=1, mouth=None, arms=('hip', 'gesture'),
  talk=[sp('अगर छोटे पिटारे में', 'पूरा ख़ज़ाना होगा')]), after=many(lambda c, t: smoke_ears(c, 700, 1330, 1.35, t, .3), thought(1420, 420, 260, lambda c, t: (tara_nagar(c, t, moon=False, palace=False), pitara(c, 960, 900, 2.0, t, 'big', lid=.6)))),
  bubbles=[B('बड़े पिटारे में ख़ज़ाना!', 700, 140, (0, 1), 'अगर छोटे पिटारे में', 'पूरा ख़ज़ाना होगा')])
S(T('उस रात चाची, अपनी छत') - .2, night, X(CHAMELI, 1500, GROUND, .92, face=-.1, mouth=None, arms=('hat', 'hat'), talk=[sp('ओ तारो, जल्दी गिरो')]),
  bubbles=[B('ओ तारो, जल्दी गिरो!', 1450, 250, (0, 1), 'ओ तारो, जल्दी गिरो')], push=(1.0, 1.15), focus=(1450, 650))
tdim = T('तभी एक धुँधला सा तारा')
S(tdim - .2, night, X(CHAMELI, 1500, GROUND, .92, face=-.3, eyes='wide', mouth='o'), after=falling_star(tdim + .2, 1200, 960, 1.6))
S(T('वो तारा परी ही थी') - .2, night, X(CHAMELI, 1500, GROUND, .92, face=-.3, eyes='half', mouth='smirk'), X(TARA_PARI_DIM, 1150, GROUND, .5, face=.3, eyes='dot'),
  push=(1.0, 1.15), focus=(1320, 700))
S(T('परी ने धीमे से कहा') - .2, night, X(TARA_PARI_DIM, 1150, GROUND, .5, face=.3, mouth=None, talk=[sp('चाची, मुझे थोड़ी सी', 'रोशनी दे दो')], arms=('present', 'present')),
  X(CHAMELI, 1500, GROUND, .92, face=-.3, eyes='half'), bubbles=[B('थोड़ी सी रोशनी दे दो.', 1150, 380, (0, 1), 'चाची, मुझे थोड़ी सी', 'रोशनी दे दो')], push=(1.0, 1.1), focus=(1320, 700))
S(T('चाची ने मुँह बनाया') - .2, night, X(CHAMELI, 960, 1330, 1.4, face=-.2, brow=-1, brow_tilt=1, arms=('hip', 'gesture'), talk=[sp('रोशनी वोशनी कुछ नहीं', 'पहले सीढ़ी ला')]),
  bubbles=[B('पहले सीढ़ी ला!', 960, 140, (0, 1), 'रोशनी वोशनी कुछ नहीं', 'पहले सीढ़ी ला')], push=(1.0, 1.04))
tcs = T('फिर भी परी ने सीढ़ी')
CX0, CY0, CX1, CY1 = 1100, 930, 300, 60      # Chameli's staircase goes up to the left
cp = lambda i: step_xy(CX0, CY0, CX1, CY1, i)
S(tcs - .2, night, Fn(stairs(kt=tcs, dur=2.0, x0=CX0, y0=CY0, x1=CX1, y1=CY1)), X(CHAMELI, 1500, GROUND, .92, face=-.3, eyes='wide', mouth='smirk'), P(1250, GROUND, .5, face=.3))
tcl = T('चाची हाँफती हाँफती ऊपर')
S(tcl - .2, night, Fn(stairs(x0=CX0, y0=CY0, x1=CX1, y1=CY1)), X(CHAMELI, 0, 0, .8, face=-.4, mouth='open', eyes='half', path=(tcl, tcl + 3.5, (1300, 1010), cp(5)), sweat=1.0),
  after=pop(tcl + .8, 'हाँफ हाँफ!', 1500, 420, 80, '#FFFFFF', 1.6))
tgrab = T('बड़ा पिटारा पकड़ लिया')
S(T('और तारा रानी के महल में') - .2, gold_room, X(CHAMELI, 1150, GROUND, .9, face=-.4, mouth='open', eyes='wide', move=(T('और तारा रानी के महल में'), tgrab, 1500, 1050)),
  Fn(lambda c, t: pitara(c, 760, 1000, 1.0, t, 'big')), Fn(lambda c, t: pitara(c, 1250 if t < tgrab else 1700, 1000, 1.0, t, 'small')), P(400, GROUND, .8, TR, face=.3))
S(T('बोलीं, ये मेरा है') - .2, gold_room, X(CHAMELI, 960, 1330, 1.4, face=0, mouth=None, eyes='wide', arms=('hold', 'gesture'), talk=[sp('ये मेरा है', 'छोटा वाला भी दे दो')]),
  Fn(lambda c, t: pitara(c, 960, 1080, 1.1, t, 'big')),
  bubbles=[B('ये मेरा है! वो भी दे दो!', 960, 120, (0, 1), 'ये मेरा है', 'छोटा वाला भी दे दो')])
S(T('रानी ने कुछ नहीं कहा') - .2, gold_room, P(960, 1300, 1.25, TR, face=0, mouth='smile', eyes='half', arms=('down', 'down')), push=(1.0, 1.05))
# opening the big box halfway down
mid = cp(4)
tob = T('उन्होंने बड़ा पिटारा खोल दिया')
def chameli_mid(stars_on=False, cloud_on=None, wet=False):
    def f(c, t):
        actor(c, mid[0], mid[1], .8, CHAMELI, t, face=-.2, eyes='wide', mouth='o' if cloud_on else 'smirk', arms=('hold', 'hold'))
        if stars_on: sticky_stars(c, mid[0], mid[1], .8, t, -.2)
        if wet: drips(c, mid[0], mid[1] - 240, .8, t, 6)
        pitara(c, mid[0], mid[1] - 120, .45, t, 'big', lid=K(t, tob + .3, .6) if cloud_on is None else 1.0)
        if cloud_on: kaala_badal(c, mid[0], mid[1] - 520 - 60 * (1 - ease(K(t, cloud_on, .8))), .9, t, thunder=True)
    return f
S(T('आधी सीढ़ी उतरते ही') - .2, night, Fn(stairs(x0=CX0, y0=CY0, x1=CX1, y1=CY1)), Fn(chameli_mid()), push=(1.0, 1.2), focus=(mid[0], mid[1] - 200))
tcloud = T('गड़गड़ाता हुआ, एक काला बादल')
S(tcloud - .3, night, Fn(stairs(x0=CX0, y0=CY0, x1=CX1, y1=CY1)), Fn(chameli_mid(cloud_on=tcloud, wet=True)),
  after=pop(tcloud + .2, 'गड़ गड़!', 1200, 200, 90, '#FFE45A', 1.6), push=(1.0, 1.1), focus=(mid[0], mid[1] - 250))
tst = T('फिर ढेर सारे शरारती तारे')
S(tst - .2, night, X(CHAMELI, 960, 1330, 1.4, face=0, eyes='wide', mouth='o', stars=True, wet=True, arms=('hat', 'hat')),
  after=many(pop(T('टिम टिम करने लगे'), 'टिम टिम!', 960, 160, 100, '#FFE45A', 1.6),
             lambda c, t: [tara(c, 960 + 500 * math.cos(t * 2 + k), 520 + 300 * math.sin(t * 3 + k), 26, '#FFE45A', glow=120, rot=t * 90) for k in range(4)]))
tsl = T('तभी सीढ़ी एक फिसलपट्टी')
S(tsl - .2, night, Fn(stairs(x0=CX0, y0=CY0, x1=CX1, y1=CY1, slide=tsl + .2)),
  X(CHAMELI, 0, 0, .8, face=.3, eyes='wide', mouth='o', stars=True, arms=('hat', 'hat'), path=(T('चाची फिसलती हुई नीचे') - .4, T('भूसे के ढेर में, धप्प') - .2, mid, (1450, 1010))),
  after=many(pop(T('सर्र्र्र्र') , 'सर्र्र्र!', 900, 300, 110, '#FFFFFF', 1.8), lambda c, t: bhusa_heap(c, 1450, 1060, 1.1)))
tdh = T('भूसे के ढेर में, धप्प')
S(tdh - .2, night, Fn(lambda c, t: (bhusa_heap(c, 1150, 1010, 1.3, puff=K(t, tdh + .3, .6)), legs_out(c, 1150, 1010, 1.3, t, '#F28AC8'))),
  after=pop(tdh + .4, 'धप्प!', 1150, 450, 130, '#D94F4A', 1.8), push=(1.0, 1.08), focus=(1150, 800))

# =================================================================== 6. the brightest heart
t6 = CH('सबसे चमकीला दिल') + 1.4
S(T('सुबह पूरा गाँव, भूसे') - .2, day, Fn(lambda c, t: bhusa_heap(c, 700, 1010, 1.2)), after=VILL)
S(T('चाची भीगी हुई थीं') - .2, day, X(CHAMELI, 960, 1330, 1.4, face=0, eyes='half', mouth='flat', stars=True, wet=True, hay=True, arms=('chin', 'chin')), push=(1.0, 1.05))
S(T('सब हँसने लगे') - .2, day, Fn(lambda c, t: [actor(c, x, 1010, s_, sp_, t, face=f_, eyes='closed', mouth='open', bob=10 * abs(math.sin(t * 9 + x))) for x, s_, sp_, f_ in
                     ((300, .85, FARMER, .4), (520, .82, WOMAN, .4), (1400, .6, BOY, -.4), (1650, .86, OLD_MAN, -.5))]),
  X(CHAMELI, 960, GROUND, .92, face=0, eyes='half', mouth='flat', stars=True, hay=True), after=pop(T('सब हँसने लगे') + .2, 'हा हा हा!', 960, 250, 100, '#2E9A4A', 1.8))
tnh = T('पर गुनगुन नहीं हँसी')
S(tnh - .2, day, X(GUNGUN_NEW, 600, GROUND, .62, face=.4, mouth='flat', move=(tnh, tnh + 2.0, 300, 600)), X(CHAMELI, 1150, GROUND, .92, face=-.4, eyes='half', mouth='flat', stars=True, hay=True))
S(T('उसने अपना कंबल चाची') - .2, day, X(GUNGUN_NEW, 640, GROUND, .64, face=.4, mouth=None, arms=('down', 'present'), talk=[sp('चाची, चलिए, मेरे घर', 'गरम खाना है')]),
  Fn(lambda c, t: wrapped(c, 1150, GROUND, .9, CHAMELI, t, n=2, face=-.3, eyes='half')), Fn(lambda c, t: sticky_stars(c, 1150, GROUND, .9, t, -.3)),
  bubbles=[B('चाची, चलिए, गरम खाना है!', 700, 250, (0, 1), 'चाची, चलिए, मेरे घर', 'गरम खाना है')])
S(T('चाची की आँखों में आँसू') - .2, day, X(CHAMELI, 960, 1330, 1.4, face=0, tear=True, mouth=None, stars=True, talk=[sp('गुनगुन, मैं तुम पर', 'मुझे माफ़ कर दो')], arms=('chin', 'chin')),
  bubbles=[B('मुझे माफ़ कर दो.', 960, 140, (0, 1), 'गुनगुन, मैं तुम पर', 'मुझे माफ़ कर दो')])
tfly = T('उसी पल, चाची की नाक')
def star_flies(c, t):
    k = ease(K(t, tfly + 1.0, 2.0))
    actor(c, 960, 1330, 1.4, CHAMELI_KIND if k > .3 else CHAMELI, t, face=0, eyes='wide', mouth='o' if k < .9 else 'smile')
    hx_, hy_ = 960, 1330 + (HEAD_CY) * 1.4
    tara(c, lerp(hx_, 1500, k), lerp(hy_ + 14, -80, k), 34, '#FFE45A', glow=200, rot=t * 90)
S(tfly - .2, day, Fn(star_flies), push=(1.0, 1.04))
S(T('उस दिन से चाची बदल गईं') - .2, day_palace, X(CHAMELI_KIND, 1250, GROUND, .9, face=-.3, mouth='smile', eyes='closed'), X(GUNGUN_NEW, 900, GROUND, .62, face=.4, mouth='smile'),
  after=lambda c, t: heart_icon(c, 1080, 420, 2.4 + .2 * math.sin(t * 6)))
tdy = T('गुनगुन ने अपने जादुई दीये से')
S(tdy - .2, night_palace, X(GUNGUN_NEW, 900, GROUND, .62, face=.4, mouth='smile', arms=('down', 'present')),
  after=lambda c, t: [diya(c, 1100 + k * 160, 1000, .8, t, lit=t > tdy + .8 + k * .6, magic=True) for k in range(5)])
S(T('और चाची ने अपने गहने') - .2, day, X(CHAMELI_KIND, 700, GROUND, .9, face=.4, mouth='smile', arms=('present', 'present')),
  X(BOY, 1150, GROUND, .6, face=-.4, mouth='open', eyes='closed'), X(WOMAN, 1400, GROUND, .86, face=-.4, mouth='smile'), X(GIRL, 1620, GROUND, .58, face=-.4, mouth='smile'),
  after=many(lambda c, t: razai_stack(c, 380, 1010, .8, n=7), lambda c, t: razai(c, 920, 700, w=200, h=120, col='#5AB4E8')))
tvil = T('अब चाँदपुर की हर रात')
def village_glow(c, t):
    chandpur(c, t, 'night', home='palace')
    for k in range(9): diya(c, 120 + k * 210, 1040, .7, t, magic=True)
S(tvil - .2, village_glow, push=(1.0, 1.06))
S(T('और ऊपर से, तारा परी') - .2, Fn(lambda c, t: (village_glow(c, t), pari(c, 1500, 420, .5, t, arms=('down', ('hat', 'gesture', .5 + .5 * math.sin(t * 6))), **TP))).draw,
  push=(1.0, 1.2), focus=(1500, 300))

# =================================================================== दादी closes the frame: सीख, question, outro
S(T('कहानी ख़त्म करके दादी') - .2, lambda c, t: dadi_frame(c, t, talk=T('तो बच्चो, इस कहानी') <= t <= E('हमेशा भारी पड़ता है')), push=(1.0, 1.04))
S(T('और लालच का बड़ा पिटारा') - .2, lambda c, t: dadi_frame(c, t, talk=True, point=True), push=(1.04, 1.0))
S(T('अब तुम बताओ') - .2, nagar_np, Fn(BOXES(small_glow=True)), push=(1.0, 1.06))
S(T('ऐसी ही और कहानियों') - .2, lambda c, t: (dadi_frame(c, t, sleepy=True), pari(c, 1550, 600, .45, t, **TP)), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('सुनो बच्चो, तारों') + 1.2, CH('तारे गिनने वाली गुनगुन') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#140C48', 150 * a, blur=80))
        dtext(c, 'दादी की परी कथा', 960, 360, 56, SERIF, '#FFE45A', 'center', 255 * a, wght=700)
        dtext(c, 'तारों की', 960, 545, 150, SERIF, '#FFFFFF', 'center', 255 * a, wght=700)
        dtext(c, 'सीढ़ी', 960, 735, 200, SERIF, '#FFD23A', 'center', 255 * a, wght=700)
    statement(c, t, T('ये कहानी किस्सा-कोठरी') + .3, T('गुनगुन के पड़ोस में') - .3, 'किस्सा-कोठरी की अपनी परी कथा', y=200, size=64)
    statement(c, t, T('गुनगुन के पड़ोस में') + 1.0, T('चाची के पास ढेर सारे') - .3, 'चमेली चाची', y=200, size=70)
    statement(c, t, T('तो बच्चो, इस कहानी की सीख') + .2, T('और लालच का बड़ा पिटारा') - .3, 'सच्चे दिल से मदद करो', y=200, size=64)
    statement(c, t, T('और लालच का बड़ा पिटारा') + .2, T('अब तुम बताओ') - .3, 'लालच का पिटारा भारी पड़ता है', y=200, size=60)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'तुम कौन सा पिटारा लोगे?', sub='कमेंट में बताना', y=200, size=64)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('सर्दी की उस रात'))],
                  pulse=[(T('और देखते ही देखते, दोनों'), T('वहाँ तारों का एक नगर'))],
                  hits=[T('और सीढ़ी बजी, टिन') + .1, T('छम छम छम! टूटी झोपड़ी') + .1, T('भूसे के ढेर में, धप्प') + .3],
                  drops=[(T('तभी सीढ़ी एक फिसलपट्टी') - .2, T('तभी सीढ़ी एक फिसलपट्टी') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
