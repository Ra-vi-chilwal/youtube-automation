"""सूनी हवेली — 12 घड़ियाँ, सब 3:33 पर रुकीं. HORROR DAY 1 (owner 2026-12-28): an original cartoon bhoot kahani for adults,
told in the first person by Arjun. 100% cartoon (tools/cartoon.py horror pieces). No gore, no blood, nothing shown happening to anyone."""
import sys, os, math, random
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _grad, _head_xy, _mist
from doc import text as dtext, SERIF
import audio as _audio
_tr = _audio.track
_audio.track = lambda *a, **k: _tr(*a, **k) * .62          # owner 2026-12-28: music lower under the voice (about -4 dB)

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'बारिश की रात': 'जंगल का रास्ता', 'लालटेन वाली अम्मा': 'दरवाज़ा अपने आप खुला', 'दो थालियाँ': 'दूसरी थाली किसकी?',
    'परछाईं': 'दीवार पर सिर्फ़ एक परछाईं', 'तीन बजकर तैंतीस': 'ठक... ठक... ठक...', 'अम्मा का राज़': 'चालीस साल पहले',
    'रुका हुआ समय': 'वो चाबी!', 'सुबह': 'टिक... टिक... टिक...'})

def sp(a, b=None, n=1): return (T(a), E(b or a, n))
G = 1000
CU = (960, 1280, 1.4)
HUGE = (960, 1420, 2.0)
H333 = 3 + 33 / 60

# ---------------------------------------------------------------- scene builder (as in 2026-12-28_jadui-jooti)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, path=None, shiver=False, laugh=False, tear=False, shake=False,
                 glow=None, glow_a=1.0, glow_t=None, a=1.0, fade=None, lamp=None, sweat=False, rot=0.0, beat=None, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.path = spec, x, y, s, talk, move, path
        self.shiver, self.laugh, self.tear, self.shake, self.sweat, self.kw = shiver, laugh, tear, shake, sweat, kw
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
def knocks(t0, n=3, gap=.55, txt='ठक!', y=300):
    return many(*[pop(t0 + k * gap, txt, 700 + k * 260, y - 40 * (k % 2), 120, '#E8E0D0', .6) for k in range(n)])
def knock_shake(t0, n=3, gap=.55):
    return lambda t: max([0] + [max(0, 1 - abs(t - (t0 + k * gap)) / .15) for k in range(n)])

def fb(draw):
    """flashback look: sepia + dark edges"""
    def f(c, t):
        draw(c, t)
        c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#6A4A22', 120))
        for (x0, y0, x1, y1) in ((0, 0, 1920, 120), (0, 960, 1920, 1080), (0, 0, 160, 1080), (1760, 0, 1920, 1080)):
            c.drawRect(skia.Rect(x0, y0, x1, y1), fp('#120A04', 200, blur=60))
    return f

# ---------------------------------------------------------------- sets
def hall(lamp=1.0, **kw): return lambda c, t: haveli_hall(c, t, lamp, **kw)
def hall_dark(c, t): haveli_hall(c, t, .45)
def door(**kw): return lambda c, t: darwaza_andar(c, t, **kw)
def door_q(t0, n=3, gap=.55): return lambda c, t: darwaza_andar(c, t, shake=knock_shake(t0, n, gap)(t))
def bahar(**kw): return lambda c, t: haveli_bahar(c, t, **kw)
def road(**kw): return lambda c, t: jungle_sadak(c, t, **kw)
def stairs(**kw): return lambda c, t: seedhi_andhera(c, t, **kw)
def khana(**kw): return lambda c, t: khana_kamra(c, t, **kw)
def bigclock(h=H333, run=False, glow=0.0, ring=0.0, key=False, keyrot=0.0):
    def f(c, t):
        _grad(c, '#1A1016', '#0A060A', 0, 1080)
        jx = 6 * math.sin(t * 40) * ring
        hh = h(t) if callable(h) else h
        c.save(); c.translate(jx, 0); bada_ghadi(c, 960, 2050, 2.0, t, hh, run, glow=glow)
        if key:
            c.save(); c.translate(960 + 80, 2050 - 640 * 2.0); c.rotate(keyrot(t) if callable(keyrot) else keyrot); chabi(c, 0, 60, 1.4, glow=.6); c.restore()
        c.restore()
        c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#05030A', 70 * (1 - flicker(t))))
    return f
def wallclock(style=0, h=H333, run=False, red=0.0):
    def f(c, t):
        _grad(c, '#24181E', '#0E0A0E', 0, 1080)
        if red: c.drawCircle(960, 540, 520, fp('#FF2A1A', 80 * red, blur=80))
        ghadi_333(c, 960, 540, 4.4, t, style, h(t) if callable(h) else h, run)
        jaala(c, 0, 0, 1.4, 1); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#05030A', 90 * (1 - flicker(t))))
    return f
def kamra(c, t):
    """the upstairs room: a charpai, a rainy window, the lantern"""
    _grad(c, '#2A1E26', '#120C12', 0, 1080)
    rect(c, 1280, 200, 1640, 560, '#0A0E1C', 7, r=10)
    c.save(); c.clipRect(skia.Rect(1284, 204, 1636, 556)); rain(c, t, 170, 40); c.restore()
    c.drawLine(1460, 200, 1460, 560, ink(6, '#3A2A1A'))
    rect(c, 0, 880, 1920, 1080, '#22181C', 0)
    khaat(c, 760, 960, 1.3)
    lalten(c, 1180, 960, .6, t); jaala(c, 0, 0, 1.0, 1)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#05030A', 255 * .25 * (1 - flicker(t))))
def hall_lantern_floor(c, t, x=960):
    haveli_hall(c, t, .7); lalten(c, x, G, .8, t)
def peek(inner): return lambda c, t: jhiri(c, t, inner, w=260)
def outside_chudail(arms='reach', laugh=False, talk=(), eyes=1.0, s=1.0, x=960, focus_face=False):
    def f(c, t):
        darwaza_bahar(c, t, rain_a=170)
        chudail(c, x, 1060, s, t, talk=any(a <= t <= b for a, b in talk), laugh=laugh, arms=arms, eyes=eyes, dirn=-1)
    return f
def chud_face(laugh=False, talk=(), eyes=1.0):
    def f(c, t):
        darwaza_bahar(c, t, rain_a=170)
        chudail(c, 960, 2760, 2.6, t, talk=any(a <= t <= b for a, b in talk), laugh=laugh, arms='down', eyes=eyes, feet=False)
    return f
def arjun_shadow(x, s=.85, k=1.0, **kw):
    """Arjun + his big shaking shadow on the wall (lantern on the floor at the left)"""
    def f(c, t):
        parchhai(c, lambda cc: actor(cc, x, G, s, ARJUN, t, **kw), 170 * k, dx=180, dy=-60, sx=1.7, sy=1.55, ox=x, oy=G, skew=-.25, blur=6)
    return f
def hand_to_latch(k0, k1, t0, dur=1.2):
    def f(c, t):
        k = lerp(k0, k1, ease(K(t, t0, dur)))
        hx_, hy_ = lerp(300, 905, k), lerp(1150, 545, k)
        p = skia.Path(); p.moveTo(-50, 1180); p.quadTo(200, 900, hx_, hy_); c.drawPath(p, ink(70, '#34557E')); c.drawPath(p, ink(4, '#1A2A40'))
        circ(c, hx_, hy_, 34, SKIN, 4)
        for j in range(4): c.drawLine(hx_ + 10, hy_ - 20 + j * 13, hx_ + 46, hy_ - 26 + j * 13, ink(12, SKIN)); c.drawLine(hx_ + 10, hy_ - 20 + j * 13, hx_ + 46, hy_ - 26 + j * 13, ink(2, INK, 120))
    return f
def mother_sleeping(c, t):
    hut_room_night(c, t)
    c.save(); c.translate(960, 900); c.rotate(-90); actor(c, 0, 0, .9, WOMAN, t, eyes='closed', mouth='smile', bob=0); c.restore()
    razai(c, 1000, 800, 700, 240, '#8A4A6A')
    zzz(c, 1300, 560, t)
