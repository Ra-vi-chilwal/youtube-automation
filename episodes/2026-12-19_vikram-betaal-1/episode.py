"""विक्रम-बेताल | कहानी 1: बेताल का पहला सवाल — frame story (योगी, माणिक वाले फल, पेड़ पर बेताल) + बैताल पच्चीसी tale 1
(वज्रमुकुट, बुद्धिशरीर, पद्मावती के इशारे), told family-friendly. Kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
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
    'योगी के जादुई फल': 'फल में माणिक!', 'बेताल की शर्त': 'एक शब्द भी नहीं!', 'तालाब पर इशारे': 'कान, दाँत, पैर',
    'मालिन अम्मा': 'दस उँगलियाँ', 'मंत्री पुत्र की चाल': 'सोने का हार', 'बेताल का सवाल': 'दोषी कौन?'})

def sp(a, b=None, n=1): return (T(a), E(b or a, n))
GROUND = 1010
HEAD = lambda y, s: y - 419 * s
THRONE = (1510, 760, .62)

# ---------------------------------------------------------------- scene builder
class X:
    """one actor: talk=[(a,b)], move=(t0,t1,x0,x1), laugh, tear; ride = Betaal on the shoulder (talk ranges for him);
    hold(c, hx, hy, s, t) draws a prop in the right hand; chandan = sandal dots on the cheeks; smoke = angry ears"""
    def __init__(self, spec, x, y, s, talk=(), move=None, laugh=False, tear=False, ride=None, hold=None, arm='present', chandan=None,
                 smoke=False, garland=False, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.laugh, self.tear = spec, x, y, s, talk, move, laugh, tear
        self.ride, self.hold, self.arm, self.chandan, self.smoke, self.garland, self.kw = ride, hold, arm, chandan, smoke, garland, kw
    def draw(self, c, t):
        x = self.x; walking = False; kw = dict(self.kw); y = self.y
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.laugh:
            kw.setdefault('eyes', 'closed'); kw.setdefault('mouth', 'open'); y -= 8 * self.s * abs(math.sin(t * 9))
        f = kw.get('face', 0)
        if self.ride is not None:
            betaal_ride(c, x, y, self.s, t, talk=any(a <= t <= b for a, b in self.ride), face=1 if f >= 0 else -1)
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **kw)
        if self.tear: tears(c, x, y, self.s, t, f)
        if self.garland: varmala(c, x, y, self.s)
        if self.chandan is not None and t >= self.chandan: chandan_cheek(c, x, y, self.s, f)
        if self.smoke: smoke_ears(c, x, y, self.s, t, f)
        if self.hold:
            hx_, hy_ = {'present': (208, -338), 'hold': (44, -214), 'chin': (62, -322), 'gesture': (152, -352), 'hat': (104, -482)}[self.arm]
            self.hold(c, x + hx_ * self.s, y + hy_ * self.s, self.s, t)

class Bt:
    """the Betaal on his own: x,y = anchor; path=(t0,t1,(x0,y0),(x1,y1),h) flies along an arc"""
    def __init__(self, x, y, s, talk=(), path=None, laugh=False):
        self.x, self.y, self.s, self.talk, self.path, self.laugh = x, y, s, talk, path, laugh
    def draw(self, c, t):
        x, y = self.x, self.y
        if self.path:
            t0, t1, p0, p1, h = self.path; k = K(t, t0, t1 - t0)
            x, y = lerp(p0[0], p1[0], ease(k)), lerp(p0[1], p1[1], ease(k)) - h * math.sin(math.pi * k)
        talking = any(a <= t <= b for a, b in self.talk) or (self.laugh and int(t * 6) % 2)
        y2 = y - (10 * self.s * abs(math.sin(t * 9)) if self.laugh else 0)
        betaal(c, x, y2, self.s, t, talk=talking)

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
def jungle(c, t): forest_night(c, t); ullu(c, 300, 520, .5, t)
def tree(c, t): betaal_tree(c, t)
def tree_empty(c, t): betaal_tree(c, t, hang=False)
def court(c, t): darbar(c, t)
def store(c, t): bhandar(c, t, rubies=True)
def store_plain(c, t): bhandar(c, t, rubies=False)
def pond(c, t): kamal_talab(c, t)
def varanasi(c, t): palace_terrace(c, t)
def palace_night(c, t): palace_terrace(c, t, mode='night')
def gaon(c, t): village(c, t)
def aangan(c, t): courtyard(c, t); _garlands(c, t)
def _garlands(c, t):
    for k in range(3):
        y = 480 + k * 60
        for j in range(16): circ(c, 1150 + j * 40, y + 20 * math.sin(j / 15 * math.pi), 12, '#F28A1A' if (j + k) % 2 else '#F2C21A', 1.6)
def baba_hut(c, t): kutiya(c, t)
def shop(c, t): sunar_dukan(c, t)
def wedding(c, t): vivah_mandap(c, t)
def sad_room(c, t): dukh_mahal(c, t)
def night_sky(c, t):
    _grad(c, '#0E1A30', '#24304A', 0, 1080); _stars(c, t, n=60, y1=1000)
    for k in range(5): c.drawCircle(200 + k * 400, 1000, 260, fp('#B8C8C0', 22, blur=40))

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
def qmarks(x, y, r=150, col='#F2C84A'):
    def f(c, t):
        for k in range(3):
            a = t * 1.6 + k * 2.1
            dtext(c, '?', x + r * math.cos(a), y + r * .45 * math.sin(a), 140, SERIF, col, 'center', 230, wght=700)
    return f
def thought(x, y, r, inner, tail=(-1, 1), bg='#FFF2D0'):
    def f(c, t):
        circ(c, x, y, r, '#FFFDF6', 6); circ(c, x + tail[0] * (r + 40), y + tail[1] * (r + 30), 26, '#FFFDF6', 4); circ(c, x + tail[0] * (r + 80), y + tail[1] * (r + 70), 15, '#FFFDF6', 3)
        c.save(); c.clipPath(skia.Path().addCircle(x, y, r - 6), doAntiAlias=True); c.drawRect(skia.Rect(x - r, y - r, x + r, y + r), fp(bg)); inner(c, t); c.restore()
    return f
def word_in(x, y, txt, size=70, col='#B3262A'):
    return lambda c, t: dtext(c, txt, x, y, size, SERIF, col, 'center', 255, wght=700)
def heart(x, y, s=1.6): return lambda c, t: heart_icon(c, x, y, s + .15 * math.sin(t * 6))
def fruit_hold(c, x, y, s, t): jadui_phal(c, x, y - 20 * s, .8 * s, t)
def fruit_bitten(c, x, y, s, t): jadui_phal(c, x, y - 20 * s, .8 * s, t, bitten=True)
def lotus_hold(c, x, y, s, t): lotus(c, x, y - 10 * s, .55 * s, t)
def haar_hold(c, x, y, s, t): gold_haar(c, x, y + 20 * s, .45 * s, t)
def sparkle_burst(x, y, r=170):
    def f(c, t): sparkles_around(c, t, x, y, r, r * .7, 8, '#FFF6C8', 16)
    return f
def lineup(c, t, hl=None):
    """the 4 people of the story in a row with ? over each (hl = index to light up)"""
    night_sky(c, t)
    for k, (sp_, sc) in enumerate(((VAJRA, .62), (BUDDHI, .62), (PADMA, .58), (DANTAVAT, .62))):
        x = 330 + k * 420
        if hl == k: c.drawCircle(x, 800, 260, fp('#FFE08A', 120, blur=50))
        actor(c, x, 1000, sc, sp_, t, face=0, eyes='wide' if hl == k else 'dot', mouth='o' if hl == k else 'smile', phase=k)
        dtext(c, '?', x, 470 + 10 * math.sin(t * 3 + k), 110, SERIF, '#F2C84A', 'center', 255, wght=700)

V_RIDE = lambda **k: X(VIKRAM, k.pop('x', 960), k.pop('y', GROUND), k.pop('s', .9), ride=k.pop('ride', ()), **{'face': .3, **k})

# =================================================================== cold open
S(0, jungle, X(VIKRAM, 0, GROUND, .85, face=.4, ride=(), move=(0, 6, 300, 900)), push=(1.0, 1.05))
S(T('और उनके कंधे पर लटका') - .2, jungle, X(VIKRAM, 1060, 1330, 1.5, face=.3, ride=(), mouth='flat'), push=(1.0, 1.06), focus=(900, 560))
S(T('अचानक बेताल ज़ोर से हँसा') - .2, jungle, Bt(960, 980, 1.5, laugh=True), after=pop(T('हा हा हा') - .1, 'हा हा हा!', 960, 200, 120, '#E4F3EC', 2.0))
S(T('राजा, रास्ता बहुत लंबा') - .2, jungle, V_RIDE(x=1000, ride=[sp('राजा, रास्ता बहुत लंबा', 'कहानी सुनाता हूँ')], mouth='flat'),
  bubbles=[B('चलो, एक कहानी सुनो!', 760, 180, (-.1, 1), 'चलो, तुम्हें एक', 'कहानी सुनाता हूँ')], push=(1.0, 1.06))
S(T('पर याद रखना, कहानी के') - .2, jungle, Bt(960, 1000, 1.5, talk=[sp('पर याद रखना, कहानी के', 'एक सवाल होगा')]), after=qmarks(960, 380, 380),
  bubbles=[B('आख़िर में एक सवाल!', 960, 150, (0, 1), 'आख़िर में एक सवाल', 'एक सवाल होगा')])
S(T('आज की कहानी है') - .2, tree, X(VIKRAM, 520, GROUND, .9, face=.5, eyes='wide', arms=('down', 'hat')), push=(1.0, 1.04))

# =================================================================== 1. the yogi's fruits
t1 = CH('योगी के जादुई फल') + 1.4
COURT = lambda **k: [X(VIKRAM, *THRONE, **{'face': -.4, **k.get('v', {})}), X(COURTIER, 230, GROUND, .78, **{'face': .3, **k.get('c1', {})}),
                     X(KHAZANCHI, 520, GROUND, .8, **{'face': .3, **k.get('kh', {})}), X(COURTIER2, 1180, GROUND, .78, **{'face': -.3, **k.get('c2', {})})]
S(t1, court, *COURT(), push=(1.0, 1.05))
S(T('बहुत पुराने ज़माने में') - .2, court, *COURT(v=dict(arms=('down', 'gesture'))), push=(1.0, 1.45), focus=(1500, 520))
S(T('वो बहुत बहादुर थे') - .2, court, X(VIKRAM, 960, 1300, 1.6, face=.1, mouth='smile', sparkle=1), after=sparkle_burst(960, 500, 330))
S(T('विक्रम और बेताल की ये कहानियाँ') - .2, gaon, X(DADI, 960, GROUND, 1.0, face=0, talk=[sp('विक्रम और बेताल की ये कहानियाँ', 'सुनाती आई हैं')], arms=('gesture', 'down')), push=(1.0, 1.08))
ty = T('एक दिन राजा के दरबार में')
S(ty - .2, court, X(VIKRAM, *THRONE, face=-.4), X(COURTIER, 230, GROUND, .78, face=.3), X(YOGI, 0, GROUND, .85, face=.4, move=(ty, ty + 3.5, -200, 900)))
S(T('उसका नाम था शांतिशील') - .2, court, X(YOGI, 960, 1300, 1.6, face=.1, mouth='smile', eyes='half'), push=(1.0, 1.05))
tb = T('उसने राजा को एक फल भेंट')
S(tb - .2, court, X(VIKRAM, *THRONE, face=-.4, arms=('down', 'present')), X(YOGI, 1050, GROUND, .85, face=.5, arms=('down', 'present'), hold=fruit_hold),
  push=(1.0, 1.2), focus=(1250, 600))
S(T('अगले दिन फिर आया') - .2, court, X(VIKRAM, *THRONE, face=-.4, eyes='half'), X(YOGI, 1050, GROUND, .85, face=.5, arms=('down', 'present'), hold=fruit_hold),
  after=pop(T('ऐसा रोज़ होने लगा'), 'रोज़ एक फल!', 900, 220, 90, '#B3262A', 2.0))
S(T('राजा हर फल अपने ख़ज़ांची') - .2, court, X(VIKRAM, *THRONE, face=-.4, arms=('down', 'present')),
  X(KHAZANCHI, 1150, GROUND, .82, face=.5, arms=('down', 'present'), hold=fruit_hold), X(COURTIER, 300, GROUND, .78, face=.3))
tm = T('एक दिन दरबार में, एक शरारती')
S(tm - .2, lambda c, t: (darbar(c, t), monkey(c, lerp(-150, 1100, ease(K(t, tm + .2, 3.0))), GROUND - 140 * abs(math.sin(t * 6)) * (K(t, tm + .2, 3.0) < 1), .9, t, face=1, walk=True)),
  X(VIKRAM, *THRONE, face=-.4, eyes='wide', mouth='o'))
tc = T('उसने राजा के हाथ से फल')
S(tc - .2, court, X(VIKRAM, *THRONE, face=-.4, eyes='wide', mouth='o', arms=('down', 'hat')),
  before=lambda c, t: monkey(c, 1100, GROUND, 1.1, t, face=1, arms=('down', 'hat'), hold=(lambda c2, hx, hy: jadui_phal(c2, hx, hy, .7, t, bitten=t > T('कट से काट'))) ),
  after=pop(T('कट से काट'), 'कट!', 1100, 300, 110, '#D94F4A', 1.2), push=(1.0, 1.15), focus=(1250, 640))
S(T('फल के अंदर से निकला') - .2, lambda c, t: (darbar(c, t), c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 120))),
  after=lambda c, t: (manik(c, 960, 540, 5.0, t), sparkles_around(c, t, 960, 540, 330, 260, 9, '#FFFFFF', 22)), push=(1.0, 1.08))
S(T('पूरा दरबार हैरान रह गया') - .2, court, *COURT(v=dict(eyes='wide', mouth='o'), c1=dict(eyes='wide', mouth='o', arms=('hat', 'hat')),
                                                  kh=dict(eyes='wide', mouth='o'), c2=dict(eyes='wide', mouth='o', arms=('hat', 'down'))),
  before=lambda c, t: monkey(c, 1500, GROUND, .8, t, face=-1, hold=(lambda c2, hx, hy: manik(c2, hx, hy, .5, t))))
S(T('राजा बोले, ख़ज़ांची') - .2, court, X(VIKRAM, 960, 1300, 1.6, face=.1, arms=('down', 'gesture'), talk=[sp('राजा बोले, ख़ज़ांची', 'जल्दी भंडार देखो')]),
  bubbles=[B('जल्दी भंडार देखो!', 960, 170, (0, 1), 'ख़ज़ांची, जल्दी भंडार', 'जल्दी भंडार देखो')])
S(T('भंडार में रखे हर फल') - .2, store, X(KHAZANCHI, 960, GROUND, .95, face=0, eyes='wide', mouth='o', arms=('hat', 'hat')), push=(1.0, 1.1), focus=(960, 500))

# =================================================================== 2. Betaal's condition
t2 = CH('बेताल की शर्त') + 1.4
S(t2, court, X(VIKRAM, *THRONE, face=-.4), X(YOGI, 1050, GROUND, .85, face=.5))
S(T('अगले दिन राजा ने योगी से') - .2, court, X(VIKRAM, *THRONE, face=-.4, arms=('down', 'gesture'), talk=[sp('बाबा, इतने क़ीमती', 'क्यों दे रहे हो')]),
  X(YOGI, 1050, GROUND, .85, face=.5), push=(1.0, 1.2), focus=(1250, 600),
  bubbles=[B('इतने माणिक, क्यों?', 1300, 200, (.2, 1), 'बाबा, इतने क़ीमती', 'क्यों दे रहे हो')])
S(T('योगी बोला, महाराज, मुझे एक काम') - .2, court, X(YOGI, 960, 1300, 1.6, face=.1, arms=('gesture', 'down'), talk=[sp('महाराज, मुझे एक काम', 'राजा कर सकता है')]))
S(T('अमावस की रात, नगर के बाहर') - .2, tree, push=(1.0, 1.08), focus=(960, 400))
S(T('उस पर एक बेताल उल्टा') - .2, tree, push=(1.35, 1.6), focus=BETAAL_BRANCH, after=pop(T('उल्टा लटका रहता है'), 'बेताल!', 1260, 560, 80, '#E4F3EC', 2.0))
S(T('उसे उतार कर, चुपचाप') - .2, court, X(YOGI, 960, 1300, 1.6, face=.1, eyes='half', arms=('chin', 'down'), talk=[sp('उसे उतार कर', 'पास ले आइए')]),
  bubbles=[B('चुपचाप ले आइए!', 960, 170, (0, 1), 'उसे उतार कर', 'पास ले आइए')])
S(T('राजा ने वचन दे दिया') - .2, court, X(VIKRAM, 960, 1300, 1.6, face=.1, mouth='smile', arms=('down', 'chin'), sparkle=1))
S(T('अमावस की रात आई') - .2, jungle, after=many(pop(T('उल्लू बोल रहे थे'), 'हू... हू...', 420, 380, 80, '#E8E0C8', 2.4)), push=(1.0, 1.1), focus=(400, 500))
tw_ = T('राजा विक्रम तलवार लेकर')
S(tw_ - .2, tree, X(VIKRAM, 0, GROUND, .85, face=.5, move=(tw_, tw_ + 3.5, -150, 700)))
S(T('सचमुच, एक डाल से') - .2, tree, X(VIKRAM, 820, GROUND, .85, face=.6, eyes='wide', arms=('down', 'hat')), push=(1.0, 1.15), focus=(1100, 450))
tcl = T('राजा पेड़ पर चढ़े')
def take_down(c, t):
    betaal_tree(c, t, hang=False)
    k = ease(K(t, tcl + .6, 2.4)); bx, by = BETAAL_BRANCH
    vx, vy, vs = 1000, GROUND, .9
    if k < .02: betaal(c, bx, by + 10, -.55, t)
    else:
        rx, ry = vx - 165 * vs, vy - 262 * vs
        betaal(c, lerp(bx, rx, k), lerp(by + 200, ry, k) - 120 * math.sin(math.pi * k), .63, t)
    actor(c, vx, vy, vs, VIKRAM, t, face=.3, arms=('hat', 'hat') if k < .9 else ('down', 'down'), phase=1)
S(tcl - .2, take_down, push=(1.0, 1.05))
S(T('तभी बेताल बोला, राजा, तुम') - .2, jungle, V_RIDE(x=1050, ride=[sp('तभी बेताल बोला', 'कहानी सुनाऊँगा')], mouth='flat'), push=(1.0, 1.06))
S(T('पर मेरी शर्त सुनो') - .2, jungle, Bt(960, 1000, 1.5, talk=[sp('पर मेरी शर्त सुनो')]), bubbles=[B('मेरी शर्त सुनो!', 960, 150, (0, 1), 'पर मेरी शर्त सुनो', extra=1.0)])
ta = T('अगर रास्ते में तुम एक')
S(ta - .2, tree_empty, X(VIKRAM, 700, GROUND, .85, face=.4, mouth='flat'),
  Bt(0, 0, .55, talk=[sp('अगर रास्ते में तुम एक', 'पेड़ पर चला जाऊँगा')], path=(T('तो मैं उड़ कर वापस'), T('तो मैं उड़ कर वापस') + 2.2, (560, 790), (1260, 440), 200)),
  after=pop(ta + .3, 'एक शब्द भी बोले...', 960, 180, 80, '#E4F3EC', 2.2))
S(T('और अगर सवाल का जवाब') - .2, jungle, Bt(960, 1000, 1.5, talk=[sp('और अगर सवाल का जवाब', 'भटकते रहोगे')]), after=qmarks(960, 380, 420))
S(T('राजा ने बिना बोले') - .2, jungle, X(VIKRAM, 960, 1330, 1.55, face=.2, ride=(), eyes='closed', mouth='flat'), push=(1.0, 1.05), focus=(900, 560))
S(T('और बेताल ने कहानी शुरू की') - .2, jungle, X(VIKRAM, 0, GROUND, .85, face=.4, ride=[sp('और बेताल ने कहानी शुरू की')],
  move=(T('और बेताल ने कहानी शुरू की'), T('और बेताल ने कहानी शुरू की') + 4, 400, 1200)))

# =================================================================== 3. signs at the pond (Betaal's story)
t3 = CH('तालाब पर इशारे') + 1.4
S(t3, varanasi, X(VAJRA, 760, GROUND, .85, face=.4), X(BUDDHI, 1160, GROUND, .85, face=-.4))
S(T('बहुत पहले, वाराणसी में') - .2, court, X(RAJA3, *THRONE, face=-.4, mouth='smile'), X(COURTIER, 400, GROUND, .78, face=.3), push=(1.0, 1.3), focus=(1400, 520))
S(T('उनका बेटा था') - .2, varanasi, X(VAJRA, 960, 1300, 1.6, face=.1, mouth='smile'))
S(T('और राजकुमार का सबसे पक्का') - .2, varanasi, X(VAJRA, 760, GROUND, .9, face=.4, mouth='smile', arms=('down', 'present')),
  X(BUDDHI, 1160, GROUND, .9, face=-.4, mouth='smile', arms=('present', 'down')), after=heart(960, 300, 1.4))
S(T('नाम की तरह') - .2, varanasi, X(BUDDHI, 960, 1300, 1.6, face=.1, eyes='half', mouth='smirk', arms=('chin', 'down')), after=bulb(1350, 260))
tp_ = T('एक दिन दोनों दोस्त')
S(tp_ - .2, pond, X(VAJRA, 0, GROUND, .8, face=.4, move=(tp_, tp_ + 3.5, -300, 500)), X(BUDDHI, 0, GROUND, .8, face=.4, move=(tp_ + .4, tp_ + 3.9, -500, 260)))
S(T('तालाब में कमल के फूल') - .2, pond, push=(1.0, 1.15), focus=(960, 720))
S(T('और किनारे पर, अपनी सहेलियों') - .2, pond, X(SAKHI, 1180, GROUND, .7, face=-.3), X(PADMA, 1450, GROUND, .74, face=-.3), X(SAKHI2, 1720, GROUND, .7, face=-.3),
  push=(1.0, 1.08), focus=(1450, 700))
S(T('राजकुमारी ने राजकुमार को देखा') - .2, pond, X(VAJRA, 450, GROUND, .82, face=.4, eyes='wide'), X(BUDDHI, 220, GROUND, .8, face=.4),
  X(PADMA, 1400, GROUND, .76, face=-.4, mouth='smile'), X(SAKHI, 1680, GROUND, .7, face=-.3))
S(T('फिर उसने एक कमल का फूल') - .2, pond, X(PADMA, 960, 1300, 1.55, face=.1, arms=('down', 'present'), hold=lotus_hold), push=(1.0, 1.05))
S(T('पहले फूल को अपने कान') - .2, pond, X(PADMA, 960, 1300, 1.55, face=-.1, arms=('down', 'hat'), arm='hat',
  hold=lambda c, x, y, s, t: lotus(c, 960 + 120 * 1.55, 1300 - 440 * 1.55, .55 * 1.55, t)), after=pop(T('पहले फूल को अपने कान'), '1. कान', 1500, 300, 100, '#B3262A', 2.4))
S(T('फिर दाँतों से छुआ') - .2, pond, X(PADMA, 960, 1300, 1.55, face=0, mouth='smile', arms=('down', 'chin'), arm='chin',
  hold=lambda c, x, y, s, t: lotus(c, 960 + 10, 1300 - 330 * 1.55, .5 * 1.55, t)), after=pop(T('फिर दाँतों से छुआ'), '2. दाँत', 1500, 300, 100, '#B3262A', 2.0))
S(T('फिर फूल को अपने पैरों') - .2, pond, X(PADMA, 960, GROUND, .95, face=.1), after=many(lambda c, t: lotus(c, 1090, GROUND, .8, t),
  pop(T('फिर फूल को अपने पैरों'), '3. पैर', 1450, 300, 100, '#B3262A', 2.4)), push=(1.0, 1.08), focus=(960, 800))
tg = T('और बिना कुछ बोले')
S(tg - .2, pond, X(VAJRA, 450, GROUND, .82, face=.4, eyes='wide', mouth='o'), X(PADMA, 0, GROUND, .76, face=.4, move=(tg + .3, tg + 3.2, 1300, 2200)),
  X(SAKHI, 0, GROUND, .7, face=.4, move=(tg + .5, tg + 3.4, 1600, 2400)), after=lambda c, t: lotus(c, 1430, GROUND, .6, t))
S(T('राजकुमार परेशान हो गया') - .2, pond, X(VAJRA, 760, GROUND, .9, face=.4, arms=('hat', 'down'), mouth=None, brow=1, talk=[sp('दोस्त, उसने तो कुछ', 'कहाँ ढूँढूँ')]),
  X(BUDDHI, 1160, GROUND, .9, face=-.4, eyes='half', mouth='smirk', arms=('chin', 'down')),
  bubbles=[B('अब उसे कहाँ ढूँढूँ?', 760, 200, (0, 1), 'अब उसे कहाँ', 'कहाँ ढूँढूँ')])
S(T('बुद्धिशरीर हँसा') - .2, pond, X(BUDDHI, 960, 1300, 1.6, face=.1, laugh=True, talk=[sp('राजकुमार, उसने तो सब', 'सब कुछ बता दिया')]),
  bubbles=[B('उसने सब बता दिया!', 960, 160, (0, 1), 'राजकुमार, उसने तो सब', 'सब कुछ बता दिया')])
def ear_pic(c, t): actor(c, 1460, 520, .32, PADMA, t, face=0, arms=('down', 'hat')); lotus(c, 1460 + 38, 520 - 140, .2, t)
S(T('कान को छुआ, यानी') - .2, pond, X(BUDDHI, 640, 1300, 1.55, face=.3, arms=('gesture', 'down'), talk=[sp('कान को छुआ', 'कर्नाटक देश की है')]),
  after=thought(1440, 380, 250, many(ear_pic, word_in(1440, 580, 'कर्नाटक', 64))))
S(T('दाँतों को छुआ, यानी') - .2, pond, X(BUDDHI, 640, 1300, 1.55, face=.3, arms=('gesture', 'down'), talk=[sp('दाँतों को छुआ', 'बेटी है')]),
  after=thought(1440, 380, 250, many(lambda c, t: actor(c, 1440, 560, .36, DANTAVAT, t, face=0), word_in(1440, 575, 'राजा दंतवट', 52))))
S(T('और कमल पैरों के पास') - .2, pond, X(BUDDHI, 640, 1300, 1.55, face=.3, arms=('gesture', 'down'), talk=[sp('और कमल पैरों के पास', 'पद्मावती')]),
  after=thought(1440, 380, 250, many(lambda c, t: lotus(c, 1440, 380, 1.4, t), word_in(1440, 560, 'पद्मावती', 70))))
S(T('राजकुमार की आँखें चमक') - .2, pond, X(VAJRA, 960, 1300, 1.6, face=.1, sparkle=1, arms=('down', 'gesture'), talk=[sp('वाह दोस्त', 'चलो कर्नाटक')]),
  bubbles=[B('चलो कर्नाटक!', 960, 160, (0, 1), 'वाह दोस्त', 'चलो कर्नाटक')])

# =================================================================== 4. Malin Amma
t4 = CH('मालिन अम्मा') + 1.4
S(t4, gaon, X(VAJRA, 0, GROUND, .82, face=.4, move=(t4, t4 + 3.5, -300, 760)), X(BUDDHI, 0, GROUND, .82, face=.4, move=(t4 + .3, t4 + 3.8, -500, 1100)))
S(T('वहाँ वो एक बूढ़ी मालिन') - .2, aangan, X(MALIN, 1350, GROUND, .85, face=-.3, mouth='smile', arms=('present', 'down')),
  X(VAJRA, 450, GROUND, .82, face=.4), X(BUDDHI, 760, GROUND, .82, face=.4))
S(T('बुद्धिशरीर ने अम्मा से कहा') - .2, aangan, X(BUDDHI, 760, GROUND, .9, face=.4, arms=('down', 'gesture'), talk=[sp('अम्मा, राजकुमारी को', 'राजकुमार आ गया है')]),
  X(MALIN, 1200, GROUND, .88, face=-.4, mouth='smile'),
  bubbles=[B('तालाब वाला राजकुमार आ गया!', 960, 200, (-.3, 1), 'अम्मा, राजकुमारी को', 'राजकुमार आ गया है')])
tw2 = T('अम्मा महल गई')
S(tw2 - .2, varanasi, X(MALIN, 0, GROUND, .85, face=.4, move=(tw2, tw2 + 3, 200, 900)), X(PADMA, 1400, GROUND, .76, face=-.4))
tch = T('दसों उँगलियों में चंदन')
S(T('राजकुमारी ने कुछ नहीं कहा') - .2, aangan, X(MALIN, 960, 1300, 1.6, face=.1, chandan=tch + .3, talk=[sp('राजकुमारी ने कुछ नहीं कहा', 'गाल पर छाप दिया')], arms=('chin', 'down')),
  after=pop(tch + .3, 'दस उँगलियाँ!', 1450, 300, 90, '#E8A020', 2.4))
S(T('राजकुमार उदास हो गया') - .2, aangan, X(VAJRA, 760, GROUND, .9, face=.3, mouth='flat', eyes='half', brow=-.5), X(BUDDHI, 1160, GROUND, .9, face=-.3, mouth='smile'))
S(T('पर बुद्धिशरीर मुस्कुराया') - .2, aangan, X(BUDDHI, 960, 1300, 1.6, face=.1, mouth='smile', arms=('gesture', 'down'), talk=[sp('उदास मत हो', 'दस दिन रुको')]),
  after=bulb(1350, 260), bubbles=[B('दस उँगलियाँ = दस दिन!', 960, 160, (0, 1), 'दस उँगलियाँ यानी', 'दस दिन रुको')])
td = T('और सच में, दस दिन बाद')
S(td - .2, aangan, X(VAJRA, 600, GROUND, .85, face=.4, eyes='wide', mouth='o'), X(BUDDHI, 330, GROUND, .82, face=.4), X(MALIN, 900, GROUND, .82, face=.3),
  X(PADMA, 0, GROUND, .76, face=-.4, mouth='smile', move=(td + .3, td + 3, 2100, 1350)), after=pop(td, 'दस दिन बाद...', 960, 180, 80, '#B3262A', 2.0))
S(T('राजकुमार और पद्मावती ने तय') - .2, aangan, X(VAJRA, 760, GROUND, .9, face=.4, mouth='smile'), X(PADMA, 1160, GROUND, .82, face=-.4, mouth='smile'),
  after=heart(960, 330, 1.6), push=(1.0, 1.08))
S(T('पर एक मुश्किल थी') - .2, court, X(DANTAVAT, 960, 1300, 1.6, face=.1, mouth='flat', brow=-1, brow_tilt=1, arms=('hip', 'hip')))
S(T('वो अपनी बेटी को कभी') - .2, court, X(DANTAVAT, *THRONE, face=-.4, mouth='flat', brow=-1), X(SOLDIER, 1150, GROUND, .8, face=-.3), X(SOLDIER, 300, GROUND, .8, face=.3),
  after=pop(T('वाराणसी नहीं भेजते'), 'नहीं!', 1500, 250, 110, '#D94F4A', 1.8))
S(T('पद्मावती ने अपना सोने का हार') - .2, aangan, X(VAJRA, 760, GROUND, .9, face=.4, mouth='smile', eyes='wide'),
  X(PADMA, 1120, GROUND, .82, face=-.4, mouth='smile', arms=('present', 'down')), after=lambda c, t: gold_haar(c, 945, GROUND - 330 * .82 + 30, .5, t),
  push=(1.0, 1.1), focus=(950, 640))

# =================================================================== 5. the minister's son's trick
t5 = CH('मंत्री पुत्र की चाल') + 1.4
S(t5, baba_hut, X(BUDDHI, 900, GROUND, .9, face=.2, arms=('chin', 'down'), eyes='half'))
S(T('तब बुद्धिशरीर ने एक चाल') - .2, baba_hut, X(BUDDHI, 960, 1300, 1.6, face=.1, mouth='smirk', eyes='half', arms=('chin', 'down')), after=bulb(1350, 260))
tbb = T('वो नगर के बाहर, एक बाबा')
S(tbb - .2, baba_hut, X(BUDDHI_BABA, 1000, GROUND, .9, face=-.2, mouth='smirk', eyes='half'),
  after=lambda c, t: magic_burst(c, t, tbb + .2, 1000, 700, 1.4, 400, '#FFF2C0'))
S(T('और राजकुमार से बोला') - .2, baba_hut, X(BUDDHI_BABA, 1100, GROUND, .9, face=-.4, arms=('gesture', 'down'), talk=[sp('ये हार बाज़ार में', 'बेचने जाओ')]),
  X(VAJRA, 650, GROUND, .88, face=.4, eyes='wide', arms=('down', 'present'), hold=haar_hold),
  bubbles=[B('ये हार बेचने जाओ!', 1100, 200, (.1, 1), 'ये हार बाज़ार में', 'बेचने जाओ')])
tsn = T('राजकुमार हार लेकर सुनार')
S(tsn - .2, shop, X(SUNAR, 1480, GROUND - 60, .8, face=-.4), X(VAJRA, 0, GROUND, .85, face=.4, arms=('down', 'present'), hold=haar_hold, move=(tsn, tsn + 3, 200, 900)))
S(T('सुनार ने हार देखा') - .2, shop, X(SUNAR, 960, 1300, 1.6, face=.1, eyes='wide', mouth='o', brow=1, arms=('present', 'down'), talk=[sp('ये तो राजकुमारी', 'पद्मावती का हार है')]),
  after=lambda c, t: gold_haar(c, 960 - 208 * 1.6, 1300 - 338 * 1.6 + 40, .9, t), bubbles=[B('राजकुमारी का हार!', 1150, 160, (-.2, 1), 'ये तो राजकुमारी', 'पद्मावती का हार है')])
tsp = T('सिपाही राजकुमार को पकड़')
S(tsp - .2, court, X(DANTAVAT, *THRONE, face=-.4, mouth='flat', brow=-1),
  X(SOLDIER, 0, GROUND, .85, face=.4, move=(tsp, tsp + 3, -400, 500)), X(VAJRA, 0, GROUND, .85, face=.4, move=(tsp, tsp + 3, -150, 800)))
S(T('राजकुमार बोला, महाराज, ये हार') - .2, court, X(DANTAVAT, *THRONE, face=-.4, mouth='flat', brow=-1),
  X(VAJRA, 900, GROUND, .88, face=.5, arms=('down', 'gesture'), talk=[sp('महाराज, ये हार मुझे', 'गुरु बाबा ने दिया है')]), X(SOLDIER, 500, GROUND, .85, face=.4),
  bubbles=[B('मेरे गुरु बाबा ने दिया!', 900, 200, (0, 1), 'महाराज, ये हार मुझे', 'गुरु बाबा ने दिया है')])
tbc = T('राजा ने बाबा को बुलाया')
S(tbc - .2, court, X(DANTAVAT, *THRONE, face=-.4, mouth='flat'), X(VAJRA, 500, GROUND, .85, face=.4),
  X(BUDDHI_BABA, 0, GROUND, .88, face=.4, move=(tbc, tbc + 2.5, -200, 950)))
S(T('बाबा बोला, महाराज, कल रात') - .2, court, X(BUDDHI_BABA, 960, 1300, 1.6, face=.1, eyes='half', arms=('gesture', 'down'), talk=[sp('महाराज, कल रात एक', 'ये हार छोड़ गई')]),
  bubbles=[B('वो लड़की ये हार छोड़ गई!', 960, 160, (0, 1), 'वो भागते हुए', 'ये हार छोड़ गई')])
S(T('राजा को बहुत ग़ुस्सा आया') - .2, court, X(DANTAVAT, 960, 1300, 1.6, face=.1, smoke=True, brow=-1, brow_tilt=1, mouth='flat', arms=('hip', 'hip')),
  after=lambda c, t: red_face(c, 960, 1300, 1.6, .8, .1))
S(T('उन्होंने अपनी बेटी से कुछ') - .2, court, X(DANTAVAT, *THRONE, face=-.4, mouth='flat', brow=-1), X(PADMA, 900, GROUND, .78, face=.4, eyes='wide', mouth='o'),
  after=pop(T('सच जानने की कोशिश'), 'बिना सच जाने!', 900, 200, 90, '#D94F4A', 2.4))
S(T('बस हुक्म दे दिया') - .2, court, X(DANTAVAT, 960, 1300, 1.6, face=.1, brow=-1, arms=('down', 'gesture'), talk=[sp('पद्मावती को नगर से', 'बाहर निकाल दो')], smoke=True),
  bubbles=[B('नगर से बाहर निकाल दो!', 960, 160, (0, 1), 'पद्मावती को नगर से', 'बाहर निकाल दो')])
tng = T('नगर के बाहर, राजकुमार और')
S(tng - .2, gaon, X(VAJRA, 700, GROUND, .85, face=.4, mouth='smile'), X(BUDDHI, 420, GROUND, .82, face=.4, mouth='smile'),
  X(PADMA, 0, GROUND, .76, face=-.4, mouth='smile', move=(tng + .5, tng + 3.5, 2100, 1150)))
S(T('वो पद्मावती को वाराणसी') - .2, wedding, X(VAJRA, 780, GROUND, .9, face=.4, mouth='smile', garland=True), X(PADMA, 1140, GROUND, .82, face=-.4, mouth='smile', garland=True),
  X(BUDDHI, 330, GROUND, .82, face=.4, laugh=True), X(SAKHI, 1600, GROUND, .7, face=-.3, mouth='smile'),
  after=sparkle_burst(960, 400, 300), push=(1.0, 1.06))
S(T('पर उधर कर्नाटक में') - .2, sad_room, X(DANTAVAT, 760, GROUND, .9, face=.3, mouth='flat', eyes='half', brow=-.5), X(DANTA_RANI, 1160, GROUND, .86, face=-.3, mouth='flat', eyes='half', tear=True))
S(T('तो वो इतने दुखी हुए') - .2, sad_room, X(DANTAVAT, 760, GROUND, .9, face=.3, mouth='flat', eyes='closed', tear=True), X(DANTA_RANI, 1160, GROUND, .86, face=-.3, mouth='flat', eyes='closed', tear=True),
  push=(1.0, 1.12), focus=(960, 560))

# =================================================================== 6. Betaal's question
t6 = CH('बेताल का सवाल') + 1.4
S(t6, jungle, X(VIKRAM, 0, GROUND, .85, face=.4, ride=(), move=(t6, t6 + 4, 400, 1000)))
S(T('कहानी ख़त्म करके बेताल') - .2, jungle, Bt(960, 1000, 1.5, talk=[sp('अब बताओ राजा विक्रम', 'असली दोषी कौन है')]), after=qmarks(960, 380, 400),
  bubbles=[B('असली दोषी कौन?', 960, 150, (0, 1), 'दुख का असली', 'असली दोषी कौन है')])
S(T('राजकुमार, मंत्री का बेटा, पद्मावती') - .2, lambda c, t: lineup(c, t))
S(T('जवाब जानते हो, तो बोलो') - .2, jungle, V_RIDE(x=1000, ride=[sp('जवाब जानते हो, तो बोलो')], mouth='flat'),
  bubbles=[B('जवाब जानते हो, तो बोलो!', 760, 180, (-.1, 1), 'जवाब जानते हो, तो बोलो', extra=1.0)])
S(T('राजा विक्रम से रहा नहीं') - .2, jungle, X(VIKRAM, 960, 1330, 1.55, face=.2, ride=(), mouth='flat', eyes='half', arms=('chin', 'down')), push=(1.0, 1.05), focus=(900, 560))
S(T('वो बोले, बेताल, दोषी राजा') - .2, jungle, X(VIKRAM, 960, 1330, 1.55, face=.2, ride=(), arms=('down', 'gesture'), talk=[sp('बेताल, दोषी राजा', 'ख़ुद हैं')]),
  bubbles=[B('दोषी राजा दंतवट हैं!', 1000, 150, (0, 1), 'बेताल, दोषी राजा', 'ख़ुद हैं')], focus=(900, 560))
S(T('मंत्री के बेटे ने जो किया') - .2, lambda c, t: lineup(c, t, hl=1))
S(T('राजकुमार और पद्मावती ने अपने') - .2, wedding, X(VAJRA, 780, GROUND, .9, face=.4, mouth='smile', garland=True), X(PADMA, 1140, GROUND, .82, face=-.4, mouth='smile', garland=True))
S(T('पर राजा ने बिना सच जाने') - .2, lambda c, t: lineup(c, t, hl=3), after=pop(T('पर राजा ने बिना सच जाने') + .3, 'बिना सच जाने!', 960, 220, 90, '#D94F4A', 3.0))
S(T('राजा का पहला काम है') - .2, jungle, X(VIKRAM, 960, 1330, 1.55, face=.2, ride=(), mouth='smile', sparkle=1, arms=('down', 'gesture'),
  talk=[sp('राजा का पहला काम है', 'पूरा सच जानना')]), focus=(900, 560))
S(T('बेताल ठहाका मार कर हँसा') - .2, jungle, Bt(960, 1000, 1.5, laugh=True), after=pop(T('बेताल ठहाका मार कर हँसा') + .3, 'हा हा हा!', 960, 200, 120, '#E4F3EC', 2.0))
S(T('वाह राजा, जवाब तो सही') - .2, jungle, V_RIDE(x=1000, ride=[sp('वाह राजा, जवाब तो सही', 'शर्त टूट गई')], eyes='wide', mouth='o'),
  bubbles=[B('तुम बोल पड़े! शर्त टूटी!', 760, 180, (-.1, 1), 'पर तुम बोल पड़े', 'शर्त टूट गई')])
tf = T('ये ले, मैं चला')
S(tf - .2, tree_empty, X(VIKRAM, 650, GROUND, .85, face=.4, eyes='wide', mouth='o', arms=('down', 'hat')),
  Bt(0, 0, .6, talk=[sp('ये ले, मैं चला')], path=(tf, tf + 3.0, (650 - 165 * .85, GROUND - 262 * .85), (BETAAL_BRANCH[0], 520), 260)),
  after=pop(tf, 'मैं चला!', 960, 180, 90, '#E4F3EC', 1.6))
S(T('और बेताल उड़ कर') - .2, tree, X(VIKRAM, 650, GROUND, .85, face=.5, mouth='smile', arms=('down', 'hip')), push=(1.0, 1.08), focus=(1000, 500))
tvw = T('राजा विक्रम मुस्कुराए')
S(tvw - .2, tree, X(VIKRAM, 0, GROUND, .85, face=.5, mouth='smile', move=(tvw + .5, tvw + 3.5, 300, 900)))
S(T('और इस तरह शुरू हुआ') - .2, tree, X(VIKRAM, 900, GROUND, .85, face=.5, mouth='smile', arms=('down', 'hat')), push=(1.0, 1.1), focus=(1000, 520))
S(T('तो बच्चो, इस कहानी की सीख') - .2, court, X(VIKRAM, 960, 1300, 1.6, face=.1, mouth='smile', arms=('gesture', 'down')), after=bulb(1350, 300))
S(T('ग़ुस्से में कभी फ़ैसला') - .2, court, X(DANTAVAT, 960, 1300, 1.6, face=.1, eyes='closed', mouth='flat', brow=-.3), after=sparkle_burst(960, 520, 300))
S(T('अब तुम बताओ') - .2, lambda c, t: lineup(c, t))
S(T('अगली कहानी में') - .2, tree, push=(1.35, 1.5), focus=BETAAL_BRANCH)
S(T('ऐसी ही और कहानियों') - .2, jungle, X(VIKRAM, 960, GROUND + 30, 1.0, face=.3, ride=(), mouth='smile'), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('आज की कहानी है') + .6, CH('योगी के जादुई फल') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#0E1A22', 170 * a, blur=80))
        dtext(c, 'विक्रम-बेताल · कहानी 1', 960, 360, 60, SERIF, '#9FE0C8', 'center', 255 * a, wght=700)
        dtext(c, 'बेताल का', 960, 545, 150, SERIF, '#FFFFFF', 'center', 255 * a, wght=700)
        dtext(c, 'पहला सवाल', 960, 735, 170, SERIF, '#F2C84A', 'center', 255 * a, wght=700)
    statement(c, t, T('विक्रम और बेताल की ये कहानियाँ') + .3, T('एक दिन राजा के दरबार में') - .3, 'बैताल पच्चीसी', sub='पुरानी लोक कथाएँ', y=200, size=80)
    statement(c, t, T('उसका नाम था शांतिशील') + .3, T('उसने राजा को एक फल भेंट') - .3, 'योगी शांतिशील', y=200, size=70)
    statement(c, t, T('उनका बेटा था') + .3, T('और राजकुमार का सबसे पक्का') - .3, 'राजकुमार वज्रमुकुट', y=200, size=70)
    statement(c, t, T('नाम की तरह') + .3, T('एक दिन दोनों दोस्त') - .3, 'मंत्री का बेटा बुद्धिशरीर', y=200, size=64)
    statement(c, t, T('राजा का पहला काम है') + .3, T('बेताल ठहाका मार कर हँसा') - .3, 'पहले पूरा सच जानो', y=200, size=80)
    statement(c, t, T('तो बच्चो, इस कहानी की सीख') + .2, T('ग़ुस्से में कभी फ़ैसला') - .3, 'सज़ा से पहले, पूरा सच जानो', y=200, size=64)
    statement(c, t, T('ग़ुस्से में कभी फ़ैसला') + .2, T('अब तुम बताओ') - .3, 'ग़ुस्से में फ़ैसला मत करो', y=200, size=64)
    statement(c, t, T('अब तुम बताओ') + .3, T('अगली कहानी में') - .3, 'असली दोषी कौन?', sub='कमेंट में बताओ', y=200, size=80)
    statement(c, t, T('अगली कहानी में') + .2, T('ऐसी ही और कहानियों') - .3, 'अगली कहानी: बेताल का नया सवाल', y=200, size=60)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('अमावस की रात आई'), T('और बेताल ने कहानी शुरू की')), (T('सिपाही राजकुमार को पकड़'), T('बस हुक्म दे दिया'))],
                  hits=[T('फल के अंदर से निकला') + .6, T('उस पर एक बेताल उल्टा') + .3, T('वो बोले, बेताल, दोषी राजा') + .3],
                  drops=[(T('अचानक बेताल ज़ोर से हँसा') - .2, T('अचानक बेताल ज़ोर से हँसा') + 1.5)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
