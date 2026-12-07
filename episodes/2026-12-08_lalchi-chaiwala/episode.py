"""लालची चायवाला — original kids' cartoon kahani (100% cartoon, tools/cartoon.py)."""
import sys, os, math
ENGINE = os.environ['CHS_ENGINE']
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from doc import *
from cartoon import *
from cartoon import _mist
from doc import text as dtext, SERIF

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0
T, E = film.cue, film.end
CH = film.chapter_at
doc = Doc(film, chapter_map=None, chapter_subs={
    'कल्लू की टपरी': 'चंदनपुर गाँव', 'दादी की अदरक वाली चाय': 'शारदा दादी का आँगन', 'मेले का मुक़ाबला': 'चाँदी की केतली',
    'कल्लू की गड़बड़': 'मेले का दिन', 'सच्चा मसाला': 'ईमानदारी', 'नई टपरी': 'अगली सुबह', 'कहानी की सीख': 'तीन सीख'})

def sp(a, b=None, n=1): return (T(a, n), E(b or a, n))
G = 1010

# ---------------------------------------------------------------- scene builder (from the 2026-12-07 template)
class X:
    def __init__(self, spec, x, y, s, talk=(), move=None, shiver=False, carry=None, hop=False, cry=None, lift=None, fx=None, **kw):
        self.spec, self.x, self.y, self.s, self.talk, self.move, self.shiver, self.carry, self.hop, self.cry, self.lift, self.fx, self.kw = \
            spec, x, y, s, talk, move, shiver, carry, hop, cry, lift, fx, kw
    def draw(self, c, t):
        x = self.x; y = self.y; walking = False
        if self.move:
            t0, t1, x0, x1 = self.move; k = K(t, t0, t1 - t0); x = lerp(x0, x1, ease(k)); walking = 0 < k < 1
        if self.lift: y = self.lift(t)
        if self.shiver: x += 3.5 * math.sin(t * 47)
        if self.hop: y -= 40 * self.s * abs(math.sin(t * 6))
        talking = any(a <= t <= b for a, b in self.talk)
        actor(c, x, y, self.s, self.spec, t, talk=talking, walk=walking, phase=self.x * .01, **self.kw)
        if self.carry: self.carry(c, x, y, self.s, t)
        if self.fx: self.fx(c, x, y, self.s, t)
        if self.cry is not None and t >= self.cry: tears(c, x, y, self.s, t, self.kw.get('face', 0))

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
def until(t1, fn): return lambda c, t: fn(c, t) if t < t1 else None
def flash(t0, dur=.6):
    def f(c, t):
        k = (t - t0) / dur
        if 0 <= k <= 1: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFF8E0', 255 * (1 - k)))
    return f
def at(v, t): return v(t) if callable(v) else v

# ---------------------------------------------------------------- sets, props, carries
def winter(c, t): _mist(c, t, 760, 30)
def tap(rate='एक कप ₹20'):
    return lambda c, t: (tapri(c, t, rate=rate), winter(c, t))