def chair_plate(c, t):
    khana_kamra(c, t); c.drawCircle(1450, 700, 300, fp('#B8C8FF', 30 + 20 * math.sin(t * 2), blur=60))

# =================================================================== cold open: 3:33, the knock, mother's voice
S(0, wallclock(0, red=.4), push=(1.1, 1.25), focus=(960, 480), after=pop(.6, '3:33', 960, 950, 120, '#FF5A4A', 3.0))
tk = T('तीन बार दस्तक हुई')
S(T('हवेली के दरवाज़े पर, धीरे से') - .2, door_q(T('ठक. ठक. ठक') + .1, 3, .62), push=(1.0, 1.15), focus=(966, 540),
  after=knocks(T('ठक. ठक. ठक') + .1, 3, .62))
S(T('ठक. ठक. ठक') - .1, door_q(T('ठक. ठक. ठक') + .1, 3, .62), push=(1.5, 1.6), focus=(966, 540), after=knocks(T('ठक. ठक. ठक') + .1, 3, .62))
S(T('और बाहर से, मेरी माँ की') - .2, door(), X(ARJUN, 600, G, .9, face=.6, eyes='wide', mouth='o', lamp='present'),
  bubbles=[B('अर्जुन, बेटा, दरवाज़ा खोलो!', 1250, 240, (-.3, 1), 'अर्जुन, बेटा, दरवाज़ा खोलो', 'बहुत ठंड है')], push=(1.0, 1.08))
S(T('बाहर बहुत ठंड है') - .1, hall(.5), cu(ARJUN, face=-.3, eyes='wide', mouth='o', sweat=True), push=(1.0, 1.08))
S(T('मेरा हाथ, कुंडी तक') - .2, door(), Fn(hand_to_latch(0, 1, T('मेरा हाथ, कुंडी तक'), 1.8)), push=(1.2, 1.4), focus=(950, 560))
S(T('पर तभी मुझे याद आया') - .2, hall(.6), cu(ARJUN, face=.2, eyes='wide', mouth='o', sweat=True),
  after=thought(1500, 330, 230, mother_sleeping, tail=(-1, 1)), push=(1.0, 1.06))
S(T('मेरी माँ तो, तीन सौ') - .2, mother_sleeping, push=(1.0, 1.08), focus=(960, 700))
S(T('तो फिर, बाहर कौन था') - .2, peek(lambda c, t: (darwaza_bahar(c, t), chudail(c, 960, 1060, 1.0, t, eyes=min(1, K(t, T('तो फिर, बाहर कौन था') + .4, 1.0)), arms='down'))),
  push=(1.0, 1.2), focus=(960, 380), after=pop(E('तो फिर, बाहर कौन था') + .1, '?', 1300, 400, 220, '#FF5A4A', 1.4))
tname = T('मेरा नाम है अर्जुन')
S(tname - .2, bahar(rain_a=120, flash_t=tname + 2.0, near=True), push=(1.0, 1.08), focus=(960, 500))

# =================================================================== 1. the rainy night
t1 = CH('बारिश की रात') + 1.4
S(t1, road(rain_a=60), Fn(lambda c, t: bus(c, lerp(-500, 900, ease(K(t, t1, 4.0))), 1010, .8, t)), push=(1.0, 1.06))
S(T('रास्ते में, घना जंगल') - .2, road(rain_a=90), Fn(lambda c, t: bus(c, lerp(700, 1500, ease(K(t, T('रास्ते में, घना जंगल'), 4.0))), 1010, .55, t)),
  push=(1.1, 1.0), focus=(1100, 700))
tb = T('शाम होते ही, ज़ोर की')
S(tb - .2, road(rain_a=230, flash_t=tb + 1.6), Fn(lambda c, t: bus(c, 1100, 1010, .8, t)), push=(1.0, 1.08))
tkh = T('और अचानक, खड़ खड़')
S(tkh - .2, road(rain_a=200), Fn(lambda c, t: bus(c, lerp(900, 1100, ease(K(t, tkh, 1.2))) + 6 * math.sin(t * 40) * (K(t, tkh, 1.6) < 1), 1010, .8, t,
                                            lights=int(t * 6) % 3 > 0, smoke=min(1, K(t, tkh + .8, 1.0)))),
  after=pop(tkh + .6, 'खड़ खड़!', 1100, 300, 110, '#E8E0D0', 1.6), push=(1.0, 1.1), focus=(1100, 700))
S(T('ड्राइवर बोला, इंजन') - .2, road(rain_a=160), Fn(lambda c, t: bus(c, 1400, 1010, .8, t, lights=False, smoke=.8)),
  X(DRIVER, 760, 1330, 1.35, face=.2, mouth=None, arms=('down', 'gesture'), talk=[sp('इंजन ख़राब है', 'कुछ नहीं होगा')]),
  bubbles=[B('इंजन ख़राब है!', 960, 140, (-.2, 1), 'इंजन ख़राब है', 'कुछ नहीं होगा')], push=(1.0, 1.05))
S(T('कंडक्टर ने कहा, आगे') - .2, road(rain_a=160), Fn(lambda c, t: bus(c, 1500, 1010, .8, t, lights=False)),
  X(CONDUCTOR, 1080, G, .9, face=-.4, mouth=None, arms=('down', 'present'), talk=[sp('आगे सूनगढ़ गाँव है', 'मत रुकना')]), X(ARJUN, 640, G, .9, face=.4, mouth='smile'),
  bubbles=[B('आगे सूनगढ़ गाँव है.', 1080, 220, (0, 1), 'आगे सूनगढ़ गाँव है')])
S(T('पर रास्ते की पुरानी हवेली') - .2, road(rain_a=160, flash_t=T('मत रुकना') - .2), cu(CONDUCTOR, face=0, mouth=None, eyes='wide', talk=[sp('पर रास्ते की पुरानी हवेली', 'मत रुकना')]),
  bubbles=[B('हवेली के पास मत रुकना!', 960, 130, (0, 1), 'पर रास्ते की पुरानी हवेली', 'मत रुकना')])
S(T('मैं हँस पड़ा') - .2, road(rain_a=120), cu(ARJUN, face=.1, laugh=True, talk=[sp('भूत प्रेत, ये सब')]),
  bubbles=[B('भूत प्रेत? सब कहानियाँ!', 960, 130, (0, 1), 'भूत प्रेत, ये सब', 'कहानियाँ होती हैं')])
tw = T('मैंने थैला उठाया')
def walker(x0, x1, t0, dur, torch_on=True, s=.8, shiver=False):
    def f(c, t):
        k = K(t, t0, dur); x = lerp(x0, x1, ease(k))
        actor(c, x, G, s, ARJUN, t, face=-.5 if x1 < x0 else .5, walk=0 < k < 1, arms=('down', 'present'), phase=3)
        thaila(c, x + 60 * s, G - 330 * s, s)
        hx_, hy_ = hand_xy(x, G, s, 'present', 1)
        on = torch_on(t) if callable(torch_on) else torch_on
        torch(c, hx_, hy_, s, on, math.pi if x1 < x0 else 0, 600)
    return f
S(tw - .2, road(rain_a=150), Fn(walker(1700, 700, tw, 6.0)), push=(1.0, 1.06))
S(T('बारिश और तेज़ हो गई') - .2, lambda c, t: (forest_night(c, t), rain(c, t, 240, 160), _mist(c, t, 800, 30)),
  Fn(walker(1500, 900, T('बारिश और तेज़ हो गई'), 4.0, shiver=True)), push=(1.0, 1.08), focus=(1000, 700))
ttor = T('मेरी टॉर्च, टिमटिमा')
def torch_cu(c, t):
    forest_night(c, t); rain(c, t, 200, 120)
    on = t < ttor + .6 or (t < ttor + 2.2 and int(t * 9) % 2)
    torch(c, 900, 640, 4.0, on, -.2, 1400)
    if not on: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 170))
S(ttor - .2, torch_cu, push=(1.0, 1.1))
tbj = T('तभी बिजली चमकी')
S(tbj - .2, lambda c, t: (haveli_bahar(c, t, rain_a=200, flash_t=tbj + .3), c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 230 * (1 - K(t, tbj + .25, .2)) if t < tbj + .9 else 0))),
  push=(1.0, 1.05))
