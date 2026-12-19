"""राजा-महाराजा | तेनालीराम और चोर — the classic Tenali Raman folk tale (thieves water his garden all night).
Kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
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
    'सूखा बगीचा': 'गर्मी और ख़ाली कुआँ', 'शहर में चोर': 'झाड़ियों के पीछे कौन?', 'तेनाली की चाल': 'संदूक में क्या?',
    'रात भर पानी': 'बाल्टी अंदर, बाल्टी बाहर', 'मेहनत की मज़दूरी': 'राजा का इनाम', 'आज की सीख': 'ठंडा दिमाग़'})

def sp(a, b=None, n=1): return (T(a), E(b or a, n))
GROUND = 1010
WX = 820          # the well in bagicha()

# ---------------------------------------------------------------- scene builder (as in the 2026-12-19 episode)
class X:
    """one actor: talk=[(a,b)], move=(t0,t1,x0,x1), laugh, sweat, hold(c, hx, hy, s, t) draws a prop in the hand (arm)"""
    def __init__(self, spec, x, y, s, talk=(), move=None, laugh=False, sweat=False, hold=None, arm='present', tear=False, red=False, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.laugh = spec, x, y, s, talk, move, laugh
        self.sweat, self.hold, self.arm, self.tear, self.red, self.kw = sweat, hold, arm, tear, red, kw
    def draw(self, c, t):
        x = self.x; walking = False; kw = dict(self.kw); y = self.y
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.laugh:
            kw.setdefault('eyes', 'closed'); kw.setdefault('mouth', 'open'); y -= 8 * self.s * abs(math.sin(t * 9))
        if self.sweat: kw['sweat'] = t * .9
        f = kw.get('face', 0)
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **kw)
        if self.red: red_face(c, x, y, self.s, 1.0, f)
        if self.tear: tears(c, x, y, self.s, t, f)
        if self.hold:
            hx_, hy_ = {'present': (208, -338), 'hold': (44, -214), 'chin': (62, -322), 'gesture': (152, -352), 'hat': (104, -482)}[self.arm]
            self.hold(c, x + hx_ * self.s, y + hy_ * self.s, self.s, t)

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
def court(c, t): darbar(c, t)
def dry_garden(c, t): bagicha(c, t, dry=1.0)
def night_garden(c, t): bagicha(c, t, night=True)
def night_lit(c, t): bagicha(c, t, night=True, lit=True)
def dawn_garden(c, t): bagicha(c, t, dawn=True, wet=True)
def green_garden(c, t): bagicha(c, t, wet=True)
def room(c, t): hut_room_night(c, t)
def gali(c, t): village(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 150)); _stars(c, t, n=40, y1=380)
def drying(t0, dur):
    return lambda c, t: bagicha(c, t, dry=K(t, t0, dur))
def well_bucket(x=WX, speed=2.4, water=True):
    return lambda c, t: kuan_balti(c, x, 900, .95, (math.sin(t * speed) + 1) / 2, water)
def pour(x, y, every=1.6, off=0.0):
    """water splashing out of a bucket every `every` s"""
    def f(c, t):
        ph = ((t + off) % every) / every
        if ph < .4:
            for k in range(7):
                q = ph / .4; circ(c, x + (k - 3) * 16 * q * 3, y + 140 * q * q + 10 * (k % 2), 10, '#8ED0F4', 1.8)
    return f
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
def sparkle_burst(x, y, r=170):
    def f(c, t): sparkles_around(c, t, x, y, r, r * .7, 8, '#FFF6C8', 16)
    return f
def bush(x=1250, y=1010, s=1.0, shake=None, night=True):
    def f(c, t): jhadi(c, x, y, s, t, shake=(1.0 if shake and shake[0] <= t <= shake[1] else 0.0), night=night)
    return f
def chest_at(x, y, s, open_=False, fill=None): return lambda c, t: sandook(c, x, y, s, open_, fill, t)
def stones_heap(x, y):
    def f(c, t):
        for k, (dx, dy) in enumerate(((-60, 0), (0, 0), (60, 0), (-30, -40), (30, -40), (0, -80))): pathar(c, x + dx, y + dy, .9, k)
    return f
def stone_hold(c, x, y, s, t): pathar(c, x, y + 30 * s, .9 * s, 1)
def lota_hold(c, x, y, s, t): lota(c, x, y, s * .8, t, pour=True)
def bucket_hold(c, x, y, s, t): balti(c, x, y + 120 * s, .55 * s)
def thaili_hold(c, x, y, s, t): thaili(c, x, y + 120 * s, .8 * s, t)
def haar_hold(c, x, y, s, t): gold_haar(c, x, y + 20 * s, .45 * s, t)
def moon_move(c, t):
    k = (t % 30) / 30; c.drawCircle(lerp(300, 1600, k), 140, 60, fp('#F4F0DC', 230))
def rainy(c, t):
    bagicha(c, t, wet=True); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#30405A', 70))
    for k in range(4): cloud(c, 250 + k * 480, 120 + 20 * (k % 2), 1.1, '#C8CCD8')
def rain_fx(c, t): rain(c, t, a=170)

KDR = lambda **k: X(KRISHNADEV, k.pop('x', 1520), k.pop('y', 760), k.pop('s', .62), **{'face': -.4, **k})   # the king on the throne platform
def window_scene(inner_extra=None, **kw):
    def inner(c, t):
        bagicha(c, t, night=True)
        if inner_extra: inner_extra(c, t)
    def bg(c, t): window_view(c, t, inner)
    return bg
def thieves_at_well(c, t, s=.55, k=None):
    """the two thieves pulling the bucket (small, for the window view)"""
    kuan_balti(c, WX, 900, .95, (math.sin(t * 2.4) + 1) / 2)
    actor(c, WX - 230, GROUND - 20, s, CHOR_MOTA, t, face=.4, arms=('hat', 'hat'), phase=1)
    actor(c, WX + 230, GROUND - 20, s, CHOR_PATLA, t, face=-.4, arms=('hat', 'hat'))

# =================================================================== cold open
S(0, night_garden, X(CHOR_MOTA, WX - 260, GROUND, .8, face=.4, arms=('hat', 'hat'), sweat=True), X(CHOR_PATLA, WX + 260, GROUND, .8, face=-.4, arms=('hat', 'hat'), sweat=True),
  before=well_bucket(), after=pour(WX - 120, 640), push=(1.0, 1.08), focus=(WX, 650))
S(T('खींचते जाओ, खींचते जाओ') - .2, night_garden, X(CHOR_MOTA, WX - 300, 1250, 1.3, face=.4, arms=('hat', 'hat'), sweat=True, mouth='o',
  talk=[sp('खींचते जाओ, खींचते जाओ')]), before=well_bucket(), bubbles=[B('खींचते जाओ!', 960, 200, (-.3, 1), 'खींचते जाओ, खींचते जाओ', extra=1.0)], focus=(WX, 600))
S(T('उनके हाथ थक गए') - .2, night_garden, X(CHOR_PATLA, WX + 200, 1250, 1.3, face=-.4, arms=('hat', 'hat'), sweat=True, eyes='half', mouth='open'),
  before=well_bucket(speed=1.4), focus=(WX, 600))
S(T('उन्हें लगता था, कुएँ में') - .2, night_garden, X(CHOR_MOTA, WX - 260, GROUND, .8, face=.4, arms=('hat', 'hat'), sparkle=1), X(CHOR_PATLA, WX + 260, GROUND, .8, face=-.4, arms=('hat', 'hat'), sparkle=1),
  before=well_bucket(), after=thought(1450, 330, 190, lambda c, t: sandook(c, 1450, 440, .8, True, 'gold', t), tail=(-1, 1)))
S(T('पर उन्हें पता ही नहीं था') - .2, window_scene(lambda c, t: thieves_at_well(c, t, .5)),
  X(TENALI, 600, 1330, 1.5, face=.3, mouth='smile'), X(TENALI_PATNI, 1350, 1330, 1.4, face=-.3, eyes='wide', mouth='o'), push=(1.0, 1.04))
S(T('आज की कहानी है') - .2, green_garden, X(TENALI, 1150, GROUND, .9, face=-.2, mouth='smile', arms=('down', 'hip')), push=(1.0, 1.05))

# =================================================================== 1 सूखा बगीचा
S(CH('सूखा बगीचा') + 2.4, court, KDR(mouth='smile'), X(COURTIER, 350, GROUND, .8, face=.4), X(COURTIER2, 620, GROUND, .8, face=.4), push=(1.0, 1.05))
S(T('और उनके दरबार में था') - .2, court, X(TENALI, 960, 1300, 1.6, face=.1, mouth='smile', sparkle=1, arms=('down', 'gesture')), after=sparkle_burst(960, 450, 330), focus=(960, 500))
S(T('तेनालीराम की बातें सुनकर') - .2, court, KDR(laugh=True), X(TENALI, 900, GROUND, .9, face=.4, arms=('gesture', 'down'), talk=[(T('तेनालीराम की बातें सुनकर'), T('हो जाते थे') - .5)]),
  after=pop(T('हँसते हँसते') , 'हा हा हा!', 1520, 230, 90, '#D94F4A', 1.8))
S(T('तेनालीराम के ये किस्से') - .2, court, X(TENALI, 700, GROUND, .9, face=.4, mouth='smile'), KDR(mouth='smile'), push=(1.0, 1.04))
S(T('उस साल गर्मी बहुत तेज़') - .2, dry_garden, push=(1.0, 1.08), focus=(1600, 300))
td = T('तेनालीराम के घर के पीछे')
S(td - .2, drying(T('पर अब सब मुरझा') - .5, 2.5), push=(1.0, 1.06), focus=(500, 600))
S(T('बगीचे के कोने में एक पुराना') - .2, dry_garden, before=lambda c, t: kuan_balti(c, WX, 900, .95, 0.0), push=(1.1, 1.35), focus=(WX, 700))
S(T('तेनालीराम रोज़ सुबह बाल्टी') - .2, dry_garden, X(TENALI, WX + 250, GROUND, .85, face=-.4, arms=('hat', 'hat'), sweat=True, mouth='open'),
  before=well_bucket(speed=1.2), after=pop(T('पसीने से भीग') + .2, 'उफ़!', WX + 250, 280, 90, '#D94F4A', 1.4))
S(T('उनकी पत्नी बोली') - .2, dry_garden, X(TENALI, WX + 230, GROUND, .85, face=.4, sweat=True, mouth='flat'),
  X(TENALI_PATNI, 1350, GROUND, .82, face=-.4, arms=('down', 'gesture'), talk=[sp('सुनिए जी', 'नहीं बुला लेते')]),
  bubbles=[B('मज़दूर क्यों नहीं बुला लेते?', 1250, 220, (.3, 1), 'कोई मज़दूर क्यों', 'नहीं बुला लेते', extra=1.0)])
S(T('तेनालीराम बोले, मज़दूर') - .2, dry_garden, X(TENALI, WX + 230, GROUND, .85, face=.4, arms=('down', 'gesture'), talk=[sp('तेनालीराम बोले, मज़दूर', 'रास्ता ज़रूर निकलेगा')]),
  X(TENALI_PATNI, 1350, GROUND, .82, face=-.4, mouth='flat'),
  bubbles=[B('कोई न कोई रास्ता निकलेगा!', 900, 220, (.1, 1), 'फ़िक्र मत करो', 'रास्ता ज़रूर निकलेगा', extra=1.2)])

# =================================================================== 2 शहर में चोर
tc = CH('शहर में चोर') + 2.4
S(tc, gali, X(CHOR_MOTA, 0, GROUND, .8, face=.5, move=(tc, tc + 6, 200, 1100)), X(CHOR_PATLA, 0, GROUND, .8, face=.5, move=(tc + .5, tc + 6.5, -50, 850)))
S(T('रात को किसी के घर से') - .2, gali, X(CHOR_MOTA, 800, GROUND, .85, face=.3, arms=('down', 'present'), hold=lota_hold, sparkle=1),
  X(CHOR_PATLA, 1200, GROUND, .85, face=-.3, arms=('down', 'present'), hold=haar_hold, mouth='open'), push=(1.0, 1.05))
S(T('एक दिन दरबार में राजा बहुत') - .2, court, KDR(brow=-.4, mouth='flat', talk=[sp('जो भी इन चोरों', 'उसे इनाम मिलेगा')]),
  X(TENALI, 500, GROUND, .85, face=.4), X(RAJPUROHIT, 850, GROUND, .85, face=.4),
  bubbles=[B('चोर पकड़ो, इनाम पाओ!', 1300, 200, (.4, 1), 'जो भी इन चोरों', 'उसे इनाम मिलेगा', extra=1.0)])
S(T('राजपुरोहित ने मुँह बनाया') - .2, court, X(RAJPUROHIT, 1100, GROUND, .95, face=-.4, arms=('gesture', 'down'), brow=-.3, talk=[sp('महाराज, तेनाली से', 'चोर क्या पकड़ेगा')]),
  X(TENALI, 600, GROUND, .9, face=.4, mouth='flat'),
  bubbles=[B('बगीचा भी नहीं सँभलता!', 1150, 190, (0, 1), 'महाराज, तेनाली से', 'चोर क्या पकड़ेगा', extra=.8)])
S(T('सारे दरबारी हँस पड़े') - .2, court, X(COURTIER, 380, GROUND, .8, face=.4, laugh=True), X(RAJPUROHIT, 760, GROUND, .85, face=.3, laugh=True),
  X(COURTIER2, 1120, GROUND, .8, face=-.3, laugh=True), after=pop(T('सारे दरबारी हँस पड़े') + .2, 'हा हा हा!', 760, 220, 100, '#D94F4A', 1.6))
S(T('तेनालीराम बस मुस्कुराए') - .2, court, X(TENALI, 960, 1300, 1.6, face=.1, mouth='smile'), focus=(960, 520))
tr = T('उस रात तेनालीराम देर से')
S(tr - .2, night_lit, X(TENALI, 0, GROUND, .85, face=.5, move=(tr, tr + 4, 150, 900)), after=bush(1250))
S(T('उन्हें झाड़ियों में कुछ हिलता') - .2, night_lit, X(TENALI, 850, GROUND, .85, face=.5, eyes='wide', mouth='o', arms=('down', 'chin')),
  after=many(bush(1350, shake=(T('कुछ हिलता'), T('कुछ हिलता') + 2.5)), pop(T('कुछ हिलता'), 'सर्र...', 1350, 560, 70, '#E4F3EC', 2.0)))
S(T('झाड़ियों के पीछे, दो आदमी') - .2, night_lit, X(CHOR_MOTA, 1180, 1100, 1.0, face=-.2, talk=[sp('आज रात इसी घर में', 'चोरी करेंगे')], mouth='flat'),
  X(CHOR_PATLA, 1520, 1100, 1.0, face=-.4, mouth='flat'), after=bush(1350, 1170, 1.4),
  bubbles=[B('आज रात इसी घर में!', 1350, 200, (0, 1), 'आज रात इसी घर में', 'चोरी करेंगे', extra=1.0)], focus=(1350, 600))
S(T('तेनालीराम समझ गए') - .2, night_lit, X(TENALI, 960, 1300, 1.6, face=-.1, sparkle=1, mouth='smile', arms=('chin', 'down')), after=bulb(1350, 300), focus=(960, 520))

# =================================================================== 3 तेनाली की चाल
tch = CH('तेनाली की चाल') + 2.4
S(tch, room, X(TENALI, 760, GROUND, .9, face=.4, arms=('gesture', 'down'), talk=[sp('अरी सुनती हो', 'संदूक में भर दो')]),
  X(TENALI_PATNI, 1200, GROUND, .85, face=-.4), before=chest_at(1550, GROUND, .8),
  bubbles=[B('सारे गहने संदूक में भर दो!', 900, 200, (-.1, 1), 'हमारे सारे गहने', 'संदूक में भर दो', extra=.8)])
S(T('पत्नी हैरान हो गई') - .2, room, X(TENALI_PATNI, 1000, 1300, 1.5, face=-.2, eyes='wide', mouth='o', arms=('chin', 'down'), talk=[sp('गहने? कौन से गहने')]),
  bubbles=[B('कौन से गहने?', 1000, 170, (0, 1), 'गहने? कौन से गहने', extra=1.0)], focus=(960, 520))
S(T('तेनालीराम ने आँख मारी') - .2, room, X(TENALI, 960, 1300, 1.6, face=.2, eyes='half', mouth='smile', talk=[sp('बस वही करो', 'मैं कहूँ')]),
  after=pop(T('तेनालीराम ने आँख मारी') + .2, 'चुप!', 1350, 300, 90, '#F2C84A', 1.4), focus=(960, 520))
S(T('फिर ज़ोर से बोले, आज रात') - .2, room, X(TENALI, 760, GROUND, .9, face=.4, arms=('gesture', 'gesture'), mouth='open', talk=[sp('आज रात हम ये संदूक', 'ढूँढ पाएगा')]),
  X(TENALI_PATNI, 1200, GROUND, .85, face=-.4, mouth='smile'), before=chest_at(1550, GROUND, .8),
  bubbles=[B('संदूक कुएँ में डालेंगे!', 900, 200, (-.1, 1), 'आज रात हम ये संदूक', 'कुएँ में डाल देंगे', extra=.8)])
S(T('बाहर झाड़ियों में, मोटा चोर') - .2, night_lit, X(CHOR_MOTA, 1180, 1100, 1.0, face=.2, sparkle=1, mouth='open', talk=[sp('सुना तूने', 'सारा सोना कुएँ में')]),
  X(CHOR_PATLA, 1520, 1100, 1.0, face=-.4, eyes='wide', mouth='o'), after=bush(1350, 1170, 1.4),
  bubbles=[B('सारा सोना कुएँ में!', 1350, 200, (0, 1), 'सुना तूने', 'सारा सोना कुएँ में', extra=1.0)], focus=(1350, 600))
S(T('अंदर, तेनालीराम और पत्नी') - .2, room, X(TENALI, 900, GROUND, .9, face=.4, arms=('down', 'present'), hold=stone_hold, mouth='smile'),
  X(TENALI_PATNI, 1650, GROUND, .82, face=-.4, laugh=True), before=many(chest_at(1300, GROUND, .8, True, 'stones'), stones_heap(520, GROUND)),
  after=pop(T('बड़े बड़े पत्थर') , 'पत्थर!', 1300, 280, 90, '#F2C84A', 1.6))
tu = T('फिर दोनों ने मिलकर संदूक उठाया')
def carried(c, t):
    k = K(t, tu + .3, 3.0); x = lerp(1500, WX + 40, ease(k)); y = lerp(860, 700, ease(k))
    if t < T('धड़ाम') + .1: sandook(c, x, y, .5)
S(tu - .2, night_lit, X(TENALI, 0, GROUND, .85, face=-.5, arms=('hat', 'hat'), move=(tu + .3, tu + 3.3, 1700, WX + 300)),
  X(TENALI_PATNI, 0, GROUND, .8, face=-.5, arms=('hat', 'hat'), move=(tu + .3, tu + 3.3, 1400, WX + 560)),
  after=many(carried, pop(T('धड़ाम'), 'धड़ाम!', WX, 250, 120, '#F2C84A', 1.4), lambda c, t: splash(c, WX, 760, t, T('धड़ाम') + .1, 1.2), bush(1700, 1090, 1.2)))
S(T('तेनालीराम ज़ोर से बोले, चलो') - .2, night_lit, X(TENALI, 1100, GROUND, .85, face=.3, arms=('hat', 'down'), eyes='half', mouth='open', talk=[sp('चलो, अब चैन से सोते हैं')]),
  X(TENALI_PATNI, 1350, GROUND, .8, face=-.3, mouth='smile'), after=bush(400, 1090, 1.2),
  bubbles=[B('अब चैन से सोते हैं!', 1150, 220, (0, 1), 'चलो, अब चैन से सोते हैं', extra=1.0)])
S(T('और दरवाज़ा बंद करके') - .2, window_scene(lambda c, t: jhadi(c, 1250, 1000, 1.0, t, night=True)),
  X(TENALI, 600, 1330, 1.5, face=.3, eyes='wide', mouth='smile'), X(TENALI_PATNI, 1350, 1330, 1.4, face=-.3, mouth='smile'), push=(1.0, 1.04))

# =================================================================== 4 रात भर पानी
tw_ = CH('रात भर पानी') + 2.4
S(tw_, night_garden, X(CHOR_MOTA, 0, GROUND, .8, face=-.5, move=(tw_, tw_ + 3.5, 1500, WX + 260)), X(CHOR_PATLA, 0, GROUND, .8, face=-.5, move=(tw_ + .3, tw_ + 3.8, 1750, WX + 520)),
  before=lambda c, t: kuan_balti(c, WX, 900, .95, 0.0))
S(T('पतला चोर बोला') - .2, night_garden, X(CHOR_PATLA, WX + 300, 1250, 1.3, face=-.4, arms=('chin', 'down'), talk=[sp('कुआँ तो बहुत गहरा है', 'संदूक कैसे निकालें')]),
  bubbles=[B('कुआँ तो बहुत गहरा है!', 900, 180, (.3, 1), 'कुआँ तो बहुत गहरा है', 'संदूक कैसे निकालें', extra=.6)], focus=(WX, 600))
S(T('मोटा चोर बोला, आसान है') - .2, night_garden, X(CHOR_MOTA, WX - 280, 1250, 1.3, face=.4, arms=('gesture', 'down'), sparkle=1, talk=[sp('मोटा चोर बोला, आसान है', 'पानी बाहर निकाल देते हैं')]),
  bubbles=[B('पहले सारा पानी निकालो!', 1000, 180, (-.3, 1), 'आसान है', 'पानी बाहर निकाल देते हैं', extra=.8)], focus=(WX, 600))
S(T('और दोनों ने शुरू कर दिया') - .2, night_garden, X(CHOR_MOTA, WX - 260, GROUND, .8, face=.4, arms=('hat', 'hat')), X(CHOR_PATLA, WX + 260, GROUND, .8, face=-.4, arms=('hat', 'hat')),
  before=well_bucket(speed=3.0), after=many(pour(WX - 140, 640, 1.2), pour(WX + 140, 640, 1.2, .6), pop(T('छपाक'), 'छपाक!', 1300, 300, 110, '#8ED0F4', 1.4)))
def inner_pour(c, t):
    thieves_at_well(c, t, .5); pour(WX - 120, 690, 1.3)(c, t)
S(T('तेनालीराम फुसफुसाए') - .2, window_scene(inner_pour), X(TENALI, 600, 1330, 1.5, face=.3, mouth='smile', talk=[sp('वाह, आम के पेड़', 'पानी मिल गया')]),
  X(TENALI_PATNI, 1350, 1330, 1.4, face=-.3, mouth='smile'),
  bubbles=[B('वाह, आम के पेड़ को पानी!', 900, 1000, (-.4, -1), 'वाह, आम के पेड़', 'पानी मिल गया', extra=1.0)], push=(1.0, 1.04))
S(T('थोड़ी देर बाद वो फिर') - .2, window_scene(inner_pour), X(TENALI, 600, 1330, 1.5, face=.3, mouth='smile', talk=[sp('अब केले के पौधों की बारी')]),
  X(TENALI_PATNI, 1350, 1330, 1.4, face=-.3, eyes='closed', mouth='open'),
  bubbles=[B('अब केले की बारी!', 900, 1000, (-.4, -1), 'अब केले के पौधों की बारी', extra=1.0)], push=(1.04, 1.08))
S(T('पत्नी हँसी रोक नहीं') - .2, room, X(TENALI_PATNI, 960, 1300, 1.5, face=0, laugh=True, arms=('chin', 'chin')), focus=(960, 520))
S(T('चोर रात भर पानी खींचते') - .2, night_garden, X(CHOR_MOTA, WX - 260, GROUND, .8, face=.4, arms=('hat', 'hat'), sweat=True, eyes='half', mouth='open'),
  X(CHOR_PATLA, WX + 260, GROUND, .8, face=-.4, arms=('hat', 'hat'), sweat=True, eyes='half', mouth='open'),
  before=well_bucket(speed=1.3), after=pour(WX - 140, 640, 2.0), push=(1.0, 1.05))
S(T('पर लालच ने उन्हें') - .2, night_garden, X(CHOR_MOTA, WX - 300, 1250, 1.3, face=.4, arms=('hat', 'hat'), sweat=True, sparkle=1),
  before=well_bucket(speed=1.6), after=thought(1450, 330, 170, lambda c, t: sandook(c, 1450, 430, .7, True, 'gold', t), tail=(-1, 1)), focus=(WX, 600))
ts = T('आख़िर सुबह होने वाली थी')
def chest_up(c, t):
    k = K(t, T('दोनों ने मिलकर उसे बाहर') , 2.5); y = lerp(860, 700, ease(k))
    c.drawLine(WX, 500, WX, y - 180, ink(3, '#5A3A1E'))
    if t < T('जल्दी से ढक्कन'): sandook(c, WX + 0, y, .5)
S(ts - .2, dawn_garden, X(CHOR_MOTA, WX - 260, GROUND, .8, face=.4, arms=('hat', 'hat'), sweat=True, eyes='wide', mouth='o'),
  X(CHOR_PATLA, WX + 260, GROUND, .8, face=-.4, arms=('hat', 'hat'), sweat=True), before=chest_up, after=pop(T('संदूक फँस गया'), 'मिल गया!', 1350, 260, 90, '#F2C84A', 1.6))
S(T('जल्दी से ढक्कन खोला') - .2, dawn_garden, X(CHOR_MOTA, 650, GROUND, .85, face=.4, eyes='wide', mouth='o', arms=('hat', 'hat')),
  X(CHOR_PATLA, 1300, GROUND, .85, face=-.4, eyes='wide', mouth='o', arms=('hat', 'hat')),
  before=lambda c, t: sandook(c, 975, GROUND + 20, .9, t > T('जल्दी से ढक्कन खोला') + .6, 'stones', t),
  after=pop(T('बस पत्थर ही पत्थर'), 'पत्थर!', 975, 260, 130, '#D94F4A', 2.2), push=(1.0, 1.08), focus=(975, 700))

# =================================================================== 5 मेहनत की मज़दूरी
tm = CH('मेहनत की मज़दूरी') + 2.4
S(tm, dawn_garden, X(TENALI, 0, GROUND, .85, face=-.4, mouth='smile', move=(tm, tm + 2.5, 1560, 1350)),
  X(CHOR_MOTA, 650, GROUND, .8, face=.4, eyes='wide', mouth='o'), X(CHOR_PATLA, 900, GROUND, .8, face=.4, eyes='wide', mouth='o'),
  before=chest_at(420, GROUND, .7, True, 'stones'))
S(T('उन्होंने हाथ जोड़ कर कहा') - .2, dawn_garden, X(TENALI, 1350, GROUND, .85, face=-.4, arms=('chin', 'chin'), talk=[sp('धन्यवाद भाइयो', 'काम कर दिया')]),
  X(CHOR_MOTA, 650, GROUND, .8, face=.4, eyes='wide', mouth='o'), X(CHOR_PATLA, 900, GROUND, .8, face=.4, eyes='wide', mouth='o'),
  bubbles=[B('बगीचा सींचने के लिए धन्यवाद!', 1150, 200, (.3, 1), 'धन्यवाद भाइयो', 'बहुत बहुत धन्यवाद', extra=.4),
           B('दस मज़दूरों का काम!', 1250, 200, (.2, 1), 'आज तो आपने दस', 'काम कर दिया', extra=.8)])
tb = T('चोर घबरा कर भागने')
S(tb - .2, dawn_garden, X(CHOR_MOTA, 0, GROUND, .8, face=-.6, eyes='wide', mouth='o', move=(tb, tb + 2.5, 650, 200)),
  X(CHOR_PATLA, 0, GROUND, .8, face=-.6, eyes='wide', mouth='o', move=(tb, tb + 2.5, 900, 420)),
  X(SOLDIER, 0, GROUND, .85, face=.5, move=(T('राजा के सिपाहियों') - .5, T('राजा के सिपाहियों') + 1.5, -200, 60)), X(TENALI, 1350, GROUND, .85, face=-.4, mouth='smile'))
S(T('सिपाहियों ने दोनों को') - .2, dawn_garden, X(SOLDIER, 300, GROUND, .85, face=.4), X(CHOR_MOTA, 620, GROUND, .8, face=-.2, eyes='closed', mouth='flat', arms=('down', 'down')),
  X(CHOR_PATLA, 860, GROUND, .8, face=-.2, eyes='closed', mouth='flat'), X(SOLDIER, 1160, GROUND, .85, face=-.4), push=(1.0, 1.05))
S(T('अगली सुबह, दोनों चोर दरबार') - .2, court, KDR(mouth='smile'), X(CHOR_MOTA, 650, GROUND, .8, face=.4, mouth='flat'), X(CHOR_PATLA, 880, GROUND, .8, face=.4, mouth='flat'),
  X(TENALI, 1150, GROUND, .85, face=.3, arms=('gesture', 'down'), talk=[sp('तेनालीराम ने पूरी कहानी')]), X(SOLDIER, 360, GROUND, .85, face=.4))
S(T('राजा कृष्णदेवराय ठहाका') - .2, court, X(KRISHNADEV, 960, 1300, 1.55, face=0, laugh=True, talk=[sp('वाह तेनाली, वाह', 'सिंचवा लिया')]),
  bubbles=[B('वाह तेनाली, वाह!', 960, 150, (0, 1), 'वाह तेनाली, वाह', 'सिंचवा लिया', extra=.8)], focus=(960, 520))
S(T('राजपुरोहित शर्म से') - .2, court, X(RAJPUROHIT, 960, 1300, 1.55, face=.2, eyes='closed', mouth='flat', brow=-.3, red=True), focus=(960, 520))
S(T('राजा ने तेनालीराम को, सोने') - .2, court, KDR(arms=('down', 'present'), mouth='smile'), X(TENALI, 1100, GROUND, .9, face=.4, sparkle=1, arms=('down', 'present'), hold=thaili_hold),
  after=sparkle_burst(1290, 600, 140))
S(T('फिर राजा ने चोरों से पूछा') - .2, court, KDR(arms=('down', 'gesture'), talk=[sp('बोलो, अब क्या करोगे')]),
  X(CHOR_MOTA, 700, GROUND, .85, face=.4, mouth='flat'), X(CHOR_PATLA, 960, GROUND, .85, face=.4, mouth='flat'),
  bubbles=[B('बोलो, अब क्या करोगे?', 1350, 200, (.3, 1), 'बोलो, अब क्या करोगे', extra=1.0)])
S(T('चोरों ने सिर झुका कर') - .2, court, X(CHOR_MOTA, 780, 1250, 1.25, face=.2, eyes='half', arms=('chin', 'chin'), talk=[sp('महाराज, हमें माफ़', 'कितना अच्छा लगता है')]),
  X(CHOR_PATLA, 1220, 1250, 1.25, face=-.1, eyes='half', arms=('chin', 'chin')),
  bubbles=[B('हमें माफ़ कर दीजिए!', 1000, 170, (-.2, 1), 'महाराज, हमें माफ़', 'माफ़ कर दीजिए', extra=.6)], focus=(960, 560))
S(T('राजा बोले, ठीक है') - .2, court, KDR(arms=('down', 'gesture'), talk=[sp('राजा बोले, ठीक है', 'ईमानदारी की रोटी खाओ')]),
  X(CHOR_MOTA, 700, GROUND, .85, face=.4, sparkle=1), X(CHOR_PATLA, 960, GROUND, .85, face=.4, sparkle=1),
  bubbles=[B('आज से माली बनो!', 1300, 200, (.3, 1), 'राजा के बाग़ में', 'ईमानदारी की रोटी खाओ', extra=.6)])
S(T('दोनों चोर ख़ुशी ख़ुशी माली') - .2, green_garden, X(MALI_MOTA, 560, GROUND, .85, face=.4, mouth='smile', arms=('down', 'present'), hold=lota_hold),
  X(MALI_PATLA, 1150, GROUND, .85, face=.4, mouth='smile', arms=('down', 'present'), hold=lota_hold), push=(1.0, 1.05))
S(T('और कुछ ही दिनों बाद') - .2, rainy, X(TENALI, 900, GROUND, .85, face=.3, laugh=True, arms=('hat', 'hat')), X(TENALI_PATNI, 1250, GROUND, .8, face=-.3, laugh=True, arms=('hat', 'hat')),
  after=many(rain_fx, pop(T('झमाझम बारिश'), 'झमाझम!', 960, 230, 110, '#8ED0F4', 1.8)))
S(T('तेनालीराम का बगीचा फिर से') - .2, lambda c, t: bagicha(c, t, dry=0.0), X(TENALI, 1150, GROUND, .85, face=-.3, mouth='smile', arms=('down', 'hip')),
  after=sparkle_burst(400, 400, 250), push=(1.0, 1.08), focus=(600, 600))

# =================================================================== 6 आज की सीख
S(T('तो बच्चो, इस कहानी की सीख') - .2, lambda c, t: bagicha(c, t, dry=0.0), X(TENALI, 960, 1300, 1.6, face=.1, mouth='smile', arms=('gesture', 'down')), after=bulb(1350, 300), focus=(960, 520))
S(T('और लालच हमेशा धोखा') - .2, dawn_garden, X(CHOR_MOTA, 650, GROUND, .85, face=.4, eyes='half', mouth='flat', sweat=True),
  X(CHOR_PATLA, 1300, GROUND, .85, face=-.4, eyes='half', mouth='flat', sweat=True), before=chest_at(975, GROUND + 20, .9, True, 'stones'))
S(T('अब तुम बताओ') - .2, lambda c, t: bagicha(c, t, dry=0.0), X(TENALI, 960, 1300, 1.6, face=.1, mouth='smile', arms=('chin', 'down')), after=qmarks(960, 300, 420), focus=(960, 520))
S(T('अगली बार, एक और') - .2, court, KDR(mouth='smile'), X(TENALI, 900, GROUND, .9, face=.4, mouth='smile', arms=('down', 'gesture')))
S(T('ऐसी ही और कहानियों') - .2, lambda c, t: bagicha(c, t, dry=0.0), X(TENALI, 1000, GROUND, .85, face=.2, mouth='smile', arms=('down', 'hat')),
  X(TENALI_PATNI, 1260, GROUND, .8, face=-.2, mouth='smile'), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    t0, t1 = T('आज की कहानी है') + .6, CH('सूखा बगीचा') - .2
    a = max(0.0, min(1.0, (t - t0) / .8, (t1 - t) / .7))
    if a > 0:
        c.drawRect(skia.Rect(0, 260, 1920, 820), fp('#1A1008', 160 * a, blur=80))
        dtext(c, 'राजा-महाराजा के किस्से', 960, 360, 60, SERIF, '#F2C84A', 'center', 255 * a, wght=700)
        dtext(c, 'तेनालीराम', 960, 545, 160, SERIF, '#FFFFFF', 'center', 255 * a, wght=700)
        dtext(c, 'और चोर', 960, 735, 160, SERIF, '#F2C84A', 'center', 255 * a, wght=700)
    statement(c, t, T('तेनालीराम के ये किस्से') + .3, T('उस साल गर्मी') - .3, 'तेनालीराम के किस्से', sub='दक्षिण भारत की लोककथाएँ', y=200, size=80)
    statement(c, t, T('वहाँ राजा कृष्णदेवराय') + .3, T('और उनके दरबार में था') - .3, 'राजा कृष्णदेवराय', sub='विजयनगर', y=200, size=74)
    statement(c, t, T('तो बच्चो, इस कहानी की सीख') + .2, T('और लालच हमेशा') - .3, 'ठंडा दिमाग़ = रास्ता', y=200, size=74)
    statement(c, t, T('और लालच हमेशा') + .2, T('अब तुम बताओ') - .3, 'लालच हमेशा धोखा देता है', y=200, size=64)
    statement(c, t, T('अब तुम बताओ') + .3, T('अगली बार, एक और') - .3, 'तुम चोरों को कैसे पकड़ते?', sub='कमेंट में बताओ', y=200, size=70)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('उन्हें झाड़ियों में कुछ'), T('तेनालीराम समझ गए')), (T('आख़िर सुबह होने'), T('मुँह खुला का खुला'))],
                  hits=[T('धड़ाम') + .1, T('बस पत्थर ही पत्थर') + .2, T('दो आदमी छिपे') + .2],
                  drops=[(T('तभी दरवाज़ा खुला') - .2, T('तभी दरवाज़ा खुला') + 1.2)])
doc.render(6)
if os.environ.get('DUMP'): print('SCENES', ' '.join(f'{x:.2f}' for x in SCENE_T)); sys.exit()
film.main()
