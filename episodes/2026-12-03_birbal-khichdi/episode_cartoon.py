"""बीरबल की खिचड़ी — CARTOON version (same voice), KAHANI look from tools/cartoon.py."""
import sys, os, math
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _grad

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
D = os.path.dirname(os.path.abspath(__file__))
CH = film.chapter_at
IND = ParchmentMap(40, 4, 96, 44)
doc = Doc(film, chapter_map=(IND, 78, 26, .3), chapter_subs={
    'बादशाह और बीरबल': 'अकबर 1556 – 1605', 'फ़तेहपुर सीकरी का दरबार': 'सोलहवीं सदी', 'सर्दी की एक शर्त': 'एक लोककथा',
    'तालाब में एक रात': 'आधी रात', 'दीये का इल्ज़ाम': 'अगली सुबह', 'बीरबल की खिचड़ी': 'एक हांडी, एक सबक़',
    'इंसाफ़': 'बादशाह की भूल', 'कहानी की सीख': 'तीन सीख'})

def ART(t, n, frm=(.5, .5, 1.0), to=(.5, .5, 1.12), portrait=None): doc.art(t, f'm2/{n}.jpg', frm=frm, to=to, portrait=portrait)
def sp(a, b=None): return (T(a), E(b or a))

DADI = dict(QUEEN, hat_col='#F2EEE6', jama='#E8E0CE', suit='#D8CCB4', suit_d='#B8AC94', shirt='#D8CCB4', tie='#D8CCB4',
            hair_col='#C8C4BC', glasses=True, pearls=False)

# ---------------------------------------------------------------- scene builder
class X:
    """one actor in a scene"""
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, seat=False, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.shiver, self.seat, self.kw = spec, x, y, s, talk, move, shiver, seat, kw
    def draw(self, c, t):
        x = self.x; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.shiver: x += 3.5 * math.sin(t * 47)
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, self.y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **self.kw)
        if self.seat:   # a low wooden chowki in front of the legs, so he looks seated
            rect(c, x - 150 * self.s, self.y - 150 * self.s, x + 150 * self.s, self.y - 60 * self.s, '#8A5A30', 4, r=8)
            for sx in (-1, 1): rect(c, x + sx * 130 * self.s - 12, self.y - 62 * self.s, x + sx * 130 * self.s + 12, self.y + 10, '#6A4220', 3)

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

def water(y0=900):
    def f(c, t):
        c.drawRect(skia.Rect(0, y0, 1920, 1080), fp('#1A2A48', 235))
        for k in range(10):
            xx = (k * 210 + 30 * math.sin(t + k)) % 1920; c.drawLine(xx, y0 + 20 + k * 14, xx + 120, y0 + 20 + k * 14, ink(3, '#5A7AA8', 150))
    return f

def bank_right(c, t):
    poly(c, [(1380, 1080), (1420, 905), (1920, 890), (1920, 1080)], '#2A3A2A', 4)
    for k in range(8): c.drawLine(1450 + k * 60, 905, 1440 + k * 60 + 8 * math.sin(t + k), 860, ink(3, '#4A6A3A'))

def bank_full(c, t):
    poly(c, [(0, 1080), (0, 860), (1920, 850), (1920, 1080)], '#2A3A2A', 4)
    for k in range(20): c.drawLine(40 + k * 95, 860, 30 + k * 95 + 8 * math.sin(t + k), 815, ink(3, '#4A6A3A'))

def dawn(c, t):
    night_pond_set(c, t)
    p = skia.Paint(Shader=linear(0, 0, 0, 700, [hx('#F6B26B', 200), hx('#F9DFA8', 120)])); c.drawRect(skia.Rect(0, 0, 1920, 700), p)
    circ(c, 300, 600, 90, '#FFD27A', 3)

def terrace_pool(c, t):
    palace_terrace(c, t)
    rect(c, 1150, 820, 1800, 1000, '#9CC9DE', 5, r=20)
    for k in range(4): c.drawLine(1200 + k * 140, 880 + 20 * (k % 2), 1300 + k * 140, 880 + 20 * (k % 2), ink(3, '#E8F4FA', 200))

def rig(x=1150): return lambda c, t: khichdi_rig(c, t, x)

def low_pot(c, t):
    for k in range(5):
        ph = t * 6 + k; poly(c, [(890 + k * 28, 980), (900 + k * 28, 920 + 10 * math.sin(ph)), (910 + k * 28, 980)], '#F2A33A', 2)
    poly(c, [(880, 880), (1040, 880), (1070, 930), (1040, 975), (880, 975), (850, 930)], '#9A5A36', 5)
    for k in range(3):
        v = (t * .4 + k / 3) % 1; c.drawCircle(960 + 20 * math.sin(t + k), 860 - 160 * v, 16 + 30 * v, fp('#FFFFFF', 120 * (1 - v), blur=8))

def coins(c, t):
    poly(c, [(1060, 1000), (1040, 900), (1080, 860), (1140, 860), (1180, 900), (1160, 1000)], '#C8A86A', 5)
    for k in range(6): circ(c, 1050 + k * 22, 1000 - (k % 2) * 10, 16, '#F2C84A', 3)

def court_bg(c, t): darbar(c, t)
GROUND = 1010