S(T('पहाड़ी पर, एक बहुत बड़ी') - .2, bahar(rain_a=150), X(ARJUN, 1500, 1080, .8, face=-.6, eyes='wide', mouth='o'), push=(1.0, 1.15), focus=(900, 450))
S(T('टूटी खिड़कियाँ') - .2, bahar(rain_a=150, near=True), push=(1.3, 1.5), focus=(560, 520))
S(T('सूखा पेड़') - .2, bahar(rain_a=100), Fn(lambda c, t: ullu(c, 470, 520, 1.3, t, hoot=True)), push=(1.4, 1.6), focus=(320, 560),
  after=pop(T('सूखा पेड़') + .5, 'हू... हू...', 520, 300, 80, '#C8D0E0', 1.6))
tlw = T('और ऊपर की एक खिड़की में')
def window_shadow(c, t):
    haveli_bahar(c, t, rain_a=90, near=True)
    k = K(t, tlw + 1.6, 2.0)
    if 0 < k < 1:
        x = lerp(1120, 1220, k)
        parchhai(c, lambda cc: actor(cc, x, 640, .3, AMMA_BHOOT, t, bob=0), 220, ox=x, oy=640, blur=2)
S(tlw - .2, window_shadow, push=(1.6, 1.9), focus=(1172, 400))

# =================================================================== 2. the lantern amma
t2 = CH('लालटेन वाली अम्मा') + 1.4
S(t2, lambda c, t: darwaza_bahar(c, t), X(ARJUN, 0, 0, .8, face=.5, shiver=True, path=(t2, t2 + 3.5, (200, 1060), (700, 960), .9, .8)), push=(1.0, 1.05))
tdo = T('दस्तक देने को हाथ')
S(tdo - .2, lambda c, t: darwaza_bahar(c, t, open_k=ease(K(t, T('कि दरवाज़ा, अपने आप') + .4, 2.0)) * .9),
  X(ARJUN, 420, 1060, .9, face=.5, arms=('down', 'hat'), eyes='wide', mouth='o'),
  after=pop(T('कि दरवाज़ा, अपने आप') + .4, 'चर्र्र...', 960, 160, 100, '#E8E0D0', 1.8), push=(1.0, 1.06))
tam = T('सामने, हाथ में लालटेन')
S(tam - .2, lambda c, t: darwaza_bahar(c, t, open_k=.9), X(AMMA_BHOOT, 960, 960, .85, face=0, mouth='flat', lamp='present', fade=(tam, tam + 1.2, 0, 1)),
  X(ARJUN, 420, 1060, .9, face=.5, eyes='wide', mouth='o'), push=(1.0, 1.1), focus=(960, 600))
S(T('काली शॉल') - .2, hall(.7), cu(AMMA_BHOOT, face=.1, mouth='flat', lamp='present'), push=(1.0, 1.08), focus=(960, 650))
S(T('माथे पर बड़ी सी बिंदी') - .2, hall(.7), huge(AMMA_BHOOT, face=0, mouth='flat'), push=(1.0, 1.1), focus=(960, 380))
S(T('और आँखें, एकदम शांत') - .2, hall(.6), huge(AMMA_BHOOT, face=0, mouth='flat', eyes='half'), push=(1.3, 1.5), focus=(960, 520))
S(T('वो मुस्कुराईं, और बोलीं') - .2, lambda c, t: darwaza_bahar(c, t, open_k=.9), X(AMMA_BHOOT, 960, 960, .85, face=-.2, mouth=None, lamp='present', talk=[sp('आ जाओ बेटा, अंदर', 'अंदर आ जाओ')]),
  X(ARJUN, 420, 1060, .9, face=.5, mouth='flat'), bubbles=[B('आ जाओ बेटा, अंदर आ जाओ.', 960, 200, (0, 1), 'आ जाओ बेटा, अंदर', 'अंदर आ जाओ')])
S(T('बहुत दिनों बाद, कोई') - .2, hall(.7), cu(AMMA_BHOOT, face=-.1, mouth=None, lamp='present', talk=[sp('बहुत दिनों बाद, कोई', 'मेहमान आया है')]),
  bubbles=[B('बहुत दिनों बाद कोई मेहमान आया है.', 960, 120, (0, 1), 'बहुत दिनों बाद, कोई', 'मेहमान आया है')])
tin = T('अंदर एक बड़ा सा हॉल')
S(tin - .2, hall(.8), X(AMMA_BHOOT, 0, 0, .85, face=.4, lamp='present', path=(tin, tin + 3, (300, G), (700, G))),
  X(ARJUN, 0, 0, .85, face=.4, eyes='wide', mouth='o', path=(tin + .4, tin + 3.4, (80, G), (420, G))), push=(1.0, 1.06))
S(T('और दीवारों पर, घड़ियाँ') - .2, hall(.85), push=(1.5, 1.3), focus=(460, 400))
tgin = T('मैंने गिनीं')
CLOCKS = [(170, 260), (420, 200), (660, 300), (1260, 300), (1500, 210), (1760, 280), (290, 520), (560, 560), (1360, 560), (1640, 500), (120, 720), (1830, 700)]
NUMS = ['एक', 'दो', 'तीन', 'चार', 'पाँच', 'छह', 'सात', 'आठ', 'नौ', 'दस', 'ग्यारह', 'बारह']
S(tgin - .2, hall(.9), after=many(*[pop(tgin + .3 + k * .28, str(k + 1), x, y - 120, 70, '#FFD23A', 1.6) for k, (x, y) in enumerate(CLOCKS)]), push=(1.0, 1.04))
S(T('और सबकी सुइयाँ') - .2, wallclock(2), push=(1.0, 1.2), after=pop(T('तीन बजकर, तैंतीस मिनट', 1, after=T('और सबकी सुइयाँ')), '3:33', 960, 1000, 130, '#FF5A4A', 2.4))
S(T('मैंने पूछा, अम्मा, ये घड़ियाँ') - .2, hall(.8), X(ARJUN, 700, G, .85, face=.4, mouth=None, talk=[sp('अम्मा, ये घड़ियाँ बंद')]),
  X(AMMA_BHOOT, 1200, G, .85, face=-.4, mouth='flat', lamp='present'), bubbles=[B('ये घड़ियाँ बंद क्यों हैं?', 700, 240, (0, 1), 'अम्मा, ये घड़ियाँ बंद')])
S(T('अम्मा धीरे से बोलीं') - .2, hall(.6), cu(AMMA_BHOOT, face=.1, mouth=None, eyes='half', talk=[sp('ये घड़ियाँ चालीस साल', 'नहीं चलीं, बेटा')]),
  bubbles=[B('चालीस साल से नहीं चलीं, बेटा.', 960, 120, (0, 1), 'ये घड़ियाँ चालीस साल', 'नहीं चलीं, बेटा')])
S(T('उस रात से, इस हवेली में') - .2, hall(.5), push=(1.0, 1.25), focus=(1300, 500))
tkey = T('फिर उन्होंने, गले में')
S(tkey - .2, hall(.6), huge(AMMA_BHOOT, face=0, mouth='flat', arms=('chin', 'down')), Fn(lambda c, t: chabi(c, 1010, 900, 1.6, .2, glow=ease(K(t, tkey + .6, 1.0)))),
  push=(1.0, 1.1), focus=(960, 800))
S(T('और कुछ नहीं बोलीं') - .2, hall(.6), X(AMMA_BHOOT, 0, 0, .85, face=-.5, lamp='present', path=(T('और कुछ नहीं बोलीं'), T('और कुछ नहीं बोलीं') + 3, (1100, G), (1700, G))),
  X(ARJUN, 600, G, .85, face=.4, mouth='flat', eyes='half'), push=(1.0, 1.06))

# =================================================================== 3. two plates
t3 = CH('दो थालियाँ') + 1.4
S(t3, khana(plates=1), X(AMMA_BHOOT, 1100, G, .85, face=-.3, mouth='smile', arms=('present', 'present')), push=(1.0, 1.06))
def big_thali(c, t):
    _grad(c, '#2A1E22', '#160E12', 0, 1080); rect(c, 0, 600, 1920, 1080, '#5A3420', 0); thali(c, 960, 760, 3.6, t=t)
    c.drawCircle(1500, 300, 300, fp('#FFB040', 50, blur=60))
