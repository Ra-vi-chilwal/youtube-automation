"""बातूनी कछुआ और दो हंस — Panchatantra classic, kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
import sys, os, math, random
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _grad, _c
from doc import text as dtext, SERIF

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'सरोवर के तीन दोस्त': 'कम्बू, संकट और विकट', 'सूखा पड़ गया': 'पानी कहाँ गया?', 'लकड़ी वाली तरकीब': 'मुँह बंद रखना!',
    'आसमान की सैर': 'उड़ने वाला कछुआ', 'बच्चों का शोर': 'चुप रहो कम्बू!', 'भूसे का ढेर': 'धप्प!',
    'नई झील, नया कम्बू': 'बड़ी नीली झील', 'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))

# ---------------------------------------------------------------- generic actor + scene builder
class Ac:
    """fn(c, x, y, s, t, talk=, walk=, **kw). talk=[(a,b)], move=(t0,t1,x0,x1[,y0,y1]), hop=True"""
    def __init__(self, fn, x, y, s, talk=(), move=None, hop=False, walkable=True, **kw):
        self.fn, self.x, self.y, self.s, self.talk, self.move, self.hop, self.wk, self.kw = fn, x, y, s, talk, move, hop, walkable, kw
    def draw(self, c, t):
        x, y = self.x, self.y; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move[:4]; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
            if len(self.move) > 4: y = lerp(self.move[4], self.move[5], ease(k))
        if self.hop: y -= 30 * self.s * abs(math.sin(t * 6))
        kw = dict(self.kw)
        if callable(kw.get('kwf')): kw.update(kw.pop('kwf')(t))
        else: kw.pop('kwf', None)
        talking = any(a <= t <= b for a, b in self.talk)
        if self.wk: kw.setdefault('walk', walking)
        self.fn(c, x, y, self.s, t, talk=talking, phase=self.x * .01, **kw)

def KAM(x=430, y=1000, s=.9, **kw): return Ac(kachhua, x, y, s, **{**dict(face=1), **kw})
def SAN(x=1380, y=1000, s=.8, **kw): return Ac(hans, x, y, s, **{**dict(face=-1), **kw})
def VIK(x=1640, y=1000, s=.8, **kw): return Ac(hans, x, y, s, **{**dict(face=-1), **kw})
def KID(spec, x, y=1000, s=.62, **kw):
    return Ac(lambda c, x, y, s, t, talk=False, walk=False, phase=0, **k: actor(c, x, y, s, spec, t, talk=talk, walk=walk, phase=phase, **k), x, y, s, **kw)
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
WIDE = None
def S(t, *a, **k):
    if a and a[0] in WIDE and 'push' not in k and 'focus' not in k: k.update(push=(1.1, 1.16), focus=(960, 760))
    SCENE_T.append(t); doc.scene(t, scene(*a, **k), paper_bg=False)
def B(txt, x, y, a, b, tail=(0, 1)): return (txt, x, y, tail, a, b)
def many(*fs):
    def f(c, t):
        for g in fs:
            if g: g(c, t)
    return f
def pop(t0, txt, x, y, size=90, col='#D94F4A', dur=1.0):
    def f(c, t):
        if t0 <= t <= t0 + dur:
            dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
    return f
def sparkles(x, y, r=150, col='#FFF2A0'):
    def f(c, t):
        for k in range(7):
            a = t * 1.4 + k * .9; sx_, sy_ = x + r * math.cos(a), y + r * .6 * math.sin(a * 1.3)
            c.drawLine(sx_ - 12, sy_, sx_ + 12, sy_, ink(3.5, col)); c.drawLine(sx_, sy_ - 12, sx_, sy_ + 12, ink(3.5, col))
    return f
def thought(fn, x=1450, y=300, r=190, tx=-1, ty=1):
    def f(c, t):
        circ(c, x, y, r, '#FFFDF6', 5); circ(c, x + tx * (r + 30), y + ty * (r - 20), 26, '#FFFDF6', 3); circ(c, x + tx * (r + 80), y + ty * (r + 50), 16, '#FFFDF6', 3)
        c.save(); c.clipPath(skia.Path().addCircle(x, y, r - 4)); fn(c, t); c.restore()
    return f
def hearts(x, y, r=160):
    return lambda c, t: [heart_icon(c, x + r * math.cos(t * 1.2 + k * 2.1), y + 40 * math.sin(t * 1.5 + k * 2.1), 1.0) for k in range(3)]
def big_q(c, t):
    c.drawCircle(960, 560, 260, fp('#FFE08A', 70, blur=40))
    dtext(c, '?', 960, 700 + 10 * math.sin(t * 5), 420, SERIF, '#3A7EC8', 'center', 255, wght=700)
def bulb(x, y):
    def f(c, t):
        c.drawCircle(x, y, 70, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=30))
        circ(c, x, y, 40, '#FFF2A0', 4); rect(c, x - 18, y + 36, x + 18, y + 62, '#9A9AA8', 3, r=4)
    return f
def tint(col, a): return lambda c, t: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp(col, a))
def dim(a=90, col='#101830'): return tint(col, a)
def heat(c, t):
    for k in range(6):
        x = 200 + k * 300; p = skia.Path(); p.moveTo(x, 700)
        for j in range(6): p.quadTo(x + 20 * math.sin(t * 3 + j), 700 - j * 40 - 20, x, 700 - (j + 1) * 40)
        c.drawPath(p, ink(3, '#FFFFFF', 90))

# ---------------------------------------------------------------- sets
def POND(c, t): sarovar(c, t, 'green')
def POND_E(c, t): sarovar(c, t, 'green'); tint('#F2904A', 55)(c, t)
def DRYING(c, t): sarovar(c, t, 'drying'); heat(c, t)
def DRY(c, t): sarovar(c, t, 'dry'); heat(c, t)
def DRY_DAWN(c, t): sarovar(c, t, 'dry'); tint('#F2B07A', 40)(c, t)
def SUN(c, t):
    _grad(c, '#F2A04A', '#FBE3B0', 0, 1080); sooraj(c, 960, 480, 230, t)
    rect(c, 0, 900, 1920, 1080, '#C8A468', 4); heat(c, t)
def SKY(c, t): aasmaan(c, t, 'jungle')
def SKY_R(c, t): aasmaan(c, t, 'river')
def SKY_V(c, t): aasmaan(c, t, 'village')
def SKY_M(c, t): aasmaan(c, t, 'mountains')
def SKY_ME(c, t): aasmaan(c, t, 'mountains', mode='eve')
def CLOUDS(c, t):
    _grad(c, '#6EBEEC', '#D8F0FA', 0, 1080)
    for k in range(5): cloud(c, (k * 520 - t * 120) % 2600 - 300, 200 + (k % 3) * 300, 1.0 + (k % 2) * .4, a=235)
def GAON(c, t): village(c, t)
def HAY(c, t): village(c, t)
def JHEEL(c, t): jheel(c, t)
def JHEEL_E(c, t): jheel(c, t, 'eve')

WIDE = (POND, POND_E, DRYING, DRY, DRY_DAWN, JHEEL, JHEEL_E, HAY)
HX, HY, HS = 960, 1000, 1.4          # haystack in the village
HAY_TOP = HY - 172 * HS + 48

def trio(x=960, y=420, s=1.0, **kw): return Fn(lambda c, t: udaan(c, x, y, s, t, **kw))
def trio_move(t0, t1, p0, p1, s=1.0, **kw):
    return Fn(lambda c, t: udaan(c, lerp(p0[0], p1[0], ease(K(t, t0, t1 - t0))), lerp(p0[1], p1[1], ease(K(t, t0, t1 - t0))), s, t, **kw))
def hang_close(**kw):
    """Kambu big, hanging from the stick (close-up)"""
    def f(c, t):
        y = 330 + 10 * math.sin(t * 2.2)
        danda(c, -100, 2020, y, 2.0)
        kachhua(c, 900, y + 8, 2.0, t, pose='hang', **{**dict(mouth='bite'), **kw})
    return Fn(f)
def fall(t0, p0, p1, dur=1.6, s=.9, **kw):
    """Kambu tumbling down from p0 to p1"""
    def f(c, t):
        k = K(t, t0, dur); x = lerp(p0[0], p1[0], k); y = lerp(p0[1], p1[1], k * k)
        if t < t0 + dur: kachhua(c, x, y, s, t, rot=t * 400, eyes='wide', mouth='open', kick=True, **kw)
    return Fn(f)
def stick_ground(x0=700, x1=1700, y=990):
    return Fn(lambda c, t: danda(c, x0, x1, y, 1.0))
def heap(puff_t=None):
    return Fn(lambda c, t: bhusa_heap(c, HX, HY, HS, puff=(K(t, puff_t, 1.0) if puff_t and t >= puff_t else 0)))

MUNNA = dict(BOY, **_c('#E8A020'))
GUDDI = dict(GIRL, **_c('#3A8E6E'), jama='#5AB08E')
PAPPU = dict(BOY, **_c('#D94F4A'))

# =================================================================== cold open: in the sky
S(0, SKY, trio(960, 420, 1.0), push=(1.0, 1.06))
S(T('उनकी चोंच में') - .2, SKY, trio(960, 420, 1.0), push=(1.4, 1.55), focus=(960, 430))
S(T('और उस लकड़ी के बीच') - .2, CLOUDS, hang_close(eyes='dot'), push=(1.0, 1.06), focus=(960, 400))
tnb = T('नीचे से बच्चे चिल्लाए')
S(tnb - .2, GAON, KID(MUNNA, 700, arms=('down', 'hat'), face=.2, eyes='wide', mouth='open', talk=[sp('अरे देखो, उड़ने वाला', 'उड़ने वाला कछुआ')]),
  KID(GUDDI, 1000, arms=('hat', 'down'), face=-.2, mouth='grin'), KID(PAPPU, 1300, face=-.4, eyes='wide', mouth='o'),
  trio_move(tnb, tnb + 6, (300, 200), (1500, 160), .35),
  bubbles=[B('उड़ने वाला कछुआ!', 700, 420, T('अरे देखो, उड़ने वाला'), E('उड़ने वाला कछुआ') + .7, (0, 1))])
S(T('कछुए का मन किया') - .2, CLOUDS, hang_close(eyes='wide', blush=True, brow=1), push=(1.0, 1.08), focus=(1100, 420))
S(T('पर अगर उसने मुँह खोला') - .2, SKY, trio(960, 300, .7), after=big_q, push=(1.0, 1.04))
S(T('आज की कहानी है') - .2, POND, KAM(), SAN(), VIK(), push=(1.0, 1.04))

# =================================================================== 1. friends of the pond
c1 = CH('सरोवर के तीन दोस्त') + 1.4
S(c1, POND, push=(1.0, 1.08), focus=(960, 700))
S(T('उसमें कमल खिलते') - .2, POND, push=(1.5, 1.7), focus=(700, 820))
tk = T('उसी सरोवर में रहता था')
S(tk - .2, POND, KAM(move=(tk, tk + 2.5, -200, 430), eyes='happy', mouth='grin'), push=(1.2, 1.3), focus=(500, 800))
tsw = T('और उसके दो पक्के दोस्त')
S(tsw - .2, POND, KAM(), SAN(move=(tsw, tsw + 2.4, 2200, 1380)), VIK(move=(tsw + .4, tsw + 2.8, 2400, 1640)), push=(1.0, 1.05))
S(T('तीनों रोज़ शाम को') - .2, POND_E, KAM(talk=[(T('तीनों रोज़ शाम को'), E('बैठ कर बातें करते'))]), SAN(mood='smile'), VIK(), push=(1.0, 1.05))
tsc = T('पर सच कहें')
S(tsc - .2, POND_E, KAM(talk=[(tsc, E('कम्बू ही करता था') + 2)]), SAN(eyes='half'), VIK(eyes='half'), push=(1.05, 1.12), focus=(900, 760))
tbj = T('वो बोलता ही जाता')
S(tbj - .2, POND_E, KAM(800, 1050, 1.6, talk=[(tbj, E('बोलता ही जाता', 2))]),
  after=many(pop(tbj + .2, 'बक बक बक...', 1350, 380, 90, '#7A3AA8', 1.6), pop(tbj + 1.9, 'बक बक!', 1350, 520, 80, '#D94F4A', 1.2)), push=(1.0, 1.06), focus=(960, 700))
tsn = T('सुनो सुनो, आज मैंने')
S(tsn - .2, POND, KAM(talk=[(tsn, E('फिर छपाक') )], hop=False, eyes='wide', mouth=None), SAN(eyes='half'), VIK(eyes='half'),
  after=many(lambda c, t: splash(c, 960, 860, t, T('फिर छपाक') - .1, .7), pop(T('फिर छपाक'), 'छपाक!', 960, 560, 100, '#3A7EC8', 1.2)),
  bubbles=[B('वो ऐसे कूदा, फिर वैसे कूदा!', 800, 250, T('वो ऐसे कूदा'), E('फिर वैसे कूदा') + .5, (-.5, 1))])
thh = T('हंस हँसते, और कहते')
S(thh - .2, POND, KAM(), SAN(eyes='happy', talk=[sp('कम्बू भाई, तुम्हारी', 'थकती नहीं क्या')]), VIK(eyes='happy'),
  bubbles=[B('तुम्हारी ज़ुबान थकती नहीं?', 1250, 260, T('कम्बू भाई, तुम्हारी'), E('थकती नहीं क्या') + .7, (.3, 1))])
tsh = T('कम्बू शान से बोलता')
S(tsh - .2, POND, KAM(mouth=None, talk=[sp('बिलकुल नहीं', 'पसंदीदा काम है')]), SAN(eyes='happy'), VIK(eyes='happy'),
  after=sparkles(600, 760, 160),
  bubbles=[B('बोलना मेरा पसंदीदा काम है!', 760, 280, T('बोलना तो मेरा'), E('पसंदीदा काम है') + .7, (-.5, 1))])

# =================================================================== 2. drought
c2 = CH('सूखा पड़ गया') + 1.4
S(c2, DRYING, push=(1.0, 1.06))
S(T('सूरज रोज़ आग') - .2, SUN, push=(1.0, 1.1), focus=(960, 480))
S(T('पेड़ों के पत्ते मुरझा') - .2, DRYING, push=(1.4, 1.55), focus=(300, 400))
S(T('और सरोवर का पानी') - .2, DRYING, KAM(eyes='wide', mouth='o'), SAN(mood='worried'), VIK(mood='worried'), push=(1.0, 1.05))
S(T('एक दिन तो, बस बीच में') - .2, DRY, KAM(860, 900, .7, eyes='half', mouth='sad'), push=(1.0, 1.1), focus=(960, 800))
tmp_ = T('मछलियाँ परेशान')
S(tmp_ - .2, DRY, KAM(560, 980, 1.1, eyes='half', mouth='sad', brow=1),
  after=many(lambda c, t: fish_jump(c, t, tmp_, 880, 850, 1.0, 1.2), pop(T('मेंढक परेशान'), 'टर्र...', 1350, 500, 80, '#2E8A3E', 1.0)),
  push=(1.0, 1.06), focus=(960, 800))
tsk = T('संकट बोला, विकट')
S(tsk - .2, DRY, KAM(eyes='half', mouth='sad'), SAN(talk=[sp('विकट, अब यहाँ', 'कहीं और जाना होगा')], mood='worried'), VIK(face=-1),
  bubbles=[B('हमें कहीं और जाना होगा.', 1300, 260, T('हमें कहीं और'), E('कहीं और जाना होगा') + .6, (.2, 1))])
tvk = T('विकट ने कहा, हाँ')
S(tvk - .2, DRY, KAM(eyes='half', mouth='sad'), SAN(mood='worried'), VIK(talk=[(tvk, E('पानी रहता है'))]),
  after=thought(lambda c, t: (c.save(), c.translate(1300, 300), c.scale(.3, .3), c.translate(-960, -540), jheel(c, t), c.restore()), 1300, 300, 200, 1, 1))
thu = T('हम तो उड़ कर')
S(thu - .2, DRY, KAM(eyes='wide', mouth='o'), SAN(), VIK(talk=[(thu, E('पहुँच जाएँगे'))], mood='smile'), push=(1.0, 1.05))
tas = T('ये सुन कर कम्बू')
S(tas - .2, DRY, KAM(800, 1060, 1.7, eyes='dot', mouth='sad', tears_=True), push=(1.0, 1.06), focus=(960, 700))
tmk = T('और मेरा क्या होगा')
S(tmk - .2, DRY, KAM(talk=[(tmk, E('महीनों लग जाएँगे'))], tears_=True, brow=1), SAN(mood='worried'), VIK(mood='worried'),
  bubbles=[B('मैं तो उड़ नहीं सकता!', 760, 280, T('मैं तो उड़ नहीं'), E('उड़ नहीं सकता') + .6, (-.5, 1))])
tak = T('मुझे यहाँ अकेला छोड़')
S(tak - .2, DRY, KAM(800, 1060, 1.7, talk=[(tak, E('मत जाओ'))], tears_=True, brow=1), push=(1.0, 1.06), focus=(960, 700),
  bubbles=[B('मुझे छोड़ कर मत जाओ!', 1350, 250, tak, E('मत जाओ') + .8, (-.6, 1))])

# =================================================================== 3. the stick plan
c3 = CH('लकड़ी वाली तरकीब') + 1.4
S(c3, DRY, KAM(eyes='half', mouth='sad'), SAN(eyes='happy'), VIK(eyes='happy'), after=hearts(1500, 560, 170))
S(T('वो सोच में पड़ गए') - .2, DRY, KAM(eyes='half', mouth='flat'), SAN(mood='worried'), VIK(mood='worried'),
  after=many(pop(T('वो सोच में पड़ गए') + .2, '?', 1380, 560, 120, '#3A7EC8', 1.4), pop(T('वो सोच में पड़ गए') + .6, '?', 1640, 560, 120, '#3A7EC8', 1.2)))
tuc = T('तभी कम्बू उछल पड़ा')
S(tuc - .2, DRY, KAM(hop=True, eyes='wide', mouth='grin', talk=[sp('मेरे पास एक तरकीब')]), SAN(eyes='wide'), VIK(eyes='wide'), after=bulb(470, 560),
  bubbles=[B('मेरे पास एक तरकीब है!', 900, 280, T('मेरे पास एक तरकीब'), E('मेरे पास एक तरकीब') + .8, (-.5, 1))])
ttd = T('तुम दोनों एक मज़बूत')
mini = lambda c, t: (c.save(), c.translate(1350, 330), c.scale(.36, .36), c.translate(-960, -540), CLOUDS(c, t), udaan(c, 960, 480, 1.0, t), c.restore())
S(ttd - .2, DRY, KAM(talk=[(ttd, E('कस कर पकड़ लूँगा'))], mouth=None), SAN(), VIK(), after=thought(mini, 1350, 330, 230, -1, 1))
tfu = T('फिर तुम उड़ना')
S(tfu - .2, DRY, KAM(talk=[(tfu, E('साथ उड़ जाऊँगा'))], eyes='happy'), SAN(), VIK(), after=thought(mini, 1350, 330, 230, -1, 1), push=(1.0, 1.06))
tsv = T('संकट बोला, वाह')
S(tsv - .2, DRY, KAM(eyes='happy', mouth='grin'), SAN(talk=[(tsv, E('एक ख़तरा है'))], mood='worried'), VIK(),
  bubbles=[B('पर इसमें एक ख़तरा है.', 1300, 260, T('पर इसमें एक'), E('एक ख़तरा है') + .6, (.2, 1))])
tgm = T('विकट ने गंभीर हो कर')
S(tgm - .2, DRY, VIK(1150, 1060, 1.5, mood='angry', talk=[(tgm, E('एक शब्द भी मत बोलना'))]), push=(1.0, 1.06), focus=(960, 600),
  bubbles=[B('मुँह बंद रखना होगा!', 700, 250, T('पूरे रास्ते तुम्हें'), E('मुँह बंद रखना होगा') + .6, (.6, 1)),
           B('एक शब्द भी मत बोलना!', 700, 250, T('तुम एक शब्द'), E('एक शब्द भी मत बोलना') + .6, (.6, 1))])
tam = T('अगर तुमने मुँह खोला')
S(tam - .2, DRY, KAM(eyes='wide', mouth='o'), SAN(mood='worried'), VIK(talk=[(tam, E('नीचे गिर जाओगे'))], mood='worried'),
  after=thought(lambda c, t: (CLOUDS(c, t), kachhua(c, 1300, 260 + ((t - tam) * 120) % 200, .3, t, rot=t * 300, mouth='open', eyes='wide')), 1300, 300, 190, 1, 1))
tjk = T('कम्बू ने झट से कहा')
S(tjk - .2, DRY, KAM(talk=[(tjk, E('पक्का वादा'))], mouth=None), SAN(eyes='half'), VIK(eyes='half'),
  bubbles=[B('मैं बिलकुल चुप रहूँगा!', 800, 280, T('मैं बिलकुल चुप'), E('चुप रहूँगा') + .5, (-.5, 1)),
           B('पक्का वादा!', 800, 280, T('पक्का वादा'), E('पक्का वादा') + 1.0, (-.5, 1))])

# =================================================================== 4. into the sky
c4 = CH('आसमान की सैर') + 1.4
S(c4, DRY_DAWN, KAM(eyes='happy'), SAN(move=(c4, c4 + 2.5, 2300, 1380)), VIK(move=(c4 + .3, c4 + 2.8, 2500, 1640)),
  Fn(lambda c, t: danda(c, lerp(2300, 1300, ease(K(t, c4, 2.5))) - 300, lerp(2300, 1300, ease(K(t, c4, 2.5))) + 300, 1000, 1.0)))
tbd = T('कम्बू ने बीच से')
def bite_close(c, t):
    s = 1.8; x = 700; y = 960
    danda(c, x + 202 * s - 900, x + 202 * s + 700, y - 88 * s - 12, 1.6)
    kachhua(c, x, y, s, t, mouth='bite', eyes='dot', brow=.5)
S(tbd - .2, DRY_DAWN, Fn(bite_close), push=(1.0, 1.06), focus=(1000, 700))
t123 = T('एक, दो, तीन')
S(t123 - .2, DRY_DAWN, trio_move(t123 + 1.6, t123 + 4.5, (960, 700), (960, 260), .9),
  after=many(pop(t123, 'एक!', 500, 300, 100, '#D94F4A', .6), pop(t123 + .55, 'दो!', 960, 260, 100, '#E8A020', .6), pop(t123 + 1.1, 'तीन!', 1420, 300, 110, '#2E8A3E', .8)))
tup = T('कम्बू भी ऊपर उठने')
S(tup - .2, SKY, trio_move(tup, tup + 4, (900, 760), (960, 380), 1.0, turtle_kw=dict(eyes='wide')))
S(T('नीचे पेड़ छोटे') - .2, SKY, trio(1100, 280, .55), push=(1.0, 1.05), focus=(960, 800))
S(T('नदी एक पतली') - .2, SKY_R, trio(800, 260, .55), push=(1.0, 1.05), focus=(960, 800))
thw = T('ठंडी हवा चेहरे')
S(thw - .2, CLOUDS, hang_close(eyes='happy'), after=lambda c, t: wind_lines(c, t, 1900, 600, 6, -1))
S(T('कम्बू ने सोचा') - .2, CLOUDS, hang_close(eyes='happy'),
  after=thought(lambda c, t: (rect(c, 1350, 600, 1850, 1000, '#FFFDF6', 0), dtext(c, 'वाह! मज़ा आ रहा है!', 1600, 810, 50, SERIF, '#7A3AA8', 'center', 255, wght=700)), 1600, 790, 190, -1, -1))
tmb = T('पर उसने मुँह बंद ही')
S(tmb - .2, CLOUDS, hang_close(eyes='dot', brow=.8), after=pop(tmb + .3, 'म्म्म!', 1500, 700, 110, '#D94F4A', 1.5))

# =================================================================== 5. the children's noise
c5 = CH('बच्चों का शोर') + 1.4
S(c5, SKY_V, trio(960, 300, .6), push=(1.0, 1.05))
tkh = T('नीचे खेतों में')
S(tkh - .2, GAON, KID(MUNNA, 600, move=(tkh, tkh + 3, 450, 650)), KID(GUDDI, 960, hop=True, mouth='grin', eyes='happy'), KID(PAPPU, 1320, arms=('hat', 'hat'), mouth='grin'))
tou = T('एक बच्चे ने ऊपर')
S(tou - .2, GAON, KID(MUNNA, 650, arms=('down', 'hat'), eyes='wide', mouth='open', talk=[(T('अरे देखो देखो'), E('ले जा रहे हैं'))]),
  KID(GUDDI, 960, eyes='wide', mouth='o', face=-.2), KID(PAPPU, 1320, face=-.4, eyes='wide'), trio_move(tou, tou + 7, (200, 190), (1300, 170), .35),
  bubbles=[B('दो हंस, एक कछुए को उड़ा ले जा रहे हैं!', 900, 430, T('अरे देखो देखो'), E('ले जा रहे हैं') + .6, (-.4, 1))])
tdb = T('दूसरा बच्चा हँसा')
S(tdb - .2, GAON, KID(MUNNA, 650, arms=('down', 'hat'), mouth='grin'), KID(GUDDI, 960, eyes='happy', mouth='grin'),
  KID(PAPPU, 1320, face=-.4, arms=('gesture', 'hat'), talk=[(tdb + .3, E('कितना अजीब कछुआ'))]), trio(1400, 170, .35),
  after=pop(tdb + .3, 'हा हा!', 1320, 330, 90, '#2E9A4A', 1.2),
  bubbles=[B('कछुआ भी कहीं उड़ता है!', 1150, 400, T('कछुआ भी कहीं'), E('कहीं उड़ता है') + .5, (.4, 1)),
           B('कितना मोटा कछुआ!', 1150, 400, T('कितना मोटा'), E('कितना अजीब कछुआ') + .5, (.4, 1))])
tgu = T('कम्बू को बहुत गुस्सा')
S(tgu - .2, CLOUDS, hang_close(eyes='dot', brow=-1, blush=True), after=lambda c, t: red_face(c, 900, 500, t) if False else None, push=(1.0, 1.08), focus=(1100, 400))
tmm = T('मुझे मोटा कहा')
S(tmm - .2, CLOUDS, hang_close(eyes='wide', brow=-1, blush=True),
  after=thought(lambda c, t: (rect(c, 1300, 600, 1900, 1000, '#FFFDF6', 0), dtext(c, 'मुझे मोटा कहा?!', 1600, 800, 58, SERIF, '#D94F4A', 'center', 255, wght=700)), 1600, 790, 200, -1, -1))
tis = T('हंसों ने आँखों से इशारा')
S(tis - .2, SKY_V, trio(960, 380, 1.0, swan_kw=dict(eyes='wide', mood='worried')),
  after=pop(T('नहीं कम्बू, नहीं') , 'नहीं! नहीं!', 960, 150, 100, '#D94F4A', 1.6), push=(1.0, 1.05))
S(T('पर कम्बू से रहा नहीं') - .2, CLOUDS, hang_close(eyes='dot', brow=-1, blush=True), push=(1.05, 1.15), focus=(1100, 400))
tmo = T('उसने मुँह खोला, और बोला')
S(tmo - .2, CLOUDS, Fn(lambda c, t: (danda(c, -100, 2020, 330, 2.0), kachhua(c, 900, 338, 2.0, t, pose='hang', talk=True, eyes='wide', brow=-1))),
  bubbles=[B('तुम्हें क्या, ईर्ष्या हो रही है?', 1450, 760, T('तुम्हें क्या'), E('हो रही है क्या') + .4, (-.5, -1))])
tch = T('और बस, लकड़ी छूट गई')
S(tch - .2, SKY_V, trio(960, 380, 1.0, tortoise=False, swan_kw=dict(eyes='wide', mood='worried')), fall(tch, (960, 520), (1000, 1300), 2.0, .9),
  after=pop(tch + .3, 'अरे!', 1500, 300, 100, '#D94F4A', 1.2))
tgg = T('गोल गोल घूमता')
S(tgg - .2, CLOUDS, fall(tgg - .3, (960, -150), (960, 1350), 5.5, 1.5), after=lambda c, t: wind_lines(c, t, 700, 600, 6, 1))

# =================================================================== 6. the haystack
c6 = CH('भूसे का ढेर') + 1.4
S(c6, CLOUDS, Fn(lambda c, t: kachhua(c, 960, 700 + 40 * math.sin(t * 3), 1.6, t, rot=t * 300, eyes='wide', talk=True, kick=True)),
  bubbles=[B('बचाओ! बचाओ!', 960, 160, c6, E('कम्बू चिल्लाया') + .3, (0, 1))])
tki = T('नीचे एक किसान का')
S(tki - .2, HAY, heap(), fall(tki + .3, (960, -200), (HX, HAY_TOP), T('धप्प') - tki - .3, .7), push=(1.0, 1.05))
tdh = T('धप्प')
S(tdh - .25, HAY, heap(tdh), Fn(lambda c, t: kachhua(c, HX, HAY_TOP, .7, t, eyes='wide', mouth='o', straw=True) if t >= tdh else None),
  after=pop(tdh, 'धप्प!', 960, 300, 150, '#E8602A', 1.5))
S(T('भूसा चारों तरफ़') - .2, HAY, heap(T('भूसा चारों तरफ़')), KAM(HX, HAY_TOP, .7, eyes='wide', mouth='o', straw=True), push=(1.0, 1.08), focus=(960, 700))
tki2 = T('कम्बू की किस्मत अच्छी')
S(tki2 - .2, HAY, heap(), KAM(HX, HAY_TOP, .7, eyes='happy', mouth='smile', straw=True), after=sparkles(HX, HAY_TOP - 120, 160), push=(1.2, 1.35), focus=(960, 700))
tbs = T('बस उसके सिर पर')
S(tbs - .2, HAY, heap(), KAM(HX, HAY_TOP, .7, eyes='dot', mouth='flat', straw=True), push=(1.8, 1.95), focus=(1020, 700))
tbd2 = T('बच्चे दौड़ कर आए')
S(tbd2 - .2, HAY, heap(), KAM(HX, HAY_TOP, .7, eyes='dot', mouth='sad', straw=True),
  KID(MUNNA, 450, move=(tbd2, tbd2 + 2, 100, 450), mouth='grin'), KID(GUDDI, 1500, move=(tbd2, tbd2 + 2, 1950, 1500), mouth='grin', face=-.3),
  KID(PAPPU, 1720, move=(tbd2 + .3, tbd2 + 2.3, 2100, 1720), mouth='open', face=-.3), after=pop(T('और हँसने लगे'), 'हा हा हा!', 960, 260, 90, '#2E9A4A', 1.5))
tsv2 = T('संकट और विकट भी')
S(tsv2 - .2, HAY, heap(), KAM(HX, HAY_TOP, .7, eyes='half', mouth='sad', straw=True),
  Fn(lambda c, t: hans(c, lerp(1900, 1450, ease(K(t, tsv2, 2.2))), lerp(200, 1000, ease(K(t, tsv2, 2.2))), .7, t, face=-1,
                       pose='fly' if t < tsv2 + 2.2 else 'stand', mood='worried')),
  Fn(lambda c, t: hans(c, lerp(2100, 1700, ease(K(t, tsv2 + .3, 2.2))), lerp(150, 1000, ease(K(t, tsv2 + .3, 2.2))), .7, t, face=-1,
                       pose='fly' if t < tsv2 + 2.5 else 'stand', mood='worried')))
tvb = T('विकट बोला, कम्बू')
S(tvb - .2, HAY, heap(), KAM(HX, HAY_TOP, .7, eyes='half', mouth='sad', straw=True), SAN(1450, 1000, .7, mood='worried'),
  VIK(1700, 1000, .7, mood='angry', talk=[(tvb, E('मुँह मत खोलना'))]),
  bubbles=[B('हमने कहा था ना!', 1550, 380, T('हमने कहा था'), E('मुँह मत खोलना') + .6, (.3, 1))])
S(T('कम्बू शर्म से लाल') - .2, HAY, heap(), KAM(HX, HAY_TOP, .7, eyes='half', mouth='sad', straw=True, blush=True), push=(1.6, 1.75), focus=(1000, 700))
S(T('उसने अपना सिर खोल') - .2, HAY, heap(), KAM(HX, HAY_TOP, .7, hide=True), push=(1.6, 1.75), focus=(1000, 700))
tdb3 = T('फिर धीरे से बोला')
S(tdb3 - .2, HAY, heap(), KAM(HX, HAY_TOP, .7, mouth=None, eyes='half', straw=True, talk=[(tdb3 + .8, E('माफ़ कर दो'))]), SAN(1450, 1000, .7), VIK(1700, 1000, .7),
  KID(MUNNA, 450), bubbles=[B('मुझे माफ़ कर दो.', 960, 300, T('दोस्तो, मुझे माफ़'), E('माफ़ कर दो') + .6, (0, 1))])
tsa = T('आज समझ आया')
S(tsa - .2, HAY, heap(), KAM(HX, HAY_TOP, .7, straw=True, talk=[(tsa, E('ज़रूरी नहीं होता'))]), push=(1.6, 1.75), focus=(1000, 700),
  bubbles=[B('हर बात पर बोलना ज़रूरी नहीं!', 960, 260, T('हर बात पर बोलना'), E('ज़रूरी नहीं होता') + .6, (0, 1))])
tbg = T('बच्चों को भी अपनी')
S(tbg - .2, HAY, heap(), KAM(HX, HAY_TOP, .7, straw=True, eyes='happy'), KID(MUNNA, 450, face=.4, mouth='sad', talk=[(T('सॉरी कछुए भाई'), E('नहीं चाहिए था'))]),
  KID(GUDDI, 1500, face=-.3, mouth='sad'), KID(PAPPU, 1720, face=-.3, mouth='sad'),
  bubbles=[B('सॉरी कछुए भाई!', 520, 330, T('सॉरी कछुए भाई'), E('नहीं चाहिए था') + .6, (0, 1))])

# =================================================================== 7. the new lake
c7 = CH('नई झील, नया कम्बू') + 1.4
S(c7, HAY, heap(), KAM(HX, HAY_TOP, .7, straw=True, eyes='happy', mouth='grin'), SAN(1450, 1000, .7, eyes='happy'), VIK(1700, 1000, .7, eyes='happy'),
  after=hearts(1250, 560, 160))
S(T('फिर से लकड़ी') - .2, SKY_M, trio(960, 380, .9))
tib = T('इस बार रास्ते में')
S(tib - .2, SKY_M, trio(960, 420, .9), Fn(lambda c, t: [kauwa(c, 960 + 520 * math.cos(t * 1.3 + k * 2.1), 420 + 200 * math.sin(t * 1.3 + k * 2.1), .7, t,
                                                              face=1 if math.sin(t * 1.3 + k * 2.1) > 0 else -1, fly=True, talk=True, phase=k) for k in range(3)]),
  after=pop(T('काँव काँव'), 'काँव काँव!', 960, 140, 90, '#2A2A33', 1.6),
  bubbles=[B('उड़ने वाला कछुआ!', 1500, 160, T('काँव काँव'), E('उड़ने वाला कछुआ', 2) + .6, (-.4, 1))])
tkm = T('पर कम्बू ने मुँह कस')
S(tkm - .2, CLOUDS, hang_close(eyes='closed'), after=pop(tkm + .5, 'चुप!', 1500, 700, 130, '#2E8A3E', 1.8))
S(T('बस आँखें बंद कीं') - .2, CLOUDS, hang_close(eyes='closed'), after=sparkles(900, 450, 260), push=(1.05, 1.15), focus=(1000, 450))
tsh2 = T('शाम होते होते')
S(tsh2 - .2, SKY_ME, trio_move(tsh2, tsh2 + 5, (600, 400), (1300, 450), .8))
tcp = T('कम्बू छपाक से')
S(tcp - .2, JHEEL_E, SAN(1450, 1000, .8, eyes='happy'), VIK(1700, 1000, .8, eyes='happy'),
  Fn(lambda c, t: kachhua(c, lerp(500, 820, K(t, tcp, 1.0)), 1000 - 260 * math.sin(math.pi * K(t, tcp, 1.0)), .8, t, eyes='happy', mouth='grin')
     if t < tcp + 1.0 else kachhua(c, 820, 870, .7, t, eyes='happy', mouth='grin')),
  after=many(lambda c, t: splash(c, 820, 800, t, tcp + 1.0, 1.0), pop(tcp + 1.0, 'छपाक!', 820, 400, 120, '#3A7EC8', 1.4)))
tab = T('अब बोलो कम्बू')
S(tab - .2, JHEEL_E, KAM(600, 1000, .9), SAN(1350, 1000, .8, eyes='happy'), VIK(1620, 1000, .8, eyes='happy', talk=[(tab, E('विकट हँसा'))]),
  bubbles=[B('अब बोलो कम्बू!', 1500, 380, tab, E('विकट हँसा') + .6, (.2, 1))])
tkb = T('कम्बू बोला, अब तो')
S(tkb - .2, JHEEL_E, KAM(600, 1000, .9, hop=True, mouth=None, eyes='happy', talk=[(tkb, E('जब बोलना सही हो'))]), SAN(1350, 1000, .8, eyes='happy'), VIK(1620, 1000, .8, eyes='happy'),
  bubbles=[B('अब तो ख़ूब बोलूँगा!', 800, 330, T('अब तो मैं बोलूँगा'), E('ख़ूब बोलूँगा') + .5, (-.4, 1)),
           B('पर तब, जब बोलना सही हो!', 800, 330, T('पर सिर्फ़ तब'), E('जब बोलना सही हो') + 1.0, (-.4, 1))])

# =================================================================== 8. lessons
c8 = CH('कहानी की सीख') + 1.4
S(T('ये कहानी पंचतंत्र से') - .2, JHEEL, KAM(600, 1000, .9), SAN(1350, 1000, .8), VIK(1620, 1000, .8), push=(1.05, 1.1))
S(T('इस कहानी की पहली सीख') - .2, JHEEL, KAM(760, 1080, 1.7, eyes='happy', mouth='smile'), after=bulb(1400, 380), push=(1.0, 1.05), focus=(960, 700))
S(T('दूसरी सीख') - .2, JHEEL, KAM(600, 1000, .9, eyes='happy'), SAN(1350, 1000, .8, eyes='happy'), VIK(1620, 1000, .8, eyes='happy'), after=hearts(1100, 560, 170))
S(T('और तीसरी सीख') - .2, GAON, KID(MUNNA, 650, mouth='sad', face=.3), KID(GUDDI, 960, mouth='sad'), KID(PAPPU, 1270, mouth='sad', face=-.3))
S(T('अब तुम बताओ') - .2, JHEEL, KAM(760, 1080, 1.7, mouth=None, talk=[sp('अब तुम बताओ', 'ज़रूर बताना')]), push=(1.0, 1.05), focus=(960, 700))
S(T('ऐसी ही और कहानियों') - .2, JHEEL, KAM(600, 1000, .9, eyes='happy', mouth='grin'), SAN(1350, 1000, .8, eyes='happy'), VIK(1620, 1000, .8, eyes='happy'), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('आज की कहानी है') + .6, CH('सरोवर के तीन दोस्त') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#F4E6C8', 170 * a, blur=80))
        dtext(c, 'आज की कहानी', 960, 360, 50, SERIF, '#9A6A10', 'center', 255 * a, wght=700)
        dtext(c, 'बातूनी कछुआ', 960, 540, 150, SERIF, '#2E8A3E', 'center', 255 * a, wght=700)
        dtext(c, 'और दो हंस', 960, 730, 150, SERIF, '#2A1D12', 'center', 255 * a, wght=700)
    statement(c, t, T('उसका नाम था, कम्बू') + .2, T('और उसके दो पक्के दोस्त') - .3, 'कम्बू कछुआ', y=200, size=70)
    statement(c, t, T('दो सफ़ेद हंस') + .2, T('तीनों रोज़ शाम को') - .3, 'संकट और विकट', y=200, size=70)
    statement(c, t, T('ये कहानी पंचतंत्र से') + .2, T('इस कहानी की पहली सीख') - .3, 'पंचतंत्र की कहानी', sub='श्रेय: विष्णु शर्मा', y=200, size=70)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'सोच समझ कर बोलो', y=200, size=66)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'दोस्तों की अच्छी सलाह मानो', y=200, size=62)
    statement(c, t, T('और तीसरी सीख') + .2, T('अब तुम बताओ') - .3, 'किसी को चिढ़ाना अच्छी बात नहीं', y=200, size=60)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'क्या तुम चुप रह पाते?', sub='मम्मी पापा को बताइए', y=200, size=62)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('कम्बू को बहुत गुस्सा'), T('नीचे एक किसान का'))],
                  hits=[T('और बस, लकड़ी छूट गई'), T('धप्प'), T('अगर तुमने मुँह खोला')],
                  drops=[(T('पर अगर उसने मुँह खोला') - .2, T('पर अगर उसने मुँह खोला') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
