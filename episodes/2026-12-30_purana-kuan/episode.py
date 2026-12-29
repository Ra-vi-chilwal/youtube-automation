"""पुराने कुएँ का रहस्य — 100 घर, पर एक भी आईना नहीं. HORROR DAY 2 (owner 2026-12-28): an original cartoon bhoot kahani for adults,
told by a storyteller who talks to the viewer. 100% cartoon (tools/cartoon.py horror pieces). No gore, no blood, nothing shown happening to anyone."""
import sys, os, math, random
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _grad, _mist, _stars
from doc import text as dtext, SERIF
import audio as _audio
_tr = _audio.track
_audio.track = lambda *a, **k: _tr(*a, **k) * .62          # owner 2026-12-28: music lower under the voice (about -4 dB)

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'धुंधपुर': 'सौ घर, एक भी आईना नहीं', 'कमला काकी': 'टप... टप... टप...', 'गीले पैर': 'कुएँ से पीपल तक',
    'कुएँ की लोरी': 'माँ की लोरी, अपनी आवाज़', 'परात का पानी': 'सिर्फ़ एक चेहरा', 'अमावस की रात': 'झाँकना मत',
    'काकी का राज़': 'पचास साल पहले', 'आईना': 'माँ का आईना', 'सुबह': 'पलक'})

def sp(a, b=None, n=1): return (T(a), E(b or a, n))
G = 1000
CU = (960, 1280, 1.4)
HUGE = (960, 1420, 2.0)
GREEN = '#5AFF8A'

# ---------------------------------------------------------------- scene builder (as in 2026-12-29_sooni-haveli)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, path=None, shiver=False, laugh=False, tear=False, shake=False,
                 glow=None, glow_a=1.0, glow_t=None, a=1.0, fade=None, lamp=None, sweat=False, rot=0.0, beat=None, wet=False, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.path = spec, x, y, s, talk, move, path
        self.shiver, self.laugh, self.tear, self.shake, self.sweat, self.kw, self.wet = shiver, laugh, tear, shake, sweat, kw, wet
        self.glow, self.glow_a, self.glow_t, self.a, self.fade, self.lamp, self.rot, self.beat = glow, glow_a, glow_t, a, fade, lamp, rot, beat
    def pos(self, t):
        x, y = self.x, self.y; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.path:
            t0, t1, p0, p1 = self.path[:4]; k = K(t, t0, t1 - t0); x, y = lerp(p0[0], p1[0], ease(k)), lerp(p0[1], p1[1], ease(k)); walking = 0 < k < 1
        return x, y, walking
    def draw(self, c, t):
        x, y, walking = self.pos(t); kw = dict(self.kw); s = self.s
        if self.path and len(self.path) > 4:
            k = K(t, self.path[0], self.path[1] - self.path[0]); s = lerp(self.path[4], self.path[5], ease(k))
        if self.shiver or self.shake: x += (3.5 if self.shiver else 9) * math.sin(t * 47)
        if self.beat: s *= 1 + .02 * abs(math.sin(t * 7))
        if self.laugh:
            kw.setdefault('eyes', 'closed'); kw.setdefault('mouth', 'open'); y -= 8 * s * abs(math.sin(t * 9))
        talking = any(a <= t <= b for a, b in self.talk)
        a = self.a
        if self.fade: a = lerp(self.fade[2], self.fade[3], ease(K(t, self.fade[0], self.fade[1] - self.fade[0])))
        def body(cc):
            if self.rot:
                cc.save(); cc.translate(x, y); cc.rotate(self.rot); cc.translate(-x, -y)
            actor(cc, x, y, s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **kw)
            f = kw.get('face', 0)
            if self.tear: tears(cc, x, y, s, t, f)
            if self.sweat: drips(cc, x, y - 300 * s, s, t, 3)
            if self.wet:
                drips(cc, x, y - 120 * s, s, t, 5); drips(cc, x, y - 420 * s, s, t, 3)
            if self.lamp: lalten(cc, *hand_xy(x, y, s, self.lamp, 1), .55 * s / .85, t)
            if self.glow:
                ga = self.glow_a if self.glow_t is None else self.glow_a * ease(K(t, self.glow_t, .5))
                glow_eyes(cc, x, y, s, f, self.glow, ga, t=t, phase=self.x * .01)
            if self.rot: cc.restore()
        faded(c, a, body)

class Fn:
    def __init__(self, f): self.f = f
    def draw(self, c, t): self.f(c, t)

def scene(bg, *cast, bubbles=(), push=(1.0, 1.06), focus=(960, 600), after=None, before=None, quake=None):
    def draw(c, t):
        bg(c, t)
        if before: before(c, t)
        for a in cast: a.draw(c, t)
        if after: after(c, t)
    def fn(c, t, u):
        z = push[0] + (push[1] - push[0]) * ease(u)
        c.save()
        if quake:
            q = quake(t) if callable(quake) else quake
            c.translate(q * 10 * math.sin(t * 53), q * 7 * math.cos(t * 41))
        c.translate(focus[0], focus[1]); c.scale(z, z); c.translate(-focus[0], -focus[1]); draw(c, t); c.restore()
        for (txt, bx, by, tail, a, b) in bubbles: speech(c, t, a, b, txt, bx, by, tail=tail)
    return fn

SCENE_T = []
def S(t, *a, **k): SCENE_T.append(t); doc.scene(t, scene(*a, **k), paper_bg=False)
def B(txt, x, y, tail, a, b=None, extra=.6): return (txt, x, y, tail, T(a), E(b or a) + extra)
def pop(t0, txt, x, y, size=90, col='#E8E0D0', dur=1.0):
    def f(c, t):
        if t0 <= t <= t0 + dur: dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3, (t - t0) / .12 + .2), wght=700)
    return f
def many(*fs):
    def f(c, t):
        for g in fs:
            if g: g(c, t)
    return f
def thought(x, y, r, inner, tail=(-1, 1)):
    def f(c, t):
        circ(c, x, y, r, '#2A2A3A', 6); circ(c, x + tail[0] * (r + 40), y + tail[1] * (r + 30), 26, '#2A2A3A', 4); circ(c, x + tail[0] * (r + 80), y + tail[1] * (r + 70), 15, '#2A2A3A', 3)
        c.save(); c.clipPath(skia.Path().addCircle(x, y, r - 6), doAntiAlias=True); c.translate(x, y); c.scale(r * 2.2 / 1920, r * 2.2 / 1920); c.translate(-960, -540); inner(c, t); c.restore()
    return f
def cu(spec, **kw): return X(spec, CU[0], CU[1], CU[2], **kw)
def huge(spec, **kw): return X(spec, HUGE[0], HUGE[1], HUGE[2], **kw)
def flash(t0): return lambda c, t: bijli(c, t, t0, bolt=False)
def taps(t0, n=3, gap=.6, txt='टप.', y=260):
    return many(*[pop(t0 + k * gap, txt, 640 + k * 320, y + 40 * (k % 2), 100, '#9AD0E8', .7) for k in range(n)])
def fb(draw):
    """flashback look: sepia + dark edges"""
    def f(c, t):
        draw(c, t)
        c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#6A4A22', 120))
        for (x0, y0, x1, y1) in ((0, 0, 1920, 120), (0, 960, 1920, 1080), (0, 0, 160, 1080), (1760, 0, 1920, 1080)):
            c.drawRect(skia.Rect(x0, y0, x1, y1), fp('#120A04', 200, blur=60))
    return f
