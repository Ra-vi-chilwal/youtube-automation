"""गाँव में पिज़्ज़ा और लालची हलवाई — original kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
import sys, os, math
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'पिज़्ज़ा क्या होता है?': 'सुंदरपुर गाँव', 'लल्लू हलवाई की दुकान': 'कम माल, ज़्यादा दाम', 'दादी का देसी पिज़्ज़ा': 'तवे का कमाल',
    'हलवाई की चाल': 'आधी बात', 'मेले में धमाल': 'पूरी बोरी!', 'सबसे बड़ा पकवान': 'सब मिलकर', 'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
G = 1010

# ---------------------------------------------------------------- scene builder (from the 2026-12-04 template)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, carry=None, flour=0, hop=False, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.shiver, self.carry, self.flour, self.hop, self.kw = \
            spec, x, y, s, talk, move, shiver, carry, flour, hop, kw
    def draw(self, c, t):
        x = self.x; y = self.y; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.shiver: x += 3.5 * math.sin(t * 47)
        if self.hop: y -= 40 * self.s * abs(math.sin(t * 6))
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **self.kw)
        if self.flour: flour_on(c, x, y, self.s, t, self.flour)
        if self.carry: self.carry(c, x, y, self.s, t)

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
def flash(t0, dur=.6):
    def f(c, t):
        k = (t - t0) / dur
        if 0 <= k <= 1: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFF8E0', 255 * (1 - k)))
    return f

# ---------------------------------------------------------------- sets and carried props
def aroma(c, t):
    for k in range(3):
        p = skia.Path(); p.moveTo(300 + k * 120, 760)
        p.cubicTo(500 + k * 150, 560 + 30 * math.sin(t * 2 + k), 800 + k * 150, 760, 1100 + k * 120, 520 + 30 * math.sin(t * 2.4 + k))
        c.drawPath(p, ink(8, '#FFFFFF', 150))
def home(c, t): house_inside(c, t, rich=False)
def home_night(c, t):
    house_inside(c, t, rich=False); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 120))
    c.drawCircle(1500, 760, 160, fp('#FFC85A', 70, blur=40)); rect(c, 1485, 730, 1515, 790, '#F2E6CC', 3); circ(c, 1500, 718, 10, '#FFC85A', 2)
def village_night(c, t):
    village(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 150))
    c.drawCircle(640, 600, 120, fp('#FFC85A', 90, blur=40)); rect(c, 600, 570, 680, 630, '#FFD27A', 4)
    circ(c, 1650, 150, 50, '#F4F0DC', 3)
def shop(c, t): chauraha(c, t)
def counter(c, t): halwai_counter(c, t)
def board100(c, t): sign_board(c, 1530, 300, 'शहर वाला पिज़्ज़ा', sub='सिर्फ़ ₹100', s=.9)
def board10(c, t): sign_board(c, 1530, 300, 'दादी वाला देसी पिज़्ज़ा', sub='सिर्फ़ ₹10', s=.85, col='#9FD88A')
def contest(c, t):
    mela(c, t); rect(c, 1500, 820, 1800, 900, '#B3262A', 4, r=6); trophy(c, 1650, 830, .8, t)
    sign_board(c, 1650, 620, 'सबसे बड़ा पकवान', s=.75)
def sack(x, y, tip=0.0):
    def f(c, t):
        c.save(); c.translate(x, y); c.rotate(-70 * tip)
        p = skia.Path(); p.moveTo(-80, 0); p.lineTo(-90, -200); p.quadTo(0, -230, 90, -200); p.lineTo(80, 0); p.close(); shape(c, p, '#D8C49E', 5)
        from doc import text as dtext, SERIF
        dtext(c, 'ख़मीर', 0, -80, 44, SERIF, '#7A1E12', 'center', 255, wght=700); c.restore()
    return f

def hold_pizza(c, x, y, s, t): pizza(c, x - 150 * s, y - 330 * s, .55 * s / .6 if s < .7 else .6 * s, t, steam=False)
def hold_tom(c, x, y, s, t): [circ(c, x + (-40 + k * 40) * s, y - 330 * s, 26 * s, '#D8452E', 3) for k in range(3)]
def hold_paneer(c, x, y, s, t):
    oval(c, x - 230 * s, y - 380 * s, x - 70 * s, y - 320 * s, '#C9C9D0', 4)
    for k in range(3): rect(c, x - (200 - k * 40) * s, y - 400 * s, x - (170 - k * 40) * s, y - 370 * s, '#F7F0D8', 2)
def hold_veg(c, x, y, s, t):
    oval(c, x - 90 * s, y - 360 * s, x + 90 * s, y - 280 * s, '#B8863E', 4)
    for k in range(4): circ(c, x + (-50 + k * 34) * s, y - 370 * s, 22 * s, ('#5AA84A', '#9A4AA0', '#5AA84A', '#D8452E')[k], 3)
def hold_book(c, x, y, s, t): book(c, x - 180 * s, y - 360 * s, .45 * s / .9, t)
def hold_trophy(c, x, y, s, t): trophy(c, x, y - 300 * s, .7 * s / .6 if s < .7 else .6, t)

def growing(x, y, h0, h1, t0, dur, wob=1.0):
    return lambda c, t: dough(c, x, y, lerp(h0, h1, ease(K(t, t0, dur))), t, wob)

def flight(t0, t1, x0, y0, x1, y1, bs=.55, hs=.75, face=.2, mouth='o', end_splash=None):
    """balloon of dough flying from (x0,y0) to (x1,y1) with Lallu hanging below, arms up"""
    def f(c, t):
        k = ease(K(t, t0, t1 - t0)); bx = lerp(x0, x1, k); by = lerp(y0, y1, k) + 12 * math.sin(t * 2)
        fy = by + 300 * bs + 640 * hs
        for dx in (-1, 1): c.drawLine(bx + dx * 70 * bs, by + 240 * bs, bx + dx * 90 * hs, fy - 560 * hs, ink(4))
        actor(c, bx, fy, hs, HALWAI, t, face=face, eyes='wide', mouth=mouth, brow=1, arms=('hat', 'hat'),
              walk=True, phase=1)
        dough_balloon(c, bx, by, bs, t)
    return f

# =================================================================== cold open
t0 = 0
S(0, mela, X(HALWAI, 640, G, .9, face=.4, eyes='wide', mouth='smile', sparkle=1), before=growing(1200, G, 1.0, 3.0, 0, T('फूलता गया') - .2),
  push=(1.0, 1.06), focus=(960, 650))
S(T('फूलता गया, फूलता गया, और देखते') - .2, mela, X(HALWAI, 560, G, .9, face=.4, eyes='wide', mouth='o', brow=1),
  before=growing(1150, G, 3.0, 6.0, T('फूलता गया, फूलता गया, और देखते'), 4.5), push=(1.0, 1.04))
S(T('लल्लू हलवाई ने उसे कसकर') - .2, mela, X(HALWAI, 1000, G, .9, face=.2, eyes='wide', arms=('hat', 'hat'), talk=[sp('अरे रुक जा', 'तू मेरा पिज़्ज़ा है')]),
  before=lambda c, t: (c.drawLine(1000, 330, 1000, 450, ink(4)), dough_balloon(c, 1000, 230, .55, t)),
  bubbles=[B('रुक जा! तू मेरा पिज़्ज़ा है!', 1450, 620, T('अरे रुक जा'), E('तू मेरा पिज़्ज़ा है') + .6, (-.6, 1))])
S(T('पर आटे का गुब्बारा नहीं') - .2, mela, after=flight(T('वो ऊपर उठा'), T('वो ऊपर उठा') + 4.5, 1000, 190, 1250, -350, bs=.6, hs=.9))
S(T('पूरा गाँव मुँह खोलकर') - .2, mela, X(FARMER, 400, G, .85, face=.3, eyes='wide', mouth='o'), X(WOMAN, 700, G, .85, face=.3, eyes='wide', mouth='o', arms=('hat', 'down')),
  X(GOLU, 950, G, .6, face=.2, eyes='wide', mouth='o'), X(PINKI, 1120, G, .6, face=.1, eyes='wide', mouth='o', arms=('hat', 'hat')),
  X(DADI, 1400, G, .85, face=-.2, eyes='wide', mouth='o'), after=flight(0, 99, 1500, 150, 1500, 150, bs=.3, hs=.38))
S(T('आज की कहानी है') - .2, village, X(GOLU, 480, 1150, 1.0, face=.4, mouth='smile', arms=('present', 'down'), carry=hold_pizza),
  X(PINKI, 820, 1150, 1.0, face=.3, mouth='smile'), X(HALWAI, 1450, 1250, 1.4, face=-.45, eyes='wide', mouth='o', arms=('hat', 'hat'), flour=.6), push=(1.0, 1.04))

# =================================================================== 1. what is pizza?
S(CH('पिज़्ज़ा क्या होता है?') + 1.4, village, push=(1.0, 1.08))
S(T('उसी गाँव में रहते थे दो') - .2, village, X(DADI, 760, G, .85, face=.4, mouth='smile', move=(T('उसी गाँव में रहते थे दो'), T('उसी गाँव में रहते थे दो') + 4, -200, 760)),
  X(GOLU, 1000, G, .6, face=.4, move=(T('उसी गाँव में रहते थे दो') + .3, T('उसी गाँव में रहते थे दो') + 4.3, -100, 1000)),
  X(PINKI, 1180, G, .6, face=.4, move=(T('उसी गाँव में रहते थे दो') + .6, T('उसी गाँव में रहते थे दो') + 4.6, 0, 1180)))
S(T('एक दिन स्कूल में मास्टर') - .2, school, X(MASTERJI, 760, G, .85, face=.3, arms=('present', 'down'), carry=hold_book),
  X(GOLU, 1250, G, .6, face=-.4, eyes='wide'), X(PINKI, 1450, G, .6, face=-.4, eyes='wide'))
S(T('मास्टर जी बोले, बच्चो') - .2, school, X(MASTERJI, 560, G, .85, face=.3, arms=('gesture', 'down'), talk=[sp('मास्टर जी बोले, बच्चो', 'बड़े शौक़ से खाते हैं')]),
  after=lambda c, t: book(c, 1200, 640, 1.1, t), push=(1.0, 1.08), focus=(1100, 600),
  bubbles=[B('इसे कहते हैं पिज़्ज़ा!', 560, 300, T('इसे कहते हैं पिज़्ज़ा'), E('इसे कहते हैं पिज़्ज़ा') + 1.2)])
S(T('गोलू के मुँह में पानी') - .2, school, X(GOLU, 700, 1200, 1.3, face=.3, eyes='wide', mouth='open', sparkle=1),
  X(PINKI, 1300, 1200, 1.3, face=-.3, arms=('hat', 'down'), talk=[sp('मास्टर जी, क्या हमारे', 'पिज़्ज़ा मिलता है')]),
  bubbles=[B('गाँव में पिज़्ज़ा मिलता है?', 1250, 170, T('मास्टर जी, क्या हमारे'), E('पिज़्ज़ा मिलता है') + .6)])
S(T('मास्टर जी हँसे') - .2, school, X(MASTERJI, 960, 1300, 1.6, face=-.1, eyes='closed', mouth='open', talk=[sp('नहीं बिटिया', 'देखा भी नहीं')]),
  bubbles=[B('किसी ने देखा भी नहीं!', 960, 170, T('किसी ने पिज़्ज़ा देखा भी'), E('देखा भी नहीं') + .6)])
S(T('घर आकर गोलू बोला') - .2, home, X(DADI, 560, G, .85, face=.4, eyes='half'), X(GOLU, 1050, G, .6, face=-.4, arms=('hat', 'hat'), hop=True, talk=[sp('दादी, दादी', 'पिज़्ज़ा खाना है')]),
  X(PINKI, 1300, G, .6, face=-.4, arms=('hat', 'hat'), hop=True),
  bubbles=[B('हमें पिज़्ज़ा खाना है!', 1150, 360, T('दादी, दादी'), E('पिज़्ज़ा खाना है') + .6)])
S(T('दादी ने चश्मा ठीक किया') - .2, home, X(DADI, 960, 1300, 1.6, face=.1, mouth='smile', arms=('chin', 'down'), talk=[sp('अच्छा? देखते हैं')]), push=(1.0, 1.06))

# =================================================================== 2. Lallu Halwai's shop
S(CH('लल्लू हलवाई की दुकान') + 1.4, shop, X(HALWAI, 1530, G - 60, .9, face=-.3, mouth='smirk'), after=counter)
S(T('गाँव के चौराहे पर थी') - .2, shop, X(HALWAI, 1530, G - 60, .9, face=-.3, mouth='smile'), after=counter, push=(1.0, 1.12), focus=(1500, 750))
S(T('पर लल्लू हलवाई का एक ही') - .2, shop, X(HALWAI, 1400, 1300, 1.6, face=-.1, eyes='half', mouth='smirk', arms=('chin', 'down')), push=(1.0, 1.05), focus=(1400, 540))
S(T('जब उसने बच्चों को पिज़्ज़ा') - .2, shop, X(GOLU, 500, G, .6, face=.3, arms=('hat', 'down'), talk=[sp('पिज़्ज़ा पिज़्ज़ा करते')]), X(PINKI, 700, G, .6, face=-.3, arms=('hat', 'hat')),
  X(HALWAI, 1530, G - 60, .9, face=-.3, eyes='wide', mouth='smirk', sparkle=1), after=counter)
S(T('अगले ही दिन उसकी दुकान') - .2, shop, X(HALWAI, 1530, G - 60, .9, face=-.3, mouth='smirk', arms=('hip', 'gesture')), after=many(counter, appear(T('एक बड़ा सा बोर्ड') - .2, board100)))
S(T('गोलू और पिंकी ने अपनी गुल्लक') - .2, home, X(GOLU, 800, G, .6, face=.3, eyes='wide'), X(PINKI, 1150, G, .6, face=-.3, eyes='wide'),
  after=lambda c, t: gullak(c, 980, G, .8, broken=t > T('गुल्लक तोड़ी') + .4), push=(1.0, 1.1), focus=(980, 800))
S(T('दोनों भागते हुए दुकान') - .2, shop, X(GOLU, 900, G, .6, face=.4, talk=[sp('लल्लू चाचा, दस रुपये', 'पिज़्ज़ा दे दो')], move=(T('दोनों भागते हुए दुकान'), T('दोनों भागते हुए दुकान') + 2.5, -100, 900)),
  X(PINKI, 1080, G, .6, face=.4, move=(T('दोनों भागते हुए दुकान') + .2, T('दोनों भागते हुए दुकान') + 2.7, 0, 1080)),
  X(HALWAI, 1530, G - 60, .9, face=-.3, eyes='half'), after=many(counter, board100),
  bubbles=[B('दस रुपये का पिज़्ज़ा दे दो!', 800, 560, T('लल्लू चाचा, दस रुपये'), E('पिज़्ज़ा दे दो') + .6)])
S(T('लल्लू हलवाई ठहाका') - .2, shop, X(HALWAI, 1300, 1300, 1.6, face=-.1, eyes='closed', mouth='open', arms=('hip', 'hip'), talk=[sp('दस रुपये में? दस', 'ख़ुशबू मिलेगी')]),
  bubbles=[B('दस में तो बस ख़ुशबू मिलेगी!', 900, 170, T('दस रुपये में तो बस'), E('ख़ुशबू मिलेगी') + .6, (.3, 1))], focus=(1300, 540))
S(T('और फिर उसने सौ रुपये') - .2, shop, X(HALWAI, 1530, G - 60, .9, face=-.3, mouth='smirk', arms=('present', 'down')),
  after=many(counter, board100, lambda c, t: (c.drawCircle(1380, 770, 70, fp('#FFF2A8', 120 + 40 * math.sin(t * 5), blur=20)), tiny_pizza(c, 1380, 770, 1.3))),
  push=(1.25, 1.6), focus=(1380, 760))
S(T('पिंकी बोली, लल्लू चाचा') - .2, shop, X(PINKI, 960, 1200, 1.3, face=.1, eyes='half', brow_tilt=.6, arms=('hip', 'gesture'), talk=[sp('लल्लू चाचा, ये पिज़्ज़ा', 'या बटन')]),
  bubbles=[B('ये पिज़्ज़ा है या बटन?', 960, 170, T('लल्लू चाचा, ये पिज़्ज़ा'), E('या बटन') + .8)])
S(T('लल्लू ने मुँह फेर लिया') - .2, shop, X(GOLU, 900, G, .6, face=.4, eyes='half'), X(PINKI, 1080, G, .6, face=.4, eyes='half'),
  X(HALWAI, 1530, G - 60, .9, face=.6, eyes='closed', mouth='flat', arms=('hip', 'hip'), talk=[sp('लेना है तो लो', 'वरना जाओ')]), after=many(counter, board100),
  bubbles=[B('लेना है तो लो, वरना जाओ!', 1400, 330, T('लेना है तो लो'), E('वरना जाओ') + .6)])
S(T('गोलू और पिंकी उदास') - .2, village, X(GOLU, 900, G, .6, face=-.4, eyes='half', mouth='flat', move=(T('गोलू और पिंकी उदास'), T('गोलू और पिंकी उदास') + 4, 1300, 500)),
  X(PINKI, 1080, G, .6, face=-.4, eyes='half', mouth='flat', move=(T('गोलू और पिंकी उदास') + .2, T('गोलू और पिंकी उदास') + 4.2, 1480, 680)))

# =================================================================== 3. Dadi's desi pizza
S(CH('दादी का देसी पिज़्ज़ा') + 1.4, home, before=lambda c, t: chulha(c, 1100, G, 1.0, t, tawa=True), push=(1.0, 1.1), focus=(1100, 800))
S(T('दादी ने दोनों के उतरे') - .2, home, X(DADI, 700, G, .85, face=.4, arms=('gesture', 'down'), talk=[sp('बस इतनी सी बात', 'ख़ुद बनाएँगे')]),
  X(GOLU, 1100, G, .6, face=-.4, eyes='half', mouth='flat'), X(PINKI, 1300, G, .6, face=-.4, eyes='half', mouth='flat'),
  bubbles=[B('पिज़्ज़ा हम ख़ुद बनाएँगे!', 700, 300, T('पिज़्ज़ा हम ख़ुद'), E('ख़ुद बनाएँगे') + .8)])
S(T('दादी ने आटा गूँधा') - .2, home, X(DADI, 700, G, .85, face=.4, arms=('hold', 'hold'), mouth='smile'), before=lambda c, t: dough(c, 1050, G, .6, t),
  after=appear(T('चुटकी भर ख़मीर') - .2, lambda c, t: [circ(c, 1050 + 20 * math.sin(k), lerp(720, 900, ((t * .8 + k * .25) % 1)), 5, '#E8D4A8', 1) for k in range(4)]), push=(1.0, 1.1), focus=(900, 750))
S(T('फिर गोलू दौड़कर रामू काका') - .2, village, X(FARMER, 1400, G, .85, face=-.4, mouth='smile', arms=('present', 'down')),
  X(GOLU, 900, G, .6, face=-.4, carry=hold_tom, arms=('hold', 'hold'), move=(T('ले आया') - 2.5, T('ले आया') + .5, 1300, 600)))
S(T('पड़ोस की गंगा मौसी') - .2, village, X(WOMAN, 1000, G, .85, face=-.3, mouth='smile', arms=('present', 'down'), carry=hold_paneer),
  before=lambda c, t: cow(c, 1450, G, .9, t))
S(T('पिंकी ने बाग़ीचे से') - .2, courtyard, X(PINKI, 900, G, .6, face=.3, mouth='smile', arms=('hold', 'hold'), carry=hold_veg))
S(T('दादी ने चूल्हे पर तवा') - .2, home, X(DADI, 650, G, .85, face=.4, arms=('present', 'down'), talk=()), X(GOLU, 1450, G, .6, face=-.4, eyes='wide'),
  X(PINKI, 1650, G, .6, face=-.4, eyes='wide'),
  before=lambda c, t: chulha(c, 1050, G, 1.0, t), after=appear(T('मोटी सी रोटी सेंकी') - .1, lambda c, t: pizza(c, 1050, G - 175, .95, t, steam=t > T('पनीर बिखेर दिया'))),
  push=(1.0, 1.1), focus=(1050, 800))
S(T('फिर तवे को ढक्कन से') - .2, village, X(FARMER, 1100, G, .85, face=-.4, eyes='closed', mouth='smile'), X(WOMAN, 1400, G, .85, face=-.4, eyes='closed', mouth='smile'),
  X(BOY, 1650, G, .55, face=-.4, eyes='closed', mouth='o'),
  before=aroma)
S(T('दादी ने ढक्कन हटाया') - .2, home, before=lambda c, t: pizza(c, 960, 640, 3.2, t), after=flash(T('दादी ने ढक्कन हटाया') + .6, .6), push=(1.0, 1.06))
S(T('गोलू ने पहला टुकड़ा') - .2, home, X(GOLU, 960, 1200, 1.3, face=.1, eyes='closed', mouth='open', arms=('hat', 'down'), sparkle=1, talk=[sp('वाह दादी', 'ऐसा नहीं होगा')]),
  bubbles=[B('वाह दादी!', 960, 200, T('वाह दादी'), E('ऐसा नहीं होगा') + .6)])
S(T('दादी बोलीं, जो चीज़ मिलकर') - .2, home, X(DADI, 960, 1300, 1.6, face=-.1, mouth='smile', arms=('gesture', 'down'), talk=[sp('जो चीज़ मिलकर', 'खाई जाती है')]),
  bubbles=[B('मिलकर बनाओ, मिलकर खाओ.', 960, 170, T('जो चीज़ मिलकर'), E('खाई जाती है') + .8)])
S(T('उस शाम दादी ने ढेर') - .2, village, X(DADI, 450, G, .85, face=.4, mouth='smile', arms=('present', 'down'), carry=hold_pizza),
  X(OLD_MAN, 800, G, .85, face=-.3, eyes='closed', mouth='smile', carry=hold_pizza), X(GOLU, 1050, G, .6, face=.3, carry=hold_pizza, mouth='open'),
  X(GIRL, 1250, G, .55, face=-.3, mouth='smile', carry=hold_pizza), X(FARMER, 1500, G, .85, face=-.3, mouth='open', carry=hold_pizza),
  X(WOMAN, 1760, G, .85, face=-.4, mouth='smile'))

# =================================================================== 4. the halwai's trick
S(CH('हलवाई की चाल') + 1.4, shop, X(HALWAI, 1530, G - 60, .9, face=-.3, eyes='half', mouth='flat'), after=many(counter, board100))
S(T('अगले दिन लल्लू हलवाई की') - .2, shop, X(HALWAI, 1530, G - 60, .9, face=-.5, eyes='half', mouth='flat', brow_tilt=.8),
  X(FARMER, 600, G, .85, face=-.4, mouth='open', move=(T('अगले दिन लल्लू हलवाई की'), T('अगले दिन लल्लू हलवाई की') + 5, 1100, -300)),
  X(WOMAN, 800, G, .85, face=-.4, mouth='smile', move=(T('अगले दिन लल्लू हलवाई की') + .5, T('अगले दिन लल्लू हलवाई की') + 5.5, 1200, -200)), after=many(counter, board100))
S(T('लल्लू जल भुन गया') - .2, shop, X(HALWAI, 1300, 1300, 1.6, face=-.1, eyes='half', mouth='flat', brow=-1, brow_tilt=-1, shiver=True), focus=(1300, 540), push=(1.0, 1.08))
S(T('और मेले में एक मुक़ाबला') - .2, contest, push=(1.0, 1.18), focus=(1650, 750))
S(T('लल्लू ने मूँछों पर हाथ') - .2, shop, X(HALWAI, 1300, 1300, 1.6, face=-.1, eyes='half', mouth='smirk', arms=('chin', 'gesture'), sparkle=1, talk=[sp('मैं बनाऊँगा दुनिया', 'ग्राहक भी मेरे')]),
  bubbles=[B('सबसे बड़ा पिज़्ज़ा, मेरा!', 900, 170, T('मैं बनाऊँगा दुनिया'), E('ग्राहक भी मेरे') + .6, (.3, 1))], focus=(1300, 540))
S(T('उस रात लल्लू चुपके से') - .2, village_night, X(HALWAI, 640, G, .9, face=.2, eyes='wide', mouth='flat', squash=.12, move=(T('उस रात लल्लू चुपके से'), T('उस रात लल्लू चुपके से') + 3.5, 1500, 640)))
S(T('अंदर दादी पिंकी को') - .2, home_night, X(DADI, 650, G, .85, face=.4, arms=('gesture', 'down'), talk=[sp('याद रखना बिटिया', 'बेक़ाबू हो जाता है')]), X(PINKI, 1250, G, .6, face=-.4, eyes='wide'),
  before=lambda c, t: dough(c, 950, G, .6, t),
  bubbles=[B('बस चुटकी भर ख़मीर!', 650, 300, T('आटे में बस चुटकी भर'), E('आटे में बस चुटकी भर ख़मीर') + 2.0)])
S(T('लल्लू ने बस आधी बात') - .2, village_night, X(HALWAI, 960, 1300, 1.6, face=.1, eyes='wide', mouth='smirk', sparkle=1, arms=('chin', 'down'), talk=[sp('ख़मीर से आटा फूलता', 'उतना ही बड़ा बनेगा')]),
  bubbles=[B('मैं डालूँगा पूरी बोरी!', 960, 170, T('मैं डालूँगा पूरी बोरी'), E('उतना ही बड़ा बनेगा') + .6)])

# =================================================================== 5. chaos at the mela
S(CH('मेले में धमाल') + 1.4, mela, X(FARMER, 900, G, .85, face=.3, mouth='smile'), X(WOMAN, 1200, G, .85, face=-.3, mouth='smile'), X(BOY, 1450, G, .55, face=-.3, hop=True),
  X(GIRL, 1600, G, .55, face=-.3, hop=True))
S(T('लल्लू हलवाई ने एक बहुत बड़ी') - .2, mela, X(HALWAI, 620, G, .9, face=.4, mouth='smirk', arms=('present', 'down')),
  before=lambda c, t: dough(c, 1050, G, .7, t), after=lambda c, t: sack(1350, G, ease(K(t, T('ख़मीर की पूरी बोरी') - .3, 1.2)))(c, t), push=(1.0, 1.06))
S(T('गोलू ने देखा तो बोला') - .2, mela, X(GOLU, 960, 1200, 1.3, face=.2, eyes='wide', arms=('gesture', 'down'), talk=[sp('लल्लू चाचा, दादी कहती', 'बस चुटकी भर')]),
  bubbles=[B('बस चुटकी भर, चाचा!', 960, 170, T('लल्लू चाचा, दादी कहती'), E('बस चुटकी भर', 2) + .6)])
S(T('लल्लू ने आँख दिखाई') - .2, mela, X(HALWAI, 960, 1300, 1.6, face=-.1, eyes='half', brow=-1, brow_tilt=-1, arms=('hip', 'gesture'), talk=[sp('चुप कर', 'बड़े दिल वाले बनाते हैं')]),
  bubbles=[B('चुप कर!', 960, 170, T('चुप कर'), E('बड़े दिल वाले बनाते हैं') + .4)])
S(T('आटा फूलने लगा') - .2, mela, X(HALWAI, 480, G, .9, face=.4, eyes='wide', mouth='smile'), before=growing(1050, G, .7, 4.0, T('आटा फूलने लगा'), 6.0), push=(1.0, 1.04))
S(T('लल्लू ख़ुशी से नाचने') - .2, mela, X(HALWAI, 480, G, .9, face=.3, eyes='closed', mouth='open', arms=('hat', 'hat'), hop=True, talk=[sp('देखो देखो', 'सबसे बड़ा पिज़्ज़ा')]),
  before=lambda c, t: dough(c, 1050, G, 4.0 + .1 * math.sin(t * 3), t, 1),
  bubbles=[B('सबसे बड़ा पिज़्ज़ा!', 520, 300, T('देखो देखो'), E('सबसे बड़ा पिज़्ज़ा', 1) + .6)])
S(T('पर आटा रुका ही नहीं') - .2, mela, X(HALWAI, 480, G, .9, face=.4, eyes='wide', mouth='o', brow=1),
  before=lambda c, t: dough(c, 1050, G, 4.0, t, 1) if t < T('और बन गया एक गोल') else None,
  after=lambda c, t: dough_balloon(c, 1050, lerp(700, 330, ease(K(t, T('और बन गया एक गोल'), 1.5))), lerp(.5, .8, ease(K(t, T('और बन गया एक गोल'), 1.5))), t)
  if t >= T('और बन गया एक गोल') else None, push=(1.0, 1.04))
S(T('लल्लू ने उसे कसकर पकड़ा') - .2, mela, after=flight(T('गुब्बारा उसे लेकर') - .3, T('गुब्बारा उसे लेकर') + 4, 1050, 190, 1300, -350, bs=.6, hs=.9))
S(T('पूरा मेला हँस हँसकर') - .2, mela, X(FARMER, 400, G, .85, face=.3, eyes='closed', mouth='open', arms=('hip', 'hip')), X(WOMAN, 700, G, .85, face=.3, eyes='closed', mouth='open'),
  X(GOLU, 950, G, .6, face=.2, eyes='closed', mouth='open', hop=True), X(PINKI, 1120, G, .6, face=.1, eyes='closed', mouth='open', hop=True),
  X(OLD_MAN, 1400, G, .85, face=-.2, eyes='closed', mouth='open'), after=flight(0, 99, 1550, 170, 1550, 170, bs=.3, hs=.38))
S(T('गुब्बारा झूले के ऊपर') - .2, mela, after=flight(T('गुब्बारा झूले के ऊपर'), T('और फिर धीरे धीरे नीचे'), 100, 150, 1800, 200, bs=.4, hs=.5))
S(T('और फिर धीरे धीरे नीचे') - .2, talab, after=many(flight(T('और फिर धीरे धीरे नीचे'), T('छपाक'), 300, -150, 850, 330, bs=.4, hs=.5),
  lambda c, t: splash(c, 850, 790, t, T('छपाक')), flash(T('छपाक'), .4)))
S(T('लल्लू हलवाई पानी से बाहर') - .2, talab, X(HALWAI, 960, 1300, 1.6, face=.1, eyes='wide', mouth='o', brow=1, flour=.8, shiver=True),
  after=appear(T('कान में एक छोटी') - .1, lambda c, t: fish(c, 1140, 600, 1.4, t)), push=(1.0, 1.06), focus=(960, 520))

# =================================================================== 6. the biggest dish
S(CH('सबसे बड़ा पकवान') + 1.4, talab, X(HALWAI, 1300, G - 40, .9, face=-.3, eyes='half', mouth='flat', flour=.8))
S(T('गोलू और पिंकी दौड़कर') - .2, talab, X(HALWAI, 1250, G - 40, .9, face=-.4, eyes='half', mouth='flat', flour=.8, arms=('present', 'down')),
  X(FARMER, 880, G, .85, face=.4, arms=('present', 'present')), X(DADI, 600, G, .85, face=.4, eyes='wide', move=(T('गोलू और पिंकी दौड़कर'), T('गोलू और पिंकी दौड़कर') + 3, -100, 600)),
  X(GOLU, 330, G, .6, face=.4, move=(T('गोलू और पिंकी दौड़कर'), T('गोलू और पिंकी दौड़कर') + 2.5, -200, 330)),
  X(PINKI, 180, G, .6, face=.4, move=(T('गोलू और पिंकी दौड़कर') + .2, T('गोलू और पिंकी दौड़कर') + 2.7, -300, 180)))
S(T('लल्लू ने सिर झुका लिया') - .2, talab, X(HALWAI, 960, 1300, 1.6, face=-.1, eyes='half', mouth='flat', brow_tilt=1, arms=('hold', 'hold'), flour=.5, talk=[sp('दादी, मैंने आपकी', 'मज़ाक़ बन गया')]),
  bubbles=[B('मुझे माफ़ कर दो, दादी.', 960, 170, T('दादी, मैंने आपकी'), E('मज़ाक़ बन गया') + .6)])
S(T('दादी ने उसके सिर से') - .2, talab, X(DADI, 750, G, .85, face=.4, mouth='smile', arms=('gesture', 'down'), talk=[sp('ग़लती मान ली', 'साथ में सीखते हैं')]),
  X(HALWAI, 1150, G, .9, face=-.4, eyes='half', mouth='smile', flour=.3),
  bubbles=[B('आओ, साथ में सीखते हैं.', 750, 300, T('बाक़ी आधा, आओ'), E('साथ में सीखते हैं') + .6)])
S(T('फिर दादी ने पूरे गाँव') - .2, mela, X(DADI, 700, G, .85, face=.4, arms=('hat', 'down'), talk=[sp('आज हम सब मिलकर')]),
  X(HALWAI, 1050, G, .9, face=.3, mouth='smile'), X(FARMER, 1350, G, .85, face=-.4, mouth='smile'), X(WOMAN, 1620, G, .85, face=-.4, mouth='smile'),
  bubbles=[B('आज सब मिलकर बनाएँगे!', 700, 300, T('आज हम सब मिलकर'), E('आज हम सब मिलकर') + 1.5)])
S(T('किसी ने आटा दिया') - .2, mela, X(FARMER, 400, G, .85, face=.4, carry=hold_tom, arms=('hold', 'hold')), X(WOMAN, 700, G, .85, face=.4, carry=hold_paneer, arms=('present', 'down')),
  X(HALWAI, 1500, G, .9, face=-.4, mouth='smile', arms=('present', 'down')),
  before=lambda c, t: [chulha(c, 1050 + k * 230, G, .55, t) for k in range(2)] + [chulha(c, 1750, G, .55, t)])
S(T('सैकड़ों छोटे छोटे') - .2, mela, X(GOLU, 300, 860, .6, face=.4, mouth='open', hop=True), X(PINKI, 1650, 860, .6, face=-.4, mouth='open', hop=True),
  after=lambda c, t: pizza_line(c, 960, t), push=(1.0, 1.1), focus=(960, 850))
S(T('सरपंच जी ने ऐलान') - .2, contest, X(SARPANCH, 1250, G, .85, face=-.3, arms=('gesture', 'down'), talk=[sp('सरपंच जी ने ऐलान', 'मिलकर बनाया हुआ पिज़्ज़ा')]),
  X(DADI, 500, G, .85, face=.4, mouth='smile'), X(HALWAI, 800, G, .9, face=.4, mouth='smile'),
  bubbles=[B('सबसे बड़ा पकवान: पूरे गाँव का!', 960, 300, T('इस साल का सबसे'), E('मिलकर बनाया हुआ पिज़्ज़ा') + .6, (.3, 1))])
S(T('और चाँदी की ट्रॉफ़ी') - .2, mela, X(GOLU, 860, G, .6, face=.3, eyes='closed', mouth='open', arms=('hat', 'hat'), carry=lambda c, x, y, s, t: trophy(c, x + 90, y - 440 * s, .7, t)),
  X(PINKI, 1060, G, .6, face=-.3, eyes='closed', mouth='open', arms=('hat', 'hat')), X(DADI, 500, G, .85, face=.4, mouth='open'),
  X(HALWAI, 1400, G, .9, face=-.3, mouth='open', arms=('hat', 'down')), X(FARMER, 1700, G, .85, face=-.4, mouth='open'), push=(1.0, 1.06))
S(T('उस दिन के बाद लल्लू') - .2, shop, X(HALWAI, 1530, G - 60, .9, face=-.3, mouth='smile', arms=('present', 'down')), X(BOY, 900, G, .55, face=.3, carry=hold_pizza, mouth='open'),
  X(GIRL, 1080, G, .55, face=.3, mouth='smile'), after=many(counter, appear(T('नया बोर्ड लगा') - .2, board10), lambda c, t: pizza(c, 1380, 770, .6, t)))

# =================================================================== 7. lessons
S(CH('कहानी की सीख') + 1.4, village, X(DADI, 600, G, .85, face=.3, mouth='smile'), X(GOLU, 900, G, .6, face=.3), X(PINKI, 1080, G, .6, face=-.2),
  X(HALWAI, 1400, G, .9, face=-.3, mouth='smile'))
S(T('पहली सीख') - .2, mela, after=flight(0, 99, 960, 200, 960, 200, bs=.5, hs=.72))
S(T('दूसरी सीख') - .2, mela, X(GOLU, 300, 860, .6, face=.4, mouth='open'), X(PINKI, 1650, 860, .6, face=-.4, mouth='open'), after=lambda c, t: pizza_line(c, 960, t))
S(T('और तीसरी सीख, किसी की') - .2, home, X(DADI, 750, G, .85, face=.4, arms=('gesture', 'down'), mouth='smile'), X(PINKI, 1100, G, .6, face=-.4, eyes='wide'), X(HALWAI, 1450, G, .9, face=-.4, mouth='smile'),
  before=lambda c, t: dough(c, 930, G, .5, t))
S(T('ये एक नई कहानी है') - .2, village, X(DADI, 450, G, .85, face=.3, mouth='smile'), X(GOLU, 760, G, .6, face=.3, carry=hold_pizza), X(PINKI, 940, G, .6, face=.2),
  X(HALWAI, 1250, G, .9, face=-.3, mouth='smile'), X(SARPANCH, 1580, G, .85, face=-.3, mouth='smile'))
S(T('अब तुम बताओ') - .2, home, X(GOLU, 960, 1200, 1.3, face=.1, arms=('present', 'down'), carry=hold_pizza, talk=[sp('अब तुम बताओ', 'क्या क्या डालोगे')]), push=(1.0, 1.05))
S(T('कमेंट में ज़रूर') - .2, village, X(GOLU, 800, G, .6, face=.3, arms=('hat', 'down'), talk=[sp('कमेंट में ज़रूर बताना')]), X(PINKI, 1100, G, .6, face=-.3, arms=('hat', 'down')))
S(T('ऐसी ही और कहानियों') - .2, village, X(GOLU, 480, 1150, 1.0, face=.4, mouth='smile', arms=('present', 'down'), carry=hold_pizza),
  X(PINKI, 820, 1150, 1.0, face=.3, mouth='smile'), X(HALWAI, 1450, 1250, 1.4, face=-.45, mouth='smile', arms=('present', 'down')), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    note(c, t, .5, T('लल्लू हलवाई ने उसे कसकर') - .3, 'एक नई कहानी')
    title_card(c, t, T('आज की कहानी है') + .6, CH('पिज़्ज़ा क्या होता है?') - .2, 'आज की कहानी', 'गाँव में पिज़्ज़ा')
    statement(c, t, T('उसी गाँव में रहते थे दो') + 4.5, T('एक दिन स्कूल में मास्टर') - .3, 'गोलू, पिंकी और दादी', y=200, size=84)
    statement(c, t, T('पर लल्लू हलवाई का एक ही') + .3, T('जब उसने बच्चों को पिज़्ज़ा') - .3, 'कम माल, ज़्यादा दाम', y=H - 160, size=84)
    statement(c, t, T('गोलू और पिंकी ने अपनी गुल्लक') + 1.5, T('दोनों भागते हुए दुकान') - .3, 'पूरे ₹10', y=200, size=96)
    statement(c, t, T('दादी ने ढक्कन हटाया') + 1.2, T('गोलू ने पहला टुकड़ा') - .3, 'सुंदरपुर का पहला पिज़्ज़ा!', y=170, size=84)
    statement(c, t, T('और मेले में एक मुक़ाबला') + 1.5, T('लल्लू ने मूँछों पर हाथ') - .3, 'मेले का मुक़ाबला', y=200, size=84)
    statement(c, t, T('लल्लू ने बस आधी बात') + .2, T('लल्लू ने बस आधी बात') + 3.5, 'आधी बात सुनी!', y=H - 140, size=80)
    statement(c, t, T('पहली सीख') + .2, T('दूसरी सीख') - .3, 'लालच से चीज़ें फूटती हैं', sub='बड़ी नहीं होतीं', y=H - 220)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख, किसी की') - .3, 'मिलकर बनाओ, बाँटकर खाओ', y=200)
    statement(c, t, T('और तीसरी सीख, किसी की') + .2, T('ये एक नई कहानी है') - .3, 'पूरी बात सीखो', sub='चोरी से नहीं, मेहनत से', y=200)
    statement(c, t, T('अब तुम बताओ') + .3, T('कमेंट में ज़रूर') + 1.5, 'आप क्या डालोगे?', sub='कमेंट में बताइए', y=200)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('आटा फूलने लगा'), T('छपाक'))],
                  hits=[T('वो ऊपर उठा') + .1, T('छपाक') + .05, T('दादी ने ढक्कन हटाया') + .6],
                  drops=[(T('लल्लू ने बस आधी बात') - .2, T('लल्लू ने बस आधी बात') + 1.5)])
doc.render(6)
film.main()