# =================================================================== cold open (cartoon)
S(0, night_pond_set, push=(1.0, 1.1), focus=(1270, 500))
S(T('उस पानी में, गले तक') - .2, night_pond_set, X(POOR_MAN, 620, 1150, 1.0, shiver=True, eyes='half', mouth='flat', face=.5), after=water(), push=(1.05, 1.12), focus=(620, 760))
S(T('किनारे पर बादशाह के दो') - .2, night_pond_set, X(POOR_MAN, 420, 1080, .55, shiver=True, eyes='half', mouth='flat', face=.6),
  X(SOLDIER, 1560, 900, .5, face=-.5), X(SOLDIER, 1740, 900, .5, face=-.5, eyes='half'), before=bank_right, after=water(980), push=(1.0, 1.05))
S(T('पर वो आदमी बाहर नहीं') - .2, night_pond_set, X(POOR_MAN, 620, 1150, 1.0, shiver=True, face=.7, eyes='dot', mouth='flat', brow=.3), after=water(), push=(1.0, 1.15), focus=(1000, 600))
S(T('उसे लगता है, बस सुबह') - .2, night_pond_set, X(POOR_MAN, 700, 1260, 1.35, shiver=True, face=.4, eyes='closed', mouth='smile'), after=water(950), push=(1.0, 1.06), focus=(700, 600))
S(T('पर उसे नहीं पता') - .2, night_pond_set, push=(1.3, 1.6), focus=(1270, 500))
S(T('और फिर, इस ग़रीब का') - .2, courtyard, before=rig(), push=(1.0, 1.08), focus=(1150, 500))
S(T('आज की कहानी है') - .2, courtyard, X(AKBAR, 420, 1250, 1.4, face=.45, eyes='wide', mouth='o', arms=('hip', 'gesture'), brow=1),
  X(BIRBAL, 1520, 1250, 1.4, face=-.45, eyes='half', mouth='smirk', arms=('chin', 'down')), before=rig(960), push=(1.0, 1.04))

# =================================================================== 1. the emperor and Birbal (real facts: paintings)
S(CH('बादशाह और बीरबल') + 1.4, village, X(DADI, 960, GROUND, 1.0, talk=[sp('तो आओ, आज की सर्द', 'और कहानी सुनो')], face=0), push=(1.0, 1.08))
ART(T('पर कहानी से पहले') - .2, 'akbar_court', frm=(.5, .5, 1.0), to=(.5, .45, 1.1), portrait=.5)
ART(T('अकबर और बीरबल, दोनों') - .2, 'akbar_lion', frm=(.5, .4, 1.0), to=(.5, .35, 1.08), portrait=.3)
ART(T('जलालुद्दीन मुहम्मद अकबर') - .2, 'akbar_goshawk', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.3)
ART(T('और बीरबल का असली नाम') - .2, 'birbal', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.32)
doc.map(T('उनका जन्म पंद्रह सौ') - .3, IND, [(T('उनका जन्म पंद्रह सौ') - .3, 79, 25.5, .7), (T('कालपी के पास'), 79, 26.5, 1.3)],
        layers=[IND.place('दिल्ली', 77.21, 28.61, T('उनका जन्म पंद्रह सौ'), None), IND.place('आगरा', 78.01, 27.18, T('उनका जन्म पंद्रह सौ') + .4, None),
                IND.place('कालपी', 79.75, 26.12, T('कालपी के पास') - .3, None, size=44)])
S(T('वो एक ब्राह्मण कवि थे') - .2, court_bg, X(AKBAR, 1510, 760, .62, face=-.4), X(BIRBAL, 800, GROUND, .9, face=.4, talk=[sp('वो एक ब्राह्मण कवि थे', 'दरबार तक पहुँचे')], arms=('gesture', 'down')), push=(1.0, 1.05))
S(T('अकबर ने उन्हें बीरबल नाम') - .2, court_bg, X(AKBAR, 1510, 760, .62, face=-.4, arms=('down', 'gesture'), talk=[sp('अकबर ने उन्हें बीरबल नाम', 'राजा का ख़िताब भी')]),
  X(BIRBAL, 800, GROUND, .9, face=.4, eyes='closed', mouth='smile', arms=('present', 'present')), push=(1.0, 1.08), focus=(1100, 600))
S(T('वो बादशाह के सबसे क़रीबी') - .2, palace_terrace, X(AKBAR, 760, GROUND + 60, 1.1, face=.3, talk=[sp('वो बादशाह के सबसे क़रीबी', 'से एक बन गए')]), X(BIRBAL, 1180, GROUND + 60, 1.1, face=-.3, arms=('chin', 'down')))
S(T('पर जो किस्से आज हम') - .2, village, X(DADI, 760, GROUND, 1.0, face=.3, talk=[sp('पर जो किस्से आज हम', 'ज़ुबान से आए हैं')], arms=('gesture', 'down')), push=(1.0, 1.06))
ART(T('इतिहासकार इन्हें लोककथाएँ') - .2, 'cooks', frm=(.5, .35, 1.1), to=(.5, .3, 1.35))
S(T('सदियों तक दादी नानी') - .2, village, X(DADI, 960, 1300, 1.6, face=.1, talk=[sp('सदियों तक दादी नानी', 'नया मसाला जुड़ता गया')]), push=(1.0, 1.05))
S(T('तो आज की कहानी भी') - .2, court_bg, X(BIRBAL, 960, 1300, 1.6, face=.2, eyes='half', mouth='smirk', arms=('chin', 'down')), push=(1.0, 1.05))