S(T('गरम रोटी, दाल') - .2, big_thali, push=(1.0, 1.1), focus=(960, 700))
S(T('पर थालियाँ लगाईं, दो') - .2, khana(), after=pop(T('पर थालियाँ लगाईं, दो') + 1.2, '2', 1040, 380, 200, '#FFD23A', 1.8), push=(1.0, 1.05))
def arjun_at_table(c, t, **kw):
    actor(c, 700, 1030, .95, ARJUN, t, face=.3, **kw)
    rect(c, 360, 780, 1660, 830, '#5A3420', 5, r=8); thali(c, 700, 770, 1.0, t=t); thali(c, 1400, 770, 1.0, t=t); lalten(c, 1040, 780, .7, t)
S(T('एक मेरे सामने') - .2, khana(), Fn(lambda c, t: arjun_at_table(c, t, mouth='smile')), push=(1.0, 1.08), focus=(800, 650))
S(T('और एक, खाली कुर्सी') - .2, chair_plate, push=(1.2, 1.5), focus=(1450, 720))
S(T('मैंने पूछा, अम्मा, ये दूसरी') - .2, khana(), Fn(lambda c, t: arjun_at_table(c, t, mouth=('open', 'mid')[int(t * 9) % 2] if T('अम्मा, ये दूसरी थाली') <= t <= E('किसकी है') else 'flat')),
  bubbles=[B('ये दूसरी थाली किसकी है?', 700, 260, (0, 1), 'अम्मा, ये दूसरी थाली', 'किसकी है')], push=(1.0, 1.05))
tkh2 = T('अम्मा ने खिड़की की तरफ़')
S(tkh2 - .2, lambda c, t: (khana_kamra(c, t), bijli(c, t, tkh2 + 1.4, bolt=False)), X(AMMA_BHOOT, 1150, G, .9, face=.6, mouth='flat'), push=(1.0, 1.1), focus=(1300, 500))
S(T('उसकी, जो रात को आएगा') - .2, hall(.5), huge(AMMA_BHOOT, face=0, mouth=None, eyes='half', talk=[sp('उसकी, जो रात को आएगा')]),
  after=flash(E('उसकी, जो रात को आएगा') + .2), bubbles=[B('उसकी... जो रात को आएगा.', 960, 110, (0, 1), 'उसकी, जो रात को आएगा')])
trt = T('मेरे हाथ से, रोटी का')
def roti_drop(c, t):
    big_thali(c, t)
    k = K(t, trt + .6, .7); roti(c, lerp(760, 820, k), lerp(200, 700, k * k), 2.0)
S(trt - .2, roti_drop, push=(1.0, 1.06), after=pop(trt + 1.3, 'धप्प.', 1300, 400, 90, '#E8E0D0', 1.2))
tjh = T('फिर अम्मा मेरे पास झुकीं')
S(tjh - .2, khana(), Fn(lambda c, t: arjun_at_table(c, t, eyes='wide', mouth='o')), X(AMMA_BHOOT, 1050, G, .95, face=-.6, mouth='flat', tilt=-10),
  push=(1.0, 1.15), focus=(860, 560))
S(T('बेटा, आज रात एक बात') - .2, hall(.45), huge(AMMA_BHOOT, face=0, mouth=None, eyes='half', talk=[sp('बेटा, आज रात एक बात', 'याद रखना')]), push=(1.15, 1.3), focus=(960, 520))
S(T('ठीक तीन बजकर तैंतीस मिनट पर, कोई') - .2, wallclock(3, red=.8), push=(1.0, 1.25))
tmk = T('दरवाज़ा मत खोलना. जवाब')
S(T('कोई भी आवाज़ आए') - .2, door(lamp=.5), push=(1.0, 1.2), focus=(966, 540))
S(T('मैंने हँसने की कोशिश') - .2, khana(), cu(ARJUN, face=.1, mouth='smile', eyes='half', sweat=True), push=(1.0, 1.06))
S(T('पर अम्मा नहीं हँसीं') - .2, hall(.4), huge(AMMA_BHOOT, face=0, mouth='flat'), push=(1.2, 1.35), focus=(960, 520))

# =================================================================== 4. the shadow
t4 = CH('परछाईं') + 1.4
S(t4, kamra, X(ARJUN, 760, 900, .8, face=.3, eyes='half', mouth='flat', arms=('hold', 'hold')), push=(1.0, 1.06))
tch = T('आधी रात को, ऊपर से')
S(tch - .2, kamra, cu(ARJUN, face=.1, eyes='wide', mouth='o', pupil=-1.0),
  after=many(pop(T('छम. छम. छम') + 0.0, 'छम...', 600, 220, 100, '#C8D0E0', 1.2), pop(T('छम. छम. छम') + .9, 'छम...', 1000, 160, 100, '#C8D0E0', 1.2), pop(T('छम. छम. छम') + 1.8, 'छम...', 1400, 220, 100, '#C8D0E0', 1.2)))
tchm = T('छम. छम. छम')
def payal_feet(c, t):
    _grad(c, '#1E1418', '#0A0608', 0, 1080)
    for k in range(9): c.drawLine(0, 700 + k * 45, 1920, 700 + k * 45, ink(3, '#2A1A14'))
    c.drawCircle(300, 900, 400, fp('#FFB040', 40, blur=80))
    k = K(t, tchm, 3.2); x = lerp(1700, 300, k); lift = 40 * abs(math.sin(k * math.pi * 3))
    c.drawLine(x, 300, x, 840 - lift, ink(70, '#B4C2BA'))
    oval(c, x - 50, 820 - lift, x + 150, 880 - lift, '#B4C2BA', 5)
    for j in range(7): circ(c, x - 30 + j * 12, 790 - lift + 6 * math.sin(j), 12, '#D8DCE4', 3)
    p = skia.Path(); p.moveTo(x - 260, 260); p.lineTo(x + 260, 260); p.lineTo(x + 300, 640)
    for j in range(10): p.lineTo(x + 300 - j * 60, 640 + (30 if j % 2 else 0))
    p.close(); shape(c, p, '#3E5248', 5)
S(tchm - .1, payal_feet, push=(1.0, 1.06), after=many(pop(tchm + .1, 'छम...', 600, 220, 100, '#C8D0E0', 1.0), pop(tchm + 1.1, 'छम...', 1000, 160, 100, '#C8D0E0', 1.0), pop(tchm + 2.1, 'छम...', 1400, 220, 100, '#C8D0E0', 1.0)))
tpy = T('जैसे कोई, पायल पहन')
def payal_shadow(c, t):
    seedhi_andhera(c, t, doll=False)
    k = K(t, tpy, 3.0); x = lerp(1500, 500, k)
    parchhai(c, lambda cc: chudail(cc, x, 1000, .9, t, arms='down', eyes=0), 160, dx=0, dy=-80, sx=1.3, sy=1.2, ox=x, oy=1000, skew=.3, blur=10)
S(tpy - .2, payal_shadow, push=(1.0, 1.06))
tll = T('मैं लालटेन लेकर बाहर')
S(tll - .2, stairs(lamp=.7), X(ARJUN, 0, 0, .7, face=-.4, lamp='present', eyes='wide', path=(tll, tll + 3.0, (1700, 1080), (1300, 1040))), push=(1.0, 1.05))
tgd = T('सीढ़ियों पर, एक पुरानी')
S(tgd - .2, lambda c, t: (seedhi_andhera(c, t, doll=False), gudiya(c, 960, 1040, 3.0, t, 0)), push=(1.0, 1.12), focus=(960, 560))
tgr = T('मैं आगे बढ़ा, तो लगा')
S(tgr - .2, lambda c, t: (seedhi_andhera(c, t, doll=False), gudiya(c, 960, 1040, 3.0, t, ease(K(t, T('उसकी गर्दन मेरी तरफ़'), .6)), ease(K(t, T('उसकी गर्दन मेरी तरफ़') + .4, .4)))),
  push=(1.0, 1.35), focus=(960, 480))