def fbx(spec, x, y, s, **kw):
    """an actor drawn inside a flashback (call fb() on the whole scene instead when possible)"""
    return X(spec, x, y, s, **kw)

# ---------------------------------------------------------------- sets
def gaon(mode='night', **kw): return lambda c, t: dhundhpur(c, t, mode, **kw)
def ghar(**kw): return lambda c, t: kaki_ghar(c, t, **kw)
def jhaank(**kw): return lambda c, t: kuan_jhaank2(c, t, **kw)
def dark_bg(col='#0E1216'):
    def f(c, t):
        _grad(c, col, '#030406', 0, 1080); c.drawCircle(960, 540, 600, fp('#5AFF9A', 18, blur=120))
    return f
def mirror_cu(spec=NEHA, real=False, glow=0.0, bg='bus', face_kw=None):
    def f(c, t):
        if bg == 'bus': bus_khidki(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 90))
        elif bg == 'day': kaki_ghar(c, t, mode='day'); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 70))
        else: dark_bg()(c, t)
        fk = face_kw(t) if callable(face_kw) else face_kw
        neha_haath_aaina(c, t, 960, 520, 2.6, spec=spec, real=real, glow=glow, face_kw=fk)
    return f
def well_cu(mode='amavas', glow=.6, lid=0.0, bells=False, **kw):
    return lambda c, t: dhundhpur(c, t, mode, well_x=960, well_s=1.9, glow=glow, lid=lid, bells=bells, **kw)
def khidki(prints=0.0, path='lane', mode='night'):
    """Neha's window: the lane outside seen through the bars"""
    def f(c, t):
        _grad(c, '#2A1E18', '#120C0A', 0, 1080); rect(c, 460, 120, 1460, 860, '#0A0E1C', 8, r=10)
        c.save(); c.clipRect(skia.Rect(466, 126, 1454, 854)); dhundhpur(c, t, mode, prints=prints, path=path, well_x=760); c.restore()
        for k in range(1, 5): c.drawLine(460 + k * 200, 120, 460 + k * 200, 860, ink(12, '#2A1E14'))
        rect(c, 0, 880, 1920, 1080, '#1E1612', 0)
    return f
def grab_cu(k0=None):
    """close-up: the wet hand from the water closes around Neha's wrist on the well's rim"""
    def f(c, t):
        _grad(c, '#0A0C10', '#14181C', 0, 1080)
        rect(c, -20, 640, 1940, 1100, '#5A5650', 6)
        for k in range(6): c.drawLine(k * 340, 640, k * 340 + 40, 1080, ink(3, INK, 110))
        c.drawRect(skia.Rect(0, 600, 1920, 660), fp('#5AFF9A', 40, blur=30))
        p = skia.Path(); p.moveTo(400, -40); p.quadTo(700, 300, 900, 560); c.drawPath(p, ink(110, NEHA['jama'])); c.drawPath(p, ink(5, INK))
        oval(c, 860, 520, 1060, 660, SKIN, 5)
        k = ease(K(t, k0, .6)) if k0 is not None else 1
        geela_haath(c, lerp(1250, 1040, k), lerp(1100, 700, k), 1.7, lerp(-60, -120, k), t)
        c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 50 * (1 - flicker(t))))
    return f
def faces_morph(t0, dur=3.6):
    """the face it wears: Kamla the bride → Kaki → Neha, cross-fading in the dark"""
    specs = (KAMLA_DULHAN, KAKI, NEHA)
    def f(c, t):
        dark_bg()(c, t)
        u = K(t, t0, dur) * (len(specs) - 1)
        for i, sp_ in enumerate(specs):
            a = max(0.0, 1 - abs(u - i))
            if a > 0: faded(c, a, lambda cc, sp_=sp_: actor(cc, 960, 1420, 2.0, sp_, t, bob=0, mouth='flat', eyes='half'))
        bina_chehra(c, 960, 1000, .9, t, a=.25)
    return f
def broken_mirrors(t0):
    def f(c, t):
        fb(lambda cc, tt: dhundhpur(cc, tt, 'day', well=False))(c, t)
        for k, (x, y, s) in enumerate(((560, 860, .8), (900, 900, 1.0), (1240, 870, .9), (1560, 900, .7))):
            if t > t0 + k * .5: aaina(c, x, y, s, t, crack=True)
    return f
def lid_push(t0, dur=3.0, **kw):
    def f(c, t):
        dhundhpur(c, t, 'amavas', well_x=960, well_s=1.2, lid=lerp(.02, 1.0, ease(K(t, t0, dur))), **kw)
    return f
def aaina_blink(t0):
    """the last image: Neha blinks (t0); the reflection blinks a moment LATE, then smiles"""
    def fk(t):
        late = t0 + .55 <= t <= t0 + .85
        return dict(face=0, eyes='closed' if late else 'dot', mouth='smirk' if t > t0 + 1.3 else 'flat')
    return fk