# =================================================================== 2. Fatehpur Sikri (real places: photos + map), then the court in cartoon
ART(CH('फ़तेहपुर सीकरी का दरबार') + 1.4, 'fs_panch', frm=(.5, .5, 1.0), to=(.5, .45, 1.15))
doc.map(T('आगरा से कुछ कोस') - .3, IND, [(T('आगरा से कुछ कोस') - .3, 78.5, 26.8, 1.3), (T('फ़तेहपुर सीकरी.'), 77.9, 27.1, 3.0)],
        layers=[IND.place('आगरा', 78.01, 27.18, T('आगरा से कुछ कोस'), None, size=44), IND.place('फ़तेहपुर सीकरी', 77.66, 27.09, T('फ़तेहपुर सीकरी.') - .3, None, size=44),
                IND.route([(78.01, 27.18), (77.66, 27.09)], T('फ़तेहपुर सीकरी.') - .2, 1.4, OXBLOOD)])
ART(T('ऊँचे दरवाज़े') - .2, 'diwan_khas', frm=(.5, .5, 1.0), to=(.55, .45, 1.18))
ART(T('कहते हैं कि इसी महल') - .2, 'beerbul_bourne', frm=(.5, .5, 1.0), to=(.5, .45, 1.15))
ART(T('आज भी उस इमारत') - .2, 'beerbul_dpla', frm=(.5, .45, 1.15), to=(.5, .45, 1.0))
CAST_COURT = lambda **k: [X(AKBAR, 1510, 760, .62, face=-.4, **k.get('ak', {})), X(COURTIER, 260, GROUND, .8, face=.3, **k.get('c1', {})),
                          X(COURTIER2, 560, GROUND, .8, face=.3, **k.get('c2', {})), X(BIRBAL, 880, GROUND, .85, face=.4, **k.get('b', {}))]
S(T('दरबार में बड़े बड़े विद्वान') - .2, court_bg, *CAST_COURT(), push=(1.0, 1.05))
S(T('और इन सबके बीच, बीरबल') - .2, court_bg, *CAST_COURT(), push=(1.0, 1.6), focus=(880, 640))
S(T('बीरबल के पास न तलवार') - .2, court_bg, X(SOLDIER, 600, GROUND, .9, face=.4), X(BIRBAL, 1200, GROUND, .9, face=-.3, arms=('down', 'down'), eyes='half'), push=(1.0, 1.05))
S(T('उनके पास था बस एक') - .2, court_bg, X(BIRBAL, 960, 1300, 1.6, face=.1, arms=('chin', 'down'), eyes='half', mouth='smirk'), push=(1.0, 1.08))
S(T('जब भी दरबार में कोई') - .2, court_bg, *CAST_COURT(ak=dict(arms=('down', 'gesture'), talk=[sp('बीरबल, तुम क्या कहते', 'तुम क्या कहते हो')])),
  bubbles=[('बीरबल, तुम क्या कहते हो?', 1300, 300, (.2, 1), T('बीरबल, तुम क्या कहते'), E('तुम क्या कहते हो') + .6)])
S(T('और बीरबल हर बार') - .2, court_bg, *CAST_COURT(ak=dict(mouth='open', eyes='closed'), c1=dict(mouth='open', eyes='closed'), c2=dict(mouth='open'),
  b=dict(talk=[sp('और बीरबल हर बार', 'ऐसा जवाब देते')], arms=('gesture', 'down'))), push=(1.0, 1.06))

# =================================================================== 3. a winter wager
S(CH('सर्दी की एक शर्त') + 1.4, terrace_pool, push=(1.0, 1.06))
S(T('एक सुबह बादशाह अकबर') - .2, terrace_pool, X(AKBAR, 700, GROUND, .9, face=.4, move=(T('एक सुबह बादशाह अकबर'), T('एक सुबह बादशाह अकबर') + 4, 300, 1000)))
S(T('उन्होंने तालाब के ठंडे') - .2, terrace_pool, X(AKBAR, 1050, 1250, 1.4, face=.5, eyes='wide', mouth='o', brow=1, arms=('down', 'push'), shiver=True), push=(1.0, 1.06), focus=(1200, 700))
S(T('उन्होंने दरबारियों से पूछा') - .2, court_bg, *CAST_COURT(ak=dict(arms=('down', 'gesture'), talk=[sp('क्या कोई आदमी इतने', 'खड़ा रह सकता है')])),
  bubbles=[('पूरी रात, ठंडे पानी में?', 1300, 300, (.2, 1), T('क्या कोई आदमी इतने'), E('खड़ा रह सकता है') + .6)])
S(T('एक दरबारी बोला') - .2, court_bg, *CAST_COURT(c2=dict(talk=[sp('नहीं जहाँपनाह', 'नहीं टिक सकता')], eyes='wide', arms=('gesture', 'down'))),
  bubbles=[('नहीं जहाँपनाह!', 560, 420, (0, 1), T('नहीं जहाँपनाह'), E('नहीं टिक सकता') + .4)])