tgb = T('मैं घबरा कर नीचे आया')
S(tgb - .2, stairs(lamp=.7, doll_turn=1, doll_glow=1), X(ARJUN, 0, 0, .7, face=.5, lamp='present', eyes='wide', mouth='o', path=(tgb, tgb + 2.2, (900, 620), (1600, 1060), .6, .75)), push=(1.0, 1.05))
tps = T('वहाँ अम्मा, लालटेन के सामने')
def lantern_floor(c, t): hall_lantern_floor(c, t, 700)
S(tps - .2, lantern_floor, Fn(arjun_shadow(1350, eyes='wide', mouth='o')), X(ARJUN, 1350, G, .85, face=-.4, eyes='wide', mouth='o'),
  X(AMMA_BHOOT, 0, 0, .85, face=.4, path=(tps + .3, tps + 4.0, (200, G), (1000, G))), push=(1.0, 1.05))
S(T('दीवार पर, मेरी परछाईं') - .2, lantern_floor, Fn(arjun_shadow(1350, eyes='wide', mouth='o')), X(ARJUN, 1350, G, .85, face=-.4, eyes='wide', mouth='o', shiver=True),
  X(AMMA_BHOOT, 1000, G, .85, face=.3), push=(1.1, 1.3), focus=(1500, 420))
tnone = T('पर अम्मा की... कोई')
S(tnone - .2, lantern_floor, X(AMMA_BHOOT, 1000, G, .85, face=.3, mouth='flat'), push=(1.2, 1.45), focus=(1080, 520),
  after=pop(tnone + 1.6, '?', 1400, 300, 220, '#FF5A4A', 1.6))
S(T('मेरा दिल, ज़ोर ज़ोर से') - .2, hall(.6), cu(ARJUN, face=0, eyes='wide', mouth='o', beat=True, sweat=True),
  after=many(pop(T('मेरा दिल, ज़ोर ज़ोर से') + .5, 'धक् धक्', 1450, 300, 90, '#D94F4A', 2.4)), push=(1.0, 1.08))
S(T('फिर मेरी नज़र, दीवार पर') - .2, hall(.7), X(ARJUN, 300, G, .85, face=.5, lamp='present'), push=(1.0, 1.6), focus=(960, 400))
def photo_cu(c, t):
    _grad(c, '#2A1E2A', '#140E16', 0, 1080); tasveer(c, 960, 520, 2.1, t)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#05030A', 70 * (1 - flicker(t))))
S(T('उसमें अम्मा थीं') - .2, photo_cu, push=(1.0, 1.25), focus=(820, 500))
S(T('साथ में एक नौजवान') - .2, photo_cu, push=(1.2, 1.4), focus=(1100, 480))
S(T('और नीचे लिखा था') - .2, photo_cu, push=(1.3, 1.6), focus=(960, 950))
S(T('यानी चालीस साल पहले') - .2, lambda c, t: (haveli_hall(c, t, .6), tasveer(c, 560, 500, 1.3, t)), X(AMMA_BHOOT, 1350, 1330, 1.35, face=-.2, mouth='flat'), push=(1.0, 1.06))
S(T('और अम्मा, आज भी') - .2, hall(.45), huge(AMMA_BHOOT, face=0, mouth='smirk', eyes='half'), push=(1.0, 1.35), focus=(960, 520))

# =================================================================== 5. 3:33
t5 = CH('तीन बजकर तैंतीस') + 1.4
S(t5, hall(.5), X(ARJUN, 1650, G, .75, face=-.3, eyes='wide', mouth='flat', arms=('hold', 'hold'), shiver=True), push=(1.0, 1.1), focus=(1500, 700))
trg = T('सारी बारह घड़ियाँ, एक साथ')
S(T('और तभी, बिल्कुल अचानक') - .2, lambda c, t: haveli_hall(c, t, .8, ring=1.0 if t > trg else 0, clock_glow=.6 if t > trg else 0), push=(1.0, 1.08),
  quake=lambda t: .6 if t > trg else 0, after=many(pop(trg + .2, 'टन!', 500, 200, 130, '#FFD23A', .8), pop(trg + 1.0, 'टन!', 1400, 260, 130, '#FFD23A', .8)))
ttn = T('टन. टन. टन')
S(ttn - .2, bigclock(ring=1.0, glow=.5), push=(1.2, 1.35), focus=(960, 500),
  after=many(pop(ttn, 'टन!', 500, 260, 130, '#FFD23A', .6), pop(ttn + .6, 'टन!', 1400, 300, 130, '#FFD23A', .6), pop(ttn + 1.2, 'टन!', 960, 160, 130, '#FFD23A', .6)))
S(T('फिर सन्नाटा') - .2, lambda c, t: (haveli_hall(c, t, .05), glow_eyes(c, 1650, G, .75, -.3, '#FFFFFF', .5, t=t)), push=(1.0, 1.04))
tds = T('और फिर, दरवाज़े पर दस्तक')
S(tds - .2, door_q(tds + 1.0, 3, .5), push=(1.0, 1.1), focus=(966, 540), after=knocks(tds + 1.0, 3, .5))
S(T('अर्जुन, बेटा, दरवाज़ा खोलो. वही') - .2, door(lamp=.6), X(ARJUN, 1500, G, .85, face=-.5, eyes='wide', mouth='o'),
  bubbles=[B('अर्जुन, बेटा, दरवाज़ा खोलो...', 900, 200, (0, 1), 'अर्जुन, बेटा, दरवाज़ा खोलो. वही')])
S(T('मेरी माँ की आवाज़. फिर') - .2, hall(.5), cu(ARJUN, face=-.2, eyes='wide', mouth='o'), push=(1.0, 1.08))
S(T('फिर मेरी छोटी बहन') - .2, door(lamp=.6), bubbles=[B('भैया, मुझे डर लग रहा है!', 960, 200, (0, 1), 'भैया, मुझे डर लग', 'खोलो ना')], push=(1.0, 1.12), focus=(966, 540))
S(T('मेरी आँखों में आँसू') - .2, hall(.5), cu(ARJUN, face=0, eyes='half', mouth='flat', tear=True), push=(1.0, 1.06))
tut = T('मैं उठा. मेरा हाथ')
S(tut - .2, door(lamp=.6), X(ARJUN, 0, 0, .9, face=-.4, arms=('down', 'present'), path=(tut, tut + 2.4, (1600, G), (1150, G))), push=(1.0, 1.06))
tjk = T('और मैंने, दरवाज़े की दरार')
def eye_at_crack(c, t):
    darwaza_andar(c, t, lamp=.5)
    actor(c, 1080, 1330, 1.45, ARJUN, t, face=-.8, eyes='wide', mouth='o')
    c.drawRect(skia.Rect(930, 0, 990, 1080), fp('#BFD0F0', 60, blur=20))
S(tjk - .2, eye_at_crack, push=(1.0, 1.1), focus=(960, 500))
tlo = T('बाहर, बारिश में, एक लंबी')
S(tlo - .2, peek(outside_chudail('down', eyes=.3)), push=(1.0, 1.1), focus=(960, 600))
S(T('ज़मीन तक लंबे, काले बाल') - .2, peek(outside_chudail('down', eyes=.3)), push=(1.4, 1.2), focus=(960, 700))
tlal = T('लाल लाल चमकती आँखें')
S(tlal - .2, chud_face(eyes=1.0), push=(1.0, 1.15), focus=(960, 420), after=flash(tlal + .1))
S(T('और उसके पैर... उल्टे') - .2, ulte_pair, push=(1.0, 1.12), focus=(960, 760))
S(T('एड़ियाँ आगे') - .2, ulte_pair, push=(1.2, 1.5), focus=(1100, 760),
  after=many(pop(T('एड़ियाँ आगे') + .2, 'एड़ी', 760, 620, 70, '#FFD23A', 2.6), pop(T('और उँगलियाँ पीछे'), 'उँगलियाँ', 1340, 620, 70, '#FFD23A', 2.4)))
S(T('वो चुड़ैल, मेरी माँ की आवाज़ में') - .2, peek(outside_chudail('knock', talk=[sp('वो चुड़ैल, मेरी माँ', 'मुझे बुला रही थी')])), push=(1.0, 1.1), focus=(960, 420),
  bubbles=[B('अर्जुन... दरवाज़ा खोलो...', 960, 140, (0, 1), 'वो चुड़ैल, मेरी माँ', 'मुझे बुला रही थी')])
