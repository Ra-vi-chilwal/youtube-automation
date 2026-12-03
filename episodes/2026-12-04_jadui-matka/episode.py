"""जादुई मटका और लालची सेठ — original kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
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
    'ग़रीब कुम्हार': 'रामपुर गाँव', 'प्यासे बाबा': 'गर्मी का एक दिन', 'मटके का जादू': 'एक रोटी, दो रोटी',
    'सेठ की चाल': 'झूठा काग़ज़', 'लालच का धमाका': 'सौ गुना!', 'सेठ का सबक़': 'अगली सुबह', 'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
GROUND = 1010

# ---------------------------------------------------------------- scene builder (from the 2026-12-03 template)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, carry=None, mud=0, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.shiver, self.carry, self.mud, self.kw = spec, x, y, s, talk, move, shiver, carry, mud, kw
    def draw(self, c, t):
        x = self.x; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.shiver: x += 3.5 * math.sin(t * 47)
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, self.y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **self.kw)
        if self.mud: mud_on(c, x, self.y, self.s, t, self.mud if not callable(self.mud) else self.mud(t))
        if self.carry: self.carry(c, x, self.y, self.s, t)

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

# ---------------------------------------------------------------- sets and carried props
def seth_house(c, t): house_inside(c, t, rich=True)
def poor_house(c, t): house_inside(c, t, rich=False)
def poor_night(c, t):
    house_inside(c, t, rich=False); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 120))
    c.drawCircle(1500, 760, 160, fp('#FFC85A', 70, blur=40)); rect(c, 1485, 730, 1515, 790, '#F2E6CC', 3); circ(c, 1500, 718, 10, '#FFC85A', 2)
def yard(c, t):
    village(c, t); pots_row(c, 1250, GROUND - 20, 5, .9)
def bazaar(c, t):
    market(c, t)
def shop(c, t):
    market(c, t); rect(c, 1150, 760, 1750, 900, '#8A5A30', 5, r=8); rect(c, 1130, 740, 1770, 770, '#C9A227', 4, r=6); coin_pile(c, 1600, 745, .7)
def shop_front(c, t):       # counter drawn after Seth so he stands behind it
    rect(c, 1150, 820, 1750, 1000, '#8A5A30', 5, r=8); rect(c, 1130, 800, 1770, 830, '#C9A227', 4, r=6); coin_pile(c, 1620, 805, .7)
def pyaau_market(c, t):
    market(c, t)
def tree_set(c, t): courtyard(c, t)

def hold_matka(mode='gold', dy=150):
    return lambda c, x, y, s, t: magic_matka(c, x + 20 * s, y - dy * s, .55 * s / .6 if s < .7 else .5 * s, t, mode)
def hold_pot(c, x, y, s, t): pots_row(c, x - 10, y - 160 * s, 1, s * .9)
def hold_paper(c, x, y, s, t):
    c.save(); c.translate(x - 200 * s, y - 360 * s); c.rotate(-8); rect(c, -50 * s, -70 * s, 50 * s, 70 * s, '#F4ECD2', 3)
    for k in range(4): c.drawLine(-34 * s, (-40 + k * 24) * s, 34 * s, (-40 + k * 24) * s, ink(2, '#8A7A5A'))
    c.restore()
def hold_box(c, x, y, s, t): treasure_box(c, x, y - 230 * s, .8 * s)
def hold_roti(c, x, y, s, t): roti(c, x - 140 * s, y - 330 * s, .7 * s)
def hold_bowl(c, x, y, s, t): oval(c, x - 170 * s, y - 360 * s, x - 70 * s, y - 310 * s, '#E8E0CE', 3)

def matka_at(x=1150, y=GROUND, s=.9, mode='gold', shake=0.0):
    return lambda c, t: magic_matka(c, x, y, s, t, mode, shake)
def flash(t0, dur=.6):
    def f(c, t):
        k = (t - t0) / dur
        if 0 <= k <= 1: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFF8E0', 255 * (1 - k)))
    return f
def many(*fs):
    def f(c, t):
        for g in fs:
            if g: g(c, t)
    return f
def rotis(n, x=1150, y=880):
    return lambda c, t: [roti(c, x + (k - (n - 1) / 2) * 150, y - 30 * (k % 2), .9) for k in range(n)]
def appear(t0, fn):
    return lambda c, t: fn(c, t) if t >= t0 else None
def buyers(c, t): pass

# =================================================================== cold open
t0 = 0
S(0, seth_house, X(SETH, 640, GROUND, .95, face=.4, eyes='wide', mouth='smile', sparkle=1), before=many(matka_at(1200), lambda c, t: treasure_box(c, 300, GROUND)),
  push=(1.0, 1.08), focus=(900, 600))
S(T('उसके सामने एक छोटा सा मिट्टी') - .2, seth_house, before=matka_at(960, 1000, 1.6), push=(1.0, 1.12), focus=(960, 700))
S(T('सेठ अपनी सोने के सिक्कों') - .2, seth_house, X(SETH, 640, GROUND, .95, face=.4, eyes='wide', arms=('hold', 'hold'), carry=lambda c, x, y, s, t: treasure_box(c, x, y - 170 * s, .75 * s),
  talk=[sp('दुगना कर सौ गुना कर', 'सारा सोना मेरा')]), before=matka_at(1250),
  bubbles=[B('सौ गुना कर!', 900, 160, T('दुगना कर सौ गुना कर'), E('सारा सोना मेरा') + .5, (-.3, 1))])
S(T('मटका काँपने लगता है') - .2, seth_house, before=matka_at(960, 1000, 1.6, 'red', 1), push=(1.0, 1.15), focus=(960, 750))
S(T('और फिर, एक ज़ोर का धमाका') - .2, seth_house, X(SETH, 640, GROUND, .95, face=.4, eyes='wide', mouth='o', brow=1), before=matka_at(1250, mode='red', shake=1),
  after=flash(T('धमाका होता है') + .1, .9), push=(1.0, 1.05))
S(T('पर उसमें से सोना नहीं') - .2, seth_house, X(SETH, 960, 1300, 1.6, face=.1, eyes='wide', mouth='o', brow=1, shiver=True), push=(1.0, 1.1), focus=(960, 500))
S(T('आज की कहानी है') - .2, village, X(CHUTKI, 520, 1150, 1.0, face=.4, mouth='smile', arms=('hold', 'hold'), carry=hold_matka()),
  X(SETH, 1450, 1250, 1.4, face=-.45, eyes='wide', mouth='o', arms=('hat', 'hat'), mud=.5), push=(1.0, 1.04))

# =================================================================== 1. the poor potter
S(CH('ग़रीब कुम्हार') + 1.4, river_day, push=(1.0, 1.08))
S(T('उस गाँव में भोलू नाम') - .2, yard, X(KUMHAR, 700, GROUND, .9, face=.4, move=(T('उस गाँव में भोलू नाम'), T('उस गाँव में भोलू नाम') + 3, -150, 700)))
S(T('भोलू सुबह से शाम तक') - .2, yard, X(KUMHAR, 520, GROUND, .9, face=.5, arms=('hold', 'hold'), mouth='smile'), before=lambda c, t: chaak(c, 760, GROUND, 1.0, t), push=(1.0, 1.15), focus=(700, 700))
S(T('उसकी एक छोटी सी बेटी') - .2, yard, X(KUMHAR, 520, GROUND, .9, face=.5, arms=('hold', 'hold')), X(CHUTKI, 1050, GROUND, .6, face=-.4, arms=('hold', 'hold'), carry=hold_pot,
  move=(T('उसकी एक छोटी सी बेटी'), T('उसकी एक छोटी सी बेटी') + 3, 1700, 1050)), before=lambda c, t: chaak(c, 760, GROUND, 1.0, t))
S(T('मटके बहुत सुंदर बनते') - .2, bazaar, X(KUMHAR, 500, GROUND, .9, face=.4, eyes='half'), X(CHUTKI, 800, GROUND, .6, face=.3),
  X(FARMER, 1500, GROUND, .85, face=-.4, move=(T('मटके बहुत सुंदर बनते'), T('मटके बहुत सुंदर बनते') + 5, 2100, -300)), before=lambda c, t: pots_row(c, 950, GROUND, 4, .9))
S(T('किसी दिन दो मटके') - .2, bazaar, X(KUMHAR, 960, 1300, 1.6, face=.1, eyes='half', mouth='flat', brow_tilt=.8), push=(1.0, 1.06))
S(T('घर में अक्सर बस दो') - .2, poor_house, X(KUMHAR, 560, GROUND, .9, face=.4), X(CHUTKI, 1360, GROUND, .6, face=-.4), after=rotis(2, 960, 900))
S(T('फिर भी चुटकी कहती') - .2, poor_house, X(KUMHAR, 560, GROUND, .9, face=.4, eyes='half', mouth='smile'),
  X(CHUTKI, 1150, GROUND, .6, face=-.4, arms=('gesture', 'down'), talk=[sp('पापा, जब तक हम साथ', 'हम ग़रीब नहीं हैं')]),
  bubbles=[B('हम साथ हैं, तो ग़रीब नहीं!', 1150, 380, T('पापा, जब तक हम साथ'), E('हम ग़रीब नहीं हैं') + .6)])
S(T('और भोलू मुस्कुरा देता') - .2, poor_house, X(KUMHAR, 960, 1300, 1.6, face=.1, eyes='closed', mouth='smile'), push=(1.0, 1.06))

# =================================================================== 2. the thirsty baba
SUN = lambda c, t: c.drawCircle(1650, 150, 160, fp('#FFB44A', 120 + 40 * math.sin(t * 3), blur=50))
S(CH('प्यासे बाबा') + 1.4, bazaar, X(KUMHAR, 600, GROUND, .9, face=.4, carry=hold_pot, arms=('hold', 'hold'), move=(CH('प्यासे बाबा') + 2, CH('प्यासे बाबा') + 7, -200, 600)),
  X(CHUTKI, 860, GROUND, .6, face=.4, carry=hold_pot, arms=('hold', 'hold'), move=(CH('प्यासे बाबा') + 2.4, CH('प्यासे बाबा') + 7.4, -100, 860)), before=SUN)
S(T('बाज़ार में सबसे बड़ी दुकान') - .2, shop, X(SETH, 1450, GROUND - 60, .9, face=-.3, mouth='smirk'), after=shop_front, push=(1.0, 1.1), focus=(1450, 600))
S(T('सेठ धनीराम के पास बहुत') - .2, shop, X(SETH, 1450, 1300, 1.6, face=-.1, eyes='half', mouth='smirk', arms=('chin', 'down')), push=(1.0, 1.06), focus=(1450, 540))
S(T('तभी एक बूढ़े बाबा') - .2, shop, X(SETH, 1450, GROUND - 60, .9, face=-.3), X(BABA, 900, GROUND, .85, face=.4, move=(T('तभी एक बूढ़े बाबा'), T('तभी एक बूढ़े बाबा') + 5, -150, 900)), after=shop_front, before=SUN)
S(T('बाबा बोले, बेटा, बहुत प्यास') - .2, shop, X(SETH, 1450, GROUND - 60, .9, face=-.3), X(BABA, 900, GROUND, .85, face=.4, arms=('present', 'down'), eyes='half',
  talk=[sp('बाबा बोले, बेटा, बहुत प्यास', 'थोड़ा पानी पिला दो')]), after=shop_front,
  bubbles=[B('थोड़ा पानी पिला दो, बेटा.', 760, 330, T('बेटा, बहुत प्यास'), E('थोड़ा पानी पिला दो') + .6, (.2, 1))])
S(T('सेठ ने मुँह बनाया') - .2, shop, X(SETH, 1450, GROUND - 60, .9, face=-.3, brow=-1, brow_tilt=1, arms=('gesture', 'hip'), talk=[sp('पानी मुफ़्त में नहीं', 'फिर पानी लो')]),
  X(BABA, 900, GROUND, .85, face=.4, eyes='wide', mouth='o'), after=shop_front,
  bubbles=[B('पहले एक पैसा निकालो!', 1300, 250, T('पानी मुफ़्त में नहीं'), E('फिर पानी लो') + .6, (.2, 1))])
S(T('बाबा चुपचाप आगे बढ़') - .2, shop, X(SETH, 1450, GROUND - 60, .9, face=-.3, mouth='smirk'), X(BABA, 900, GROUND, .85, face=-.4, eyes='half', mouth='flat',
  move=(T('बाबा चुपचाप आगे बढ़'), T('बाबा चुपचाप आगे बढ़') + 4, 900, 250)), after=shop_front)
S(T('चुटकी ने ये सब देखा') - .2, bazaar, X(BABA, 1250, GROUND, .85, face=-.4, eyes='half'), X(CHUTKI, 800, GROUND, .6, face=.4, arms=('present', 'present'), carry=hold_pot,
  move=(T('चुटकी ने ये सब देखा') + 1, T('चुटकी ने ये सब देखा') + 3, 200, 800), talk=[sp('बाबा, ये लीजिए', 'जितना चाहिए, पीजिए')]), before=SUN,
  bubbles=[B('बाबा, ये लीजिए, ठंडा पानी!', 800, 420, T('बाबा, ये लीजिए'), E('जितना चाहिए, पीजिए') + .5)])
S(T('बाबा ने पेट भरकर') - .2, bazaar, X(BABA, 1150, GROUND, .85, face=-.4, eyes='closed', mouth='smile', arms=('present', 'down'), carry=hold_roti),
  X(CHUTKI, 800, GROUND, .6, face=.4, mouth='smile'), before=SUN)
S(T('बाबा मुस्कुराए. उन्होंने') - .2, bazaar, X(BABA, 1150, GROUND, .85, face=-.4, mouth='smile', arms=('present', 'down')),
  X(CHUTKI, 800, GROUND, .6, face=.4, eyes='wide', mouth='o'), after=appear(T('झोली से एक छोटा') + .2, lambda c, t: magic_matka(c, 960, 760, .5, t)), push=(1.0, 1.1), focus=(960, 650))
S(T('बाबा बोले, बिटिया') - .2, bazaar, X(BABA, 1150, GROUND, .85, face=-.4, arms=('gesture', 'down'), talk=[sp('बाबा बोले, बिटिया', 'दुगना होकर निकलेगा')]),
  X(CHUTKI, 800, GROUND, .6, face=.4, eyes='wide', mouth='smile', arms=('hold', 'hold'), carry=hold_matka()),
  bubbles=[B('जो डालोगी, दुगना निकलेगा!', 1150, 300, T('इसमें जो भी डालोगी'), E('दुगना होकर निकलेगा') + .6, (.2, 1))])
S(T('पर एक बात याद रखना') - .2, bazaar, X(BABA, 960, 1300, 1.6, face=-.1, eyes='half', mouth='smile', arms=('gesture', 'down'), talk=[sp('पर एक बात याद रखना', 'दिल देखता है')]),
  bubbles=[B('ये मटका दिल देखता है.', 960, 170, T('ये मटका हाथ नहीं'), E('दिल देखता है') + 1.0)])
S(T('चुटकी ने पलटकर') - .2, bazaar, X(CHUTKI, 800, GROUND, .6, face=.5, eyes='wide', mouth='o', arms=('hold', 'hold'), carry=hold_matka()),
  after=lambda c, t: c.drawCircle(1150, 750, 200, fp('#FFF2A8', max(0, 160 - 80 * (t - T('पर बाबा वहाँ'))), blur=50)) if t > T('पर बाबा वहाँ') else None)

# =================================================================== 3. the magic works
S(CH('मटके का जादू') + 1.4, poor_night, before=matka_at(960, GROUND, .9), push=(1.0, 1.1), focus=(960, 800))
S(T('उस रात घर में बस एक') - .2, poor_night, X(KUMHAR, 560, GROUND, .9, face=.4, eyes='half'), X(CHUTKI, 1350, GROUND, .6, face=-.4), before=matka_at(960, GROUND, .8),
  after=lambda c, t: roti(c, 1200, 720, .8))
S(T('चुटकी ने डरते डरते') - .2, poor_night, X(CHUTKI, 1250, GROUND, .6, face=-.5, arms=('present', 'down'), eyes='half', mouth='o'), before=matka_at(960, GROUND, .9),
  after=lambda c, t: roti(c, lerp(1150, 960, K(t, T('वो रोटी मटके में'), 1.5)), lerp(720, 830, K(t, T('वो रोटी मटके में'), 1.5)), lerp(.8, .3, K(t, T('वो रोटी मटके में'), 1.5)))
  if t < T('वो रोटी मटके में') + 1.5 else None, push=(1.0, 1.1), focus=(1050, 750))
S(T('मटका चमका, और उसमें से निकलीं') - .2, poor_night, before=matka_at(960, GROUND, 1.2), after=many(flash(T('मटका चमका, और उसमें से निकलीं'), .5),
  appear(T('दो रोटियाँ') - .1, rotis(2, 960, 620))), push=(1.0, 1.08), focus=(960, 750))
S(T('भोलू की आँखें फटी') - .2, poor_night, X(KUMHAR, 560, GROUND, .9, face=.4, eyes='wide', mouth='o', brow=1, arms=('hat', 'down')),
  X(CHUTKI, 1350, GROUND, .6, face=-.4, arms=('hat', 'hat'), talk=[sp('पापा, देखा आपने', 'बाबा सच कह रहे थे')]), before=matka_at(960, GROUND, .8), after=rotis(2, 960, 660),
  bubbles=[B('बाबा सच कह रहे थे!', 1300, 420, T('पापा, देखा आपने'), E('बाबा सच कह रहे थे') + .6)])
S(T('अगले दिन उन्होंने एक मुट्ठी') - .2, poor_house, before=matka_at(960, GROUND, 1.0),
  after=many(appear(T('दो मुट्ठी निकले') - .2, lambda c, t: [oval(c, 600 + k * 120, 900, 700 + k * 120, 950, '#F2EEE6', 3) for k in range(2)]),
             appear(T('दो कटोरी निकली') - .2, lambda c, t: [oval(c, 1200 + k * 120, 900, 1300 + k * 120, 950, '#F2C84A', 3) for k in range(2)])), push=(1.0, 1.08))
S(T('भोलू बोला, बेटी, अब हम') - .2, poor_house, X(KUMHAR, 600, GROUND, .9, face=.4, eyes='wide', mouth='smile', arms=('gesture', 'hat'), talk=[sp('बेटी, अब हम इसमें', 'अमीर बन जाएँगे')]),
  X(CHUTKI, 1300, GROUND, .6, face=-.4, eyes='half'), before=matka_at(960, GROUND, .8),
  bubbles=[B('बहुत अमीर बन जाएँगे!', 650, 300, T('बहुत अमीर बन'), E('अमीर बन जाएँगे') + .6, (-.1, 1))])
S(T('चुटकी ने सिर हिलाया') - .2, poor_house, X(CHUTKI, 960, 1200, 1.3, face=-.1, arms=('gesture', 'down'), talk=[sp('नहीं पापा. बाबा ने कहा', 'जितनी ज़रूरत है')]),
  bubbles=[B('जितनी ज़रूरत, उतना ही.', 960, 180, T('हम उतना ही लेंगे'), E('जितनी ज़रूरत है') + .8)], push=(1.0, 1.05))
S(T('और जो बचेगा, वो गाँव') - .2, village, X(CHUTKI, 700, GROUND, .6, face=.4, arms=('present', 'present'), carry=hold_roti, talk=[sp('और जो बचेगा', 'में बाँटेंगे')]),
  X(KUMHAR, 420, GROUND, .9, face=.4, carry=hold_bowl, arms=('present', 'down')), X(OLD_MAN, 1150, GROUND, .85, face=-.4, mouth='smile'), X(BOY, 1450, GROUND, .55, face=-.4, mouth='smile'))
S(T('उस दिन से भोलू के घर') - .2, village, X(KUMHAR, 500, GROUND, .9, face=.4, mouth='smile', arms=('present', 'down'), carry=hold_bowl),
  X(FARMER, 1000, GROUND, .85, face=-.3, eyes='closed', mouth='smile', carry=hold_roti), X(GIRL, 1350, GROUND, .55, face=-.3, carry=hold_roti), X(BOY, 1600, GROUND, .55, face=-.3, mouth='open'))
S(T('गाँव के बच्चे, बूढ़ी अम्मा') - .2, village, X(WOMAN, 500, GROUND, .85, face=.3, mouth='smile', carry=hold_roti), X(BOY, 800, GROUND, .55, face=.3, arms=('hat', 'down')),
  X(GIRL, 1050, GROUND, .55, face=-.2, arms=('hat', 'hat')), X(FARMER, 1400, GROUND, .85, face=-.3, mouth='smile', move=(T('थका हुआ किसान'), T('थका हुआ किसान') + 3, 2100, 1400)))
S(T('पूरे गाँव में बात फैल') - .2, village, X(WOMAN, 760, GROUND, .85, face=.4, arms=('gesture', 'down'), talk=[sp('पूरे गाँव में बात फैल', 'कोई जादू है')]),
  X(FARMER, 1160, GROUND, .85, face=-.4, eyes='wide', mouth='o'), push=(1.0, 1.15), focus=(960, 600),
  bubbles=[B('भोलू के घर में जादू है!', 960, 260, T('भोलू कुम्हार के घर में'), E('कोई जादू है') + .6)])

# =================================================================== 4. the seth's trick
S(CH('सेठ की चाल') + 1.4, shop, X(SETH, 1450, GROUND - 60, .9, face=-.3, mouth='smirk'), X(WOMAN, 900, GROUND, .85, face=.4), after=shop_front)
S(T('ये बात उड़ते उड़ते') - .2, shop, X(SETH, 1450, GROUND - 60, .9, face=-.3, eyes='wide', mouth='o', brow=1), X(WOMAN, 900, GROUND, .85, face=.4, arms=('gesture', 'down'),
  talk=[sp('ये बात उड़ते उड़ते', 'तक भी पहुँची')]), after=shop_front)
S(T('सेठ ने अपनी मूँछ पर') - .2, shop, X(SETH, 1450, 1300, 1.6, face=-.1, eyes='half', mouth='smirk', arms=('chin', 'down'), sparkle=1, talk=[sp('जादुई मटका? वो तो', 'तिजोरी में होना चाहिए')]),
  bubbles=[B('जादुई मटका? मेरा होगा!', 1300, 160, T('जादुई मटका? वो तो'), E('तिजोरी में होना चाहिए') + .6, (.2, 1))], push=(1.0, 1.06), focus=(1450, 540))
S(T('अगली सुबह सेठ एक पुराना') - .2, yard, X(KUMHAR, 500, GROUND, .9, face=.4), X(CHUTKI, 780, GROUND, .6, face=.4, arms=('hold', 'hold'), carry=hold_matka()),
  X(SETH, 1250, GROUND, .95, face=-.4, carry=hold_paper, arms=('gesture', 'down'), move=(T('अगली सुबह सेठ एक पुराना'), T('अगली सुबह सेठ एक पुराना') + 4, 2100, 1250)))
S(T('सेठ बोला, भोलू! तेरे बाप') - .2, yard, X(KUMHAR, 500, GROUND, .9, face=.4, eyes='wide', mouth='o'), X(CHUTKI, 780, GROUND, .6, face=.4, arms=('hold', 'hold'), carry=hold_matka()),
  X(SETH, 1250, GROUND, .95, face=-.4, carry=hold_paper, arms=('gesture', 'down'), mouth='smirk', talk=[sp('भोलू! तेरे बाप ने', 'अब हुए पूरे हज़ार')]),
  bubbles=[B('ब्याज लगाकर पूरे हज़ार!', 1250, 260, T('ब्याज लगाकर'), E('अब हुए पूरे हज़ार') + .6, (.1, 1))])
S(T('भोलू घबरा गया') - .2, yard, X(KUMHAR, 960, 1300, 1.6, face=.1, eyes='wide', mouth='o', brow=1, brow_tilt=1, shiver=True, talk=[sp('सेठ जी, मेरे पास', 'कहाँ हैं')]),
  bubbles=[B('इतने पैसे कहाँ हैं?', 960, 170, T('सेठ जी, मेरे पास'), E('कहाँ हैं') + .6)])
S(T('सेठ हँसा. पैसे नहीं') - .2, yard, X(SETH, 1000, 1300, 1.6, face=-.1, eyes='closed', mouth='open', arms=('hip', 'gesture'), talk=[sp('पैसे नहीं हैं, तो वो मटका', 'हिसाब बराबर')]),
  bubbles=[B('तो वो मटका दे दे!', 960, 170, T('पैसे नहीं हैं, तो वो मटका'), E('हिसाब बराबर') + .6)])
S(T('चुटकी ने मटके को कसकर') - .2, yard, X(CHUTKI, 960, 1200, 1.3, face=.1, brow=-1, arms=('hold', 'hold'), carry=hold_matka(dy=150), talk=[sp('नहीं! ये बाबा का', 'दिया हुआ है')]),
  bubbles=[B('ये बाबा का दिया है!', 960, 170, T('नहीं! ये बाबा का'), E('दिया हुआ है') + .6)])
S(T('पर सेठ ने मटका छीन') - .2, yard, X(KUMHAR, 500, GROUND, .9, face=.4, eyes='wide', mouth='o'), X(CHUTKI, 780, GROUND, .6, face=.4, eyes='wide', mouth='o', arms=('present', 'present')),
  X(SETH, 1250, GROUND, .95, face=.4, eyes='closed', mouth='open', arms=('hold', 'hold'), carry=lambda c, x, y, s, t: magic_matka(c, x, y - 140 * s, .45, t, 'plain'),
    move=(T('और हँसता हुआ चला गया'), T('और हँसता हुआ चला गया') + 3.5, 1250, 2200)))
S(T('उस रात चुटकी बहुत रोई') - .2, poor_night, X(KUMHAR, 820, GROUND, .9, face=.4, arms=('present', 'down'), eyes='half', talk=[sp('रो मत बेटी', 'कभी नहीं छोड़ता')]),
  X(CHUTKI, 1080, GROUND, .6, face=-.4, eyes='closed', mouth='flat', brow_tilt=1), push=(1.0, 1.12), focus=(950, 700))

# =================================================================== 5. the greedy blast
BLAST = T('धड़ाम')
SLAB = lambda c, t: coin_pile(c, 1500, GROUND, 1.0, mud=t > BLAST + .5)
S(CH('लालच का धमाका') + 1.4, seth_house, X(SETH, 900, GROUND, .95, face=.4, mouth='smile', arms=('hold', 'hold'), carry=lambda c, x, y, s, t: magic_matka(c, x, y - 140 * s, .45, t, 'plain'),
  move=(CH('लालच का धमाका') + 2, CH('लालच का धमाका') + 6, -200, 900)))
S(T('सेठ घर पहुँचा तो सेठानी') - .2, seth_house, X(SETH, 700, GROUND, .95, face=.4, arms=('hold', 'hold'), carry=lambda c, x, y, s, t: magic_matka(c, x, y - 140 * s, .45, t, 'plain')),
  X(SETHANI, 1250, GROUND, .9, face=-.4, arms=('hip', 'gesture'), talk=[sp('अरे, ये मिट्टी का मटका', 'क्यों ले आए')]),
  bubbles=[B('ये मिट्टी का मटका क्यों?', 1250, 300, T('अरे, ये मिट्टी का मटका'), E('क्यों ले आए') + .5)])
S(T('सेठ बोला, सेठानी, ये मिट्टी') - .2, seth_house, X(SETH, 700, GROUND, .95, face=.4, arms=('gesture', 'down'), sparkle=1, talk=[sp('सेठानी, ये मिट्टी का नहीं', 'अब देखो तमाशा')]),
  X(SETHANI, 1250, GROUND, .9, face=-.4, eyes='half'), before=matka_at(980, GROUND, .6, 'plain'),
  bubbles=[B('ये सोने का मटका है!', 700, 300, T('ये मिट्टी का नहीं'), E('अब देखो तमाशा') + .5)])
S(T('सेठ ने एक सिक्का डाला') - .2, seth_house, before=matka_at(960, GROUND, 1.2),
  after=many(lambda c, t: coin_pile(c, 1350, GROUND - 20, 1.3, n=1) if t < T('दो सिक्के निकले') else coin_pile(c, 1350, GROUND - 20, 1.3, n=2),
             flash(T('मटका चमका, और दो'), .4)), push=(1.0, 1.08), focus=(1100, 800))
S(T('सेठ नाचने लगा') - .2, seth_house, X(SETH, 900, GROUND, .95, face=.2, eyes='closed', arms=('hat', 'hat'), squash=.0, talk=[sp('दो सिक्के! अब दस', 'अब दस डालूँगा')]),
  before=matka_at(1400, GROUND, .7), bubbles=[B('अब दस डालूँगा!', 900, 260, T('दो सिक्के! अब दस'), E('अब दस डालूँगा') + .5)])
S(T('उसने दस डाले, बीस') - .2, seth_house, before=matka_at(800, GROUND, 1.0), after=appear(T('बीस निकले') - .1, lambda c, t: coin_pile(c, 1250, GROUND, 1.2, n=13)), push=(1.0, 1.08))
S(T('अब सेठ से रुका नहीं') - .2, seth_house, X(SETH, 700, GROUND, .95, face=.4, eyes='wide', mouth='smile', arms=('hold', 'hold'), carry=lambda c, x, y, s, t: treasure_box(c, x, y - 170 * s, .75 * s),
  move=(T('वो अपनी पूरी पेटी'), T('वो अपनी पूरी पेटी') + 3, -200, 700)), before=matka_at(1300, GROUND, .8))
S(T('सेठानी बोली, अजी सुनते') - .2, seth_house, X(SETHANI, 960, 1300, 1.6, face=.1, brow_tilt=1, arms=('gesture', 'down'), talk=[sp('अजी सुनते हो', 'लालच ठीक नहीं')]),
  bubbles=[B('इतना लालच ठीक नहीं!', 960, 170, T('अजी सुनते हो'), E('लालच ठीक नहीं') + .6)])
S(T('पर सेठ ने एक न सुनी') - .2, seth_house, X(SETH, 640, GROUND, .95, face=.4, eyes='wide', arms=('hold', 'hold'), carry=lambda c, x, y, s, t: treasure_box(c, x, y - 170 * s, .75 * s),
  talk=[sp('दुगना कर सौ गुना कर', 'सारा सोना मेरा', 2)]), before=matka_at(1250),
  bubbles=[B('सौ गुना कर! सारा सोना मेरा!', 960, 160, T('दुगना कर सौ गुना कर', 2), E('सारा सोना मेरा', 2) + .5, (-.3, 1))])
S(T('इस बार मटका सुनहरा नहीं') - .2, seth_house, before=lambda c, t: magic_matka(c, 960, 1000, 1.6, t, 'gold' if t < T('लाल हो गया') else 'red'), push=(1.0, 1.12), focus=(960, 750))
S(T('वो काँपने लगा, गड़ गड़') - .2, seth_house, X(SETH, 640, GROUND, .95, face=.4, eyes='wide', mouth='o', brow=1, mud=lambda t: 1.0 if t > BLAST + .3 else 0),
  X(SETHANI, 1650, GROUND, .9, face=-.4, eyes='wide', mouth='o'), before=lambda c, t: magic_matka(c, 1150, GROUND, .9, t, 'red', 1.0 if t < BLAST else 0),
  after=many(lambda c, t: mud_blast(c, 1150, 820, t, BLAST), flash(BLAST, .6)))
S(T('मटके में से निकली ढेर') - .2, seth_house, X(SETH, 760, GROUND, .95, face=.3, eyes='wide', mouth='o', mud=1, shiver=True), X(SETHANI, 1650, GROUND, .9, face=-.4, eyes='wide', mouth='o'),
  before=matka_at(1200, GROUND, .8, 'plain'), after=lambda c, t: mud_blast(c, 1200, 830, t, T('छपाक') - .2), push=(1.0, 1.05))
S(T('सेठ ऊपर से नीचे तक') - .2, seth_house, X(SETH, 960, 1300, 1.6, face=.1, eyes='wide', mouth='flat', brow=1, mud=.6), push=(1.0, 1.1), focus=(960, 450))
S(T('और उसके सारे सोने के') - .2, seth_house, after=lambda c, t: coin_pile(c, 960, 960, 2.0, mud=t > T('मिट्टी के छोटे छोटे')), push=(1.0, 1.1), focus=(960, 850))
S(T('सेठानी अपनी हँसी नहीं') - .2, seth_house, X(SETH, 700, GROUND, .95, face=.4, eyes='half', mouth='flat', mud=1),
  X(SETHANI, 1250, GROUND, .9, face=-.4, eyes='closed', mouth='open', arms=('hip', 'hip'), talk=[sp('सेठानी अपनी हँसी नहीं', 'रोक पाई')]))
S(T('और तभी, वो मटका अपने') - .2, village_lane, after=lambda c, t: rolling_matka(c, t, T('लुढ़कता हुआ आँगन'), T('भोलू के घर की तरफ़') + 1.0))

# =================================================================== 6. the lesson
S(CH('सेठ का सबक़') + 1.4, yard, X(KUMHAR, 480, GROUND, .9, face=.4, eyes='wide'), X(CHUTKI, 760, GROUND, .6, face=.4, arms=('hold', 'hold'), carry=hold_matka()),
  X(SETH, 1250, GROUND, .95, face=-.4, eyes='half', mouth='flat', brow_tilt=1, mud=.7, move=(CH('सेठ का सबक़') + 2, CH('सेठ का सबक़') + 6, 2100, 1250)))
S(T('सेठ ने हाथ जोड़कर') - .2, yard, X(KUMHAR, 480, GROUND, .9, face=.4), X(CHUTKI, 760, GROUND, .6, face=.4, arms=('hold', 'hold'), carry=hold_matka()),
  X(SETH, 1250, GROUND, .95, face=-.4, eyes='half', arms=('hold', 'hold'), brow_tilt=1, mud=.7, talk=[sp('भोलू, चुटकी, मुझे माफ़', 'काग़ज़ झूठा था')]),
  bubbles=[B('मुझे माफ़ कर दो.', 1250, 260, T('मुझे माफ़ कर दो'), E('काग़ज़ झूठा था') + .5)])
S(T('उसने वो काग़ज़ फाड़') - .2, yard, X(SETH, 760, 1300, 1.6, face=.2, eyes='half', mouth='flat', arms=('hold', 'hold'), mud=.4),
  after=lambda c, t: [rect(c, 1250 + k * 90 + 40 * math.sin(t + k) * K(t, T('उसने वो काग़ज़ फाड़'), 2), 640 + 160 * K(t, T('उसने वो काग़ज़ फाड़'), 2) * (k % 2 + 1),
                            1300 + k * 90 + 40 * math.sin(t + k) * K(t, T('उसने वो काग़ज़ फाड़'), 2), 700 + 160 * K(t, T('उसने वो काग़ज़ फाड़'), 2) * (k % 2 + 1), '#F4ECD2', 3) for k in range(3)])
S(T('सेठ बोला, लालच में') - .2, yard, X(SETH, 960, 1300, 1.6, face=.1, eyes='closed', mouth='flat', brow_tilt=1, mud=.45, talk=[sp('लालच में मैंने', 'मिट्टी हो गया')]), push=(1.0, 1.05))
S(T('चुटकी ने थोड़ा सोचा') - .2, yard, X(CHUTKI, 700, GROUND, .6, face=.4, arms=('present', 'down'), talk=[sp('मटके जी', 'सोना लौटा दो')], eyes='half', mouth='smile'),
  X(SETH, 1450, GROUND, .95, face=-.4, eyes='half', mud=.7), before=many(matka_at(1000, GROUND, .7), lambda c, t: coin_pile(c, 1180, GROUND, .8, mud=True)),
  bubbles=[B('सेठ जी का सोना लौटा दो.', 960, 300, T('मटके जी'), E('सोना लौटा दो') + .6)])
S(T('मटका सुनहरा चमका, और') - .2, yard, X(CHUTKI, 700, GROUND, .6, face=.4, mouth='smile', arms=('hat', 'down')), X(SETH, 1450, GROUND, .95, face=-.4, eyes='wide', mouth='o', mud=.7),
  before=many(matka_at(1000, GROUND, .7), lambda c, t: coin_pile(c, 1180, GROUND, .8, mud=t < T('मटका सुनहरा चमका, और') + 1)), after=flash(T('मटका सुनहरा चमका, और') + .9, .5))
S(T('चुटकी बोली, सेठ जी, बस') - .2, yard, X(CHUTKI, 960, 1200, 1.3, face=.2, arms=('gesture', 'down'), talk=[sp('सेठ जी, बस एक वादा', 'मुफ़्त पानी मिलेगा')]),
  bubbles=[B('हर प्यासे को मुफ़्त पानी!', 960, 170, T('हर प्यासे को'), E('मुफ़्त पानी मिलेगा') + .6)])
S(T('सेठ ने वादा किया') - .2, yard, X(SETH, 960, 1300, 1.6, face=-.1, eyes='closed', mouth='smile', arms=('hold', 'hold'), mud=.2), push=(1.0, 1.05))
S(T('अब बाज़ार में सेठ की') - .2, bazaar, X(SETH, 640, GROUND, .9, face=.4, mouth='smile', arms=('present', 'down'), carry=hold_bowl),
  X(BOY, 1000, GROUND, .55, face=-.3, mouth='smile'), X(OLD_MAN, 1700, GROUND, .85, face=-.4, mouth='smile'), before=lambda c, t: pyaau(c, 1300, GROUND, .9, t))
S(T('भोलू के मटके अब ख़ूब') - .2, bazaar, X(KUMHAR, 520, GROUND, .9, face=.4, mouth='open', eyes='closed', arms=('present', 'down')), X(CHUTKI, 800, GROUND, .6, face=.4, arms=('hat', 'down')),
  X(WOMAN, 1500, GROUND, .85, face=-.4, carry=hold_pot, arms=('hold', 'hold')), X(FARMER, 1750, GROUND, .85, face=-.4, carry=hold_pot, arms=('hold', 'hold')),
  before=lambda c, t: pots_row(c, 980, GROUND, 4, .9))
S(T('और दूर पेड़ के नीचे') - .2, tree_set, X(BABA, 330, 1000, .7, face=.3, mouth='smile', eyes='closed'),
  after=lambda c, t: c.drawCircle(330, 700, 220, fp('#FFF2A8', 50 + 20 * math.sin(t * 3), blur=50)), push=(1.0, 1.2), focus=(330, 700))

# =================================================================== 7. the lessons
S(CH('कहानी की सीख') + 1.4, village, X(CHUTKI, 760, GROUND, .6, face=.3, arms=('hold', 'hold'), carry=hold_matka()), X(KUMHAR, 1150, GROUND, .9, face=-.3, mouth='smile'))
S(T('पहली सीख') - .2, seth_house, X(SETH, 960, 1300, 1.6, face=.1, eyes='wide', mouth='o', mud=.55), after=lambda c, t: coin_pile(c, 1550, 1060, 1.3, mud=True))
S(T('दूसरी सीख') - .2, village, X(CHUTKI, 760, GROUND, .6, face=.4, arms=('present', 'down'), carry=hold_roti), X(OLD_MAN, 1150, GROUND, .85, face=-.4, mouth='smile'),
  X(BOY, 1450, GROUND, .55, face=-.4, mouth='smile'))
S(T('और तीसरी सीख, जो अपनी') - .2, bazaar, X(SETH, 640, GROUND, .9, face=.4, mouth='smile', arms=('present', 'down')), before=lambda c, t: pyaau(c, 1300, GROUND, .9, t))
S(T('ये एक नई कहानी है') - .2, village, X(KUMHAR, 500, GROUND, .9, face=.3, mouth='smile'), X(CHUTKI, 800, GROUND, .6, face=.3, arms=('hold', 'hold'), carry=hold_matka()),
  X(SETH, 1200, GROUND, .9, face=-.3, mouth='smile'), X(BABA, 1550, GROUND, .85, face=-.3, mouth='smile'))
S(T('अब तुम बताओ') - .2, village, X(CHUTKI, 960, 1200, 1.3, face=.1, arms=('hold', 'hold'), carry=hold_matka(dy=150), talk=[sp('अब तुम बताओ', 'क्या डालोगे')]), push=(1.0, 1.05))
S(T('कमेंट में ज़रूर') - .2, village, X(KUMHAR, 600, GROUND, .9, face=.3, arms=('down', 'gesture')), X(CHUTKI, 1150, GROUND, .6, face=-.3, arms=('hat', 'down'), talk=[sp('कमेंट में ज़रूर बताना')]),
  before=matka_at(880, GROUND, .6))
S(T('ऐसी ही और कहानियों') - .2, village, X(CHUTKI, 520, 1150, 1.0, face=.4, mouth='smile', arms=('hold', 'hold'), carry=hold_matka()),
  X(SETH, 1450, 1250, 1.4, face=-.45, mouth='smile', arms=('present', 'down')), push=(1.0, 1.05))


@doc.screen
def words(c, t):
    note(c, t, .5, T('उसके सामने एक छोटा सा मिट्टी') - .3, 'एक नई कहानी')
    title_card(c, t, T('आज की कहानी है') + .6, CH('ग़रीब कुम्हार') - .2, 'आज की कहानी', 'जादुई मटका')
    statement(c, t, T('उस गाँव में भोलू नाम') + .3, T('भोलू सुबह से शाम तक') - .3, 'भोलू कुम्हार', y=260)
    statement(c, t, T('उसकी एक छोटी सी बेटी') + 1.5, T('मटके बहुत सुंदर बनते') - .3, 'चुटकी', y=200, size=90)
    statement(c, t, T('सेठ धनीराम के पास बहुत') + .2, T('तभी एक बूढ़े बाबा') - .3, 'पैसा बहुत, दिल छोटा', y=H - 160, size=84)
    statement(c, t, T('मटका चमका, और उसमें से निकलीं') + 1.2, T('भोलू की आँखें फटी') - .3, '1 रोटी = 2 रोटियाँ!', y=200, size=90)
    statement(c, t, T('ये बात उड़ते उड़ते') + 2, T('सेठ ने अपनी मूँछ पर') - .3, 'सेठ के कान खड़े!', y=200, size=84)
    statement(c, t, T('और उसके सारे सोने के') + 1, T('सेठानी अपनी हँसी नहीं') - .3, 'सोना बना मिट्टी!', y=200, size=96)
    statement(c, t, T('पहली सीख') + .2, T('दूसरी सीख') - .3, 'लालच बुरी बला है', y=200)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख, जो अपनी') - .3, 'बाँटने से बढ़ता है', y=200)
    statement(c, t, T('और तीसरी सीख, जो अपनी') + .2, T('ये एक नई कहानी है') - .3, 'ग़लती मानो', sub='दूसरा मौक़ा मिलेगा', y=200)
    statement(c, t, T('अब तुम बताओ') + .3, T('कमेंट में ज़रूर') + 1.5, 'आप क्या डालोगे?', sub='कमेंट में बताइए', y=200)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('अब सेठ से रुका नहीं'), T('धड़ाम')), (T('और तभी, वो मटका अपने'), CH('सेठ का सबक़'))],
                  hits=[T('धमाका होता है') + .1, BLAST + .05, T('मटका चमका, और उसमें से निकलीं') + .1],
                  drops=[(T('पर बाबा वहाँ') - .2, T('पर बाबा वहाँ') + 2.0)])
doc.render(6)
film.main()