S(T('बीरबल ने कहा') - .2, court_bg, *CAST_COURT(b=dict(talk=[sp('जहाँपनाह, अगर ज़रूरत', 'बहुत कुछ कर जाता है')], arms=('gesture', 'down'))),
  bubbles=[('ज़रूरत बड़ी हो, तो इंसान सब कर जाता है.', 960, 380, (-.3, 1), T('जहाँपनाह, अगर ज़रूरत'), E('बहुत कुछ कर जाता है') + .5)])
S(T('बादशाह को ये बात जँच') - .2, court_bg, *CAST_COURT(ak=dict(mouth='smile', arms=('down', 'gesture'), talk=[sp('उन्होंने ऐलान करवा दिया', 'से इनाम मिलेगा')])), push=(1.0, 1.4), focus=(1500, 520))
S(T('कई दिन तक कोई नहीं') - .2, court_bg, *CAST_COURT(ak=dict(arms=('chin', 'down'), eyes='half'), c1=dict(eyes='half'), c2=dict(eyes='half'), b=dict(eyes='half')))
S(T('फिर एक दिन, एक दुबला') - .2, court_bg, X(AKBAR, 1510, 760, .62, face=-.4, eyes='wide'), X(COURTIER, 260, GROUND, .8, face=.3),
  X(POOR_MAN, 900, GROUND, .85, face=.4, move=(T('फिर एक दिन, एक दुबला'), T('फिर एक दिन, एक दुबला') + 3.5, -150, 900), eyes='half', mouth='flat'))
S(T('उसने हाथ जोड़कर कहा') - .2, court_bg, X(AKBAR, 1510, 760, .62, face=-.4), X(POOR_MAN, 900, GROUND, .85, face=.4, arms=('present', 'present'),
  talk=[sp('हुज़ूर, मेरे घर में', 'शर्त पूरी करूँगा')]), bubbles=[('मैं ये शर्त पूरी करूँगा.', 900, 380, (0, 1), T('मैं ये शर्त'), E('शर्त पूरी करूँगा') + .6)])

# =================================================================== 4. a night in the pond
S(CH('तालाब में एक रात') + 1.4, dawn, X(POOR_MAN, 700, GROUND - 60, .7, face=.5, move=(CH('तालाब में एक रात') + 3, CH('तालाब में एक रात') + 8, 300, 700), eyes='half', mouth='flat'), after=water(960))
S(T('पानी इतना ठंडा था') - .2, night_pond_set, X(POOR_MAN, 620, 1150, 1.0, shiver=True, eyes='wide', mouth='o', brow=1, face=.4), after=water(), push=(1.05, 1.15), focus=(620, 760))
S(T('किनारे पर दो सिपाही बैठे') - .2, night_pond_set, X(SOLDIER, 760, GROUND, .95, face=-.3, eyes='half'), X(SOLDIER, 1200, GROUND, .95, face=-.4), before=bank_full, push=(1.0, 1.05))
S(T('घंटे बीतने लगे') - .2, night_pond_set, X(POOR_MAN, 700, 1260, 1.35, shiver=True, face=.3, eyes='closed', mouth='flat', brow_tilt=.8), after=water(950), push=(1.0, 1.06), focus=(700, 600))
S(T('तब उसने दूर, महल की') - .2, night_pond_set, push=(1.0, 1.5), focus=(1270, 500))
S(T('उसने अपनी नज़र उसी') - .2, night_pond_set, X(POOR_MAN, 620, 1150, 1.0, shiver=True, face=.7, eyes='dot', mouth='smile'), after=water(), push=(1.0, 1.08), focus=(900, 600))
S(T('रात कटती गई') - .2, night_pond_set, X(POOR_MAN, 420, 1080, .55, shiver=True, eyes='closed', mouth='flat', face=.6), X(SOLDIER, 1600, 900, .5, face=-.5, eyes='closed'), before=bank_right, after=water(980), push=(1.0, 1.06))
S(T('और आख़िर में, पूरब में') - .2, dawn, X(POOR_MAN, 620, 1150, 1.0, eyes='half', mouth='smile', face=.3), after=water(), push=(1.0, 1.06))
S(T('वो आदमी काँपता हुआ') - .2, dawn, X(POOR_MAN, 900, GROUND - 40, .85, shiver=True, move=(T('वो आदमी काँपता हुआ'), T('वो आदमी काँपता हुआ') + 3, 600, 1000), mouth='smile', arms=('hip', 'hip')),
  X(SOLDIER, 1600, GROUND - 40, .8, face=-.4, eyes='wide', mouth='o'), after=water(1020))

# =================================================================== 5. the lamp is blamed
CAST5 = lambda **k: [X(AKBAR, 1510, 760, .62, face=-.4, **k.get('ak', {})), X(COURTIER, 260, GROUND, .8, face=.3, **k.get('c1', {})),
                     X(COURTIER2, 520, GROUND, .8, face=.3, **k.get('c2', {})), X(POOR_MAN, 930, GROUND, .85, face=.4, **k.get('p', {})),
                     X(BIRBAL, 1180, GROUND, .8, face=-.3, **k.get('b', {}))]
