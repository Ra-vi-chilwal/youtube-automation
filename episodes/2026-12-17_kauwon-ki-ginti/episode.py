"""कौवों की गिनती — Akbar-Birbal classic, kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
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
    'दरबार की जलन': 'हर बार बीरबल ही क्यों?', 'अजीब सवाल': 'कितने कौवे?', 'छत पर गिनती': 'एक, दो, तीन...',
    'बीरबल का जवाब': 'पचानवे हज़ार चार सौ तिरसठ!', 'हुक्मचंद की गिनती': 'गिनते गिनते...', 'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a), E(b or a, n))   # n = which occurrence of the END phrase
GROUND = 1010
HEAD = lambda y, s: y - 419 * s           # head centre of an actor standing at y
TOP = lambda y, s: y - 540 * s            # top of the pagdi (a crow can sit here)

# ---------------------------------------------------------------- scene builder
class X:
    """one actor: talk=[(a,b)], move=(t0,t1,x0,x1), shiver, look=(amp, speed) head turning, crow=True: a crow sits on the pagdi"""
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, look=None, crow=None, laugh=False, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.shiver, self.look, self.crow, self.laugh, self.kw = spec, x, y, s, talk, move, shiver, look, crow, laugh, kw
    def pos(self, t):
        x = self.x; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        return x, walking
    def draw(self, c, t):
        x, walking = self.pos(t); kw = dict(self.kw); y = self.y
        if self.shiver: x += 3.5 * math.sin(t * 47)
        if self.look: kw['face'] = self.look[0] * math.sin(t * self.look[1])
        if self.laugh:
            kw.setdefault('eyes', 'closed'); kw.setdefault('mouth', 'open'); y -= 8 * self.s * abs(math.sin(t * 9))
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **kw)
        if self.crow is not None:
            ct = self.crow if isinstance(self.crow, (tuple, list)) else ()
            kauwa(c, x + 6 * self.s, TOP(y, self.s) + 14 * self.s, .55 * self.s, t, face=1, talk=any(a <= t <= b for a, b in ct))

class Cw:
    """a crow: path=(t0, t1, (x0,y0), (x1,y1), h) flies along an arc; perched otherwise"""
    def __init__(self, x, y, s=.6, face=1, talk=(), path=None, fly=False, hop=False, eyes='dot'):
        self.x, self.y, self.s, self.face, self.talk, self.path, self.fly, self.hop, self.eyes = x, y, s, face, talk, path, fly, hop, eyes
    def draw(self, c, t):
        x, y, fly = self.x, self.y, self.fly
        if self.path:
            t0, t1, p0, p1, h = self.path; k = K(t, t0, t1 - t0)
            x, y = lerp(p0[0], p1[0], ease(k)), lerp(p0[1], p1[1], ease(k)) - h * math.sin(math.pi * k)
            fly = k < 1
        talking = any(a <= t <= b for a, b in self.talk)
        kauwa(c, x, y, self.s, t, face=self.face, talk=talking, fly=fly, hop=self.hop, eyes=self.eyes)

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
def terrace(c, t): palace_terrace(c, t); crow_flock(c, t, n=10, y0=60, y1=420, seed=3, s=.4)
def terrace_night(c, t):
    palace_terrace(c, t, mode='night'); r = random.Random(7)
    for k in range(60): c.drawCircle(r.uniform(0, 1920), r.uniform(0, 560), r.uniform(1.5, 3.5), fp('#F2EEE0', 140 + 90 * math.sin(t * 2 + k)))
def sky(c, t):
    _grad(c, '#7CC4E8', '#E8F6FA', 0, 1080); cloud(c, 400 + (t * 10) % 300, 220, 1.2); cloud(c, 1450, 760, 1.0)
    crow_flock(c, t, n=16, y0=80, y1=980, seed=8, s=.8, speed=110)
def court(c, t): darbar(c, t)
def roof(c, t): chhat(c, t)
def roof_eve(c, t): chhat(c, t, mode='eve')
def roof_busy(c, t):
    chhat(c, t, crows=False); crow_flock(c, t, n=14, y0=80, y1=600, seed=21, s=.5, speed=220)
def village_bg(c, t): village(c, t)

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
def dizzy(x, y, r=120):
    def f(c, t):
        for k in range(4):
            a = t * 4 + k * math.pi / 2; sx_, sy_ = x + r * math.cos(a), y + r * .35 * math.sin(a)
            p = skia.Path()
            for j in range(10):
                rr = 18 if j % 2 == 0 else 8; aa = j * math.pi / 5 - math.pi / 2
                (p.moveTo if j == 0 else p.lineTo)(sx_ + rr * math.cos(aa), sy_ + rr * math.sin(aa))
            p.close(); shape(c, p, '#F2C84A', 2.5)
    return f
def thought(x, y, r, inner, tail=(-1, 1)):
    """round thought cloud with a little picture inside: inner(c, t) drawn clipped to the circle"""
    def f(c, t):
        circ(c, x, y, r, '#FFFDF6', 6); circ(c, x + tail[0] * (r + 40), y + tail[1] * (r + 30), 26, '#FFFDF6', 4); circ(c, x + tail[0] * (r + 80), y + tail[1] * (r + 70), 15, '#FFFDF6', 3)
        c.save(); c.clipPath(skia.Path().addCircle(x, y, r - 6), doAntiAlias=True); inner(c, t); c.restore()
    return f
def crows_leaving(x, y):
    def f(c, t):
        c.drawRect(skia.Rect(x - 300, y - 300, x + 300, y + 300), fp('#BFE4F4'))
        for k in range(4):
            xx = x - 200 + ((t * 120 + k * 150) % 500); kauwa(c, xx, y - 80 + 40 * (k % 2), .5, t, face=1, fly=True, phase=k)
            rect(c, xx - 40, y - 80 + 40 * (k % 2) - 10, xx - 10, y - 80 + 40 * (k % 2) + 14, '#D94F4A', 2, r=4)   # little bundle
        dtext(c, 'मौसी के घर!', x, y + 150, 46, SERIF, '#2A1D12', 'center', 255, wght=700)
    return f
def crows_coming(x, y):
    def f(c, t):
        c.drawRect(skia.Rect(x - 300, y - 300, x + 300, y + 300), fp('#BFE4F4'))
        rect(c, x - 300, y + 40, x + 300, y + 300, '#D9B98A', 0)
        for k in range(5):
            xx = x + 220 - ((t * 110 + k * 120) % 500); kauwa(c, xx, y - 60 + 30 * (k % 2), .45, t, face=-1, fly=True, phase=k)
        for k in range(3): kauwa(c, x - 150 + k * 110, y + 110, .45, t, face=1, hop=True, phase=k)
        dtext(c, 'मेहमान आए!', x, y + 230, 46, SERIF, '#2A1D12', 'center', 255, wght=700)
    return f
def wall_front(c, t):     # a mud wall in front, so Hukumchand peeks over it
    rect(c, 1180, 820, 1940, 1090, '#C8955A', 6);
    for k in range(5): rect(c, 1220 + k * 140, 860, 1300 + k * 140, 900, '#B07A40', 3, r=6)
def tear(x, y, s): return lambda c, t: tears(c, x, y, s, t)

CAST = lambda **k: [X(AKBAR, 1510, 760, .62, **{'face': -.4, **k.get('ak', {})}), X(COURTIER, 230, GROUND, .78, **{'face': .3, **k.get('c1', {})}),
                    X(HUKUMCHAND, 520, GROUND, .82, **{'face': .3, **k.get('h', {})}), X(COURTIER2, 1210, GROUND, .78, **{'face': -.3, **k.get('c2', {})}),
                    X(BIRBAL, 860, GROUND, .86, **{'face': .3, **k.get('b', {})})]
LAUGH = dict(laugh=True)

# =================================================================== cold open
c0 = 0
S(0, terrace, X(AKBAR, 960, GROUND + 40, .95, face=.2, arms=('down', 'hat'), eyes='wide', mouth='o'), push=(1.0, 1.06))
S(T('चारों तरफ़ कौवे ही कौवे') - .2, sky, Cw(960, 640, 1.6, face=-1, fly=True, talk=[sp('काँव काँव काँव')]), push=(1.0, 1.08),
  after=many(pop(T('काँव काँव काँव'), 'काँव!', 520, 300, 110, '#2A1D12', 1.6)))
S(T('बादशाह मुस्कुराए और बोले') - .2, terrace, X(AKBAR, 700, GROUND + 40, .95, face=.4, arms=('down', 'hat'), talk=[sp('बीरबल, बताओ, हमारे पूरे', 'कितने कौवे हैं')]),
  X(BIRBAL, 1230, GROUND + 40, .92, face=-.4, eyes='wide'), bubbles=[B('पूरे शहर में कितने कौवे?', 760, 200, (-.1, 1), 'बीरबल, बताओ, हमारे पूरे', 'कितने कौवे हैं')])
S(T('सारे दरबारी हँसने लगे') - .2, court, *CAST(c1=LAUGH, h=LAUGH, c2=LAUGH, b=dict(eyes='half', arms=('chin', 'down'))))
S(T('पर बीरबल ने बड़े आराम से') - .2, court, X(BIRBAL, 960, 1300, 1.6, face=.1, arms=('chin', 'down'), talk=[sp('जहाँपनाह, कल सुबह', 'बता दूँगा')], mouth=None),
  bubbles=[B('कल सुबह बता दूँगा!', 960, 170, (0, 1), 'जहाँपनाह, कल सुबह', 'बता दूँगा')])
S(T('आज की कहानी है') - .2, terrace, X(AKBAR, 470, 1250, 1.35, face=.45, eyes='wide', mouth='o', brow=1, arms=('down', 'hat')),
  X(BIRBAL, 1450, 1250, 1.35, face=-.45, eyes='half', mouth='smirk', arms=('chin', 'down'), crow=True), push=(1.0, 1.04))

# =================================================================== 1. jealousy in the court
S(CH('दरबार की जलन') + 1.4, court, *CAST(), push=(1.0, 1.05))
S(T('आगरा में बादशाह अकबर का') - .2, court, *CAST(ak=dict(mouth='smile', arms=('down', 'gesture'))), push=(1.0, 1.45), focus=(1500, 520))
S(T('दरबार में बहुत से दरबारी') - .2, court, *CAST(b=dict(mouth='smile', arms=('present', 'down'))), push=(1.0, 1.08), focus=(700, 640))
S(T('बीरबल हर मुश्किल सवाल') - .2, court, X(BIRBAL, 960, 1300, 1.6, face=.1, mouth='smile', eyes='happy' if False else 'dot', sparkle=1), after=bulb(1350, 260))
S(T('अकबर बीरबल के ये किस्से') - .2, village_bg, X(DADI, 960, GROUND, 1.0, face=0, talk=[sp('अकबर बीरबल के ये किस्से', 'सुनाती आई हैं')], arms=('gesture', 'down')), push=(1.0, 1.08))
S(T('उसी दरबार में एक दरबारी') - .2, court, X(HUKUMCHAND, 960, 1300, 1.6, face=.1, mouth='smirk', brow=-1), push=(1.0, 1.06))
S(T('हुक्मचंद को बीरबल से') - .2, court, X(HUKUMCHAND, 560, GROUND, .9, face=.5, brow=-1, brow_tilt=1, mouth='flat', arms=('hip', 'hip')),
  X(BIRBAL, 1250, GROUND, .9, face=-.3, mouth='smile', arms=('present', 'present')), after=many(lambda c, t: smoke_ears(c, 560, GROUND, .9, t, .5) if t > T('वो सोचता') else None),
  bubbles=[B('हर बार बीरबल ही क्यों?', 560, 240, (0, 1), 'हर बार इनाम बीरबल', 'क्यों मिलता है')])
S(T('एक दिन उसने धीरे से') - .2, court, X(AKBAR, 1510, 760, .62, face=-.4, eyes='half'),
  X(HUKUMCHAND, 1160, GROUND, .85, face=.6, mouth='smirk', arms=('down', 'chin'), talk=[sp('जहाँपनाह, बीरबल को एक', 'कितने चतुर हैं बीरबल')]),
  push=(1.0, 1.25), focus=(1330, 600), bubbles=[B('एक ऐसा सवाल दीजिए...', 1000, 230, (.3, 1), 'जहाँपनाह, बीरबल को एक', 'जवाब दुनिया में')])
S(T('बादशाह को ये खेल') - .2, court, X(AKBAR, 960, 1300, 1.6, face=.1, arms=('chin', 'down'), mouth='smile', talk=[sp('ठीक है, सवाल हम ख़ुद', 'ख़ुद सोचेंगे')]),
  bubbles=[B('सवाल हम ख़ुद सोचेंगे!', 960, 170, (0, 1), 'ठीक है, सवाल हम ख़ुद', 'ख़ुद सोचेंगे')])

# =================================================================== 2. a strange question
t2 = CH('अजीब सवाल') + 1.4
S(t2, terrace, X(AKBAR, 960, GROUND + 40, .9, face=.4, move=(t2 + .5, t2 + 5, 300, 900)))
tk = T('तभी कौवों का एक बड़ा')
S(tk - .2, lambda c, t: (palace_terrace(c, t), crow_flock(c, t, n=22, y0=80, y1=600, seed=4, s=.6, speed=260)),
  X(AKBAR, 900, GROUND + 40, .9, face=.2, eyes='wide', mouth='o', arms=('hat', 'hat')), after=pop(T('काँव काँव करता'), 'काँव काँव!', 1450, 640, 90, '#2A1D12', 2.0))
tp = T('एक कौवा तो बादशाह')
S(tp - .2, palace_terrace, X(AKBAR, 960, 1300, 1.6, face=-.2, eyes='wide', mouth='o', brow=1), Cw(0, 0, 1.0, face=1, path=(tp + .5, tp + 2.8, (-150, 260), (2100, 300), 140)), push=(1.0, 1.04))
S(T('बादशाह हँस पड़े') - .2, palace_terrace, X(AKBAR, 960, 1300, 1.6, face=.1, laugh=True), after=bulb(1330, 250), push=(1.0, 1.05))
S(T('दरबार में उन्होंने ऐलान') - .2, court, *CAST(ak=dict(arms=('down', 'gesture'), talk=[sp('बीरबल, आज तुम्हारी', 'कितने कौवे हैं', 2)])),
  bubbles=[('शहर में कुल कितने कौवे?', 1250, 250, (.3, 1), T('बताओ, हमारे शहर में'), E('कितने कौवे हैं', 2) + .8)])
S(T('पूरा दरबार चुप हो गया') - .2, court, *CAST(c1=dict(eyes='wide', mouth='o'), h=dict(eyes='wide', mouth='o'), c2=dict(eyes='wide', mouth='o'), b=dict(eyes='half', mouth='flat')))
S(T('हुक्मचंद मन ही मन') - .2, court, X(HUKUMCHAND, 820, 1300, 1.6, face=.3, mouth='smirk', eyes='half', arms=('hip', 'hip')),
  after=thought(1450, 360, 230, lambda c, t: (c.drawRect(skia.Rect(1200, 100, 1700, 620), fp('#FFF2D0')), actor(c, 1450, 760, .7, BIRBAL, t, face=0, eyes='wide', mouth='o', arms=('hat', 'hat'), sweat=1.0),
    pop(T('अब फँसे बीरबल'), '?', 1600, 250, 120, '#D94F4A', 3.0)(c, t))),
  bubbles=[B('अब फँसे बीरबल!', 820, 170, (0, 1), 'अब फँसे बीरबल')], push=(1.0, 1.04))
S(T('बीरबल ने एक पल सोचा') - .2, court, X(BIRBAL, 960, 1300, 1.6, face=.1, arms=('chin', 'down'), eyes='half', talk=[sp('जहाँपनाह, गिनती में', 'एक दिन दीजिए')]),
  bubbles=[B('मुझे बस एक दिन दीजिए.', 960, 170, (0, 1), 'मुझे बस एक दिन', 'एक दिन दीजिए')])
S(T('बादशाह बोले, मंज़ूर है') - .2, court, *CAST(ak=dict(arms=('down', 'gesture'), talk=[sp('मंज़ूर है', 'सही होना चाहिए')])), push=(1.0, 1.45), focus=(1500, 520),
  bubbles=[B('मंज़ूर! पर जवाब सही हो!', 1250, 220, (.3, 1), 'मंज़ूर है', 'सही होना चाहिए')])

# =================================================================== 3. counting on the roof
t3 = CH('छत पर गिनती') + 1.4
S(t3, roof, X(BIRBAL, 760, GROUND, .88, face=.4, move=(t3 + .3, t3 + 4, -200, 760)), X(BHOLA, 1100, GROUND, .82, face=.4, move=(t3 + .8, t3 + 4.6, -500, 1100)))
def bhola_bahi(open_=True, rot=0.0): return lambda c, t: bahi(c, 1150, GROUND - 250 * .82, .5, rot=rot, open_=open_)
S(T('भोला के हाथ में') - .2, roof, X(BHOLA, 960, 1300, 1.6, face=-.1, arms=('present', 'present'), mouth='smile'),
  after=lambda c, t: bahi(c, 960, 1300 - 330 * 1.6 + 120, 1.1), push=(1.0, 1.05))
tg = T('बीरबल ने आसमान की')
S(tg - .2, roof, X(BIRBAL, 760, GROUND, .88, face=.3, arms=('down', 'hat'), talk=[sp('एक, दो, तीन, चार')]),
  X(BHOLA, 1150, GROUND, .82, face=-.3, arms=('present', 'present')), after=many(bhola_bahi(),
  *[pop(T('एक, दो, तीन, चार') + k * .45, n, 560 + k * 150, 380 - k * 20, 100, '#D94F4A', .9) for k, n in enumerate(('१', '२', '३', '४'))]))
tb = T('भोला बोला, मालिक')
S(tb - .2, roof, X(BIRBAL, 760, GROUND, .88, face=.3, arms=('down', 'hat')),
  X(BHOLA, 1150, GROUND, .82, face=-.3, arms=('present', 'gesture'), talk=[sp('मालिक, वो कौवा तो', 'दोबारा गिनूँ क्या')]),
  Cw(0, 0, .55, face=-1, path=(tb + .4, tb + 2.6, (1900, 200), (300, 260), -80)), after=bhola_bahi(),
  bubbles=[B('इसे दोबारा गिनूँ क्या?', 1150, 240, (0, 1), 'मालिक, वो कौवा तो', 'दोबारा गिनूँ क्या')])
S(T('बीरबल बोले, नहीं भोला') - .2, roof, X(BIRBAL, 960, 1300, 1.6, face=.1, arms=('gesture', 'down'), eyes='half', mouth=None, talk=[sp('नहीं भोला, उसे मेहमान', 'मेहमान समझो')]),
  bubbles=[B('उसे मेहमान समझो!', 960, 170, (0, 1), 'नहीं भोला, उसे मेहमान', 'मेहमान समझो')])
tn = T('तभी एक नटखट कौवा')
S(tn - .2, roof, X(BIRBAL, 760, GROUND, .88, face=.3, eyes='wide', mouth='o', arms=('down', 'down'), crow=None),
  Cw(0, 0, .48, face=1, path=(tn + .4, tn + 2.6, (1700, 150), (766, TOP(GROUND, .88) + 12), 60)), X(BHOLA, 1150, GROUND, .82, face=-.3, eyes='wide', mouth='o'), after=bhola_bahi())
S(T('भोला हँसते हँसते') - .2, roof, X(BIRBAL, 760, GROUND, .88, face=.3, eyes='half', mouth='flat', crow=True),
  X(BHOLA, 1150, GROUND, .82, face=-.3, laugh=True, arms=('hip', 'hip')), after=pop(T('लोटपोट हो गया') - .3, 'हा हा हा!', 1150, 300, 80, '#2E9A4A', 1.6))
S(T('बीरबल बोले, देखा') - .2, roof, X(BIRBAL, 960, 1300, 1.6, face=.1, eyes='half', mouth=None, arms=('chin', 'down'),
  crow=[sp('ख़ुद गिनती में आने')], talk=[sp('देखा, ये तो ख़ुद', 'आने आया है')]), push=(1.0, 1.04),
  bubbles=[B('ये ख़ुद गिनती में आया है!', 960, 120, (0, 1), 'देखा, ये तो ख़ुद', 'आने आया है')])
S(T('उधर दीवार के पीछे') - .2, roof, X(BIRBAL, 560, GROUND, .8, face=.3, arms=('down', 'hat')), X(HUKUMCHAND, 1500, 1350, 1.4, face=-.5, mouth='smirk', eyes='half'),
  after=wall_front)
S(T('वो ख़ुश हो कर बोला') - .2, roof, X(BIRBAL, 560, GROUND, .8, face=.3, arms=('down', 'hat')),
  X(HUKUMCHAND, 1500, 1350, 1.4, face=-.5, mouth=None, talk=[sp('ये तो पागलपन है', 'पोल खुल जाएगी')]), after=wall_front,
  bubbles=[B('कल पोल खुल जाएगी!', 1350, 230, (.2, 1), 'ये तो पागलपन है', 'पोल खुल जाएगी')])
S(T('पर शाम को बीरबल ने') - .2, roof_eve, X(BIRBAL, 960, GROUND, .9, face=.1, mouth='smirk', eyes='half', arms=('down', 'present')),
  after=lambda c, t: bahi(c, 1080, GROUND - 330 * .9 + 60, .45, open_=False), push=(1.0, 1.2), focus=(960, 520))

# =================================================================== 4. Birbal's answer
CROWD = lambda c, t: [actor(c, x, 900, .55, sp_, t, face=.2 * (1 if x < 960 else -1), phase=x * .01) for x, sp_ in ((120, SOLDIER), (380, SERVANT), (1000, COURTIER), (1180, SERVANT))]
t4 = CH('बीरबल का जवाब') + 1.4
S(t4, court, *CAST(), before=CROWD)
S(T('बादशाह ने पूछा, तो बीरबल') - .2, court, *CAST(ak=dict(arms=('down', 'gesture'), talk=[sp('तो बीरबल, कितने कौवे', 'हमारे शहर में', 2)])),
  before=CROWD, push=(1.0, 1.45), focus=(1500, 520))
tj = T('बीरबल ने बही खोली')
S(tj - .2, court, X(BIRBAL, 960, 1300, 1.6, face=.1, mouth=None, arms=('present', 'present'), talk=[sp('जहाँपनाह, हमारे शहर में पूरे', 'तिरसठ कौवे हैं')]),
  after=lambda c, t: bahi(c, 960, 1300 - 330 * 1.6 + 150, 1.0), push=(1.0, 1.04))
S(T('दरबार में सब एक दूसरे') - .2, court, *CAST(c1=dict(eyes='wide', mouth='o', face=.8), h=dict(eyes='wide', mouth='o', face=-.6), c2=dict(eyes='wide', mouth='o'),
  b=dict(mouth='smirk', eyes='half')), before=CROWD)
S(T('हुक्मचंद तुरंत खड़ा हुआ') - .2, court, X(BIRBAL, 1250, GROUND, .9, face=-.3, mouth='smile'),
  X(HUKUMCHAND, 620, GROUND, .9, face=.4, brow=-1, arms=('down', 'gesture'), mouth=None, talk=[sp('जहाँपनाह, अगर गिनने पर', 'इससे कम निकले')]),
  bubbles=[B('अगर कम निकले, तो?', 620, 230, (0, 1), 'जहाँपनाह, अगर गिनने पर', 'इससे कम निकले')])
tm = T('बीरबल मुस्कुराए और बोले')
S(tm - .2, court, X(BIRBAL, 560, 1300, 1.5, face=.3, mouth=None, arms=('gesture', 'down'), talk=[sp('तो समझ लेना, कि कुछ', 'शहर गए हुए हैं')]),
  after=thought(1380, 450, 280, crows_leaving(1380, 450)))
S(T('हुक्मचंद ने फिर पूछा') - .2, court, X(BIRBAL, 1250, GROUND, .9, face=-.3, mouth='smile'),
  X(HUKUMCHAND, 620, GROUND, .9, face=.4, brow=-1, brow_tilt=1, arms=('hip', 'gesture'), mouth=None, talk=[sp('और अगर ज़्यादा निकले')]),
  bubbles=[B('और ज़्यादा निकले, तो?', 620, 230, (0, 1), 'और अगर ज़्यादा निकले')])
S(T('बीरबल बोले, तो समझ लेना') - .2, court, X(BIRBAL, 560, 1300, 1.5, face=.3, mouth=None, arms=('gesture', 'down'), talk=[sp('कि दूसरे शहरों से', 'आए हुए हैं')]),
  after=thought(1380, 450, 280, crows_coming(1380, 450)))
S(T('इतना सुनना था कि') - .2, court, *CAST(ak=LAUGH, c1=LAUGH, h=dict(eyes='wide', mouth='flat'), c2=LAUGH, b=dict(mouth='smile', arms=('present', 'present'))), before=CROWD,
  after=pop(T('हँसी से गूँज उठा') - .3, 'हा हा हा!', 960, 230, 120, '#FFE08A', 2.2))
S(T('बादशाह अकबर तो इतना') - .2, court, X(AKBAR, 960, 1300, 1.6, face=.1, laugh=True), after=tear(960, 1300 - 8, 1.6), push=(1.0, 1.05))

# =================================================================== 5. Hukumchand counts
t5 = CH('हुक्मचंद की गिनती') + 1.4
S(t5, court, X(HUKUMCHAND, 960, 1300, 1.6, face=.1, brow=-1, mouth=None, arms=('hip', 'gesture'), talk=[sp('जहाँपनाह, मैं ख़ुद', 'ग़लत साबित करूँगा')]),
  bubbles=[B('मैं ख़ुद गिनूँगा!', 960, 170, (0, 1), 'जहाँपनाह, मैं ख़ुद', 'ख़ुद कौवे गिनूँगा')])
S(T('बादशाह बोले, ठीक है, गिन') - .2, court, *CAST(ak=dict(mouth=None, arms=('down', 'gesture'), talk=[sp('ठीक है, गिन कर', 'कर दिखाओ')]), b=dict(mouth='smirk')),
  push=(1.0, 1.45), focus=(1500, 520))
th = T('हुक्मचंद छत पर चढ़ा')
S(th - .2, roof, X(HUKUMCHAND, 900, GROUND, .9, face=.2, arms=('down', 'hat'), mouth=None, talk=[sp('और गिनने लगा. एक, दो', 'एक, दो, तीन', 2)]),
  after=many(lambda c, t: bahi(c, 1010, GROUND - 250 * .9, .45),
             *[pop(T('एक, दो, तीन', 2) + k * .45, n, 700 + k * 160, 380, 100, '#D94F4A', .9) for k, n in enumerate(('१', '२', '३'))]))
S(T('पर कौवे कहाँ रुकते') - .2, roof_busy, X(HUKUMCHAND, 900, GROUND, .9, look=(.8, 3.5), arms=('down', 'hat'), eyes='wide', mouth='o'))
S(T('हुक्मचंद की गर्दन') - .2, roof_busy, X(HUKUMCHAND, 960, 1300, 1.6, look=(.9, 5), eyes='wide', mouth='o', brow=1), push=(1.0, 1.04))
S(T('सत्रह, अठारह') - .2, roof_busy, X(HUKUMCHAND, 960, 1300, 1.6, face=.1, brow=-1, brow_tilt=1, mouth=None, arms=('hat', 'hat'), talk=[sp('सत्रह, अठारह', 'अभी गिना था')]),
  bubbles=[B('अरे, ये तो अभी गिना था!', 960, 170, (0, 1), 'सत्रह, अठारह', 'अभी गिना था')])
S(T('शाम तक हुक्मचंद का') - .2, roof_eve, X(HUKUMCHAND, 960, GROUND, .9, face=0, eyes='closed', mouth='flat', shiver=True, arms=('hat', 'hat')),
  after=dizzy(960, HEAD(GROUND, .9) - 120), push=(1.0, 1.2), focus=(960, 560))
tw_ = T('एक कौवा उसकी बही')
S(tw_ - .2, roof_eve, X(HUKUMCHAND, 820, 1300, 1.6, face=.4, eyes='wide', mouth='o', brow=1, arms=('down', 'present')),
  after=many(lambda c, t: bahi(c, 1260, 900, .9), Cw(1270, 820, .9, face=-1, talk=[sp('ज़ोर से बोला, काँव', 'काँव')]).draw,
             pop(T('ज़ोर से बोला, काँव') + .6, 'काँव!', 1430, 420, 120, '#2A1D12', 1.6)))
ta = T('अगले दिन हुक्मचंद सिर')
S(ta - .2, court, X(AKBAR, 1510, 760, .62, face=-.4), X(BIRBAL, 1200, GROUND, .86, face=-.3),
  X(HUKUMCHAND, 700, GROUND, .86, face=.4, eyes='half', mouth='flat', brow_tilt=1, move=(ta + .2, ta + 3.5, -200, 700)))
S(T('बोला, जहाँपनाह, कौवे तो') - .2, court, X(HUKUMCHAND, 960, 1300, 1.6, face=.1, eyes='half', mouth=None, brow_tilt=1, arms=('present', 'present'),
  talk=[sp('जहाँपनाह, कौवे तो नहीं', 'गड़बड़ हो गई')]), after=dizzy(960, HEAD(1300, 1.6) - 200, 160),
  bubbles=[B('मेरी गिनती ही गड़बड़ हो गई!', 960, 120, (0, 1), 'गिनते गिनते मेरी', 'गड़बड़ हो गई')])
S(T('दरबार फिर से हँस पड़ा') - .2, court, *CAST(ak=LAUGH, c1=LAUGH, h=dict(eyes='half', mouth='smile'), c2=LAUGH), before=CROWD)
tr_ = T('बादशाह ने बीरबल को सोने')
S(tr_ - .2, court, X(AKBAR, 1510, 760, .62, face=-.4, mouth='smile', arms=('down', 'gesture')), X(SERVANT, 1230, GROUND, .8, face=-.4, arms=('present', 'present')),
  X(BIRBAL, 800, GROUND, .86, face=.4, mouth='smile', eyes='happy' if False else 'dot', arms=('present', 'present')),
  after=lambda c, t: gold_haar(c, 1080, GROUND - 330 * .8 + 30, .7, t))
tq = T('और बीरबल ने क्या किया')
S(tq - .2, court, X(HUKUMCHAND, 560, GROUND, .86, face=.3, eyes='half', mouth='flat'),
  X(BIRBAL, 900, GROUND, .86, face=-.4, mouth='smile', move=(tq + .3, tq + 3, 1500, 900), arms=('down', 'down')))
S(T('उन्होंने हुक्मचंद के कंधे') - .2, court, X(HUKUMCHAND, 700, GROUND, .95, face=.4, eyes='wide', mouth='o'),
  X(BIRBAL, 1000, GROUND, .95, face=-.4, mouth=None, arms=('down', 'present'), talk=[sp('चलो, अगली बार', 'मिल कर गिनेंगे')]), push=(1.0, 1.12), focus=(850, 600),
  bubbles=[B('अगली बार साथ गिनेंगे!', 850, 200, (.1, 1), 'चलो, अगली बार', 'मिल कर गिनेंगे')])
S(T('हुक्मचंद शर्मा कर') - .2, court, X(HUKUMCHAND, 700, GROUND, .95, face=.4, eyes='closed', mouth='smile'),
  X(BIRBAL, 1000, GROUND, .95, face=-.4, mouth='smile', arms=('down', 'present')), after=lambda c, t: red_face(c, 700, GROUND, .95, .7, .4),
  push=(1.0, 1.12), focus=(850, 600))

# =================================================================== 6. lessons
t6 = CH('कहानी की सीख') + 1.4
# (chapter card covers the start of ch 6)
S(T('तो बच्चो, इस कहानी की पहली') - .2, court, X(BIRBAL, 960, 1300, 1.6, face=.1, eyes='half', mouth='smirk', arms=('chin', 'down')), after=bulb(1350, 300))
S(T('दूसरी सीख') - .2, roof_busy, X(HUKUMCHAND, 960, 1300, 1.6, face=0, eyes='closed', mouth='flat'), after=dizzy(960, HEAD(1300, 1.6) - 200, 160))
S(T('और तीसरी सीख') - .2, court, X(HUKUMCHAND, 700, GROUND, .95, face=.4, mouth='smile'), X(BIRBAL, 1000, GROUND, .95, face=-.4, mouth='smile', arms=('down', 'present')),
  after=lambda c, t: heart_icon(c, 850, 300, 2.2 + .2 * math.sin(t * 6)))
S(T('अब तुम बताओ') - .2, terrace_night, X(AKBAR, 700, GROUND + 40, .95, face=.4, arms=('down', 'hat'), eyes='wide'),
  X(BIRBAL, 1230, GROUND + 40, .92, face=-.4, arms=('chin', 'down'), talk=[sp('अब तुम बताओ', 'ज़रूर बताना')]))
S(T('ऐसी ही और कहानियों') - .2, terrace, X(AKBAR, 470, 1250, 1.35, face=.45, mouth='smile', arms=('down', 'gesture')),
  X(BIRBAL, 1450, 1250, 1.35, face=-.45, mouth='smile', arms=('gesture', 'down'), crow=True), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('आज की कहानी है') + .6, CH('दरबार की जलन') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#F4E6C8', 170 * a, blur=80))
        dtext(c, 'अकबर-बीरबल', 960, 360, 56, SERIF, '#9A6A10', 'center', 255 * a, wght=700)
        dtext(c, 'कौवों की', 960, 545, 150, SERIF, '#2A1D12', 'center', 255 * a, wght=700)
        dtext(c, 'गिनती', 960, 735, 190, SERIF, '#B3262A', 'center', 255 * a, wght=700)
    statement(c, t, T('अकबर बीरबल के ये किस्से') + .3, T('उसी दरबार में एक दरबारी') - .3, 'लोककथा, इतिहास नहीं', y=200, size=70)
    statement(c, t, T('उसी दरबार में एक दरबारी') + .3, T('हुक्मचंद को बीरबल से') - .3, 'हुक्मचंद दरबारी', y=200, size=70)
    statement(c, t, T('भोला के हाथ में') + .3, T('बीरबल ने आसमान की') - .3, 'सेवक भोला', y=200, size=70)
    statement(c, t, T('पचानवे हज़ार, चार सौ') - .1, T('दरबार में सब एक दूसरे') + 1.5, '95,463 कौवे!', y=200, size=110)
    statement(c, t, T('तो बच्चो, इस कहानी की पहली') + .2, T('दूसरी सीख') - .3, 'सवाल ताक़त से नहीं, दिमाग़ से हल होते हैं', y=200, size=56)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'जलन से कभी कुछ नहीं मिलता', y=200, size=62)
    statement(c, t, T('और तीसरी सीख') + .2, T('अब तुम बताओ') - .3, 'जीत कर भी प्यार से बोलो', y=200, size=62)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'आसमान में कितने तारे हैं?', sub='तुम क्या जवाब देते?', y=200, size=64)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('पर कौवे कहाँ रुकते'), T('शाम तक हुक्मचंद का'))],
                  hits=[T('बताओ, हमारे शहर में') + .1, T('पचानवे हज़ार, चार सौ') + .1, T('इतना सुनना था कि') + 1.0],
                  drops=[(T('पर बीरबल ने बड़े आराम से') - .2, T('पर बीरबल ने बड़े आराम से') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