TAP20, TAP10 = tap(), tap('चाय ₹10 · बुज़ुर्गों को मुफ़्त')
def tap_plain(c, t): tapri(c, t); winter(c, t)
def aangan(c, t): dadi_aangan(c, t)
def aangan_eve(c, t): dadi_aangan(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#E8803A', 40))
def wall_set(c, t): aangan_eve(c, t)
def mela_set(c, t): mela(c, t)
def contest(c, t):
    mela(c, t); chai_table(c, 640, 1000, 1.0, 'कल्लू'); chai_table(c, 1300, 1000, 1.0, 'चिंटू-मिनी', col='#9FD88A')
def kallu_pot(c, t, red=False): stove(c, 640, 740, .6, t); bhagona(c, 640, 740 - 90, .55, t, red=red)
def kids_ketli(c, t): stove(c, 1300, 740, .6, t); ketli(c, 1300, 740 - 90, .6, t)
def counter(c, t): tapri_front(c, t)

def hold_kulhad(c, x, y, s, t): kulhad(c, x - 208 * s, y - 318 * s, 1.1 * s / .85, t)
def hold_kulhad_r(c, x, y, s, t): kulhad(c, x + 208 * s, y - 318 * s, 1.1 * s / .85, t)
def hold_lota(c, x, y, s, t): lota(c, x - 170 * s, y - 320 * s, s, t)
def hold_ketli(c, x, y, s, t): ketli(c, x - 220 * s, y - 230 * s, .5 * s / .85, t, silver=True, steam=False)
def drinking(c, x, y, s, t): kulhad(c, x + 30 * s, y - 330 * s, 1.0 * s / .85, t, steam=False)
def fumes(c, x, y, s, t): red_face(c, x, y, s, .8); smoke_ears(c, x, y, s, t)

def board_20(c, t): sign_board(c, 960, 170, 'एक कप चाय ₹20', s=.9)
def thought(c, t, fn):
    circ(c, 1450, 300, 190, '#FFFDF6', 5); circ(c, 1230, 470, 26, '#FFFDF6', 3); circ(c, 1180, 540, 16, '#FFFDF6', 3); fn(c, t)
def flies(c, t):
    makkhi(c, 560, 820, t, 0); makkhi(c, 640, 760, t, 2)

# =================================================================== cold open (the sneeze at the fair)
S(0, contest, X(SARPANCH, 960, G, .9, face=.1, carry=drinking), after=lambda c, t: kallu_pot(c, t, True), push=(1.0, 1.06), focus=(960, 560))
S(T('और फिर, उनकी आँखें गोल') - .2, mela_set, X(SARPANCH, 960, 1320, 1.6, face=0, eyes='wide', mouth='o', brow=1,
  fx=lambda c, x, y, s, t: (red_face(c, x, y, s, K(t, T('चेहरा लाल हो गया'), 1.0)),
                            smoke_ears(c, x, y, s, t) if t > T('कानों से धुआँ निकलने') else None,
                            sneeze_burst(c, x, y, s, t, T('आक्छीं')))),
  focus=(960, 540), bubbles=[B('आ... आ... आक्छीं!', 960, 150, T('आ, आ, आक्छीं') - .1, E('आ, आ, आक्छीं') + .8)])
S(T('पूरा मेला हँस पड़ा') - .2, mela_set, *[X(sp_, x, G, s_, face=f_, eyes='closed', mouth='open', hop=s_ < .7) for sp_, x, s_, f_ in
    ((FARMER, 300, .85, .3), (WOMAN, 520, .85, .3), (CHINTU, 760, .6, .2), (MINI, 920, .6, .1), (RAMDIN, 1150, .85, -.2), (SHARDA, 1400, .85, -.3), (GOLU, 1620, .6, -.3))])
S(T('ये चाय बनाई थी') - .2, contest, X(KALLU, 330, G, .9, face=.3, eyes='wide', mouth='o', brow_tilt=1, arms=('chin', 'down')), after=lambda c, t: kallu_pot(c, t, True),
  push=(1.0, 1.1), focus=(480, 560))
S(T('पर उसकी चाय में ऐसी') - .2, contest, after=lambda c, t: kallu_pot(c, t, True), push=(1.0, 1.25), focus=(640, 640))
S(T('आज की कहानी है') - .2, TAP20, X(KALLU, 1500, G, .9, face=-.3, mouth='smirk', arms=('hip', 'hip')), after=counter, push=(1.0, 1.04))

# =================================================================== 1. Kallu's tapri
S(CH('कल्लू की टपरी') + 1.4, lambda c, t: (village(c, t), _mist(c, t, 700, 60)), X(FARMER, 600, G, .85, face=.3, shiver=True, arms=('hold', 'hold')),
  X(WOMAN, 1300, G, .85, face=-.3, shiver=True, arms=('hold', 'hold')), push=(1.0, 1.08))
S(T('सुबह सुबह सबको बस') - .2, tap_plain, X(KALLU, 1500, G, .9, face=-.3, mouth='smile'), after=counter, push=(1.0, 1.12), focus=(1400, 600))
S(T('गाँव के चौराहे पर कल्लू') - .2, tap_plain, X(KALLU, 1500, G, .9, face=-.3, mouth='smile', arms=('present', 'down')), after=counter)
S(T('कल्लू की चाय पहले बहुत') - .2, tap_plain, X(KALLU, 1500, G, .9, face=-.3, mouth='smile', arms=('present', 'down'), carry=hold_kulhad),
  X(FARMER, 800, G, .85, face=.3, eyes='closed', mouth='open', carry=hold_kulhad_r), after=counter)
S(T('पर जैसे जैसे सर्दी बढ़ी') - .2, tap_plain, X(KALLU, 1300, 1300, 1.55, face=-.1, eyes='half', mouth='smirk', arms=('chin', 'down'), sparkle=1), focus=(1300, 540))
S(T('उसने बोर्ड पर लिखा') - .2, tap(None), X(KALLU, 1500, G, .9, face=-.3, mouth='smirk', arms=('gesture', 'hip')), after=many(counter,
  appear(T('एक कप चाय बीस रुपये') - .2, lambda c, t: sign_board(c, 1640, 470, 'एक कप ₹20', s=.75)), flash(T('एक कप चाय बीस रुपये') - .2, .3)))
def watering(c, t):
    t0 = T('और चुपके से दूध कम'); stove(c, 960, G, 1.0, t); bhagona(c, 960, G - 160, 1.0, t, col='#D8B890' if t > T('और पानी ज़्यादा') else CHAI_COL)
    if t > T('और पानी ज़्यादा') - .3: masala_rain(c, 960, G - 330, t, T('और पानी ज़्यादा') - .3, 'paani', n=10, dur=2.0)
S(T('और चुपके से दूध कम') - .2, tap_plain, X(KALLU, 1350, G, .9, face=-.4, eyes='half', mouth='smirk', arms=('present', 'down'),
  carry=lambda c, x, y, s, t: lota(c, x - 170 * s, y - 320 * s, s, t, pour=t > T('और पानी ज़्यादा') - .3)), after=watering, push=(1.0, 1.06), focus=(1100, 650))
S(T('कल्लू मन ही मन बोला') - .2, tap_plain, X(KALLU, 960, 1300, 1.55, face=0, eyes='half', mouth='smirk', arms=('hip', 'gesture'), sparkle=1,
  talk=[sp('पानी डालो, पैसा कमाओ')]), focus=(960, 540),
  bubbles=[B('पानी डालो, पैसा कमाओ!', 960, 150, T('पानी डालो, पैसा कमाओ'), E('पानी डालो, पैसा कमाओ') + .9)])
S(T('तभी बूढ़े रामदीन काका') - .2, TAP20, X(RAMDIN, 950, G, .85, face=.4, eyes='half', mouth='flat', shiver=True, arms=('hold', 'hold'),
  move=(T('तभी बूढ़े रामदीन काका'), T('तभी बूढ़े रामदीन काका') + 3, 150, 950)), X(KALLU, 1500, G, .9, face=-.3, mouth='smirk', arms=('hip', 'hip')), after=counter)
S(T('बोले, कल्लू बेटा') - .2, TAP20, X(RAMDIN, 950, G, .85, face=.4, eyes='half', mouth='flat', shiver=True, arms=('present', 'hold'), talk=[sp('कल्लू बेटा, दस रुपये', 'आधी चाय दे दो')]),
  X(KALLU, 1500, G, .9, face=-.3, eyes='half', mouth='flat', arms=('hip', 'hip')), after=counter,
  bubbles=[B('आधी चाय दे दो, बेटा', 900, 380, T('कल्लू बेटा, दस रुपये'), E('आधी चाय दे दो') + .7)])
S(T('कल्लू ने मुँह बनाया') - .2, TAP20, X(KALLU, 1300, 1300, 1.55, face=-.2, eyes='half', mouth='flat', brow=1, brow_tilt=-1, arms=('hip', 'gesture'),
  talk=[sp('आधी चाय? यहाँ', 'जाओ काका, जाओ')]), focus=(1300, 540),
  bubbles=[B('यहाँ आधा कुछ नहीं मिलता!', 1150, 150, T('यहाँ आधा कुछ'), E('जाओ काका, जाओ') + .6)])
S(T('रामदीन काका ठंड में') - .2, lambda c, t: (village(c, t), _mist(c, t, 700, 70)), X(RAMDIN, 900, G, .85, face=-.4, eyes='half', mouth='flat', shiver=True, arms=('hold', 'hold'),
  brow_tilt=1, move=(T('रामदीन काका ठंड में'), T('रामदीन काका ठंड में') + 4.5, 1100, 400)))
S(T('चिंटू और मिनी स्कूल जाते') - .2, lambda c, t: (village(c, t), _mist(c, t, 700, 50)),
  X(CHINTU, 1250, G, .6, face=-.3, eyes='wide', mouth='o', move=(T('चिंटू और मिनी स्कूल जाते'), T('चिंटू और मिनी स्कूल जाते') + 2.2, 1800, 1250)),
  X(MINI, 1450, G, .6, face=-.3, eyes='wide', mouth='o', move=(T('चिंटू और मिनी स्कूल जाते') + .2, T('चिंटू और मिनी स्कूल जाते') + 2.4, 2000, 1450)),
  X(RAMDIN, 500, G, .85, face=.2, eyes='half', mouth='flat', shiver=True, arms=('hold', 'hold')))
S(T('मिनी बोली, भैया') - .2, lambda c, t: (village(c, t), _mist(c, t, 700, 50)),
  X(MINI, 960, 1250, 1.25, face=-.1, eyes='half', mouth='flat', brow_tilt=1, arms=('chin', 'down'), talk=[sp('भैया, काका को', 'ठंड लग रही है')]), focus=(960, 600),
  bubbles=[B('काका को कितनी ठंड लग रही है!', 960, 170, T('भैया, काका को'), E('ठंड लग रही है') + .8)])
S(T('चिंटू बोला, चलो') - .2, lambda c, t: (village(c, t), _mist(c, t, 700, 50)),
  X(CHINTU, 1000, G, .6, face=-.3, mouth='open', arms=('gesture', 'down'), talk=[sp('चलो, उन्हें दादी', 'ले चलते हैं')]),
  X(MINI, 1200, G, .6, face=-.3, mouth='smile'), X(RAMDIN, 650, G, .85, face=.3, eyes='wide', mouth='o', shiver=True, arms=('hold', 'hold')),
  bubbles=[B('चलो, दादी के पास!', 1000, 350, T('चलो, उन्हें दादी'), E('ले चलते हैं') + .7)])

# =================================================================== 2. Dadi's ginger chai
S(CH('दादी की अदरक वाली चाय') + 1.4, aangan, X(SHARDA, 1100, G, .85, face=-.3, mouth='smile'), X(CHINTU, 700, G, .6, face=.3, mouth='smile'),
  X(MINI, 880, G, .6, face=.3, mouth='smile'), push=(1.0, 1.06))
S(T('दादी हर सुबह अपने') - .2, aangan, X(SHARDA, 1150, G, .85, face=.4, mouth='smile', arms=('present', 'down')), push=(1.0, 1.1), focus=(1350, 650))
def masala_in(c, t):
    stove(c, 1100, G, 1.0, t); bhagona(c, 1100, G - 160, 1.0, t)
    masala_rain(c, 1100, G - 330, t, T('थोड़ा सा अदरक', 1) - .2, 'adrak', n=2, dur=1.0)
    masala_rain(c, 1100, G - 330, t, T('दो इलायची', 1) - .2, 'elaichi', n=2, dur=1.0)
    masala_rain(c, 1100, G - 330, t, T('चार तुलसी के पत्ते', 1) - .2, 'tulsi', n=4, dur=1.2)
S(T('उसमें डालतीं थोड़ा सा') - .2, aangan, X(SHARDA, 1450, G, .85, face=-.4, mouth='smile', arms=('present', 'down')), after=masala_in, push=(1.0, 1.08), focus=(1150, 650))
def milk_in(c, t):
    stove(c, 1100, G, 1.0, t); bhagona(c, 1100, G - 160, 1.0, t)
    masala_rain(c, 1100, G - 330, t, T('भोला दूधवाले का पूरा'), 'paani', n=0)
S(T('फिर भोला दूधवाले का') - .2, aangan, X(MILKMAN, 700, G, .85, face=.4, mouth='smile', arms=('present', 'down'),
  carry=lambda c, x, y, s, t: lota(c, x + 220 * s, y - 340 * s, 1.2 * s, t, pour=True)), X(SHARDA, 1450, G, .85, face=-.4, mouth='smile'), after=milk_in)
def smell(c, t):
    for k in range(5):
        ph = (t * .25 + k * .2) % 1; x = 1350 - 1300 * ph; y = 560 + 60 * math.sin(ph * 9 + k)
        p = skia.Path(); p.moveTo(x, y); p.cubicTo(x - 60, y - 50, x - 120, y + 50, x - 180, y); c.drawPath(p, ink(7, '#FFF4D8', 220 * math.sin(ph * math.pi)))
S(T('पूरी गली में ख़ुशबू') - .2, lambda c, t: (village(c, t), smell(c, t)), X(FARMER, 600, G, .85, face=.4, eyes='closed', mouth='smile', arms=('chin', 'down')),
  X(WOMAN, 900, G, .85, face=.4, eyes='closed', mouth='smile'), X(GOLU, 1150, G, .6, face=.4, eyes='closed', mouth='open'))
S(T('चिंटू और मिनी रामदीन काका') - .2, aangan,
  X(RAMDIN, 750, G, .85, face=.4, shiver=True, arms=('hold', 'hold'), move=(T('चिंटू और मिनी रामदीन काका'), T('चिंटू और मिनी रामदीन काका') + 3, 100, 750)),
  X(CHINTU, 950, G, .6, face=.4, mouth='open', move=(T('चिंटू और मिनी रामदीन काका') + .2, T('चिंटू और मिनी रामदीन काका') + 3.2, 250, 950)),
  X(MINI, 550, G, .6, face=.4, mouth='open', move=(T('चिंटू और मिनी रामदीन काका'), T('चिंटू और मिनी रामदीन काका') + 2.8, -100, 550)),
  X(SHARDA, 1250, G, .85, face=-.4, mouth='smile'))
S(T('दादी ने उन्हें गरम चाय') - .2, aangan, X(SHARDA, 1150, G, .85, face=-.4, mouth='smile', arms=('present', 'down'), carry=lambda c, x, y, s, t: hold_kulhad(c, x, y, s, t) if t < T('और बोलीं, पैसे की') else None,
  talk=[sp('पैसे की चिंता मत करो', 'वो भी पिए')]),
  X(RAMDIN, 750, G, .85, face=.4, mouth='smile', carry=lambda c, x, y, s, t: hold_kulhad_r(c, x, y, s, t) if t >= T('और बोलीं, पैसे की') else None),
  bubbles=[B('पैसे की चिंता मत करो!', 1100, 330, T('पैसे की चिंता मत करो'), E('पैसे की चिंता मत करो') + 1.6, tail=(.2, 1))])
S(T('जो दे सके, वो दे') - .2, aangan, X(SHARDA, 960, 1300, 1.5, face=0, eyes='closed', mouth='open', arms=('present', 'present')), focus=(960, 540),
  bubbles=[B('जो ना दे सके, वो भी पिए', 960, 150, T('जो ना दे सके'), E('वो भी पिए') + .9)])
S(T('धीरे धीरे पूरा गाँव दादी') - .2, aangan, *[X(sp_, x, G, s_, face=f_, mouth='smile', carry=hold_kulhad_r if s_ > .7 else None) for sp_, x, s_, f_ in
    ((FARMER, 200, .85, .3), (WOMAN, 400, .85, .3), (RAMDIN, 600, .85, .3), (GOLU, 790, .6, .2), (PINKI, 920, .6, .2), (OLD_MAN, 1100, .85, .2))],
  X(SHARDA, 1650, G, .85, face=-.4, mouth='open', arms=('present', 'down'), carry=hold_kulhad))
S(T('और कल्लू की टपरी? वहाँ') - .2, tap(None), after=flies, push=(1.0, 1.15), focus=(600, 760))
S(T('कल्लू ने ग़ुस्से में अपनी') - .2, tap(None), X(KALLU, 1300, 1300, 1.55, face=-.1, eyes='half', mouth='flat', brow=1, brow_tilt=-1, arms=('hip', 'hip'),
  talk=[sp('ये दादी तो मेरा', 'खा जाएँगी')]), focus=(1300, 540),
  bubbles=[B('मेरा सारा धंधा खा जाएँगी!', 1150, 150, T('ये दादी तो मेरा'), E('खा जाएँगी') + .8)])

# =================================================================== 3. the contest is announced
S(CH('मेले का मुक़ाबला') + 1.4, tap(None), X(SARPANCH, 900, G, .9, face=.3, mouth='open', arms=('gesture', 'down'), carry=lambda c, x, y, s, t: dhol(c, x + 40 * s, y - 230 * s, .7 * s / .9, t),
  talk=[(T('सुनो सुनो'), E('चाय का राजा'))]), X(KALLU, 1500, G, .9, face=-.3, eyes='wide', mouth='o'), after=counter, push=(1.0, 1.04))
S(T('सुनो सुनो') - .2, mela_set, X(SARPANCH, 960, 1300, 1.5, face=0, mouth='open', arms=('gesture', 'gesture'), talk=[sp('सुनो सुनो', 'चाय का मुक़ाबला')]), focus=(960, 540),
  bubbles=[B('चाय का मुक़ाबला!', 960, 150, T('इस बार मेले में'), E('होगा चाय का मुक़ाबला') + .8)])
S(T('जिसकी चाय सबसे अच्छी') - .2, mela_set, X(SARPANCH, 650, G, .9, face=.3, arms=('present', 'down'), talk=[sp('जिसकी चाय सबसे अच्छी', 'चाय का राजा')]),
  after=many(appear(T('उसे मिलेगी चाँदी की'), lambda c, t: ketli(c, 1200, 820, 1.3, t, silver=True)), flash(T('उसे मिलेगी चाँदी की'), .4)),
  bubbles=[B('चाय का राजा!', 1200, 260, T('और नाम मिलेगा'), E('चाय का राजा') + .8)])
S(T('कल्लू की आँखें चमक') - .2, tap(None), X(KALLU, 1000, 1300, 1.55, face=.1, eyes='wide', mouth='smirk', arms=('chin', 'down'), sparkle=1,
  talk=[sp('चाँदी की केतली मेरी होगी')]), focus=(960, 540), after=lambda c, t: thought(c, t, lambda c, t: ketli(c, 1450, 400, .9, t, silver=True, steam=False)))
S(T('पर दादी की चाय से') - .2, tap(None), X(KALLU, 1000, 1300, 1.55, face=.1, eyes='half', mouth='flat', brow_tilt=1, arms=('chin', 'down'), talk=[sp('पर दादी की चाय से', 'कैसे जीतूँ')]),
  focus=(960, 540), bubbles=[B('कैसे जीतूँ?', 1000, 150, T('पर दादी की चाय से'), E('कैसे जीतूँ') + .8)])
def spy(c, t):
    t0 = T('उसी शाम कल्लू चुपके से'); x = lerp(-150, 330, ease(K(t, t0, 3.0)))
    actor(c, x, G, .9, KALLU, t, face=.4, eyes='half', mouth='flat', arms=('chin', 'down'), walk=0 < K(t, t0, 3.0) < 1, bob=-40 if t > t0 + 3.2 else None)
    mud_wall(c, 0, 700, G, 330)
S(T('उसी शाम कल्लू चुपके से') - .2, wall_set, X(SHARDA, 1150, G, .85, face=.3, mouth='smile', arms=('present', 'down')), X(MINI, 950, G, .6, face=.4, mouth='smile'), after=spy)
def peek(c, t):
    actor(c, 330, G - 30, .9, KALLU, t, face=.5, eyes='wide', mouth='flat', arms=('down', 'down')); mud_wall(c, 0, 700, G, 330)
S(T('अंदर दादी मिनी को') - .2, wall_set, X(SHARDA, 1150, G, .85, face=-.4, mouth='smile', arms=('gesture', 'down'), talk=[sp('बेटा, थोड़ा सा अदरक', 'ढेर सारा प्यार')]),
  X(MINI, 950, G, .6, face=.4, mouth='smile', arms=('chin', 'down')), after=peek,
  bubbles=[B('अदरक, इलायची, तुलसी...', 1150, 330, T('बेटा, थोड़ा सा अदरक'), E('चार तुलसी के पत्ते', 2) + .3, tail=(0, 1)),
           B('...और ढेर सारा प्यार!', 1150, 330, T('और सबसे ज़रूरी'), E('ढेर सारा प्यार') + .9, tail=(0, 1))])
S(T('कल्लू ने सुना और मुस्कुराया') - .2, wall_set, push=(1.0, 1.05), focus=(500, 520),
  after=lambda c, t: (actor(c, 480, 1350, 1.5, KALLU, t, face=.3, eyes='half', mouth='smirk', arms=('chin', 'down'),
                            talk=any(a <= t <= b for a, b in [sp('थोड़ा सा अदरक? हुँह', 'उतनी अच्छी चाय')])), mud_wall(c, -50, 1100, 1250, 330)),
  bubbles=[B('जितना ज़्यादा मसाला, उतनी अच्छी!', 1100, 160, T('जितना ज़्यादा मसाला'), E('उतनी अच्छी चाय') + 1.0, tail=(-.6, 1))])

# =================================================================== 4. the mess
S(CH('कल्लू की गड़बड़') + 1.4, mela_set, push=(1.0, 1.08))
S(T('झूले चल रहे थे') - .2, mela_set, X(SARPANCH, 1500, G, .9, face=-.3, mouth='open', carry=lambda c, x, y, s, t: dhol(c, x + 40 * s, y - 230 * s, .7 * s / .9, t)),
  X(GOLU, 700, G, .6, face=.3, mouth='open', hop=True), X(PINKI, 900, G, .6, face=.2, mouth='open', hop=True))
S(T('और सबसे बीच में लगी') - .2, contest, X(KALLU, 330, G, .9, face=.3, mouth='smirk', arms=('hip', 'hip')), X(CHINTU, 1600, G, .6, face=-.2, mouth='smile'),
  X(MINI, 1760, G, .6, face=-.3, mouth='smile'), after=many(lambda c, t: kallu_pot(c, t), kids_ketli))
def kallu_cooks(red_at=None):
    def f(c, t):
        red = red_at is not None and t > red_at
        stove(c, 900, G, 1.0, t); bhagona(c, 900, G - 160, 1.0, t, red=red)
        masala_rain(c, 900, G - 330, t, T('उसमें डाला पूरा थैला') + .3, 'adrak', n=9, dur=1.6)
        masala_rain(c, 900, G - 330, t, T('फिर मुट्ठी भर इलायची') + .1, 'elaichi', n=12, dur=1.3)
        masala_rain(c, 900, G - 330, t, T('फिर काली मिर्च') + .1, 'kali', n=14, dur=1.0)
        masala_rain(c, 900, G - 330, t, T('फिर लाल मिर्च') + .1, 'lal', n=8, dur=1.2)
        masala_rain(c, 900, G - 330, t, T('और ज़्यादा पानी') + .1, 'paani', n=12, dur=1.8)
    return f
def kallu_pour(c, x, y, s, t):
    if T('उसमें डाला पूरा थैला') < t < T('फिर मुट्ठी भर इलायची'): sack(c, x + 250 * s, y - 330 * s, .8 * s, 'अदरक')
    elif T('और ज़्यादा पानी') - .3 < t: lota(c, x + 200 * s, y - 330 * s, s, t, pour=True)
S(T('कल्लू ने अपना भगोना') - .2, mela_set, X(KALLU, 560, G, .9, face=.4, mouth='smirk', arms=('down', 'present'), carry=kallu_pour),
  after=kallu_cooks(T('फिर लाल मिर्च') + .6), push=(1.0, 1.06), focus=(760, 640),
  bubbles=[B('और प्यार?', 1300, 260, T('और प्यार? उसकी जगह'), T('उसकी जगह कल्लू ने') + .2, tail=(-.4, 1))])
S(T('ताकि दूध बच जाए') - .2, mela_set, X(KALLU, 960, 1300, 1.55, face=0, eyes='half', mouth='smirk', sparkle=1, arms=('hip', 'hip')), focus=(960, 540))
S(T('सबसे पहले सरपंच जी आए') - .2, contest, X(SARPANCH, 900, G, .9, face=-.3, mouth='smile', move=(T('सबसे पहले सरपंच जी आए'), T('सबसे पहले सरपंच जी आए') + 2.5, 1300, 900),
  carry=lambda c, x, y, s, t: hold_kulhad(c, x, y, s, t) if t > T('कल्लू ने शान से') + .6 else None),
  X(KALLU, 330, G, .9, face=.4, mouth='smirk', arms=('present', 'hip'), talk=[sp('सरपंच जी, ऐसी चाय', 'नहीं मिलेगी')],
    carry=lambda c, x, y, s, t: hold_kulhad_r(c, x, y, s, t) if t < T('कल्लू ने शान से') + .6 else None),
  after=lambda c, t: kallu_pot(c, t, True),
  bubbles=[B('ऐसी चाय दुनिया में नहीं!', 520, 300, T('सरपंच जी, ऐसी चाय'), E('नहीं मिलेगी') + .4),
           B('अच्छा? तो देखते हैं.', 1050, 330, T('सरपंच जी बोले, अच्छा'), E('तो देखते हैं') + .5)])
def sip_and_jump(c, t):
    t0 = T('एक घूँट, और सरपंच'); tj = T('सरपंच जी उछल पड़े')
    y = G - (160 * math.sin(math.pi * K(t, tj, .7)) if tj < t < tj + .7 else 0)
    hot = t > tj
    actor(c, 960, y, .9, SARPANCH, t, face=0, eyes='wide' if hot else 'closed', mouth='o' if hot else 'smile', brow=1 if hot else 0,
          arms=('hat', 'hat') if hot else ('down', 'down'))
    if not hot: drinking(c, 960, y, .9, t)
    if hot:
        red_face(c, 960, y, .9, K(t, tj, .5)); tears(c, 960, y, .9, t)
        if t > T('और कानों से धुआँ', 2) - .2: smoke_ears(c, 960, y, .9, t)
        sneeze_burst(c, 960, y, .9, t, T('आक्छीं', 2))
S(T('एक घूँट, और सरपंच') - .2, contest, X(KALLU, 330, G, .9, face=.4, eyes='wide', mouth='o', arms=('chin', 'down')), after=many(lambda c, t: kallu_pot(c, t, True), sip_and_jump),
  bubbles=[B('आ... आ... आक्छीं!', 960, 160, T('आ, आ, आक्छीं', 2) - .1, E('आ, आ, आक्छीं', 2) + .6),
           B('पानी! पानी!', 960, 160, T('पानी, पानी, कोई'), E('कोई पानी लाओ') + .6)])
S(T('मिनी दौड़कर पानी का लोटा') - .2, contest,
  X(MINI, 920, G, .6, face=.4, mouth='open', carry=hold_lota, move=(T('मिनी दौड़कर पानी का लोटा'), T('मिनी दौड़कर पानी का लोटा') + 2, 1700, 920)),
  X(SARPANCH, 1130, G, .9, face=-.3, eyes='wide', mouth='o', fx=fumes, carry=lambda c, x, y, s, t: lota(c, x + 30 * s, y - 360 * s, 1.1 * s, t) if t > T('सरपंच जी ने पूरा लोटा') else None),
  after=lambda c, t: kallu_pot(c, t, True))
S(T('तब जाकर उनकी साँस') - .2, mela_set, X(SARPANCH, 960, 1300, 1.5, face=0, eyes='closed', mouth='open', arms=('chin', 'down')), focus=(960, 540))
S(T('अब बारी थी चिंटू और मिनी') - .2, contest, X(CHINTU, 1580, G, .6, face=-.2, mouth='smile', arms=('present', 'down')), X(MINI, 1720, G, .6, face=-.3, mouth='smile'),
  X(SHARDA, 1860, G, .85, face=-.4, mouth='smile'), after=kids_ketli, push=(1.0, 1.06), focus=(1450, 620))
S(T('सरपंच जी ने घूँट लिया') - .2, contest, X(CHINTU, 1650, G, .6, face=-.3, eyes='wide', mouth='o'), X(MINI, 1820, G, .6, face=-.3, eyes='wide', mouth='o'),
  X(SARPANCH, 960, G, .9, face=.2, eyes='closed', mouth='smile', carry=lambda c, x, y, s, t: drinking(c, x, y, s, t) if t < T('और बोले, वाह') else None,
    talk=[sp('वाह! ऐसी चाय', 'कभी नहीं पी')], sparkle=1), after=kids_ketli,
  bubbles=[B('वाह!', 960, 300, T('और बोले, वाह'), E('कभी नहीं पी') + .4)])
S(T('चाँदी की केतली जाती है') - .2, mela_set, X(SHARDA, 1150, G, .85, face=-.2, mouth='open', carry=hold_ketli), X(CHINTU, 820, G, .6, face=.3, mouth='open', hop=True),
  X(MINI, 1450, G, .6, face=-.3, mouth='open', hop=True), X(SARPANCH, 500, G, .9, face=.4, mouth='open', arms=('present', 'down')),
  after=flash(T('चाँदी की केतली जाती है'), .4),
  bubbles=[B('दादी के घर!', 960, 160, T('जाती है, दादी के घर'), E('जाती है, दादी के घर') + 1.2)])

# =================================================================== 5. the real masala
S(CH('सच्चा मसाला') + 1.4, mela_set, X(KALLU, 1300, G, .9, face=-.3, eyes='half', mouth='flat', brow_tilt=1, arms=('chin', 'down')),
  before=lambda c, t: bench(c, 1300, G + 10, 1.0), push=(1.0, 1.1), focus=(1300, 620))
S(T('तभी चिंटू एक कुल्हड़') - .2, mela_set, X(KALLU, 1300, G, .9, face=-.3, eyes='half', mouth='flat', brow_tilt=1),
  X(CHINTU, 950, G, .6, face=.4, mouth='smile', arms=('down', 'present'), carry=hold_kulhad_r, talk=[sp('कल्लू काका, आप भी', 'चखिए ना')],
    move=(T('तभी चिंटू एक कुल्हड़'), T('तभी चिंटू एक कुल्हड़') + 2.2, 300, 950)),
  bubbles=[B('काका, आप भी चखिए ना', 950, 380, T('कल्लू काका, आप भी'), E('चखिए ना') + .8)])
S(T('कल्लू की आँखें भर आईं') - .2, mela_set, X(KALLU, 960, 1300, 1.55, face=0, eyes='half', mouth='flat', brow_tilt=1, arms=('chin', 'down'), cry=T('कल्लू की आँखें भर आईं') + .5,
  talk=[sp('मैंने तुम्हारी दादी का', 'चाय दे रहे हो')]), focus=(960, 540),
  bubbles=[B('फिर भी मुझे चाय?', 960, 150, T('और फिर भी तुम मुझे'), E('चाय दे रहे हो') + .8)])
S(T('दादी मुस्कुराईं और बोलीं, कल्लू') - .2, mela_set, X(SHARDA, 760, G, .85, face=.4, mouth='smile', arms=('gesture', 'down'), talk=[sp('कल्लू, नुस्ख़ा तो', 'असली मसाला है ईमानदारी')]),
  X(KALLU, 1200, G, .9, face=-.4, eyes='wide', mouth='o', carry=hold_kulhad), X(CHINTU, 1450, G, .6, face=-.3, mouth='smile'),
  bubbles=[B('असली मसाला है ईमानदारी', 800, 330, T('असली मसाला है ईमानदारी'), E('असली मसाला है ईमानदारी') + 1.0)])
def honest_items(c, t):
    t0 = T('पूरा दूध, सही दाम')
    if t > t0: lota(c, 600, 900, 1.3, t)
    if t > T('सही दाम, और'): sign_board(c, 960, 840, '₹10', s=.9)
    if t > T('पीने वाले के लिए प्यार'):
        p = skia.Path(); x, y = 1330, 820; p.moveTo(x, y + 60); p.cubicTo(x - 110, y - 20, x - 50, y - 100, x, y - 40); p.cubicTo(x + 50, y - 100, x + 110, y - 20, x, y + 60); shape(c, p, '#E0405A', 5)
S(T('पूरा दूध, सही दाम') - .2, mela_set, after=many(honest_items, flash(T('पूरा दूध, सही दाम'), .3)), push=(1.0, 1.04))
S(T('मिनी बोली, और काका') - .2, mela_set, X(MINI, 960, 1250, 1.25, face=.1, mouth='smile', arms=('gesture', 'down'), talk=[sp('और काका, ज़्यादा', 'सही डालने से होती है')]), focus=(960, 600),
  bubbles=[B('ज़्यादा नहीं, सही डालो!', 960, 170, T('सही डालने से होती है') - .4, E('सही डालने से होती है') + .9)])
S(T('कल्लू ने सिर झुकाया') - .2, mela_set, X(KALLU, 1000, G, .9, face=-.3, eyes='half', mouth='smile', arms=('chin', 'down'), talk=[sp('आज से मेरी चाय', 'यही मसाला होगा')]),
  X(SHARDA, 650, G, .85, face=.4, mouth='smile'), X(MINI, 1300, G, .6, face=-.3, mouth='smile'), X(CHINTU, 1480, G, .6, face=-.3, mouth='smile'),
  bubbles=[B('आज से यही मसाला!', 1000, 330, T('आज से मेरी चाय'), E('यही मसाला होगा') + .8)])

# =================================================================== 6. the new tapri
S(CH('नई टपरी') + 1.4, tap(None), X(KALLU, 1500, G, .9, face=-.3, mouth='smile', arms=('gesture', 'down')), after=counter, push=(1.0, 1.06))
S(T('उस पर लिखा था, चाय') - .2, tap(None), X(KALLU, 1500, G, .9, face=-.3, mouth='smile', arms=('gesture', 'down')),
  after=many(counter, appear(T('उस पर लिखा था, चाय'), lambda c, t: sign_board(c, 1640, 470, 'चाय ₹10', sub='बुज़ुर्गों के लिए मुफ़्त', s=.62, col='#9FD88A')),
             flash(T('उस पर लिखा था, चाय'), .3)))
S(T('कल्लू ने सबसे पहला कुल्हड़') - .2, TAP10, X(KALLU, 1500, G, .9, face=-.3, mouth='smile', arms=('present', 'down'), carry=lambda c, x, y, s, t: hold_kulhad(c, x, y, s, t) if t < T('रामदीन काका को', 2) + .5 else None),
  X(RAMDIN, 950, G, .85, face=.4, mouth='smile', carry=lambda c, x, y, s, t: hold_kulhad_r(c, x, y, s, t) if t >= T('रामदीन काका को', 2) + .5 else None), after=counter)
S(T('काका बोले, अरे वाह कल्लू') - .2, TAP10, X(RAMDIN, 960, 1300, 1.5, face=0, eyes='closed', mouth='open', arms=('present', 'down'), talk=[sp('अरे वाह कल्लू', 'पूरा दूध है')],
  carry=lambda c, x, y, s, t: hold_kulhad_r(c, x, y, s, t)), focus=(960, 540),
  bubbles=[B('आज तो पूरा दूध है!', 960, 150, T('आज तो चाय में पूरा'), E('पूरा दूध है') + .8)])
S(T('और चिंटू मिनी के लिए') - .2, TAP10, X(KALLU, 1500, G, .9, face=-.3, mouth='smile', arms=('present', 'down')), X(CHINTU, 900, G, .6, face=.4, mouth='open', carry=hold_kulhad_r),
  X(MINI, 1060, G, .6, face=.4, mouth='open', carry=hold_kulhad_r), after=counter,
  bubbles=[B('गुड़ वाला गरम दूध!', 1000, 330, T('गुड़ वाला गरम दूध'), E('गुड़ वाला गरम दूध') + 1.0)])
S(T('धीरे धीरे गाँव के लोग') - .2, TAP10, X(KALLU, 1500, G, .9, face=-.3, mouth='open', arms=('present', 'down'), carry=hold_kulhad),
  *[X(sp_, x, G, s_, face=.4, mouth='smile', move=(T('धीरे धीरे गाँव के लोग') + d, T('धीरे धीरे गाँव के लोग') + d + 2.5, x - 900, x)) for sp_, x, s_, d in
    ((FARMER, 1000, .85, 0), (WOMAN, 780, .85, .3), (RAMDIN, 560, .85, .6), (GOLU, 380, .6, .9))], after=counter)
S(T('कोई अदरक वाली माँगता') - .2, TAP10, X(KALLU, 1500, G, .9, face=-.3, mouth='smile', arms=('present', 'down'), carry=hold_kulhad,
  talk=[sp('ध्यान से, गरम है')]), X(FARMER, 1000, G, .85, face=.4, mouth='open', talk=[sp('कोई अदरक वाली माँगता')]),
  X(WOMAN, 780, G, .85, face=.4, mouth='open', talk=[sp('कोई इलायची वाली')]), after=counter,
  bubbles=[B('ध्यान से, गरम है!', 1400, 300, T('ध्यान से, गरम है'), E('ध्यान से, गरम है') + 1.0)])
S(T('और चाँदी की केतली? दादी') - .2, TAP10, X(SHARDA, 950, G, .85, face=.4, mouth='smile', arms=('present', 'down'), talk=[sp('जो सबको प्यार से', 'असली चाय का राजा')],
  carry=lambda c, x, y, s, t: hold_ketli(c, x, y, s, t) if False else (ketli(c, x + 240 * s, y - 230 * s, .55, t, silver=True, steam=False) if t < T('दादी ने उसे कल्लू की') + 1.5 else None)),
  X(KALLU, 1500, G, .9, face=-.3, eyes='wide', mouth='o', sparkle=1),
  after=many(counter, appear(T('दादी ने उसे कल्लू की') + 1.5, lambda c, t: ketli(c, 1420, 740, .55, t, silver=True))),
  bubbles=[B('वही असली चाय का राजा!', 960, 300, T('वही असली चाय का राजा') - .4, E('वही असली चाय का राजा') + 1.0)])

# =================================================================== 7. lessons
S(CH('कहानी की सीख') + 1.4, TAP10, X(KALLU, 1500, G, .9, face=-.3, mouth='smile'), X(SHARDA, 650, G, .85, face=.3, mouth='smile'),
  X(CHINTU, 900, G, .6, face=.3, mouth='smile'), X(MINI, 1060, G, .6, face=.2, mouth='smile'), after=many(counter, lambda c, t: ketli(c, 1420, 740, .55, t, silver=True)))
S(T('इस कहानी की पहली सीख') - .2, tap(None), after=flies, push=(1.0, 1.12), focus=(600, 760))
S(T('दूसरी सीख') - .2, contest, after=lambda c, t: kallu_pot(c, t, True), push=(1.0, 1.2), focus=(640, 640))
S(T('और तीसरी सीख') - .2, aangan, X(SHARDA, 1000, G, .85, face=.2, mouth='smile', carry=hold_kulhad), X(RAMDIN, 700, G, .85, face=.3, mouth='smile', carry=hold_kulhad_r))
S(T('और हाँ, चूल्हा और गरम') - .2, aangan, X(SHARDA, 1150, G, .85, face=.4, mouth='smile', arms=('present', 'down')),
  X(CHINTU, 600, G, .6, face=.3, mouth='smile'), X(MINI, 780, G, .6, face=.3, mouth='smile'))
S(T('ये एक नई कहानी है') - .2, TAP10, X(CHINTU, 560, G, .6, face=.3, mouth='smile'), X(MINI, 720, G, .6, face=.3, mouth='smile'), X(SHARDA, 920, G, .85, face=.1, mouth='smile'),
  X(RAMDIN, 300, G, .85, face=.3, mouth='smile'), X(KALLU, 1500, G, .9, face=-.3, mouth='smile'), after=counter)
S(T('अब तुम बताओ') - .2, aangan, X(MINI, 960, 1250, 1.25, face=.1, arms=('present', 'down'), talk=[sp('अब तुम बताओ', 'ज़रूर बताना')]), push=(1.0, 1.05))
S(T('ऐसी ही और कहानियों') - .2, TAP10, X(KALLU, 1500, G, .9, face=-.3, mouth='smile', arms=('present', 'down'), carry=hold_kulhad),
  X(CHINTU, 900, G, .6, face=.3, mouth='smile'), X(MINI, 1060, G, .6, face=.2, mouth='smile'), after=many(counter, lambda c, t: ketli(c, 1420, 740, .55, t, silver=True)), push=(1.0, 1.04))


@doc.screen
def words(c, t):
    note(c, t, .5, T('पूरा मेला हँस पड़ा') - .3, 'एक नई कहानी')
    title_card(c, t, T('आज की कहानी है') + .6, CH('कल्लू की टपरी') - .2, 'आज की कहानी', 'लालची चायवाला')
    statement(c, t, T('और चुपके से दूध कम') + .2, T('कल्लू मन ही मन बोला') - .3, 'दूध कम, पानी ज़्यादा!', y=200, size=90)
    statement(c, t, T('गाँव के दूसरे छोर पर') + .3, T('दादी हर सुबह अपने') - .3, 'शारदा दादी, चिंटू और मिनी', y=200, size=80)
    statement(c, t, T('और कल्लू की टपरी? वहाँ') + .3, T('कल्लू ने ग़ुस्से में अपनी') - .3, 'बस दो मक्खियाँ!', y=200, size=96)
    statement(c, t, T('उसी शाम कल्लू चुपके से') + .3, T('अंदर दादी मिनी को') - .3, 'उसी शाम...', y=200, size=96)
    statement(c, t, T('तब जाकर उनकी साँस') + .2, T('अब बारी थी चिंटू और मिनी') - .3, 'उफ़्फ़!', y=200, size=110)
    statement(c, t, T('इस कहानी की पहली सीख') + .2, T('दूसरी सीख') - .3, 'लालच की कमाई नहीं टिकती', y=200, size=80)
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख') - .3, 'ज़्यादा नहीं, सही अच्छा है', y=200, size=80)
    statement(c, t, T('और तीसरी सीख') + .2, T('और हाँ, चूल्हा और गरम') - .3, 'सबसे अच्छा मसाला: ईमानदारी', y=200, size=76)
    statement(c, t, T('और हाँ, चूल्हा और गरम') + .2, T('ये एक नई कहानी है') - .3, 'चूल्हा और गरम केतली', sub='बड़ों का काम है', y=200, size=80)
    statement(c, t, T('अब तुम बताओ') + .3, T('ऐसी ही और कहानियों') - .3, 'तुम्हारी टपरी का नाम?', sub='मम्मी पापा को बताइए', y=200)
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी', y=200)


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('एक घूँट, और सरपंच'), T('तब जाकर उनकी साँस') + 1)],
                  hits=[T('आक्छीं') + .05, T('उसे मिलेगी चाँदी की'), T('सरपंच जी उछल पड़े'), T('आक्छीं', 2) + .05, T('चाँदी की केतली जाती है')],
                  drops=[(T('उसी शाम कल्लू चुपके से') - .2, T('उसी शाम कल्लू चुपके से') + 1.5)])
doc.render(6)
film.main()