S(CH('दीये का इल्ज़ाम') + 1.4, court_bg, *CAST5(p=dict(mouth='smile')))
S(T('बादशाह हैरान थे') - .2, court_bg, *CAST5(ak=dict(eyes='wide', talk=[sp('इतनी ठंड में तुमने', 'रात कैसे काटी')])), push=(1.0, 1.45), focus=(1500, 520),
  bubbles=[('पूरी रात कैसे काटी?', 1250, 220, (.3, 1), T('इतनी ठंड में तुमने'), E('रात कैसे काटी') + .6)])
S(T('आदमी ने भोलेपन से') - .2, court_bg, X(POOR_MAN, 960, 1300, 1.6, face=.2, talk=[sp('हुज़ूर, मैं दूर महल', 'रात कट गई')], arms=('present', 'present')),
  bubbles=[('एक दीये के सहारे, हुज़ूर.', 960, 180, (0, 1), T('हुज़ूर, मैं दूर महल'), E('रात कट गई') + .6)])
S(T('इतना सुनना था') - .2, court_bg, X(COURTIER2, 960, 1300, 1.6, face=.2, eyes='wide', brow=-1, brow_tilt=1, arms=('gesture', 'hip'),
  talk=[sp('जहाँपनाह, ये तो धोखा', 'पूरी नहीं की')]), bubbles=[('ये तो धोखा है!', 960, 170, (0, 1), T('जहाँपनाह, ये तो धोखा'), E('पूरी नहीं की') + .5)])
S(T('कुछ और दरबारियों ने भी') - .2, court_bg, *CAST5(c1=dict(talk=[sp('कुछ और दरबारियों ने भी', 'हाँ मिला दी')], brow=-1), c2=dict(talk=[sp('कुछ और दरबारियों ने भी', 'हाँ मिला दी')], brow=-1),
  p=dict(eyes='wide', mouth='o')))
S(T('बादशाह ने एक पल सोचा') - .2, court_bg, *CAST5(ak=dict(arms=('chin', 'down'), eyes='half', talk=[sp('ठीक है', 'इनाम नहीं मिलेगा')])), push=(1.0, 1.45), focus=(1500, 520),
  bubbles=[('इसे इनाम नहीं मिलेगा.', 1250, 220, (.3, 1), T('इसे इनाम नहीं'), E('इनाम नहीं मिलेगा') + .8)])
S(T('उस ग़रीब का चेहरा') - .2, court_bg, X(POOR_MAN, 900, GROUND, .85, face=-.5, eyes='half', mouth='flat', brow_tilt=1,
  move=(T('वो चुपचाप सिर'), T('वो चुपचाप सिर') + 4.5, 900, -200)), push=(1.0, 1.04))
S(T('दरबार में बीरबल भी') - .2, court_bg, X(BIRBAL, 960, 1300, 1.6, face=-.1, eyes='half', mouth='flat'), push=(1.0, 1.05))
S(T('पर उनकी आँखों में') - .2, court_bg, X(BIRBAL, 960, 1400, 2.0, face=.2, eyes='half', mouth='smirk', arms=('chin', 'down'), sparkle=1), push=(1.0, 1.1), focus=(960, 500))

# =================================================================== 6. Birbal's khichdi
S(CH('बीरबल की खिचड़ी') + 1.4, court_bg, X(AKBAR, 1510, 760, .62, face=-.4), X(COURTIER, 300, GROUND, .8, face=.3), X(COURTIER2, 620, GROUND, .8, face=.3))
S(T('बादशाह ने पूछा, बीरबल') - .2, court_bg, X(AKBAR, 1510, 760, .62, face=-.4, arms=('hip', 'gesture'), talk=[sp('बीरबल कहाँ हैं')]), X(COURTIER, 300, GROUND, .8, face=.3),
  X(COURTIER2, 620, GROUND, .8, face=.3), push=(1.0, 1.4), focus=(1500, 520), bubbles=[('बीरबल कहाँ हैं?', 1250, 220, (.3, 1), T('बीरबल कहाँ हैं'), E('बीरबल कहाँ हैं') + 1.0)])
S(T('एक सेवक भेजा गया') - .2, courtyard, X(SERVANT, 900, GROUND, .85, face=.4, move=(T('एक सेवक भेजा गया'), T('एक सेवक भेजा गया') + 2.5, -150, 700)))
S(T('वो लौटकर बोला') - .2, court_bg, X(AKBAR, 1510, 760, .62, face=-.4), X(SERVANT, 900, GROUND, .85, face=.4, arms=('present', 'present'), talk=[sp('जहाँपनाह, बीरबल कहते हैं', 'पकते ही आ जाऊँगा')]),
  bubbles=[('खिचड़ी पक रही है!', 900, 380, (0, 1), T('खिचड़ी पक रही है, पकते'), E('पकते ही आ जाऊँगा') + .6)])
