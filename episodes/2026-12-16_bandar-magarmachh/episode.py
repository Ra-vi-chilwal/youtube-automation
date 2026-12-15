"""बंदर और मगरमच्छ — Panchatantra classic, kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
import sys, os, math, random
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _grad, _water
from doc import text as dtext, SERIF

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'जामुन का पेड़': 'मीठे मीठे जामुन', 'पक्की दोस्ती': 'नदी किनारे दो दोस्त', 'मगरी की ज़िद': 'मुझे बंदर का दिल चाहिए!',
    'नदी की सैर': 'मगरमच्छ की पीठ पर', 'चंचल की चतुराई': 'ठंडा दिमाग़', 'दोस्ती का अंत': 'दिल तो सीने में होता है!',
    'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
WLW = WL + 8          # water clip line for crocodiles in the river

# ---------------------------------------------------------------- scene builder
def jump_xy(t, t0, dur, p0, p1, h=220):
    k = K(t, t0, dur); e = ease(k)
    return lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - h * math.sin(math.pi * k), 0 < k < 1

class Mk:
    """monkey actor: talk=[(a,b)], move=(t0,t1,x0,x1), jump=(t0,dur,p0,p1,h), hold=fn, heart=t_from (beating heart on chest)"""
    def __init__(self, x, y, s=.75, talk=(), move=None, jump=None, hop=False, heart=None, after_jump=None, hide=False, **kw):
        self.hide = hide; self.x, self.y, self.s, self.talk, self.move, self.jump, self.hop, self.heart, self.aj, self.kw = x, y, s, talk, move, jump, hop, heart, after_jump, kw
    def draw(self, c, t):
        x, y = self.x, self.y; kw = dict(self.kw); walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.jump:
            t0, dur, p0, p1, h = self.jump
            if t < t0:
                if self.hide: return
                x, y = p0
            else:
                x, y, flying = jump_xy(t, t0, dur, p0, p1, h)
                if flying: kw.update(pose='stand', arms=('up', 'up'), eyes='wide', mouth='open')
                elif self.aj: kw.update(self.aj)
        if self.hop: y -= 30 * self.s * abs(math.sin(t * 6))
        talking = any(a <= t <= b for a, b in self.talk)
        monkey(c, x, y, self.s, t, talk=talking, walk=walking, phase=self.x * .01, **kw)
        if self.heart is not None and t >= self.heart:
            b = 1 + .25 * abs(math.sin(t * 9)); d = 1 if kw.get('face', 1) >= 0 else -1
            heart_icon(c, x + 4 * self.s * d, y - (85 if kw.get('pose') == 'sit' else 110) * self.s, .9 * self.s * b)

class Cr:
    """crocodile actor (wife=True for मगरी). y defaults to the water line; water clip on unless water=None"""
    def __init__(self, x, y=WL, s=.75, talk=(), move=None, sinkf=None, water='auto', **kw):
        self.x, self.y, self.s, self.talk, self.move, self.sinkf, self.kw = x, y, s, talk, move, sinkf, kw
        self.water = (WLW if y == WL else None) if water == 'auto' else water
    def draw(self, c, t):
        x = self.x; kw = dict(self.kw); swim = kw.pop('swim', False)
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); swim = swim or 0 < k < 1
        if self.sinkf: kw['sink'] = self.sinkf(t)
        talking = any(a <= t <= b for a, b in self.talk)
        magar(c, x, self.y, self.s, t, talk=talking, water=self.water, swim=swim, phase=self.x * .003, **kw)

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
def S(t, *a, **k):
    if a and a[0] in (NADI, NADI_E, NADI_D) and 'push' not in k and 'focus' not in k: k.update(push=(1.12, 1.2), focus=(900, 560))
    if a and a[0] in (GHAR, GHAR_E, GHAR_N) and 'push' not in k and 'focus' not in k: k.update(push=(1.15, 1.22), focus=(960, 700))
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
def drops(t0, x0, y0, x1, y1, n=5, gap=.35, dur=.6):
    """jamuns falling one after another from (x0,y0) to (x1,y1)"""
    def f(c, t):
        for k in range(n):
            a = t0 + k * gap
            if a <= t <= a + dur:
                u = K(t, a, dur); jamun(c, lerp(x0, x1, u) + (k % 3 - 1) * 20, lerp(y0, y1, u * u), 1.3)
    return f
def bubbles_up(x, y, n=6):
    def f(c, t):
        for k in range(n):
            u = (t * .7 + k / n) % 1; circ(c, x + 40 * math.sin(k * 2 + t * 2), y - 160 * u, 10 + 8 * (k % 3), '#E6F6FC', 2.5)
    return f
def speed_lines(x, y, d=1):
    def f(c, t):
        for k in range(6):
            xx = x + d * ((t * 900 + k * 120) % 500); c.drawLine(xx, y + k * 22 - 60, xx + d * 120, y + k * 22 - 60, ink(4, '#FFFFFF', 200))
    return f
def dim(a=90, col='#101830'): return lambda c, t: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp(col, a))
def notes(x, y): return lambda c, t: singing_notes(c, t, x, y, 3, '#3A7EC8')
def bundle_at(x, y, s=1.0): return lambda c, t: jamun_bundle(c, x, y, s)
def hold_jamun(s=1.1): return lambda c, x, y: jamun(c, x, y, s)
def heart_on_tree(x, y, s=1.0):
    def f(c, t):
        c.drawLine(x, y - 60 * s, x, y - 26 * s, ink(3)); heart_icon(c, x, y + 4 * math.sin(t * 2), 1.3 * s)
    return f

# ---------------------------------------------------------------- sets
def NADI(c, t): nadi(c, t)
def NADI_E(c, t): nadi(c, t, 'eve')
def NADI_D(c, t): nadi(c, t, 'dawn')
def MID(c, t): mid_river(c, t)
def MID_GREY(c, t): mid_river(c, t, 'dusk')
def GHAR(c, t): magar_ghar(c, t)
def GHAR_E(c, t): magar_ghar(c, t, 'eve')
def GHAR_N(c, t): magar_ghar(c, t, 'night')
def WATER(c, t):
    _grad(c, '#8FD0EC', '#E4F6FA', 0, 420); _water(c, t, 420)
def TREE_CLOSE(c, t):
    c.save(); c.translate(960, 540); c.scale(1.7, 1.7); c.translate(-560, -260); nadi(c, t); c.restore()

LOW = (NADI_LOW[0], NADI_LOW[1] + 4)       # monkey sitting at the end of the low branch
TOP = (470, 300)                            # monkey sitting high up, at the top of the trunk
def chanchal(**kw): return Mk(LOW[0], LOW[1], .85, **{**dict(pose='sit', face=1), **kw})
def magru(x=1250, **kw): return Cr(x, WL, .75, **{**dict(face=-1), **kw})
def rider(**kw):
    return lambda c, x, y: monkey(c, x, y + 30, .62, c_t[0], **{**dict(pose='sit', face=1), **kw})
c_t = [0.0]
def tick(c, t): c_t[0] = t                  # lets rider() know the time
def ride(x=960, y=800, s=1.0, face=1, rkw=None, **kw):
    """the crocodile swimming with Chanchal on its back (mid river)"""
    rkw = rkw or {}
    class _R:
        def draw(self, c, t):
            c_t[0] = t
            magar(c, x, y, s, t, face=face, water=y + 10, swim=kw.get('swim', True),
                  rider=lambda c, bx, by: Mk(bx, by + 40 * s, .62 * s, **{**dict(pose='sit', face=face), **rkw}).draw(c, t),
                  **{k: v for k, v in kw.items() if k != 'swim'})
    return _R()

# =================================================================== cold open: in the middle of the river
S(0, MID, ride(960, 800, 1.0, rkw=dict(eyes='wide', mouth='o', shiver=True), eyes='half', mood='sad', swim=False), push=(1.0, 1.06))
S(T('मगरमच्छ बोला, दोस्त') - .2, WATER, Cr(1380, 1010, 1.7, face=-1, water=1020, eyes='half', mood='sad', talk=[sp('मगरमच्छ बोला, दोस्त', 'दिल खाना है', 1)]),
  bubbles=[B('पत्नी को तुम्हारा दिल चाहिए!', 760, 220, T('मेरी पत्नी को तुम्हारा', 1), E('दिल खाना है', 1) + .8, (.5, 1))])
S(T('अब बंदर के पास') - .2, MID, ride(1000, 980, 1.9, rkw=dict(eyes='wide', mouth='o', shiver=True), eyes='half', mood='sad', swim=False),
  push=(1.0, 1.05), focus=(960, 400))
S(T('पर बंदर ने हिम्मत') - .2, WATER, Mk(860, 1060, 2.1, face=.4, pose='sit', brow=1, mouth='flat'), after=bulb(1350, 260), focus=(960, 500))
S(T('उसने ऐसा क्या कहा') - .2, NADI, chanchal(face=1, eyes='wide'), magru(1300, eyes='half'), after=big_q, push=(1.0, 1.04))
S(T('आज की कहानी है') - .2, NADI, chanchal(arms=('down', 'eat'), hold=hold_jamun()), magru(1250, mood='smile'), push=(1.0, 1.04))

# =================================================================== 1. the jamun tree
c1 = CH('जामुन का पेड़') + 1.4
S(c1, NADI, push=(1.0, 1.08), focus=(600, 500))
S(T('उस पर रसीले') - .2, TREE_CLOSE, after=sparkles(960, 400, 300), push=(1.0, 1.06))
tc = T('और उस पेड़ पर रहता था')
S(tc - .2, NADI, Mk(TOP[0] + 40, TOP[1] - 30, .7, face=1, pose='hang', eyes='happy', mouth='grin'), push=(1.1, 1.25), focus=(700, 300))
tk = T('चंचल दिन भर')
S(tk - .2, NADI, Mk(0, 0, .7, face=1, jump=(tk + .3, 1.0, TOP, LOW, 200), after_jump=dict(pose='sit')),
  push=(1.0, 1.06), focus=(700, 400))
tg = T('मीठे मीठे जामुन')
S(tg - .2, NADI, chanchal(arms=('down', 'eat'), hold=hold_jamun(), talk=[sp('मीठे मीठे जामुन', 'प्यारे जामुन')]), after=notes(860, 260),
  push=(1.3, 1.45), focus=(760, 380), bubbles=[B('मीठे मीठे जामुन!', 1250, 200, tg, E('प्यारे जामुन') + .6, (-.6, 1))])
te = T('एक दोपहर, नदी में से')
S(te - .2, NADI, chanchal(eyes='wide', mouth='o'), Cr(1250, sinkf=lambda t: 1.12 - .0 * t, face=-1, eyes='wide'), push=(1.5, 1.7), focus=(1100, 740))
tm = T('फिर एक लंबा सा मुँह')
S(tm - .2, NADI, chanchal(eyes='wide', mouth='o'), Cr(1250, sinkf=lambda t: lerp(1.12, 0, ease(K(t, tm, 1.2))), face=-1, eyes='wide'), push=(1.0, 1.06), focus=(1100, 700))
S(T('ये था मगरू मगरमच्छ') - .2, WATER, Cr(1300, 1000, 1.6, face=-1, water=1010, eyes='half', mood='sad'), after=pop(E('और भूखा भी') - .3, 'गुर्र...', 700, 300, 80, '#3A7EC8', 1.0))
ta = T('चंचल ने ऊपर से आवाज़')
S(ta - .2, NADI, chanchal(arms=('down', 'wave'), talk=[sp('अरे भाई, बहुत', 'जामुन खाओ')]), magru(1250, eyes='half'),
  bubbles=[B('लो, कुछ जामुन खाओ!', 1250, 170, T('लो, कुछ जामुन'), E('जामुन खाओ') + .6, (-.7, 1))])
tt = T('और उसने टप टप टप')
S(tt - .2, NADI, chanchal(arms=('down', 'present')), magru(1250, jaw=.7, eyes='wide'),
  after=many(drops(tt + .2, LOW[0] + 60, LOW[1] - 60, 900, 700, 5), pop(tt + .3, 'टप टप टप!', 1300, 300, 100, '#7A3AA8', 1.6)))

# =================================================================== 2. friendship
c2 = CH('पक्की दोस्ती') + 1.4
S(c2, WATER, Cr(1300, 1000, 1.6, face=-1, water=1010, eyes='closed', mood='smile'), after=drops(c2 + .3, 900, 300, 820, 880, 1, dur=.8), push=(1.0, 1.05))
S(T('वाह! इतने मीठे जामुन') - .2, WATER, Cr(1300, 1000, 1.6, face=-1, water=1010, mood='smile', talk=[sp('वाह! इतने मीठे जामुन', 'शुक्रिया दोस्त')]),
  after=sparkles(800, 600, 200), bubbles=[B('वाह! इतने मीठे जामुन!', 760, 220, T('वाह! इतने मीठे जामुन'), E('कभी नहीं खाए') + .5, (.5, 1))])
tr = T('उस दिन से, मगरू')
S(tr - .2, NADI, chanchal(arms=('down', 'wave')), Cr(1250, move=(tr, tr + 2.5, 2300, 1250), face=-1, mood='smile'))
tj = T('चंचल डाल पर बैठ कर')
S(tj - .2, NADI, chanchal(arms=('down', 'present'), mouth='grin'), magru(1250, jaw=.6, mood='smile'), after=drops(tj + .3, LOW[0] + 60, LOW[1] - 60, 900, 700, 8, gap=.6))
tb = T('दोनों घंटों बातें करते')
S(tb - .2, NADI_E, chanchal(talk=[(tb, tb + 1.2)], arms=('down', 'wave')), magru(1250, mood='smile', talk=[(tb + 1.3, tb + 2.6)]))
S(T('चंचल जंगल के मज़ेदार') - .2, NADI_E, chanchal(talk=[sp('चंचल जंगल के', 'किस्से सुनाता')], arms=('down', 'up')),
  magru(1250, mood='smile', talk=[sp('और मगरू नदी', 'गहराई की बातें')]), push=(1.15, 1.25), focus=(1000, 520))
tl = T('कभी चंचल पूँछ से')
S(tl - .2, NADI, Mk(LOW[0] - 20, LOW[1] - 6, .75, face=1, pose='hang', eyes='happy', mouth='grin'), magru(1250, mood='laugh', eyes='closed'),
  after=many(bubbles_up(1000, 760), pop(T('तो मगरू इतना हँसता'), 'हा हा हा!', 1300, 380, 90, '#2E9A4A', 1.6)))
S(T('धीरे धीरे, दोनों पक्के') - .2, NADI, chanchal(mouth='grin', eyes='happy'), magru(1250, mood='smile'), after=hearts(1000, 300, 180))
tsh = T('एक शाम मगरू बोला')
S(tsh - .2, NADI_E, chanchal(), magru(1250, mood='smile', talk=[sp('दोस्त, मेरी पत्नी भी', 'जामुन ले जाऊँ')]),
  bubbles=[B('पत्नी के लिए भी ले जाऊँ?', 1250, 220, T('क्या मैं उसके लिए'), E('जामुन ले जाऊँ') + .7, (-.3, 1))])
th = T('चंचल ने हँस कर कहा')
S(th - .2, NADI_E, chanchal(mouth='grin', talk=[sp('हाँ हाँ, ज़रूर')], arms=('down', 'present'),
                            hold=lambda c, x, y: jamun_bundle(c, x, y + 50, .7) if c_t[0] < T('और उसने ढेर सारे') + 1.6 else None),
  magru(1250, mood='smile'), before=tick,
  after=lambda c, t: jamun_bundle(c, lerp(LOW[0] + 90, 900, ease(K(t, T('और उसने ढेर सारे') + 1.6, .8))), lerp(LOW[1] - 60, 730, K(t, T('और उसने ढेर सारे') + 1.6, .8) ** 2), .7)
  if t >= T('और उसने ढेर सारे') + 1.6 else None,
  bubbles=[B('हाँ हाँ, ज़रूर!', 1200, 200, T('हाँ हाँ, ज़रूर'), E('हाँ हाँ, ज़रूर') + .8, (-.6, 1))])

# =================================================================== 3. Magri wants the heart
c3 = CH('मगरी की ज़िद') + 1.4
S(c3, GHAR, Cr(1350, 820, .7, face=-1, wife=True, water=None, mood='smile'), push=(1.0, 1.06))
tw_ = T('उसने जामुन खाए')
S(tw_ - .2, GHAR, Cr(1350, 820, .7, face=-1, wife=True, water=None, mood='smile', talk=[sp('उम्म! इतने मीठे', 'कहाँ से लाए')]),
  Cr(500, WL, .65, face=1, mood='smile'), after=bundle_at(1000, 860, .8),
  bubbles=[B('ये कहाँ से लाए?', 1100, 250, T('ये कहाँ से लाए'), E('कहाँ से लाए') + .8, (.3, 1))])
S(T('मगरू ने गर्व से कहा') - .2, GHAR, Cr(1350, 820, .7, face=-1, wife=True, water=None, mood='smile'),
  Cr(500, WL, .65, face=1, mood='smile', talk=[sp('मेरे दोस्त चंचल', 'ने दिए हैं')]), after=bundle_at(1000, 860, .8),
  bubbles=[B('मेरे दोस्त चंचल ने दिए!', 700, 250, T('मेरे दोस्त चंचल'), E('ने दिए हैं') + .7, (0, 1))])
tey = T('मगरी की आँखें चमक')
S(tey - .2, WATER, Cr(1250, 1000, 1.6, face=-1, wife=True, water=1010, eyes='sly', mood='smile'), after=sparkles(1000, 600, 220), push=(1.0, 1.06))
td = T('जो बंदर रोज़ इतने')
S(td - .2, GHAR, Cr(1350, 820, .7, face=-1, wife=True, water=None, eyes='sly'),
  after=thought(lambda c, t: (monkey(c, 700, 470, .55, t, face=1, mouth='grin'), heart_icon(c, 860, 320, 1.6)), 760, 330, 210, 1, 1))
tdl = T('वो बोली, सुनो जी')
S(tdl - .2, WATER, Cr(1250, 1000, 1.6, face=-1, wife=True, water=1010, eyes='sly', talk=[(T('सुनो जी, मुझे'), E('दिल खाना है', 2))]),
  bubbles=[B('मुझे बंदर का दिल चाहिए!', 760, 220, T('मुझे उस बंदर का'), E('दिल खाना है', 2) + .8, (.5, 1))])
tch = T('मगरू चौंक गया')
S(tch - .2, GHAR, Cr(1350, 820, .7, face=-1, wife=True, water=None, eyes='sly'), Cr(500, WL, .65, face=1, eyes='wide', jaw=.6, talk=[sp('ये क्या कह रही हो', 'अच्छा दोस्त है')]),
  after=pop(tch, '!!', 560, 420, 120, '#D94F4A', 1.0),
  bubbles=[B('वो मेरा सबसे अच्छा दोस्त है!', 820, 230, T('वो मेरा सबसे'), E('अच्छा दोस्त है') + .7, (-.4, 1))])
tzd = T('पर मगरी ने ज़िद')
S(tzd - .2, GHAR, Cr(1350, 820, .7, face=1, wife=True, water=None, mood='angry', eyes='closed'), Cr(500, WL, .65, face=1, eyes='half', mood='sad'),
  after=pop(T('उसने मुँह फुला लिया'), 'हुँह!', 1500, 450, 100, '#D94F4A', 1.4))
tnk = T('जब तक बंदर का दिल')
S(tnk - .2, GHAR, Cr(1350, 820, .7, face=1, wife=True, water=None, mood='angry', talk=[sp('जब तक बंदर का दिल', 'कुछ नहीं खाऊँगी')]), Cr(500, WL, .65, face=1, eyes='half', mood='sad'),
  bubbles=[B('मैं कुछ नहीं खाऊँगी!', 1350, 230, T('मैं कुछ नहीं'), E('कुछ नहीं खाऊँगी') + .8, (.2, 1))])
S(T('बेचारा मगरू, रात भर') - .2, GHAR_N, Cr(1350, 820, .7, face=1, wife=True, water=None, eyes='closed', mood='angry'), Cr(600, WL, .7, face=1, eyes='wide', mood='sad'),
  after=lambda c, t: zzz(c, 1500, 560, t))
tet = T('एक तरफ़ दोस्त')
S(tet - .2, GHAR_N, Cr(960, WL, .8, face=1, eyes='half', mood='sad'),
  after=many(thought(lambda c, t: monkey(c, 420, 410, .55, t, face=1, mouth='grin'), 420, 270, 150, 1, 1) if True else None,
             (lambda c, t: thought(lambda c, t: magar(c, 1470, 330, .3, t, face=-1, wife=True, mood='angry'), 1500, 270, 150, -1, 1)(c, t) if t > T('दूसरी तरफ़ पत्नी') else None)))
S(T('आख़िर में, उसने ग़लत') - .2, WATER, Cr(1250, 1000, 1.6, face=-1, water=1010, eyes='sly', mood='sad'), after=dim(70), push=(1.0, 1.08))

# =================================================================== 4. the river ride
c4 = CH('नदी की सैर') + 1.4
tmo = c4
S(c4, NADI_D, chanchal(), Cr(1250, move=(tmo, tmo + 3, 2300, 1250), face=-1, mood='smile'))
tdv = T('दोस्त चंचल, तुम्हारी भाभी')
S(tdv - .2, NADI_D, chanchal(eyes='wide', mouth='smile'), magru(1250, mood='smile', eyes='sly', talk=[sp('दोस्त चंचल, तुम्हारी', 'दावत बनाई है')]),
  after=thought(lambda c, t: leaf_plate(c, 1500, 340, 1.0), 1500, 300, 150, -1, 1),
  bubbles=[B('भाभी ने दावत पर बुलाया है!', 1000, 160, T('तुम्हारी भाभी ने'), E('दावत बनाई है') + .6, (0, 1))])
tkh = T('चंचल ख़ुश हो गया')
S(tkh - .2, NADI_D, chanchal(hop=True, mouth='grin', eyes='happy'), magru(1250, mood='smile'),
  push=(1.25, 1.4), focus=(760, 420))
S(T('पर मैं तो तैरना') - .2, NADI_D, chanchal(arms=('down', 'scratch'), mouth='o', talk=[sp('पर मैं तो तैरना', 'पार कैसे करूँगा')]), magru(1250, mood='smile'),
  bubbles=[B('मैं तो तैरना नहीं जानता!', 1250, 200, T('पर मैं तो तैरना'), E('तैरना नहीं जानता') + .9, (-.7, 1))])
tpb = T('मगरू बोला, फ़िक्र')
S(tpb - .2, NADI_D, chanchal(), magru(1250, mood='smile', eyes='sly', talk=[sp('फ़िक्र मत करो', 'बैठ जाओ')]),
  bubbles=[B('मेरी पीठ पर बैठ जाओ!', 1250, 220, T('मेरी पीठ पर'), E('बैठ जाओ') + .8, (-.2, 1))])
tkd = T('चंचल कूद कर')
S(tkd - .2, NADI_D, Mk(0, 0, .75, face=1, pose='sit', jump=(tkd + .3, 1.1, LOW, (1257, 730), 160), after_jump=dict(pose='sit', mouth='grin')), magru(1250, mood='smile'),
  after=pop(tkd + .5, 'हुप!', 1000, 260, 100, '#E8602A', 1.0))
tsw = T('मगरू तैरने लगा')
S(tsw - .2, MID, ride(960, 800, 1.0, rkw=dict(mouth='grin', arms=('down', 'wave')), mood='smile'), after=many(speed_lines(400, 760, -1)), push=(1.0, 1.06))
twh = T('चंचल ख़ुशी से चिल्लाया')
S(twh - .2, MID, ride(960, 980, 1.8, rkw=dict(mouth='grin', arms=('up', 'up'), talk=[sp('वाह! कितनी मज़ेदार', 'सैर है')]), mood='smile'),
  focus=(960, 400), bubbles=[B('वाह! कितनी मज़ेदार सैर!', 960, 150, T('वाह! कितनी मज़ेदार'), E('सैर है') + .8, (-.2, 1))])
S(T('जब वो बीच नदी में') - .2, MID, ride(960, 800, 1.0, rkw=dict(mouth='smile'), mood='sad', eyes='half', swim=False), push=(1.0, 1.08), focus=(960, 700))
tsr = T('उसने धीरे से कहा')
S(tsr - .2, WATER, Cr(1380, 1010, 1.7, face=-1, water=1020, eyes='half', mood='sad', talk=[sp('दोस्त, मुझे माफ़ करना', 'नहीं ले जा रहा')]),
  bubbles=[B('मुझे माफ़ करना, दोस्त...', 760, 220, T('दोस्त, मुझे माफ़'), E('नहीं ले जा रहा') + .5, (.5, 1))])
tdk = T('मेरी पत्नी को तुम्हारा दिल', 2)
S(tdk - .2, WATER, Mk(860, 1060, 2.1, face=.4, pose='sit', eyes='wide', mouth='o', shiver=True), after=pop(tdk + 1.2, '!!', 1350, 300, 150, '#D94F4A', 1.4), focus=(960, 500))

# =================================================================== 5. Chanchal's clever trick
c5 = CH('चंचल की चतुराई') + 1.4
S(c5, WATER, Mk(860, 1060, 2.1, face=.4, pose='sit', eyes='wide', mouth='flat', heart=c5), push=(1.0, 1.04), focus=(960, 500),
  after=pop(c5 + .4, 'धक धक!', 1400, 330, 100, '#D94F4A', 2.0))
S(T('चारों तरफ़ पानी था') - .2, MID, ride(960, 800, .5, rkw=dict(eyes='wide', mouth='o'), mood='sad', swim=False), push=(1.3, 1.0), focus=(960, 760))
tgh = T('पर उसने घबराहट')
S(tgh - .2, WATER, Mk(860, 1060, 2.1, face=.4, pose='sit', brow=1, mouth='flat'), after=many(bulb(1350, 260)), focus=(960, 500))
S(T('वो ज़ोर से हँसा') - .2, MID, ride(960, 800, 1.0, rkw=dict(mouth='grin', eyes='happy', hop=False), mood='sad', eyes='half', swim=False),
  after=pop(T('वो ज़ोर से हँसा') + .2, 'हा हा हा!', 960, 300, 110, '#2E9A4A', 1.4))
tbt = T('अरे मगरू भाई')
S(tbt - .2, MID, ride(960, 980, 1.8, rkw=dict(mouth='grin', arms=('down', 'wave'), talk=[sp('अरे मगरू भाई', 'क्यों नहीं बताया')]), eyes='half', swim=False),
  focus=(960, 400), bubbles=[B('बस इतनी सी बात!', 960, 150, T('बस इतनी सी'), E('क्यों नहीं बताया') + .4, (-.2, 1))])
tkm = T('मगरू हैरान हो गया')
S(tkm - .2, WATER, Cr(1380, 1010, 1.7, face=-1, water=1020, eyes='wide', jaw=.5, talk=[sp('क्या मतलब')]),
  bubbles=[B('क्या मतलब?', 760, 220, T('क्या मतलब'), E('क्या मतलब') + 1.0, (.5, 1))])
tcb = T('चंचल बोला, हम बंदर')
S(tcb - .2, MID, ride(960, 800, 1.0, rkw=dict(mouth='grin', arms=('down', 'chest'), talk=[sp('हम बंदर अपना दिल', 'गिर ना जाए')]), eyes='wide', swim=False),
  after=thought(lambda c, t: (jamun_tree(c, 1530, 560, .34, t), heart_on_tree(1650, 330, .9)(c, t)), 1560, 300, 190, -1, 1),
  bubbles=[B('हम दिल पेड़ पर रखते हैं!', 700, 170, T('हमेशा पेड़ पर'), E('गिर ना जाए') + .4, (.4, 1))])
tmd = T('मेरा दिल तो जामुन')
S(tmd - .2, TREE_CLOSE, after=many(heart_on_tree(1103, 420, 1.4), sparkles(1103, 420, 160)), push=(1.0, 1.08), focus=(1100, 420))
tag = T('अगर भाभी को चाहिए')
S(tag - .2, MID, ride(960, 980, 1.8, rkw=dict(mouth='grin', arms=('down', 'present'), talk=[sp('अगर भाभी को', 'ले आते हैं')]), eyes='wide', swim=False),
  focus=(960, 400), bubbles=[B('चलो, वापस चल कर ले आते हैं!', 960, 150, T('तो चलो, वापस'), E('ले आते हैं') + .5, (-.2, 1))])
S(T('भोले मगरू ने सोचा') - .2, WATER, Cr(1380, 1010, 1.7, face=-1, water=1020, eyes='half', mood='smile'), after=pop(T('ये तो ठीक बात है') + .2, 'हम्म... ठीक!', 760, 280, 80, '#3A7EC8', 1.6))
tbk = T('और वो तेज़ी से, वापस')
S(tbk - .2, MID, ride(960, 800, 1.0, face=-1, rkw=dict(mouth='flat', eyes='half'), mood='smile'), after=speed_lines(1500, 760, 1), push=(1.0, 1.05))

# =================================================================== 6. friendship ends
c6 = CH('दोस्ती का अंत') + 1.4
tkn = T('किनारा आते ही')
S(c6, NADI, Cr(1250, move=(c6, c6 + 1.6, 1900, 1250), face=-1, mood='smile', swim=True,
             rider=lambda c, bx, by: Mk(bx, by + 30, .62, face=-1, pose='sit', mouth='flat').draw(c, c_t[0]) if c_t[0] < tkn + 1.6 else None),
  Mk(0, 0, .75, face=1, hide=True, jump=(tkn + 1.6, 1.0, (1257, 730), TOP, 260), after_jump=dict(pose='sit', face=1)), before=tick,
  after=pop(tkn + 1.9, 'छलांग!', 1150, 220, 100, '#E8602A', 1.2))
S(T('उसने चैन की साँस') - .2, NADI, Mk(TOP[0], TOP[1], .75, face=1, pose='sit', eyes='closed', mouth='smile'), magru(1250, mood='smile'),
  after=pop(T('उसने चैन की साँस') + .3, 'फ़्यू...', 1000, 150, 80, '#3A7EC8', 1.4), push=(1.2, 1.35), focus=(700, 250))
tjl = T('मगरू नीचे से बोला')
S(tjl - .2, NADI, Mk(TOP[0], TOP[1], .75, face=1, pose='sit'), magru(1250, mood='smile', eyes='sly', talk=[sp('जल्दी करो दोस्त', 'दिल ले आओ')]),
  bubbles=[B('अपना दिल ले आओ!', 1350, 260, T('अपना दिल ले आओ'), E('दिल ले आओ') + .8, (-.3, 1))])
thn = T('चंचल ऊपर से हँसा')
S(thn - .2, NADI, Mk(TOP[0], TOP[1], .75, face=1, pose='sit', mouth='grin', eyes='happy', arms=('down', 'chest'),
                    talk=[sp('अरे मूर्ख मगरमच्छ', 'सीने में होता है')]), magru(1250, eyes='wide', jaw=.5),
  after=pop(thn + .1, 'हा हा!', 1000, 140, 80, '#2E9A4A', 1.0),
  bubbles=[B('दिल पेड़ पर कौन रखता है?', 1250, 180, T('कहीं दिल भी कोई'), E('पेड़ पर रखता है') + .5, (-.6, 1)),
           B('दिल तो सीने में होता है!', 1250, 180, T('दिल तो हर किसी'), E('सीने में होता है') + .6, (-.6, 1))])
tds = T('मैंने तुम्हें दोस्त समझा')
S(tds - .2, NADI, Mk(TOP[0], TOP[1], .75, face=1, pose='sit', mouth='flat', brow=1, talk=[sp('मैंने तुम्हें दोस्त', 'धोखा दिया')]), magru(1250, eyes='half', mood='sad'),
  push=(1.1, 1.2), focus=(900, 400))
tkt = T('आज से हमारी दोस्ती')
S(tkt - .2, NADI, Mk(TOP[0], TOP[1], .75, face=1, pose='sit', mouth='flat', talk=[sp('आज से हमारी', 'दोस्ती ख़त्म')]), magru(1250, eyes='half', mood='sad'),
  after=lambda c, t: broken_heart(c, 1000, 380, 2.4, ease(K(t, tkt + .8, .8))),
  bubbles=[B('आज से दोस्ती ख़त्म!', 1350, 200, tkt, E('दोस्ती ख़त्म') + .9, (-.7, 1))])
tdb = T('मगरू शर्म से पानी')
S(tdb - .2, NADI, Mk(TOP[0], TOP[1], .75, face=1, pose='sit', mouth='flat'),
  Cr(1250, face=-1, eyes='half', mood='sad', tears_=True, sinkf=lambda t: lerp(0, 1.5, ease(K(t, tdb + .8, 2.5)))), after=bubbles_up(1100, 760, 5))
S(T('उसने एक सच्चा दोस्त भी') - .2, WATER, after=many(bubbles_up(960, 700, 6), lambda c, t: [c.drawOval(skia.Rect(960 - r, 640 - r * .15, 960 + r, 640 + r * .15), ink(3, '#E6F6FC', max(0, 220 - r)))
                                                                                      for r in ((t * 80 + k * 70) % 260 for k in range(3))]),
  push=(1.0, 1.06))
S(T('चंचल फिर से अपने पेड़') - .2, NADI, chanchal(arms=('down', 'eat'), hold=hold_jamun(), eyes='happy'), after=sparkles(LOW[0], LOW[1] - 120, 140), push=(1.1, 1.3), focus=(760, 360))

# =================================================================== 7. lessons
c7 = CH('कहानी की सीख') + 1.4
S(c7, NADI, chanchal(arms=('down', 'wave')), push=(1.0, 1.05))
S(T('इस कहानी की पहली सीख') - .2, WATER, Mk(860, 1060, 2.1, face=.4, pose='sit', mouth='grin', eyes='happy'), after=bulb(1350, 260), focus=(960, 500))
S(T('दूसरी सीख') - .2, NADI, chanchal(mouth='flat'), magru(1250, eyes='half', mood='sad'), after=lambda c, t: broken_heart(c, 1000, 380, 2.0, .6))
S(T('और तीसरी सीख') - .2, GHAR, Cr(1350, 820, .7, face=1, wife=True, water=None, mood='angry', eyes='closed'), Cr(500, WL, .65, face=1, eyes='half', mood='sad'))
S(T('अब तुम बताओ') - .2, WATER, Mk(900, 1060, 2.1, face=.3, pose='sit', arms=('down', 'present'), talk=[sp('अब तुम बताओ', 'ज़रूर बताना')]), focus=(960, 500))
S(T('ऐसी ही और कहानियों') - .2, NADI, chanchal(arms=('down', 'wave'), mouth='grin'), magru(1300, mood='smile'), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('आज की कहानी है') + .6, CH('जामुन का पेड़') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#F4E6C8', 170 * a, blur=80))
        dtext(c, 'आज की कहानी', 960, 360, 50, SERIF, '#9A6A10', 'center', 255 * a, wght=700)
        dtext(c, 'बंदर और', 960, 540, 150, SERIF, '#2A1D12', 'center', 255 * a, wght=700)
        dtext(c, 'मगरमच्छ', 960, 730, 190, SERIF, '#2E8A3E', 'center', 255 * a, wght=700)
    statement(c, t, T('एक फुर्तीला बंदर, चंचल') + .3, T('चंचल दिन भर') - .3, 'चंचल बंदर', y=1000, size=70)
    statement(c, t, T('ये था मगरू मगरमच्छ') + .3, T('चंचल ने ऊपर से') - .3, 'मगरू मगरमच्छ', y=200, size=70)
    statement(c, t, T('मगरू की पत्नी मगरी') + .3, T('उसने जामुन खाए') - .3, 'मगरी', y=200, size=80)
    statement(c, t, T('ये कहानी पंचतंत्र से') + .2, T('इस कहानी की पहली सीख') - .3, 'पंचतंत्र की कहानी', sub='श्रेय: विष्णु शर्मा', y=200, size=70)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'मुसीबत में घबराओ मत, ठंडे दिमाग़ से सोचो', y=200, size=56)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'सच्चे दोस्त को कभी धोखा मत दो', y=200, size=62)
    statement(c, t, T('और तीसरी सीख') + .2, T('अब तुम बताओ') - .3, 'किसी की ग़लत ज़िद में ग़लत काम मत करो', y=200, size=56)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'तुम चंचल की जगह होते, तो क्या करते?', sub='मम्मी पापा को बताइए', y=200, size=60)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('जब वो बीच नदी में'), T('और वो तेज़ी से, वापस'))],
                  hits=[T('मेरी पत्नी को तुम्हारा', 1), T('मगरू चौंक गया'), T('किनारा आते ही') + 1.9],
                  drops=[(T('उसने ऐसा क्या कहा') - .2, T('उसने ऐसा क्या कहा') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