tph = T('मैं पीछे हटा')
S(tph - .2, door(lamp=.5), X(ARJUN, 0, 0, .9, face=-.5, eyes='wide', mouth='o', path=(tph, tph + 1.4, (1150, G), (1500, G))), push=(1.0, 1.06))
tmud = T('मैंने मुड़ कर देखा')
S(tmud - .1, hall(.5), huge(AMMA_BHOOT, face=0, mouth='flat', glow='#FFD23A', glow_t=T('ठीक मेरे पीछे खड़ी थीं')), push=(1.6, 1.25), focus=(960, 480),
  after=flash(T('ठीक मेरे पीछे खड़ी थीं')), quake=lambda t: max(0, 1 - abs(t - T('ठीक मेरे पीछे खड़ी थीं')) / .4))
S(T('उनकी आँखें, पीली') - .2, hall(.3), huge(AMMA_BHOOT, face=0, mouth='flat', glow='#FFD23A'), push=(1.4, 1.7), focus=(960, 520))
S(T('और वो फुसफुसाईं') - .2, hall(.3), huge(AMMA_BHOOT, face=0, mouth=None, glow='#FFD23A', talk=[sp('मैंने कहा था ना')]), push=(1.3, 1.4), focus=(960, 540),
  bubbles=[B('मैंने कहा था ना... मत खोलना.', 960, 110, (0, 1), 'मैंने कहा था ना', 'दरवाज़ा मत खोलना', 2)])

# =================================================================== 6. Amma's secret
t6 = CH('अम्मा का राज़') + 1.4
S(t6, hall(.6), X(ARJUN, 600, G, .8, face=.4, eyes='wide', mouth='o', shiver=True, arms=('hold', 'hold')),
  X(AMMA_BHOOT, 1250, G, .85, face=-.4, mouth='flat', lamp='present', glow='#FFD23A', glow_a=.5), push=(1.0, 1.06))
S(T('वो बोलीं, डरो मत') - .2, hall(.7), cu(AMMA_BHOOT, face=-.1, mouth=None, talk=[sp('डरो मत बेटा', 'कुछ नहीं करूँगी')]),
  bubbles=[B('डरो मत बेटा.', 960, 120, (0, 1), 'डरो मत बेटा', 'कुछ नहीं करूँगी')])
S(T('मैंने हिम्मत करके पूछा') - .2, hall(.7), cu(ARJUN, face=.1, mouth=None, eyes='wide', talk=[sp('अम्मा, आपकी परछाईं क्यों')]),
  bubbles=[B('आपकी परछाईं क्यों नहीं है?', 960, 120, (0, 1), 'अम्मा, आपकी परछाईं क्यों', 'नहीं है')])
S(T('अम्मा ने कहा, क्योंकि') - .2, hall(.6), cu(AMMA_BHOOT, face=0, mouth=None, eyes='half', a=.8, talk=[sp('क्योंकि मैं भी, चालीस', 'अटकी हुई हूँ')]),
  bubbles=[B('मैं भी इसी रात में अटकी हूँ.', 960, 120, (0, 1), 'क्योंकि मैं भी, चालीस', 'अटकी हुई हूँ')], push=(1.0, 1.1))
tbt = T('फिर उन्होंने बताया')
S(tbt - .2, fb(lambda c, t: haveli_bahar(c, t, rain_a=160, near=True)), push=(1.0, 1.06), after=pop(tbt + .4, 'चालीस साल पहले...', 960, 200, 80, '#F2E6C8', 3.0))
tmd = T('उनका बेटा मदन')
def madan_walk(c, t):
    jungle_sadak(c, t, rain_a=180)
    k = K(t, tmd - 1.0, 5.0); x = lerp(1700, 900, ease(k))
    actor(c, x, G, .85, MADAN, t, face=-.5, walk=0 < k < 1, arms=('down', 'present'), phase=2)
    chhata(c, *hand_xy(x, G, .85, 'present', 1), .9, '#2A2A3A')
S(T('चालीस साल पहले, ऐसी ही') - .2, fb(madan_walk), push=(1.0, 1.06))
S(T('शहर से लौट रहा था') - .2, fb(lambda c, t: (jungle_sadak(c, t, rain_a=180), chhata(c, *hand_xy(960, 1280, 1.4, 'present', 1), 1.4, '#2A2A3A'))), cu(MADAN, face=-.2, mouth='smile', arms=('down', 'present')), push=(1.0, 1.06))
S(T('तीन बजकर तैंतीस पर, दरवाज़े पर मदन') - .2, fb(lambda c, t: darwaza_andar(c, t)), X(AMMA_BHOOT, 1350, G, .85, face=-.5, eyes='wide', mouth='o', lamp='present'),
  bubbles=[B('माँ, दरवाज़ा खोलो!', 900, 200, (0, 1), 'माँ, दरवाज़ा खोलो. अम्मा')], push=(1.0, 1.06))
S(T('माँ, दरवाज़ा खोलो. अम्मा') - .1, fb(lambda c, t: haveli_hall(c, t, .8)), cu(AMMA_BHOOT, face=-.2, eyes='wide', mouth='smile', arms=('hat', 'hat')), push=(1.0, 1.06))
tdk = T('अम्मा ने दौड़ कर')
S(tdk - .2, fb(lambda c, t: darwaza_andar(c, t, open_k=ease(K(t, tdk + 1.2, 1.4)))), X(AMMA_BHOOT, 0, 0, .85, face=-.5, mouth='smile', path=(tdk, tdk + 1.2, (1500, G), (1180, G))),
  push=(1.0, 1.08))
tnm = T('पर बाहर मदन नहीं था')
def door_open_chudail(c, t):
    darwaza_andar(c, t, open_k=1.0)
    c.save(); c.clipRect(skia.Rect(962, 90, 1372, 900)); chudail(c, 1170, 1000, .9, t, arms='reach', dirn=-1, eyes=ease(K(t, T('बाहर वो चुड़ैल थी'), .4))); c.restore()
S(tnm - .2, fb(door_open_chudail), X(AMMA_BHOOT, 760, G, .85, face=.5, eyes='wide', mouth='o', arms=('hat', 'hat')), after=flash(T('बाहर वो चुड़ैल थी')), push=(1.0, 1.1), focus=(1100, 500))
S(T('उस रात के बाद, न मदन') - .2, fb(lambda c, t: (jungle_sadak(c, t, rain_a=140), chhata(c, 1100, 1010, 1.1, '#2A2A3A', rot=100))), push=(1.0, 1.1), focus=(1100, 800))
S(T('न अम्मा इस हवेली से') - .2, lambda c, t: haveli_bahar(c, t, rain_a=120, near=True),
  Fn(lambda c, t: parchhai(c, lambda cc: actor(cc, 1170, 640, .3, AMMA_BHOOT, t, bob=0), 220, ox=1170, oy=640, blur=2)), push=(1.6, 1.8), focus=(1172, 400))
ttb = T('तब से, हर बरसात की रात')
S(ttb - .2, lambda c, t: darwaza_bahar(c, t, open_k=.9), X(AMMA_BHOOT, 960, 960, .85, face=.3, mouth='smile', lamp='present'),
  X(FARMER, 0, 0, .9, face=.5, shiver=True, path=(ttb, ttb + 2.5, (100, 1060), (520, 1060))), X(POOR_MAN, 0, 0, .9, face=-.5, shiver=True, path=(ttb + 1, ttb + 3.5, (1900, 1060), (1450, 1060))),
  push=(1.0, 1.05))
S(T('उसी चुड़ैल से बचाती हैं') - .2, door(lamp=.7), X(AMMA_BHOOT, 1166, G, .9, face=0, mouth='flat', lamp='present', glow='#FFD23A', glow_a=.8, arms=('hat', 'present')), push=(1.0, 1.1), focus=(1166, 600))
S(T('अब मैं समझ गया') - .2, hall(.6), cu(ARJUN, face=.2, eyes='wide', mouth='o'), push=(1.0, 1.06))
S(T('वो दूसरी थाली, मदन') - .2, chair_plate, push=(1.2, 1.5), focus=(1420, 720))
def amma_window(c, t):
    _grad(c, '#1E161E', '#0E0A0E', 0, 1080); rect(c, 560, 140, 1360, 820, '#0A0E1C', 8, r=16)
    c.save(); c.clipRect(skia.Rect(566, 146, 1354, 814)); jungle_sadak(c, t, rain_a=200); c.restore()
    c.drawLine(960, 140, 960, 820, ink(8, '#3A2A1A')); rect(c, 0, 860, 1920, 1080, '#22181C', 0)