S(T('दोपहर हो गई') - .2, court_bg, X(AKBAR, 1510, 760, .62, face=-.4, arms=('chin', 'down'), eyes='half', mouth='flat'), push=(1.0, 1.35), focus=(1500, 520))
S(T('दूसरा सेवक गया') - .2, court_bg, X(AKBAR, 1510, 760, .62, face=-.4, mouth='flat'), X(SERVANT, 900, GROUND, .85, face=.4, arms=('present', 'present'), talk=[(T('खिचड़ी पक रही है', 2), E('खिचड़ी पक रही है', 2))]),
  bubbles=[('खिचड़ी पक रही है...', 900, 380, (0, 1), T('फिर वही जवाब'), E('खिचड़ी पक रही है', 2) + .8)])
S(T('अब बादशाह को बेचैनी') - .2, court_bg, X(AKBAR, 960, 1300, 1.6, face=.1, brow=-1, brow_tilt=1, mouth='flat', arms=('hip', 'hip'),
  talk=[sp('एक खिचड़ी पकने में', 'इतनी देर')]), bubbles=[('इतनी देर?', 960, 180, (0, 1), T('एक खिचड़ी पकने में'), E('इतनी देर') + .8)])
S(T('वो ख़ुद उठे') - .2, courtyard, X(AKBAR, 600, GROUND, .9, face=.4, move=(T('वो ख़ुद उठे'), T('वो ख़ुद उठे') + 4, -200, 600)),
  X(COURTIER, 300, GROUND, .8, face=.4, move=(T('वो ख़ुद उठे') + .6, T('वो ख़ुद उठे') + 4.6, -400, 280)), before=rig(1250))
S(T('और वहाँ उन्होंने जो देखा') - .2, courtyard, X(AKBAR, 600, GROUND, .9, face=.4, eyes='wide', mouth='o', brow=1), X(COURTIER, 280, GROUND, .8, face=.4, eyes='wide', mouth='o'), before=rig(1250))
S(T('आँगन में, ज़मीन पर') - .2, courtyard, before=rig(1150), push=(1.0, 1.2), focus=(1150, 1000))
S(T('और उस आग से बहुत ऊपर') - .2, courtyard, before=rig(1150), push=(1.0, 1.25), focus=(1150, 300))
S(T('और नीचे बीरबल आराम से') - .2, courtyard, X(BIRBAL, 1500, GROUND, .9, face=-.3, eyes='half', mouth='smile', arms=('chin', 'down'), seat=True), before=rig(1100))
S(T('बादशाह हँस पड़े') - .2, courtyard, X(AKBAR, 560, GROUND, .95, face=.4, eyes='closed', arms=('hip', 'gesture'), talk=[sp('बीरबल, क्या तुम्हारी', 'कभी नहीं पकेगी')]),
  X(BIRBAL, 1500, GROUND, .9, face=-.3, eyes='half', arms=('chin', 'down'), seat=True), before=rig(1100),
  bubbles=[('ये खिचड़ी कभी नहीं पकेगी!', 700, 300, (-.2, 1), T('ये खिचड़ी कभी नहीं'), E('कभी नहीं पकेगी') + .6)])
S(T('बीरबल ने बड़े आराम से') - .2, courtyard, X(BIRBAL, 960, 1300, 1.6, face=-.1, eyes='closed', mouth='smile'), push=(1.0, 1.05))
S(T('जहाँपनाह, अगर महल का') - .2, courtyard, X(AKBAR, 560, GROUND, .95, face=.4, eyes='wide', mouth='o', brow=1),
  X(BIRBAL, 1500, GROUND, .9, face=-.3, arms=('gesture', 'down'), talk=[sp('जहाँपनाह, अगर महल का', 'ज़रूर पक जाएगी')], seat=True), before=rig(1100),
  bubbles=[('दीया गर्मी दे सकता है, तो ये भी पकेगी!', 960, 160, (.4, 1), T('जहाँपनाह, अगर महल का') + 2, E('ज़रूर पक जाएगी') + .8)])

# =================================================================== 7. justice
S(CH('इंसाफ़') + 1.4, courtyard, X(AKBAR, 560, GROUND, .95, face=.4, eyes='wide', mouth='flat'), X(BIRBAL, 1500, GROUND, .9, face=-.3, eyes='half', seat=True), before=rig(1100))
S(T('बादशाह की मुस्कान') - .2, courtyard, X(AKBAR, 960, 1300, 1.6, face=.1, eyes='half', mouth='flat', brow_tilt=1), push=(1.0, 1.08))
S(T('जिस दीये की बात पर') - .2, night_pond_set, push=(1.2, 1.5), focus=(1270, 500))
S(T('अकबर ने अपनी ग़लती') - .2, courtyard, X(AKBAR, 700, GROUND, .95, face=.4, arms=('present', 'gesture'), mouth='smile', eyes='closed'),
  X(BIRBAL, 1250, GROUND, .95, face=-.4, mouth='smile', arms=('present', 'present')))
S(T('उसी दिन उस ग़रीब') - .2, court_bg, X(AKBAR, 1510, 760, .62, face=-.4, arms=('down', 'gesture'), mouth='smile'), X(BIRBAL, 560, GROUND, .8, face=.4),
  X(POOR_MAN, 900, GROUND, .85, face=.4, eyes='wide', mouth='open', arms=('present', 'present')), after=lambda c, t: coins(c, t) if t > T('और उसे उसका पूरा') else None)