def maa_ghar(c, t):
    village(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFE8C0', 30))
def tea_cups(c, t):
    kaki_ghar(c, t)
    for x in (820, 1280):
        poly(c, [(x - 30, 900), (x - 36, 850), (x + 36, 850), (x + 30, 900)], '#B86A3A', 3)
        for k in range(2): c.drawCircle(x - 10 + k * 20, 820 - ((t * 30 + k * 20) % 60), 12, fp('#F2F0E8', 80, blur=6))
def parat_side(c, t):
    kaki_ghar(c, t, mode='day'); oval(c, 760, 900, 1160, 960, '#C9A227', 5); oval(c, 790, 905, 1130, 945, '#8AB4C8', 3)
def moon_sky(c, t):
    _grad(c, '#02030A', '#141C30', 0, 1080); _stars(c, t, 70, 1000)
    c.drawCircle(1500, 300, 60, fp('#F4F0DC', 30, blur=30))
def kaki_feet(c, t):
    kaki_ghar(c, t)
    actor(c, 960, 1040, 2.4, KAKI, t, bob=0)
    drips(c, 960, 1040 - 70 * 2.4, 2.4, t, 6)
    geele_nishan(c, [(300 + j * 120, 1040) for j in range(5)], t, 1.0, 1.4, 200)
def kaki_back_thought(c, t):
    kaki_ghar(c, t); actor(c, 960, 1300, 1.4, KAKI, t, face=-1, eyes='closed', mouth='flat')

# =================================================================== cold open: midnight, the well calls in mother's voice
S(0, gaon('amavas', glow=.6, lit=False), push=(1.0, 1.2), focus=(980, 700))
S(T('गाँव का पुराना कुआँ') - .2, well_cu(glow=.5), push=(1.0, 1.1), focus=(960, 700))
tnk = T('और कुएँ के अंदर से, कोई')
S(tnk - .2, well_cu(glow=.9), push=(1.1, 1.3), focus=(960, 650), after=many(pop(tnk + 1.0, 'नेहा...', 960, 360, 110, GREEN, 2.0)))
S(T('नेहा, बेटा, मुझे बाहर') - .2, gaon('amavas', glow=.8, lit=False), X(NEHA, 1450, G, .85, face=-.5, eyes='wide', mouth='o', shiver=True),
  bubbles=[B('नेहा, बेटा, मुझे बाहर निकालो!', 960, 200, (0, 1), 'नेहा, बेटा, मुझे बाहर', 'बाहर निकालो')], push=(1.0, 1.06))
S(T('उसकी माँ की आवाज़ में') - .2, gaon('amavas', glow=.5, lit=False), cu(NEHA, face=-.3, eyes='wide', mouth='o', sweat=True),
  after=thought(1500, 330, 230, lambda c, t: (maa_ghar(c, t), actor(c, 960, 1000, .9, NEHA_MAA, t, mouth='smile'))), push=(1.0, 1.06))
tjk0 = T('नेहा धीरे से झुकती है')
S(tjk0 - .2, gaon('amavas', glow=.7, lit=False, well_x=900), X(NEHA, 0, 0, .85, face=-.6, eyes='wide', mouth='flat', path=(tjk0, tjk0 + 2.0, (1500, G), (1160, G)), tilt=-12),
  push=(1.0, 1.15), focus=(1000, 700))
S(T('नीचे पानी में, उसका') - .2, jhaank(spec=NEHA), push=(1.0, 1.12))
tmus = T('पर पानी वाली नेहा')
S(tmus - .2, lambda c, t: kuan_jhaank2(c, t, NEHA_JAL if t > tmus + 1.6 else NEHA, smile=ease(K(t, tmus + 1.6, .8)), glow=.4 * ease(K(t, tmus + 2.0, .6))),
  push=(1.1, 1.3), focus=(960, 560), after=flash(tmus + 1.6))
S(T('और नेहा, नहीं') - .2, gaon('amavas', glow=.5, lit=False), cu(NEHA, face=0, eyes='wide', mouth='flat', sweat=True, shiver=True), push=(1.0, 1.1))
tkn = T('तो फिर... पानी में कौन')
S(tkn - .2, jhaank(spec=NEHA_JAL, smile=1, glow=1), push=(1.2, 1.5), focus=(960, 520), after=pop(E('तो फिर... पानी में कौन था') + .1, '?', 1420, 380, 220, GREEN, 1.6))
S(T('इस रात का सच') - .2, gaon('amavas', glow=.4, lit=False), push=(1.0, 1.08), focus=(980, 600))

# =================================================================== 1. धुंधपुर
t1 = CH('धुंधपुर') + 1.4
S(t1, school, X(NEHA, 0, 0, .9, face=.3, arms=('down', 'gesture'), path=(t1, t1 + 2.5, (200, G), (420, G))), push=(1.0, 1.06))
S(T('उसकी नौकरी लगी थी') - .2, maa_ghar, X(NEHA, 760, G, .85, face=.4, mouth='smile', arms=('down', 'present')), Fn(lambda c, t: thaila(c, 900, G - 260, .9)),
  X(NEHA_MAA, 1200, G, .85, face=-.4, mouth='smile'), push=(1.0, 1.06))
tmaa = T('जाते वक़्त, माँ ने')
S(tmaa - .2, maa_ghar, X(NEHA, 760, G, .85, face=.4, mouth='o'), X(NEHA_MAA, 1150, G, .85, face=-.4, mouth='smile', arms=('down', 'present')),
  Fn(lambda c, t: aaina(c, *hand_xy(1150, G, .85, 'present', 1), .35, t, glow=.6)), push=(1.0, 1.12), focus=(960, 560))
S(T('और कहा, इसे हमेशा') - .2, maa_ghar, cu(NEHA_MAA, face=-.1, mouth=None, talk=[sp('इसे हमेशा अपने पास', 'पास रखना')]),
  bubbles=[B('इसे हमेशा अपने पास रखना.', 960, 120, (0, 1), 'इसे हमेशा अपने पास', 'पास रखना')])
S(T('पास रखना') + .3, mirror_cu(NEHA, glow=.5, bg='dark', face_kw=dict(mouth='smile')), push=(1.0, 1.1))
tbus = T('शाम को बस, गाँव के बाहर')
S(tbus - .2, gaon('eve', well_x=1500), Fn(lambda c, t: bus(c, lerp(-600, 700, ease(K(t, tbus, 3.0))), 1010, .8, t, smoke=.3)), push=(1.0, 1.05))
S(T('ड्राइवर बोला, धुंधपुर') - .2, gaon('eve', well_x=1500), cu(BUS_DRIVER, face=.2, mouth=None, eyes='wide', talk=[sp('धुंधपुर? शाम के बाद', 'कोई नहीं उतरता')]),
  bubbles=[B('शाम के बाद वहाँ कोई नहीं उतरता!', 960, 120, (0, 1), 'धुंधपुर? शाम के बाद', 'कोई नहीं उतरता')])
tutr = T('नेहा मुस्कुराई, और उतर')
S(tutr - .2, gaon('eve', well_x=1500), Fn(lambda c, t: bus(c, lerp(700, 2600, ease(K(t, tutr + 1.6, 3.0))), 1010, .8, t, smoke=.5)),
  X(NEHA, 0, 0, .8, face=.4, mouth='smile', path=(tutr, tutr + 1.2, (700, 980), (820, G))), push=(1.0, 1.05))
tsh = T('गाँव बहुत शांत था')
S(tsh - .2, gaon('eve'), X(NEHA, 0, 0, .75, face=.5, path=(tsh, tsh + 3.5, (100, G), (560, G))), push=(1.0, 1.06))
S(T('और फिर नेहा ने, एक अजीब') - .2, gaon('eve'), cu(NEHA, face=.3, eyes='wide', mouth='flat', brow=.4), push=(1.0, 1.06))
t100 = T('गाँव में सौ घर थे')
S(t100 - .2, gaon('eve', well=False), push=(1.1, 1.0), focus=(960, 600), after=pop(t100 + .6, '100 घर', 960, 200, 130, '#FFD23A', 2.2))
tnai = T('पर किसी भी घर में, एक भी')
S(tnai - .2, ghar(mode='day'), push=(1.0, 1.6), focus=(640, 360), after=pop(T('एक भी आईना नहीं था') + .4, 'एक भी आईना नहीं!', 960, 620, 90, '#FF5A4A', 2.0))
S(T('हर मटका, कपड़े से') - .2, ghar(mode='day'), push=(1.4, 1.7), focus=(270, 800))
S(T('और गाँव के बीच में, एक पुराना') - .2, gaon('eve', well_x=960, well_s=1.5), push=(1.0, 1.15), focus=(960, 650))
S(T('उसकी रस्सी कटी हुई') - .2, gaon('eve', well_x=960, well_s=1.5), push=(1.6, 1.9), focus=(960, 400))
tsoch = T('सोचिए, एक पूरा गाँव')
S(tsoch - .2, gaon('night', lit=False), X(NEHA, 1500, G, .6, face=-.4, eyes='wide'), push=(1.0, 1.08), focus=(960, 600))
tky = T('क्यों', after=tsoch)
S(tky - .2, gaon('night', lit=False, glow=.3), push=(1.15, 1.3), focus=(980, 700), after=pop(tky + .1, 'क्यों?', 960, 260, 150, '#FFD23A', 1.6))

# =================================================================== 2. Kamla Kaki
t2 = CH('कमला काकी') + 1.4
S(t2, gaon('eve'), X(KAKI, 1500, G, .85, face=-.4, mouth='smile'), X(NEHA, 0, 0, .8, face=.4, path=(t2, t2 + 2.5, (500, G), (1100, G))), push=(1.0, 1.06))
S(T('काकी बहुत प्यार से') - .2, gaon('eve'), cu(KAKI, face=0, mouth=None, talk=[sp('काकी बहुत प्यार से')], arms=('down', 'gesture')), push=(1.0, 1.06))
S(T('गरम चाय दी') - .2, tea_cups, X(KAKI, 1350, G, .85, face=-.4, mouth='smile', arms=('present', 'down')), X(NEHA, 650, G, .85, face=.4, mouth='smile'), push=(1.0, 1.08))
ttap = T('पर जब वो चलती थीं')
def kaki_walk(c, t):
    kaki_ghar(c, t); k = K(t, ttap, 4.0); x = lerp(1600, 500, ease(k))
    geele_nishan(c, [(lerp(1600, x, j / 9), 1000) for j in range(10)], t, 1.0, 1.0, 180)
    actor(c, x, G, .85, KAKI, t, face=-.5, walk=0 < k < 1, mouth='smile'); drips(c, x, G - 120 * .85, .85, t, 5)
S(ttap - .2, kaki_walk, push=(1.0, 1.05), after=taps(T('टप. टप. टप') + .05, 3, .55))
S(T('उनकी साड़ी का किनारा') - .2, kaki_feet, push=(1.0, 1.12), focus=(960, 900))
tain = T('रात को नेहा ने, अपना आईना')
S(tain - .2, ghar(), X(NEHA, 760, G, .85, face=.4, mouth='smile', arms=('down', 'present')), X(KAKI, 1450, G, .85, face=-.4, mouth='smile'),
  Fn(lambda c, t: aaina(c, *hand_xy(760, G, .85, 'present', 1), .35, t, glow=.5)), push=(1.0, 1.1), focus=(1000, 600))
S(T('काकी ने एकदम, अपना मुँह') - .2, ghar(), cu(KAKI, face=-1.0, eyes='closed', mouth='flat', brow=.6), push=(1.0, 1.1), quake=lambda t: max(0, 1 - abs(t - T('अपना मुँह फेर लिया')) / .4))
S(T('और बोलीं, इसे छुपा कर') - .2, ghar(), cu(KAKI, face=-.6, mouth=None, eyes='half', talk=[sp('इसे छुपा कर रखो')]),
  bubbles=[B('इसे छुपा कर रखो, बेटा.', 960, 120, (0, 1), 'इसे छुपा कर रखो')])
S(T('फिर वो धीरे से बोलीं') - .2, ghar(lamp=.6), huge(KAKI, face=0, mouth='flat', eyes='half'), push=(1.0, 1.1), focus=(960, 520))
S(T('इस गाँव का एक नियम है') - .2, gaon('night', glow=.3), push=(1.0, 1.12), focus=(980, 700))
S(T('रात को, कुएँ से कोई भी') - .2, ghar(lamp=.5), huge(KAKI, face=0, mouth=None, eyes='half', talk=[sp('रात को, कुएँ से कोई भी', 'झाँकना मत')]), push=(1.15, 1.3), focus=(960, 520))
S(T('क्योंकि पानी में जो दिखे') - .2, jhaank(spec=NEHA), push=(1.0, 1.12))
tvt = T('वो तुम नहीं हो')
S(tvt - .3, ghar(lamp=.4), huge(KAKI, face=0, mouth='flat', eyes='wide'), push=(1.3, 1.5), focus=(960, 520), after=flash(tvt + .3))

# =================================================================== 3. wet feet
t3 = CH('गीले पैर') + 1.4
S(t3, gaon('day', lid=0), X(NEHA, 1650, G, .8, face=-.4, mouth='smile'), push=(1.0, 1.05))
tmit = T('मिट्टी पर, गीले पैरों')
S(tmit - .2, gaon('day', prints=1.0), push=(1.4, 1.6), focus=(600, 980))
S(T('कुएँ से शुरू होकर') - .2, lambda c, t: dhundhpur(c, t, 'day', prints=ease(K(t, T('कुएँ से शुरू होकर'), 3.0))), push=(1.0, 1.08), focus=(700, 800))
S(T('कुएँ के पास, भोला बाबा') - .2, gaon('day'), X(BHOLA, 1300, G, .85, face=-.4, mouth='flat', eyes='half'), X(NEHA, 1700, G, .8, face=-.4), push=(1.0, 1.1), focus=(1200, 650))
S(T('गाँव वाले उन्हें, पागल') - .2, gaon('day'), X(FARMER, 400, G, .8, face=.4, laugh=True), X(WOMAN, 650, G, .8, face=.4, laugh=True), X(BHOLA, 1400, G, .85, face=-.3, mouth='flat'),
  push=(1.0, 1.05))
S(T('बाबा फुसफुसाए') - .2, gaon('day'), cu(BHOLA, face=-.1, mouth=None, eyes='wide', talk=[sp('अमावस आ रही है', 'बिटिया')]),
  bubbles=[B('अमावस आ रही है, बिटिया.', 960, 120, (0, 1), 'अमावस आ रही है', 'बिटिया')])
t3r = T('तीन रात बाकी हैं')
def moons(c, t):
    moon_sky(c, t)
    for k, x in enumerate((560, 960, 1360)):
        if t > t3r + k * .5:
            circ(c, x, 500, 110, '#F4F0DC', 4); circ(c, x + 40 + k * 40, 480, 110, '#02030A', 0.1)
S(t3r - .2, moons, push=(1.0, 1.06), after=pop(t3r + .2, '3 रातें', 960, 820, 110, '#FFD23A', 2.2))
S(T('हर अमावस, कुआँ') - .2, gaon('day'), huge(BHOLA, face=0, mouth=None, eyes='wide', talk=[sp('हर अमावस, कुआँ', 'किसी को बुलाता है')]), push=(1.0, 1.15), focus=(960, 520))
S(T('नेहा हँस दी') - .2, gaon('day'), cu(NEHA, face=.1, laugh=True), push=(1.0, 1.06))
tsg = T('शाम को, वो कुएँ के पास')
S(tsg - .2, gaon('night', moon_sky=False, moon_well=1.0), X(NEHA, 0, 0, .8, face=-.5, path=(tsg, tsg + 3.5, (1800, G), (1300, G))), push=(1.0, 1.06))
S(T('आसमान में, चाँद नहीं') - .2, moon_sky, push=(1.0, 1.1), after=pop(T('आसमान में, चाँद नहीं') + .8, 'चाँद?', 1500, 300, 90, '#C8D0E0', 2.0))
tpch = T('पर कुएँ के पानी में')
S(tpch - .2, jhaank(moon=1.0), push=(1.0, 1.25), focus=(1060, 420), after=flash(T('पूरा चाँद चमक रहा था') + .2))

# =================================================================== 4. the lullaby from the well
t4 = CH('कुएँ की लोरी') + 1.4
S(t4, ghar(lamp=.4), X(NEHA, 1050, 900, .8, face=0, eyes='closed', mouth='flat', rot=-80), push=(1.0, 1.06))
tlr = T('और तभी, कुएँ की तरफ़')
S(tlr - .2, well_cu('night', glow=.4), push=(1.0, 1.12), focus=(960, 700),
  after=many(pop(tlr + 1.4, 'आ... आ...', 700, 260, 90, '#C8E8D8', 1.8), pop(tlr + 2.8, 'सो जा...', 1250, 220, 90, '#C8E8D8', 1.8)))
S(T('वही लोरी, जो नेहा की माँ') - .2, fb(lambda c, t: (hut_room_night(c, t), khaat(c, 960, 1000, 1.2))),
  X(NEHA_MAA, 760, G, .85, face=.4, eyes='closed', mouth='smile'), X(GIRL, 1150, 920, .55, face=-.3, eyes='closed', mouth='smile'), push=(1.0, 1.06))
tawz = T('पर आवाज़... नेहा की अपनी')
S(tawz - .2, ghar(lamp=.4), cu(NEHA, face=0, eyes='wide', mouth='o', shiver=True), push=(1.0, 1.15), after=flash(tawz + 1.4))
tkh = T('वो खिड़की तक गई')
S(tkh - .2, ghar(lamp=.4), X(NEHA, 0, 0, .85, face=.5, lamp='present', path=(tkh, tkh + 2.4, (900, G), (1400, G))), push=(1.0, 1.06))
S(T('बाहर कोई नहीं था') - .2, khidki(), push=(1.0, 1.1))
S(T('सिर्फ़ गीले पैरों के निशान') - .2, khidki(prints=1.0, path='lane'), push=(1.2, 1.5), focus=(1200, 760))
S(T('इस बार, काकी के दरवाज़े') - .2, gaon('night', prints=1.0, path='lane'), push=(1.2, 1.6), focus=(1760, 760),
  after=pop(T('काकी के दरवाज़े तक') + .5, 'काकी का दरवाज़ा?', 1300, 300, 80, '#FFD23A', 2.0))
S(T('नेहा ने ख़ुद से कहा') - .2, ghar(lamp=.4), cu(NEHA, face=.2, eyes='half', mouth=None, talk=[sp('शायद मेरा वहम है')]),
  bubbles=[B('शायद मेरा वहम है...', 960, 120, (0, 1), 'शायद मेरा वहम है')])
tkl = T('सुबह उठी, तो उसकी कलाई')
S(tkl - .2, lambda c, t: kalai_nishan(c, t, ease(K(t, T('ठंडे, गीले हाथ का निशान'), 1.0))), push=(1.0, 1.15), focus=(1450, 700),
  after=flash(T('ठंडे, गीले हाथ का निशान') + .3))
S(T('आप होते, तो क्या करते') - .2, gaon('night', glow=.3, lit=False), push=(1.0, 1.1), after=pop(T('भाग जाते') + .2, '?', 960, 300, 200, '#FFD23A', 1.6))
S(T('नेहा नहीं भागी') - .2, ghar(mode='day', lamp=0), X(NEHA, 960, G, .9, face=0, mouth='flat', brow=.5, arms=('hold', 'hold')), push=(1.0, 1.1), focus=(960, 600))

# =================================================================== 5. the water in the parat
t5 = CH('परात का पानी') + 1.4
S(t5, parat_side, X(KAKI, 1250, G, .85, face=-.5, mouth='smile', arms=('present', 'down')), Fn(lambda c, t: lota(c, 1150, 800, .8, t, pour=True)), push=(1.0, 1.06))
S(T('और बोलीं, आओ बेटा') - .2, parat_side, cu(KAKI, face=-.2, mouth=None, talk=[sp('आओ बेटा, मुँह धो लो')]),
  bubbles=[B('आओ बेटा, मुँह धो लो.', 960, 120, (0, 1), 'आओ बेटा, मुँह धो लो')])
S(T('दोनों, पानी पर झुकीं') - .2, parat_side, X(NEHA, 700, G, .85, face=.5, tilt=12, eyes='half'), X(KAKI, 1220, G, .85, face=-.5, tilt=-12, eyes='half', mouth='smile'),
  push=(1.0, 1.15), focus=(960, 750))
S(T('पानी में, नेहा का चेहरा') - .2, parat, push=(1.0, 1.08))
tkk = T('और काकी का... कुछ भी')
S(tkk - .2, parat, push=(1.1, 1.5), focus=(1230, 560), after=flash(tkk + 1.4))
S(T('पानी में, सिर्फ़ एक चेहरा') - .2, lambda c, t: parat(c, t, shock=1.0), push=(1.0, 1.1), after=pop(T('सिर्फ़ एक चेहरा था') + .3, '1', 1230, 600, 220, '#FFD23A', 2.0))
S(T('नेहा का दिल, ज़ोर से') - .2, ghar(mode='day', lamp=0), cu(NEHA, face=0, eyes='wide', mouth='o', beat=True, sweat=True),
  after=pop(T('नेहा का दिल, ज़ोर से') + .4, 'धक् धक्', 1450, 300, 90, '#D94F4A', 2.0), push=(1.0, 1.08))
S(T('उसने दोबारा देखा') - .2, lambda c, t: parat(c, t, ripple=1.0, shock=1.0), push=(1.2, 1.3), focus=(960, 560))
S(T('काकी मुस्कुरा रही थीं') - .2, ghar(mode='day', lamp=0), huge(KAKI, face=0, mouth='smile', eyes='half', wet=True), push=(1.0, 1.12), focus=(960, 520))
S(T('आज रात अमावस है') - .2, ghar(mode='day', lamp=0), huge(KAKI, face=0, mouth=None, eyes='half', talk=[sp('आज रात अमावस है', 'है, बेटा')]),
  bubbles=[B('आज रात अमावस है, बेटा.', 960, 110, (0, 1), 'आज रात अमावस है', 'है, बेटा')], push=(1.1, 1.25), focus=(960, 520))
tmj = T('आज रात, कुएँ के पास')
S(tmj - .2, ghar(lamp=.3), huge(KAKI, face=0, mouth=None, eyes='half', talk=[sp('आज रात, कुएँ के पास', 'मत जाना')], glow=GREEN, glow_a=.35),
  bubbles=[B('कुएँ के पास मत जाना.', 960, 110, (0, 1), 'आज रात, कुएँ के पास', 'मत जाना')], push=(1.25, 1.45), focus=(960, 520), after=flash(E('मत जाना') + .2))

# =================================================================== 6. new-moon night
t6 = CH('अमावस की रात') + 1.4
S(t6, gaon('amavas', glow=.4), push=(1.0, 1.08))
S(T('चारों तरफ़, घना अँधेरा') - .2, gaon('amavas', glow=.3, lit=False, fog=2.0), push=(1.1, 1.2), focus=(960, 700))
tmaw = T('और कुएँ से, माँ की आवाज़')
S(tmaw - .2, well_cu(glow=1.0), push=(1.0, 1.1), focus=(960, 650),
  bubbles=[B('नेहा, मैं गिर गई हूँ! मुझे निकालो!', 960, 160, (0, 1), 'नेहा, बेटा, मैं गिर', 'मुझे बाहर निकालो', 2)])
tbh = T('नेहा भागती है')
S(tbh - .2, gaon('amavas', glow=.8, lit=False, well_x=800), X(NEHA, 0, 0, .85, face=-.6, eyes='wide', mouth='o', path=(tbh, tbh + 1.4, (1900, G), (1080, G))), push=(1.0, 1.06))
S(T('कुएँ की मुंडेर पकड़ती') - .2, gaon('amavas', glow=.8, lit=False, well_x=900, well_s=1.5), X(NEHA, 1240, 1150, 1.2, face=-.7, eyes='wide', mouth='flat', tilt=-14, arms=('present', 'present')),
  push=(1.1, 1.3), focus=(1000, 700))
S(T('और नीचे झाँकती है') - .2, jhaank(spec=NEHA), push=(1.0, 1.12))
S(T('पानी में, उसका चेहरा. पर') - .2, jhaank(spec=NEHA), push=(1.1, 1.25), focus=(960, 520))
tvm = T('पर वो चेहरा, मुस्कुरा')
S(tvm - .2, lambda c, t: kuan_jhaank2(c, t, NEHA_JAL, smile=ease(K(t, tvm + .6, .8))), push=(1.2, 1.35), focus=(960, 560))
tha = T('उसकी आँखें, हरी हरी')
S(tha - .2, lambda c, t: kuan_jhaank2(c, t, NEHA_JAL, smile=1, glow=ease(K(t, tha + .3, .6))), push=(1.3, 1.6), focus=(960, 450), after=flash(tha + .3))
thth = T('और तभी... पानी से, एक गीला')
S(thth - .2, lambda c, t: kuan_jhaank2(c, t, NEHA_JAL, smile=1, glow=1, hand=K(t, thth + 1.4, 2.0)), push=(1.0, 1.15), focus=(1100, 600),
  quake=lambda t: .5 if t > thth + 1.6 else 0)
tkp = T('और नेहा की कलाई, पकड़')
S(tkp - .2, grab_cu(tkp + .6), push=(1.0, 1.1), focus=(1000, 640), after=flash(tkp + 1.0), quake=lambda t: .6 if t > tkp + 1.0 else 0)
tchk = T('नेहा चीखती है')
S(tchk - .2, gaon('amavas', glow=.9, lit=False), cu(NEHA, face=0, eyes='wide', mouth='o', shake=True), push=(1.0, 1.15), after=pop(tchk + .3, 'आआआ!', 960, 160, 140, '#FF5A4A', 1.4))
tkhch = T('पीछे से, कोई उसे खींचता')
S(tkhch - .2, gaon('amavas', glow=.8, lit=False, well_x=700), X(NEHA, 0, 0, .85, face=-.5, eyes='wide', mouth='o', path=(tkhch + .4, tkhch + 1.8, (900, G), (1350, G))),
  X(BHOLA, 0, 0, .85, face=-.5, lamp='present', mouth='flat', eyes='wide', path=(tkhch + .4, tkhch + 1.8, (1150, G), (1600, G))), push=(1.0, 1.06))
S(T('भोला बाबा', after=tkhch) - .2, gaon('amavas', glow=.5, lit=False), cu(BHOLA, face=-.2, eyes='wide', mouth='o', lamp='present'), push=(1.0, 1.08))
S(T('नेहा मुड़ कर देखती है') - .2, gaon('amavas', glow=.5, lit=False), cu(NEHA, face=-.8, eyes='wide', mouth='flat', shiver=True), push=(1.0, 1.1))
tkk2 = T('और पीछे, अँधेरे में, कमला')
S(tkk2 - .2, gaon('amavas', glow=.6, lit=False, fog=2.0, well_x=1500), X(KAKI_JAL, 760, G, .95, face=.2, mouth='flat', eyes='half', wet=True, glow=GREEN, glow_t=tkk2 + 1.8,
  fade=(tkk2, tkk2 + 1.6, 0, 1)), push=(1.0, 1.15), focus=(760, 600), after=flash(tkk2 + 1.8))
S(T('पूरी भीगी हुई') - .2, gaon('amavas', glow=.4, lit=False, fog=1.5), huge(KAKI_JAL, face=0, mouth='flat', eyes='half', wet=True, glow=GREEN, glow_a=.7), push=(1.0, 1.12), focus=(960, 520))
S(T('आँखें, हरी चमकती') - .2, gaon('amavas', glow=.4, lit=False, fog=1.5), huge(KAKI_JAL, face=0, mouth='flat', eyes='half', wet=True, glow=GREEN), push=(1.4, 1.75), focus=(960, 520))
tnaw = T('और वो, नेहा की आवाज़ में')
S(tnaw - .2, gaon('amavas', glow=.4, lit=False, fog=1.5), huge(KAKI_JAL, face=0, mouth=None, wet=True, glow=GREEN, talk=[sp('तुमने झाँक लिया', 'तुम्हारी बारी')]),
  bubbles=[B('तुमने झाँक लिया, बेटा. अब तुम्हारी बारी.', 960, 110, (0, 1), 'तुमने झाँक लिया', 'तुम्हारी बारी', 1.2)], push=(1.2, 1.35), focus=(960, 520))

# =================================================================== 7. Kaki's secret
t7 = CH('काकी का राज़') + 1.4
S(t7, gaon('amavas', glow=.5, lit=False), X(BHOLA, 1300, G, .85, face=-.4, mouth=None, lamp='present', talk=[sp('बाबा काँपती आवाज़ में')]), X(NEHA, 900, G, .85, face=.4, eyes='wide', mouth='o', shiver=True),
  X(KAKI_JAL, 300, G, .85, face=.4, wet=True, glow=GREEN, a=.6), push=(1.0, 1.06))
tps = T('पचास साल पहले, अमावस')
S(tps - .2, fb(gaon('night')), X(KAMLA_DULHAN, 0, 0, .8, face=-.4, path=(tps, tps + 3.0, (1600, G), (1200, G))), push=(1.0, 1.06), after=pop(tps + .3, 'पचास साल पहले...', 960, 180, 80, '#F2E6C8', 3.0))
S(T('मेरी नई दुल्हन कमला') - .2, fb(gaon('night')), cu(KAMLA_DULHAN, face=-.2, mouth='smile'), push=(1.0, 1.06))
S(T('इसी कुएँ में झाँका था') - .2, fb(jhaank(spec=KAMLA_DULHAN)), push=(1.0, 1.15))
S(T('उसे भी, अपनी माँ की') - .2, fb(well_cu('night', glow=.6)), bubbles=[B('कमला, बेटी...', 960, 200, (0, 1), 'उसे भी, अपनी माँ की', 'सुनाई दी थी')], push=(1.0, 1.1), focus=(960, 650))
tlt = T('अगली सुबह, कमला घर लौटी')
S(tlt - .2, fb(gaon('dawn')), X(BHOLA_JAWAN, 1450, G, .85, face=-.4, mouth='smile'), X(KAMLA_DULHAN, 0, 0, .8, face=.4, mouth='smile', path=(tlt, tlt + 2.6, (400, G), (1050, G))), push=(1.0, 1.06))
S(T('वैसी ही शक्ल') - .2, fb(gaon('dawn')), cu(KAMLA_DULHAN, face=0, mouth='flat'), push=(1.0, 1.08))
S(T('वैसी ही मुस्कान') - .2, fb(gaon('dawn')), huge(KAMLA_DULHAN, face=0, mouth='smile', eyes='half'), push=(1.0, 1.12), focus=(960, 520))
S(T('पर पानी में, उसकी कोई') - .2, fb(jhaank(spec=None, empty=True, dark=0)), push=(1.0, 1.15), after=pop(T('पर पानी में, उसकी कोई') + 1.5, 'कोई परछाईं नहीं!', 960, 200, 80, '#FFD23A', 2.2))
S(T('और उसकी साड़ी, कभी') - .2, fb(lambda c, t: (kaki_ghar(c, t, mode='day'), actor(c, 960, 1040, 2.4, KAMLA_DULHAN, t, bob=0), drips(c, 960, 1040 - 70 * 2.4, 2.4, t, 6))), push=(1.0, 1.1), focus=(960, 900))
S(T('तब मैं समझ गया') - .2, gaon('amavas', glow=.4, lit=False), cu(BHOLA, face=0, eyes='half', mouth='flat', tear=True), push=(1.0, 1.08))
tkv = T('वो कुएँ वाली थी')
S(tkv - .2, lambda c, t: (dark_bg()(c, t), parchhai(c, lambda cc: bina_chehra(cc, 960, 1000, 1.6, t), 230, ox=960, oy=1000, blur=3)), push=(1.0, 1.15), after=flash(tkv + .2))
tchn = T('जिसका अपना कोई चेहरा नहीं')
S(tchn - .2, lambda c, t: (dark_bg()(c, t), bina_chehra(c, 960, 1000, 1.4, t, a=.35 + .2 * math.sin(t * 2))), push=(1.0, 1.1))
tphn = T('वो दूसरों का चेहरा पहन')
S(tphn - .2, faces_morph(tphn, 3.2), push=(1.0, 1.06), focus=(960, 520))
taa = T('इसीलिए गाँव ने, सारे आईने')
S(taa - .2, broken_mirrors(taa + .8), push=(1.0, 1.08), focus=(1000, 800),
  after=many(*[pop(taa + .8 + k * .5, 'छन्न!', 560 + k * 330, 560, 80, '#E8E0D0', .6) for k in range(4)]))
S(T('ताकि कोई, उसका असली') - .2, gaon('night', lit=False, glow=.2), push=(1.0, 1.08))
tak = T('और असली कमला')
S(tak - .2, lambda c, t: (kuan_jhaank2(c, t, None, dark=1), faded(c, .55, lambda cc: actor(cc, 960, 540 + 419 * 1.5 + 40, 1.5, KAMLA_DULHAN, t, bob=0, eyes='closed', mouth='flat')),
                           c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A3A3A', 60))), push=(1.0, 1.15), focus=(960, 520))
S(T('अब कमला का चेहरा') - .2, gaon('amavas', glow=.4, lit=False, fog=1.5), huge(KAKI_JAL, face=0, mouth='flat', eyes='half', wet=True, glow=GREEN, glow_a=.6), push=(1.0, 1.1), focus=(960, 520))
S(T('उसे एक नया चेहरा') - .2, gaon('amavas', glow=.4, lit=False), X(KAKI_JAL, 0, 0, .95, face=.4, wet=True, glow=GREEN, arms=('present', 'present'), path=(T('उसे एक नया चेहरा'), T('उसे एक नया चेहरा') + 3, (300, G), (700, G))),
  X(NEHA, 1350, G, .85, face=-.4, eyes='wide', mouth='o', shiver=True), push=(1.0, 1.08))
tnh = E('उसे एक नया चेहरा चाहिए') + .1
S(tnh - .2, gaon('amavas', glow=.4, lit=False), huge(NEHA, face=0, eyes='wide', mouth='o', sweat=True), push=(1.2, 1.4), focus=(960, 520), after=flash(tnh + .2))

# =================================================================== 8. the mirror
t8 = CH('आईना') + 1.4
S(t8, gaon('amavas', glow=.5, lit=False, fog=1.6), X(KAKI_JAL, 0, 0, .95, face=.4, wet=True, glow=GREEN, arms=('present', 'present'), path=(t8, t8 + 4.5, (200, G), (800, G))),
  X(NEHA, 1450, G, .85, face=-.4, eyes='wide', mouth='o', shiver=True), push=(1.0, 1.08), after=taps(T('टप. टप. टप', 2) + .05, 3, .55))
tpht = T('नेहा पीछे हटती है')
S(tpht - .2, gaon('amavas', glow=.5, lit=False, fog=1.6), X(NEHA, 0, 0, .85, face=-.4, eyes='wide', mouth='o', path=(tpht, tpht + 1.6, (1200, G), (1500, G))),
  X(KAKI_JAL, 850, G, .95, face=.4, wet=True, glow=GREEN, arms=('present', 'present')), push=(1.0, 1.06))
tjeb = T('और उसका हाथ, जेब में')
S(tjeb - .2, mirror_cu(None, glow=.3, bg='dark'), push=(1.0, 1.1))
S(T('माँ का आईना') - .2, mirror_cu(NEHA, glow=.8, bg='dark', face_kw=dict(eyes='wide', mouth='o')), push=(1.0, 1.15))
S(T('नेहा को याद आता है') - .2, gaon('amavas', glow=.4, lit=False), cu(NEHA, face=.2, eyes='wide', mouth='flat'), after=thought(1500, 330, 230, kaki_back_thought), push=(1.0, 1.06))
S(T('काकी ने आईने से') - .2, fb(kaki_back_thought), push=(1.0, 1.08))
tkhl = T('नेहा आईना खोलती है')
def show_mirror(c, t):
    dhundhpur(c, t, 'amavas', glow=.5, lit=False, fog=1.2, well_x=200)
    actor(c, 900, G, .95, KAKI_JAL, t, face=.4, arms=('present', 'present')); glow_eyes(c, 900, G, .95, .4, GREEN, 1.0, t=t); drips(c, 900, G - 120 * .95, .95, t, 5)
    actor(c, 1400, G, .9, NEHA, t, face=-.5, eyes='wide', mouth='flat', arms=('down', 'present'))
    hx_, hy_ = hand_xy(1400, G, .9, 'present', 1)
    aaina(c, hx_ - 60, hy_ - 40, .5, t, glow=ease(K(t, tkhl + 1.2, .8)))
S(tkhl - .2, show_mirror, push=(1.0, 1.12), focus=(1100, 600))
S(T('आईने में, काकी नहीं थी') - .2, mirror_cu(real=True, glow=.6, bg='dark'), push=(1.0, 1.15))
taf = T('आईने में था, एक सफ़ेद')
S(taf - .2, lambda c, t: (dark_bg()(c, t), bina_chehra(c, 960, 1080, 1.9, t)), push=(1.0, 1.2), focus=(960, 400), after=flash(taf + 1.0))
tchk2 = T('कुएँ वाली, ज़ोर से चीखी')
S(tchk2 - .2, lambda c, t: (dark_bg()(c, t), bina_chehra(c, 960, 1080, 1.9, t, scream=True)), push=(1.2, 1.35), focus=(960, 450), quake=.8,
  after=pop(tchk2 + .5, 'आआआआ!', 960, 300, 150, '#FF5A4A', 1.6))
S(T('वो अपना असली चेहरा') - .2, gaon('amavas', glow=.8, lit=False, well_x=500), X(KAKI_JAL, 1000, G, .95, face=-.4, wet=True, glow=GREEN, arms=('hat', 'hat'), shake=True),
  X(NEHA, 1550, G, .85, face=-.5, eyes='wide', mouth='flat', arms=('down', 'present')), push=(1.0, 1.06))
tgr = T('वो पीछे हटी, और कुएँ में')
S(tgr - .2, gaon('amavas', glow=1.0, lit=False, well_x=700), X(KAKI_JAL, 0, 0, .95, face=.3, wet=True, glow=GREEN, arms=('hat', 'hat'), path=(tgr, tgr + 2.0, (1200, G), (720, 820), .95, .6),
  fade=(tgr + 1.6, tgr + 2.4, 1, 0)), push=(1.0, 1.08), focus=(800, 650), after=many(pop(T('छपाक') + .05, 'छपाक!', 700, 300, 140, '#9AD0E8', 1.4)),
  quake=lambda t: max(0, 1 - abs(t - T('छपाक')) / .4))
tdh = T('बाबा और नेहा ने मिलकर')
S(tdh - .2, lid_push(tdh + .8, 3.6), X(NEHA, 1350, G, .85, face=-.6, arms=('present', 'present'), tilt=-10), X(BHOLA, 1650, G, .85, face=-.6, arms=('present', 'present'), tilt=-10),
  push=(1.0, 1.06), after=pop(tdh + 4.2, 'धम्म!', 960, 260, 120, '#E8E0D0', 1.0))
tdn = T('और तभी, कुएँ के अंदर से')
S(tdn - .2, well_cu('amavas', glow=.2, lid=1.0), push=(1.0, 1.12), focus=(960, 700), after=pop(T('धन्यवाद') + .1, 'धन्यवाद...', 960, 260, 100, '#F2F8F4', 2.4))
S(T('बाबा की आँखों में आँसू') - .2, gaon('amavas', glow=0, lit=False, lid=1.0), cu(BHOLA, face=0, eyes='half', mouth='smile', tear=True, lamp='present'), push=(1.0, 1.08))
tpbs = T('पचास साल बाद, उन्होंने')
S(tpbs - .2, fb(gaon('dawn', well=False)), huge(KAMLA_DULHAN, face=0, mouth='smile', eyes='closed', fade=(tpbs, tpbs + 1.2, 0, .85)),
  after=lambda c, t: sparkles_around(c, t, 960, 520, 300, 300, n=10, col='#FFF2C8', size=14), push=(1.0, 1.08), focus=(960, 520))

# =================================================================== 9. morning
t9 = CH('सुबह') + 1.4
S(t9, gaon('dawn', lid=1.0), push=(1.0, 1.06))
S(T('काकी का घर, ख़ाली था') - .2, ghar(mode='day', lamp=0), push=(1.0, 1.1))
S(T('सिर्फ़, गीले पैरों के निशान, कुएँ') - .2, gaon('day', lid=1.0, prints=1.0, path='lane'), push=(1.3, 1.1), focus=(1400, 900))
S(T('गाँव वालों ने, कुएँ के ढक्कन') - .2, gaon('day', lid=1.0, bells=True), X(BHOLA, 1250, G, .85, face=-.4, mouth='smile'), X(FARMER, 650, G, .85, face=.4), X(NEHA, 1600, G, .8, face=-.4, mouth='smile'),
  push=(1.0, 1.1), focus=(960, 650))
tbs = T('कुछ दिन बाद, नेहा माँ से')
S(tbs - .2, maa_ghar, Fn(lambda c, t: bus(c, lerp(-600, 2600, K(t, tbs, 6.0)), 1010, .8, t)), push=(1.0, 1.05))
S(T('उसने माँ का आईना खोला') - .2, bus_khidki, cu(NEHA, face=0, mouth='smile', arms=('down', 'present')), push=(1.0, 1.06))
S(T('अपना चेहरा देखा') - .2, mirror_cu(NEHA, face_kw=dict(mouth='smile')), push=(1.0, 1.1))
S(T('सब ठीक था') - .2, bus_khidki, cu(NEHA, face=0, mouth='smile', eyes='half'), push=(1.0, 1.06))
tplk = T('फिर उसने, पलक झपकाई')
S(tplk - .2, mirror_cu(NEHA, face_kw=aaina_blink(T('पलक झपकाई') + .1)), push=(1.1, 1.3), focus=(960, 520))
tlate = T('और आईने वाली नेहा ने')
S(tlate - .2, mirror_cu(NEHA, face_kw=aaina_blink(T('एक पल बाद, पलक') + .1)), push=(1.3, 1.7), focus=(960, 480),
  after=many(flash(E('एक पल बाद, पलक झपकाई') + .3)))

# =================================================================== question + outro (calm last ~15 s for the end screen)
S(T('अब आप बताइए') - .2, gaon('amavas', glow=.6, lit=False), push=(1.0, 1.1), focus=(980, 700))
tjhk = T('तो क्या आप झाँकेंगे')
S(tjhk - .2, jhaank(spec=None, empty=True), push=(1.0, 1.15))
S(T('कमेंट में ज़रूर बताना') - .2, gaon('night', lid=1.0, bells=True, lit=True), push=(1.0, 1.08), focus=(980, 700))
S(T('ऐसी ही और कहानियों') - .2, gaon('night', lid=1.0, bells=True), push=(1.0, 1.06))


@doc.screen
def words(c, t):
    t0, t1 = T('ये है, पुराने कुएँ') + .2, CH('धुंधपुर') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 300, 1920, 800), fp('#04030A', 170 * a, blur=80))
        dtext(c, 'किस्सा-कोठरी की डरावनी कहानी', 960, 400, 54, SERIF, '#C8D0E0', 'center', 255 * a, wght=700)
        dtext(c, 'पुराने कुएँ का रहस्य', 960, 600, 150, SERIF, '#FFFFFF', 'center', 255 * a, wght=700)
        dtext(c, '100 घर · एक भी आईना नहीं', 960, 740, 80, SERIF, GREEN, 'center', 255 * a, wght=700)
    statement(c, t, T('रात को, कुएँ से कोई भी') - .1, E('वो तुम नहीं हो') - .1, 'कुएँ में झाँकना मत', sub='पानी में जो दिखे, वो तुम नहीं हो', y=880, size=76)
    statement(c, t, T('अब आप बताइए') + .3, T('ऐसी ही और कहानियों') - .3, 'क्या आप झाँकेंगे?', sub='कमेंट में बताना', y=200, size=64)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(T('गरम चाय दी'), T('पर जब वो चलती थीं')), (T('सुबह, धुंधपुर में'), T('फिर उसने, पलक झपकाई'))],
                  pulse=[(T('और कुएँ से, माँ की आवाज़'), T('और वो, नेहा की आवाज़ में')), (T('कुएँ वाली, धीरे धीरे'), T('बाबा और नेहा ने मिलकर'))],
                  hits=[T('पर पानी वाली नेहा') + 1.6, T('वो तुम नहीं हो') + .3, T('पूरा चाँद चमक रहा था') + .2, T('और काकी का... कुछ भी') + 1.4,
                        T('उसकी आँखें, हरी हरी') + .3, T('और नेहा की कलाई, पकड़') + 1.0, T('और पीछे, अँधेरे में, कमला') + 1.8,
                        T('आईने में था, एक सफ़ेद') + 1.0, E('एक पल बाद, पलक झपकाई') + .3],
                  drops=[(T('दूसरी रात. सन्नाटा'), T('और तभी, कुएँ की तरफ़') + .5), (T('और काकी का... कुछ भी'), T('पानी में, सिर्फ़ एक चेहरा'))])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