S(T('चालीस साल से, एक माँ') - .2, amma_window, X(AMMA_BHOOT, 960, 1150, 1.0, face=0, eyes='closed', mouth='flat', lamp='present', tear=True), push=(1.0, 1.08))

# =================================================================== 7. stopped time
t7 = CH('रुका हुआ समय') + 1.4
S(t7, door_q(t7 + 1.0, 2, .7), X(ARJUN, 1600, G, .85, face=-.5, eyes='wide', mouth='o'), push=(1.0, 1.06))
S(T('माँ, मैं मदन हूँ') - .2, door(lamp=.6), X(AMMA_BHOOT, 1500, G, .85, face=-.5, eyes='wide', mouth='o', lamp='present'),
  bubbles=[B('माँ, मैं मदन हूँ...', 900, 200, (0, 1), 'माँ, मैं मदन हूँ', 'खोलो ना, माँ')], push=(1.0, 1.06))
S(T('अम्मा की आँखों से आँसू') - .2, hall(.6), cu(AMMA_BHOOT, face=0, eyes='half', mouth='flat', tear=True), push=(1.0, 1.08))
tkp = T('उनका काँपता हाथ')
S(tkp - .2, door(lamp=.6), X(AMMA_BHOOT, 0, 0, .85, face=-.5, arms=('down', 'present'), shiver=True, path=(tkp, tkp + 2.0, (1500, G), (1150, G))), push=(1.0, 1.08), focus=(1100, 600))
tpk = T('इस बार, मैंने उनका हाथ')
S(tpk - .2, door(lamp=.6), X(AMMA_BHOOT, 1150, G, .85, face=-.5, arms=('down', 'present'), eyes='wide', mouth='o'),
  X(ARJUN, 0, 0, .9, face=-.5, arms=('down', 'present'), mouth=None, talk=[sp('नहीं अम्मा, वो मदन')], path=(tpk, tpk + .8, (1700, G), (1420, G))),
  bubbles=[B('नहीं अम्मा, वो मदन नहीं है!', 1300, 220, (0, 1), 'नहीं अम्मा, वो मदन')])
tla = T('चुड़ैल ज़ोर से हँसी')
S(tla - .2, chud_face(laugh=True), push=(1.0, 1.2), focus=(960, 420), quake=.4, after=pop(T('ही ही ही ही'), 'ही ही ही ही!', 960, 980, 110, '#FF5A4A', 2.2))
tdz = T('और दरवाज़ा, ज़ोर ज़ोर से')
S(tdz - .2, lambda c, t: darwaza_andar(c, t, shake=1.0, lamp=.6), X(ARJUN, 1500, G, .85, face=-.5, eyes='wide', mouth='o', arms=('hat', 'hat')), quake=.5,
  after=many(pop(tdz + .6, 'धड़ाम!', 800, 260, 130, '#E8E0D0', .8), pop(tdz + 1.6, 'धड़ाम!', 1200, 320, 130, '#E8E0D0', .8)))
tyd = T('तभी मुझे, अम्मा की बात')
S(tyd - .2, hall(.6), cu(ARJUN, face=.2, eyes='wide', mouth='o'), after=thought(1500, 330, 230, lambda c, t: haveli_hall(c, t, 1.0, portrait=False)), push=(1.0, 1.06))
S(T('अगर समय रुका है') - .2, hall(.7), push=(1.0, 1.3), focus=(960, 400))
S(T('मैं चिल्लाया, अम्मा') - .2, hall(.7), cu(ARJUN, face=.3, mouth=None, eyes='wide', talk=[sp('अम्मा, वो चाबी')], arms=('down', 'gesture')),
  bubbles=[B('अम्मा, वो चाबी!', 960, 120, (0, 1), 'अम्मा, वो चाबी')])
tgk = T('अम्मा ने गले से')
S(tgk - .2, hall(.7), cu(AMMA_BHOOT, face=0, mouth='flat', eyes='wide', arms=('down', 'present')),
  Fn(lambda c, t: chabi(c, *hand_xy(960, 1280, 1.4, 'present', 1), 1.4, .3, glow=ease(K(t, tgk + .5, 1.0)))), push=(1.0, 1.08))
tdg = T('मैं दौड़ कर, हॉल की सबसे')
S(tdg - .2, hall(.8), X(ARJUN, 0, 0, .85, face=.5, eyes='wide', path=(tdg, tdg + 2.4, (200, G), (1000, G))), push=(1.0, 1.1), focus=(1120, 600))
tcb = T('चाबी लगाई, और घुमाई')
S(tcb - .2, bigclock(key=True, keyrot=lambda t: 90 * ease(K(t, T('कर्र. कर्र. कर्र'), 2.0))), push=(1.0, 1.2), focus=(1040, 760),
  after=many(pop(T('कर्र. कर्र. कर्र'), 'कर्र!', 600, 300, 110, '#E8E0D0', .7), pop(T('कर्र. कर्र. कर्र') + .7, 'कर्र!', 1400, 360, 110, '#E8E0D0', .7), pop(T('कर्र. कर्र. कर्र') + 1.4, 'कर्र!', 960, 200, 110, '#E8E0D0', .7)))
tsui = T('और बड़ी सुई, एक मिनट')
S(tsui - .2, bigclock(h=lambda t: H333 + ease(K(t, tsui + .8, 1.2)) / 60, glow=.4), push=(1.25, 1.4), focus=(960, 420),
  after=pop(T('तीन बजकर, चौंतीस मिनट'), '3:34', 960, 1000, 130, '#FFD23A', 3.0))
ttik = T('टिक. टिक. टिक')
S(ttik - .2, bigclock(h=H333 + 1 / 60, run=True, glow=.8), push=(1.0, 1.06),
  after=many(*[pop(ttik + k * .6, 'टिक!', 600 + k * 360, 280 + 40 * (k % 2), 100, '#FFD23A', .5) for k in range(3)]))
tek = T('एक एक करके, सारी घड़ियाँ')
S(tek - .2, lambda c, t: haveli_hall(c, t, .9, run=True, h=H333 + 1 / 60, clock_glow=.3 + .5 * ease(K(t, tek, 2.5))), push=(1.0, 1.08))
tchk = T('बाहर, चुड़ैल ज़ोर से चीखी')
S(tchk - .2, outside_chudail('up', laugh=True, s=1.0), quake=.8, push=(1.0, 1.1), focus=(960, 400), after=pop(tchk + .6, 'आआआ!', 960, 140, 140, '#FF5A4A', 1.6))
tkr = T('आसमान में, सुबह की पहली')
S(tkr - .2, lambda c, t: (haveli_bahar(c, t, 'dawn', near=True), subah_kiran(c, t, ease(K(t, tkr, 2.0)), 1500, 700)), push=(1.0, 1.08))
tgh = T('और वो चुड़ैल, धुएँ की')
def dissolve(c, t):
    darwaza_bahar(c, t, rain_a=0); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFB860', 90))
    k = ease(K(t, tgh + .4, 2.6)); chudail(c, 960, 1060, 1.0, t, arms='up', laugh=True, a=1 - k, smoke=k, dirn=-1)
    dhuan(c, t, tgh + .6, 960, 600, 3.0, 600)
    subah_kiran(c, t, .8, 1700, -50)
S(tgh - .2, dissolve, push=(1.0, 1.06))