S(T('कहानी के कुछ रूपों में') - .2, court_bg, X(POOR_MAN, 960, 1300, 1.6, face=.1, eyes='closed', mouth='open', arms=('present', 'present')), push=(1.0, 1.06))
S(T('और बीरबल? उन्होंने') - .2, courtyard, X(AKBAR, 600, GROUND, .9, face=.4, mouth='open', eyes='closed'), X(BIRBAL, 1320, GROUND, .9, face=-.4, mouth='smile'), after=low_pot)
ART(T('ये किस्सा कई अलग') - .2, 'cooks', frm=(.5, .8, 1.3), to=(.5, .8, 1.6))
S(T('पर खिचड़ी की हांडी हर रूप') - .2, courtyard, before=rig(960), push=(1.0, 1.1), focus=(960, 330))

# =================================================================== 8. the lessons
S(CH('कहानी की सीख') + 1.4, village, X(DADI, 960, GROUND, 1.0, talk=[sp('तो इस कहानी की सीख')]))
S(T('पहली सीख') - .2, court_bg, X(POOR_MAN, 960, 1300, 1.6, face=.1, eyes='half', mouth='flat'))
S(T('दूसरी सीख') - .2, courtyard, X(BIRBAL, 960, 1300, 1.6, face=-.1, eyes='half', mouth='smirk', arms=('chin', 'down')), before=rig(1500))
S(T('और तीसरी सीख, अकबर की') - .2, court_bg, X(AKBAR, 960, 1300, 1.6, face=.1, mouth='smile', arms=('present', 'down')))
doc.map(T('बीरबल की असली ज़िंदगी') - .3, IND, [(T('बीरबल की असली ज़िंदगी') - .3, 76, 30, .8), (T('उत्तर पश्चिम की पहाड़ियों'), 74.5, 31.0, .75)],
        layers=[IND.place('आगरा', 78.01, 27.18, T('बीरबल की असली ज़िंदगी'), None, size=40), IND.place('मलंदरी दर्रा', 72.55, 34.55, T('उत्तर पश्चिम की पहाड़ियों') - .2, None, size=40),
                IND.route([(78.01, 27.18), (77.21, 28.61), (74.3, 31.5), (73.0, 33.7), (72.55, 34.55)], T('उत्तर पश्चिम की पहाड़ियों') - .3, 2.5, OXBLOOD)])
ART(T('कहते हैं कि अकबर ने उनके') - .2, 'akbar_aged', frm=(.5, .3, 1.0), to=(.5, .27, 1.1), portrait=.3)
S(T('पर बीरबल की अक़्ल') - .2, village, X(DADI, 700, GROUND, 1.0, face=.3, talk=[sp('पर बीरबल की अक़्ल', 'में ज़िंदा है')]), X(BIRBAL, 1250, GROUND, .95, face=-.3, mouth='smile'))
S(T('तो अब तुम बताओ') - .2, court_bg, *CAST5(b=dict(talk=[sp('तो अब तुम बताओ', 'किस्सा कौन सा है')], arms=('gesture', 'down'))))
S(T('कमेंट में ज़रूर') - .2, courtyard, X(AKBAR, 620, GROUND, .95, face=.3, arms=('down', 'gesture')), X(BIRBAL, 1300, GROUND, .95, face=-.3, arms=('gesture', 'down'), talk=[sp('कमेंट में ज़रूर बताना')]), before=rig(960))
S(T('ऐसी ही और कहानियों') - .2, courtyard, X(AKBAR, 420, 1250, 1.4, face=.45, mouth='smile', arms=('down', 'gesture')),
  X(BIRBAL, 1520, 1250, 1.4, face=-.45, mouth='smile', arms=('gesture', 'down')), before=rig(960), push=(1.0, 1.05))


@doc.screen
def words(c, t):
    note(c, t, .5, T('उस पानी में, गले तक') - .3, 'एक लोककथा')
    statement(c, t, T('महल के पास एक तालाब') + .2, T('उस पानी में, गले तक') - .4, 'आधी रात', sub='बर्फ़ जैसा ठंडा पानी')
    statement(c, t, T('एक हांडी खिचड़ी से') - .1, T('आज की कहानी है') - .3, 'एक हांडी खिचड़ी')
    title_card(c, t, T('आज की कहानी है') + .6, CH('बादशाह और बीरबल') - .2, 'आज की कहानी', 'बीरबल की खिचड़ी')
    # 1 (real facts)
    caption(c, t, T('पर कहानी से पहले') + .3, T('अकबर और बीरबल, दोनों') - .4, 'अकबर का दरबार, अकबरनामा', 'Basawan, c. 1590–95 · public domain', 'असली इतिहास')
    name_card(c, t, T('अकबर और बीरबल, दोनों') + .3, T('जलालुद्दीन मुहम्मद अकबर') - .5, 'बादशाह', 'अकबर', 'मुग़ल बादशाह', 'Govardhan, c. 1630 · public domain', x=1000)
    name_card(c, t, T('जलालुद्दीन मुहम्मद अकबर') + .3, T('और बीरबल का असली नाम') - .5, 'जलालुद्दीन मुहम्मद', 'अकबर', 'राज: 1556 – 1605', 'Akbar and Jahangir, c. 1602–4 · Cleveland Museum of Art, CC0', x=1000)
    name_card(c, t, T('और बीरबल का असली नाम') + .3, T('उनका जन्म पंद्रह सौ') - .5, 'राजा', 'बीरबल', 'असली नाम: महेश दास', 'Mughal portrait · public domain', x=1000)
    year_title(c, t, T('उनका जन्म पंद्रह सौ') - .1, T('वो एक ब्राह्मण कवि थे') - .4, 1528, 'कालपी के पास')
    statement(c, t, T('अकबर ने उन्हें बीरबल नाम') + .3, T('वो बादशाह के सबसे क़रीबी') - .3, 'महेश दास से राजा बीरबल', y=H - 160, size=80)
    note(c, t, T('पर जो किस्से आज हम'), T('तो आज की कहानी भी') - .3, 'इतिहास नहीं, लोककथा')
    caption(c, t, T('इतिहासकार इन्हें लोककथाएँ') + .3, T('सदियों तक दादी नानी') - .4, 'तूती-नामा का एक पन्ना', 'Mughal, c. 1560 · Cleveland Museum of Art, CC0')
    # 2
    caption(c, t, CH('फ़तेहपुर सीकरी का दरबार') + 1.8, T('आगरा से कुछ कोस') - .4, 'फ़तेहपुर सीकरी, पंच महल', 'Photo: Diego Delso, CC BY-SA 3.0')
    caption(c, t, T('ऊँचे दरवाज़े') + .3, T('कहते हैं कि इसी महल') - .4, 'फ़तेहपुर सीकरी, दीवान-ए-ख़ास', 'Photo: Clément Bardot, CC BY-SA 4.0')
    caption(c, t, T('कहते हैं कि इसी महल') + .3, T('आज भी उस इमारत') - .4, 'बीरबल का महल, फ़तेहपुर सीकरी', 'Samuel Bourne, c. 1870 · public domain')
    note(c, t, T('आज भी उस इमारत'), T('दरबार में बड़े बड़े विद्वान') - .3, 'इतिहासकारों को शक')
    statement(c, t, T('उनकी अक़्ल.') - .1, T('जब भी दरबार में कोई') - .3, 'हथियार: अक़्ल', y=H - 160, size=90)
    # 3
    statement(c, t, T('जो आदमी पूरी रात इस') - .1, T('कई दिन तक कोई नहीं') - .3, 'शर्त: पूरी रात पानी में', sub='इनाम: शाही ख़ज़ाने से', y=H - 200, size=84)
    # 4
    statement(c, t, T('एक पहर, दो पहर') - .1, T('और आख़िर में, पूरब में') - .3, 'एक पहर · दो पहर · तीन पहर', size=84)
    statement(c, t, T('उसने शर्त पूरी कर दी') - .1, CH('दीये का इल्ज़ाम') - .3, 'शर्त पूरी!', y=260)
    # 7
    statement(c, t, T('और उसे उसका पूरा') - .1, T('कहानी के कुछ रूपों में') - .3, 'पूरा इनाम', y=260)
    note(c, t, T('कहानी के कुछ रूपों में'), T('और बीरबल? उन्होंने') - .3, 'कहानी के अलग रूप')
    caption(c, t, T('ये किस्सा कई अलग') + .3, T('पर खिचड़ी की हांडी हर रूप') - .4, 'तूती-नामा का एक पन्ना', 'Mughal, c. 1560 · Cleveland Museum of Art, CC0')
    # 8
    statement(c, t, T('पहली सीख') + .2, T('दूसरी सीख') - .3, 'फ़ैसले से पहले', sub='दूसरे की जगह खड़े होकर सोचो', y=260)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख, अकबर की') - .3, 'बहस नहीं, एक तस्वीर', size=90, y=260)
    statement(c, t, T('और तीसरी सीख, अकबर की') + .2, T('बीरबल की असली ज़िंदगी') - .3, 'ग़लती मानना', sub='बड़प्पन है', y=260)
    year_title(c, t, T('बीरबल की असली ज़िंदगी') - .1, T('पर बीरबल की अक़्ल') - .3, 1586, 'मलंदरी दर्रे की जंग')
    caption(c, t, T('कहते हैं कि अकबर ने उनके') + .3, T('पर बीरबल की अक़्ल') - .4, 'बूढ़े अकबर का चित्र', 'c. 1640–50 · Cleveland Museum of Art, CC0')
    statement(c, t, T('तो अब तुम बताओ') + .3, T('कमेंट में ज़रूर') + 1.5, 'आप क्या करते?', sub='कमेंट में बताइए', y=260)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=260)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('घंटे बीतने लगे'), T('और आख़िर में, पूरब में')), (T('वो ख़ुद उठे'), T('आँगन में, ज़मीन पर'))],
                  hits=[T('एक हांडी खिचड़ी से') + .1, T('इसे इनाम नहीं मिलेगा') + .1, T('आँगन में, ज़मीन पर') + .1],
                  drops=[(T('जहाँपनाह, अगर महल का') - .2, T('ये खिचड़ी भी ज़रूर') + 2.0)])
doc.render(6)
film.main()