# =================================================================== 8. morning
t8 = CH('सुबह') + 1.4
S(t8, hall(1.0, dawn=1.0, run=True, h=H333 + .03), X(AMMA_BHOOT, 1200, G, .85, face=-.3, mouth='smile', a=.85), X(ARJUN, 700, G, .85, face=.4, mouth='o'), push=(1.0, 1.06))
tmdn = T('और दरवाज़े पर, धूप में')
S(tmdn - .2, door(open_k=1.0, dawn=1.0, crack=0), X(MADAN, 1170, G, .85, face=0, mouth='smile', fade=(tmdn + .3, tmdn + 2.0, 0, 1)),
  after=lambda c, t: sparkles_around(c, t, 1170, 600, 200, 300, n=8, col='#FFF2C8', size=14), push=(1.0, 1.08), focus=(1170, 600))
S(T('बिल्कुल उस तस्वीर वाला') - .2, lambda c, t: (photo_cu(c, t), c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFB860', 50))), push=(1.2, 1.4), focus=(1100, 480))
S(T('वो बोला, माँ, चलो') - .2, door(open_k=1.0, dawn=1.0, crack=0), cu(MADAN, face=0, mouth=None, talk=[sp('माँ, चलो', 'घर चलते हैं')]),
  bubbles=[B('माँ, चलो. अब घर चलते हैं.', 960, 120, (0, 1), 'माँ, चलो', 'घर चलते हैं')])
S(T('अम्मा ने मेरे सिर पर') - .2, hall(1.0, dawn=1.0, run=True), X(AMMA_BHOOT, 1080, G, .85, face=-.4, mouth='smile', arms=('hat', 'down')), X(ARJUN, 820, G, .78, face=.4, eyes='closed', mouth='smile'),
  push=(1.0, 1.1), focus=(960, 600))
S(T('शुक्रिया बेटा') - .2, hall(1.0, dawn=1.0, run=True), cu(AMMA_BHOOT, face=0, mouth=None, tear=True, talk=[sp('शुक्रिया बेटा', 'सुबह हुई है')]),
  bubbles=[B('चालीस साल बाद, आज सुबह हुई है.', 960, 120, (0, 1), 'शुक्रिया बेटा', 'सुबह हुई है')])
tgy = T('और दोनों, रोशनी में')
S(tgy - .2, door(open_k=1.0, dawn=1.0, crack=0), X(AMMA_BHOOT, 0, 0, .8, face=.3, mouth='smile', path=(tgy, tgy + 3.5, (900, G), (1110, G)), fade=(tgy + 1.5, tgy + 4.5, 1, 0)),
  X(MADAN, 1240, G, .82, face=-.2, mouth='smile', fade=(tgy + 1.5, tgy + 4.5, 1, 0)),
  after=lambda c, t: sparkles_around(c, t, 1170, 600, 250, 350, n=14, col='#FFF2C8', size=16), push=(1.0, 1.1), focus=(1170, 600))
tak = T('मेरी आँख खुली')
S(tak - .2, lambda c, t: haveli_hall(c, t, 1.0, ruin=1.0, dawn=.5, run=True, portrait=False), X(ARJUN, 900, 980, .85, face=0, eyes='half', rot=-80), push=(1.0, 1.06))
S(T('छत टूटी हुई थी') - .2, lambda c, t: haveli_hall(c, t, 1.0, ruin=1.0, dawn=.6, run=True, portrait=False), push=(1.3, 1.5), focus=(900, 200))
S(T('चारों तरफ़ धूल और जाले') - .2, lambda c, t: haveli_hall(c, t, 1.0, ruin=1.0, dawn=.4, run=True, portrait=False), push=(1.5, 1.7), focus=(250, 300))
S(T('जैसे यहाँ बरसों से') - .2, bahar(mode='day', near=True, lamp=0), X(ARJUN, 400, 1080, .9, face=.5, eyes='wide', mouth='o'), push=(1.0, 1.08))
S(T('पर दीवार पर, बारह की बारह') - .2, lambda c, t: haveli_hall(c, t, 1.0, ruin=1.0, dawn=.5, run=True, portrait=False), push=(1.2, 1.0), focus=(960, 400),
  after=many(*[pop(T('टिक टिक कर रही थीं') + k * .5, 'टिक', 400 + k * 500, 140, 80, '#FFD23A', .4) for k in range(3)]))
S(T('गाँव वालों ने बताया') - .2, village, X(GAON_BABA, 1200, G, .9, face=-.4, mouth=None, arms=('down', 'gesture'), talk=[sp('वो हवेली तो, चालीस', 'वीरान है')]),
  X(ARJUN, 720, G, .85, face=.4, eyes='wide', mouth='o'), bubbles=[B('वो हवेली? चालीस साल से वीरान है!', 1150, 220, (0, 1), 'वो हवेली तो, चालीस', 'वीरान है')])
tbs = T('मैं चुपचाप बस में')
S(tbs - .2, village, Fn(lambda c, t: bus(c, 1250, 1010, .8, t, lights=False)), X(ARJUN, 0, 0, .85, face=.5, mouth='flat', path=(tbs, tbs + 2.4, (400, G), (900, G))), push=(1.0, 1.05))
tkg = T('अपनी कलाई की घड़ी')
S(T('फिर मैंने, अपनी कलाई') - .2, kalai_ghadi, push=(1.0, 1.15), focus=(960, 780))
trk = T('वो रुकी हुई थी')
S(trk - .2, kalai_ghadi, push=(1.3, 1.7), focus=(960, 780), after=many(flash(T('ठीक तीन बजकर, तैंतीस मिनट पर') + .2), pop(T('ठीक तीन बजकर, तैंतीस मिनट पर') + .3, '3:33', 960, 300, 150, '#FF3A2A', 3.5)))

# =================================================================== question + outro (calm last ~15 s for the end screen)
S(T('अब आप बताइए') - .2, bahar(rain_a=80, near=True), push=(1.0, 1.08), focus=(1172, 420))
tnp = T('कोई आपका नाम पुकारे')
S(tnp - .2, door_q(tnp + .4, 3, .5), push=(1.0, 1.12), focus=(966, 540), after=knocks(tnp + .4, 3, .5))
S(T('कमेंट में ज़रूर बताना') - .2, door(lamp=.5), push=(1.0, 1.08), focus=(966, 540))
S(T('ऐसी ही और कहानियों') - .2, bahar(rain_a=60), push=(1.0, 1.06))


@doc.screen
def words(c, t):
    t0, t1 = T('और ये है, सूनी हवेली') + .4, CH('बारिश की रात') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 300, 1920, 800), fp('#04030A', 170 * a, blur=80))
        dtext(c, 'किस्सा-कोठरी की डरावनी कहानी', 960, 400, 54, SERIF, '#C8D0E0', 'center', 255 * a, wght=700)
        dtext(c, 'सूनी हवेली', 960, 600, 190, SERIF, '#FFFFFF', 'center', 255 * a, wght=700)
        dtext(c, '12 घड़ियाँ · 3:33', 960, 740, 90, SERIF, '#FF5A4A', 'center', 255 * a, wght=700)
    statement(c, t, T('दरवाज़ा मत खोलना. जवाब') - .1, E('जवाब भी मत देना') + .6, 'दरवाज़ा मत खोलना', sub='जवाब भी मत देना', y=880, size=80)
    statement(c, t, T('अब आप बताइए') + .3, T('ऐसी ही और कहानियों') - .3, 'क्या आप दरवाज़ा खोलेंगे?', sub='कमेंट में बताना', y=200, size=64)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(T('अम्मा ने खाना लगाया'), T('मैंने पूछा, अम्मा, ये दूसरी'))],
                  pulse=[(T('और फिर, दरवाज़े पर दस्तक'), T('मैंने मुड़ कर देखा')), (T('इस बार, मैंने उनका हाथ'), T('आसमान में, सुबह की पहली'))],
                  hits=[T('तभी बिजली चमकी') + .3, T('उसकी गर्दन मेरी तरफ़') + .4, T('पर अम्मा की... कोई') + 1.4, T('लाल लाल चमकती आँखें') + .1,
                        T('ठीक मेरे पीछे खड़ी थीं'), T('बाहर वो चुड़ैल थी'), T('ठीक तीन बजकर, तैंतीस मिनट पर') + .2],
                  drops=[(T('फिर सन्नाटा'), T('और फिर, दरवाज़े पर दस्तक') + .5), (T('पर अम्मा की... कोई'), T('मेरा दिल, ज़ोर ज़ोर से'))])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
