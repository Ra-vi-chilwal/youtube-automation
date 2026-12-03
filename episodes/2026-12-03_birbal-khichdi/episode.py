"""बीरबल की खिचड़ी — KAHANI (Akbar-Birbal folktale), full film (Hindi)."""
import sys, os
ENGINE = os.environ['CHS_ENGINE']   # set by: source .studio/env.sh
sys.path.insert(0, ENGINE)
from doc import *

film = Film(__file__, vo='vo.wav', words='words.json', mood='epic')
film.end_time += 12.0   # calm tail for the YouTube end screen (~17 s on one picture)
T = film.cue
D = os.path.dirname(os.path.abspath(__file__))
CH = film.chapter_at
MISSING = []
USED = []

def has(n): return os.path.exists(os.path.join(D, 'm2', n + '.jpg'))
def A(t, n, frm=(.5, .5, 1.0), to=(.5, .5, 1.12), portrait=None, alt=None):
    """painting shot; falls back to `alt` image if the first is missing. Returns the name actually used."""
    for name in (n, alt):
        if name and has(name):
            doc.art(t, f'm2/{name}.jpg', frm=frm, to=to, portrait=portrait); USED.append(name); return name
    MISSING.append(n); return None

IND = ParchmentMap(40, 4, 96, 44)
doc = Doc(film, chapter_map=(IND, 78, 26, .3), chapter_subs={
    'बादशाह और बीरबल': 'अकबर 1556 – 1605', 'फ़तेहपुर सीकरी का दरबार': 'सोलहवीं सदी', 'सर्दी की एक शर्त': 'एक लोककथा',
    'तालाब में एक रात': 'आधी रात', 'दीये का इल्ज़ाम': 'अगली सुबह', 'बीरबल की खिचड़ी': 'एक हांडी, एक सबक़',
    'इंसाफ़': 'बादशाह की भूल', 'कहानी की सीख': 'तीन सीख'})

def P(name, lon, lat, t0, until=None, size=34): return IND.place(name, lon, lat, t0, until, size=size)
AGRA, SIKRI, KALPI, DELHI = (78.01, 27.18), (77.66, 27.09), (79.75, 26.12), (77.21, 28.61)
MALANDARI = (72.55, 34.55)


# ------------------------------------------------ ink-and-wash drawings (objects/places only, no people)
def night_pond(c, t, u):
    """a cold pond at night; far away a palace with one lit window, its glow on the water"""
    s = 1 + .06 * ease(u); c.save(); c.translate(W / 2, H / 2); c.scale(s, s); c.translate(-W / 2, -H / 2)
    c.drawRect(skia.Rect(0, 0, W, H), fp('#1C2430'))
    wash(c, [(0, 0), (1920, 0), (1920, 560), (0, 600)], '#2C3848', 200, 40, 2)
    c.drawCircle(1580, 170, 46, fp('#E8E2CC', 210, blur=2)); c.drawCircle(1600, 160, 44, fp('#2A3646', 255, blur=1))
    r = random.Random(5)
    for k in range(60): c.drawCircle(r.uniform(0, 1920), r.uniform(0, 420), r.uniform(1, 2.4), fp('#E6E0D0', r.uniform(80, 200)))
    pal = [(980, 600), (980, 430), (1040, 430), (1040, 380), (1080, 340), (1120, 380), (1120, 430), (1300, 430), (1300, 390),
           (1330, 360), (1360, 390), (1360, 430), (1440, 430), (1440, 600)]
    wash(c, pal, '#10161F', 245, 3, 9); sketch(c, pal, 2.0, '#5A6678', 180, seed=11)
    flick = .85 + .15 * math.sin(t * 9) * math.sin(t * 3.7)
    c.drawCircle(1200, 470, 70, fp('#F2B44A', 90 * flick, blur=30)); c.drawRect(skia.Rect(1186, 452, 1214, 492), fp('#FFD27A', 235 * flick, blur=1))
    shore = [(0, 600), (600, 590), (1300, 605), (1920, 595)]
    wash(c, shore + [(1920, 1080), (0, 1080)], '#16202C', 255, 6, 3)
    for k in range(14):           # the lamp's reflection, broken by ripples
        y = 640 + k * 26; w_ = 40 + 10 * math.sin(t * 1.5 + k)
        c.drawRect(skia.Rect(1200 - w_ / 2 + 6 * math.sin(t + k), y, 1200 + w_ / 2 + 6 * math.sin(t + k), y + 8), fp('#F2B44A', (120 - k * 7) * flick, blur=4))
    for k in range(26):
        x = r.uniform(0, 1900); y = r.uniform(640, 1040)
        sketch(c, [(x + 10 * math.sin(t * .5 + k), y), (x + 90 + 10 * math.sin(t * .5 + k), y + 2)], 1.4, '#6E7F92', 130, 1, .8, seed=40 + k)
    for k in range(6):            # reeds at the near bank
        x = 120 + k * 40; sketch(c, [(x, 1080), (x + 20 * math.sin(t * .8 + k), 860 - k * 12)], 2.2, '#3A4652', 220, seed=70 + k)
    c.restore()

def khichdi_pot(c, t, u):
    """Birbal's courtyard: a small fire on the ground, a clay pot hung far above it on a tall bamboo"""
    s = 1.0 + .08 * ease(u); c.save(); c.translate(W / 2, H * .6); c.scale(s, s); c.translate(-W / 2, -H * .6)
    wash(c, [(0, 0), (1920, 0), (1920, 760), (0, 760)], '#E6D6B4', 70, 40, 1)
    ground = [(0, 860), (700, 850), (1300, 865), (1920, 850)]
    wash(c, ground + [(1920, 1080), (0, 1080)], '#B89A6E', 150, 10, 2); sketch(c, ground, 2.4, seed=3)
    wall = [(0, 860), (0, 420), (300, 420), (300, 860)]; wash(c, wall, '#C7A878', 120, 6, 4); sketch(c, wall, 2.2, seed=5)
    wall2 = [(1620, 860), (1620, 380), (1920, 380), (1920, 860)]; wash(c, wall2, '#C7A878', 120, 6, 6); sketch(c, wall2, 2.2, seed=7)
    # bamboo pole and the rope
    sketch(c, [(1180, 880), (1150, 150)], 7, '#5E4A2A', 240, seed=9); sketch(c, [(1150, 150), (900, 140)], 6, '#5E4A2A', 240, seed=10)
    for k in range(6): sketch(c, [(1172 - k * 5, 820 - k * 120), (1192 - k * 5, 816 - k * 120)], 2.4, SEPIA, 200, seed=20 + k)
    sw = 6 * math.sin(t * .9)
    sketch(c, [(900, 140), (900 + sw, 250)], 2.0, INK, 230, seed=12)
    pot = [(840 + sw, 262), (960 + sw, 262), (990 + sw, 320), (960 + sw, 380), (840 + sw, 380), (810 + sw, 320)]
    wash(c, pot, '#8E5A36', 220, 3, 14); sketch(c, pot, 2.8, seed=15, close=True)
    sketch(c, [(830 + sw, 262), (970 + sw, 262)], 4, INK, 230, seed=16)
    for k in range(4):            # no steam, just a few lazy flies' worth of nothing: the pot stays cold
        pass
    # the fire on the ground
    for k in range(9): sketch(c, [(820 + k * 18, 860), (880 + k * 6, 820)], 3, '#4A3420', 230, seed=30 + k)
    for k in range(7):
        ph = t * 6 + k * 1.3; hgt = 70 + 30 * math.sin(ph) + 10 * math.sin(ph * 2.3)
        x = 830 + k * 20; fl = [(x - 16, 850), (x + 3 * math.sin(ph), 850 - hgt), (x + 16, 850)]
        wash(c, fl, '#E07A2A' if k % 2 else '#F2B44A', 200, 3, 40 + k)
    c.drawCircle(890, 820, 120, fp('#F2B44A', 50, blur=40))
    # height marker: the gap between fire and pot
    a_ = min(1, max(0, (u - .25) * 3))
    if a_ > 0:
        sketch(c, [(700, 390), (700, 760)], 2, OXBLOOD, 220 * a_, seed=50)
        sketch(c, [(680, 410), (700, 388), (720, 410)], 2, OXBLOOD, 220 * a_, seed=51)
        sketch(c, [(680, 740), (700, 762), (720, 740)], 2, OXBLOOD, 220 * a_, seed=52)
    c.restore()


# ======================================================== cold open: the pond at night
doc.scene(0, night_pond)
A(T('उस पानी में, गले तक') - .2, 'river_ascetic', frm=(.5, .5, 1.0), to=(.5, .45, 1.1), portrait=.5, alt='vizier_king')
A(T('किनारे पर बादशाह के दो') - .2, 'courtier', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.32)
A(T('पर वो आदमी बाहर नहीं') - .2, 'diwali', frm=(.5, .5, 1.0), to=(.72, .55, 1.6))
A(T('उसे लगता है, बस सुबह') - .2, 'shiva_night', frm=(.5, .5, 1.0), to=(.6, .25, 1.4))
A(T('पर उसे नहीं पता') - .2, 'night_hunt', frm=(.3, .7, 1.4), to=(.28, .72, 1.9))
doc.scene(T('और फिर, इस ग़रीब का') - .2, khichdi_pot)
A(T('आज की कहानी है') - .2, 'birbal', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.32)

# ======================================================== 1. the emperor and Birbal
A(CH('बादशाह और बीरबल') + 1.4, 'akbar_court', frm=(.5, .5, 1.0), to=(.5, .45, 1.1), portrait=.5)
A(T('पर कहानी से पहले') - .2, 'akbar_court', frm=(.45, .35, 1.6), to=(.45, .32, 1.9))
A(T('अकबर और बीरबल, दोनों') - .2, 'akbar_lion', frm=(.5, .4, 1.0), to=(.5, .35, 1.08), portrait=.3)
A(T('जलालुद्दीन मुहम्मद अकबर') - .2, 'akbar_goshawk', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.3)
A(T('और बीरबल का असली नाम') - .2, 'birbal', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.32)
doc.map(T('उनका जन्म पंद्रह सौ') - .3, IND, [(T('उनका जन्म पंद्रह सौ') - .3, 79, 25.5, .7), (T('कालपी के पास'), 79, 26.5, 1.3)],
        layers=[P('दिल्ली', *DELHI, T('उनका जन्म पंद्रह सौ'), None), P('आगरा', *AGRA, T('उनका जन्म पंद्रह सौ') + .4, None),
                P('कालपी', *KALPI, T('कालपी के पास') - .3, None, 44)])
A(T('वो एक ब्राह्मण कवि थे') - .2, 'sansar_court', frm=(.5, .5, 1.0), to=(.5, .45, 1.15))
A(T('अकबर ने उन्हें बीरबल नाम') - .2, 'birbal', frm=(.5, .2, 1.5), to=(.5, .18, 1.8))
A(T('वो बादशाह के सबसे क़रीबी') - .2, 'akbar_goshawk', frm=(.5, .5, 1.3), to=(.5, .45, 1.55))
A(T('पर जो किस्से आज हम') - .2, 'vizier_king', frm=(.5, .5, 1.0), to=(.5, .55, 1.15), portrait=.5)
A(T('इतिहासकार इन्हें लोककथाएँ') - .2, 'cooks', frm=(.5, .35, 1.1), to=(.5, .3, 1.35))
A(T('तो आज की कहानी भी') - .2, 'birbal', frm=(.5, .45, 1.0), to=(.5, .4, 1.12), portrait=.32)

# ======================================================== 2. the court at Fatehpur Sikri
A(CH('फ़तेहपुर सीकरी का दरबार') + 1.4, 'fs_panch', frm=(.5, .5, 1.0), to=(.5, .45, 1.15))
doc.map(T('आगरा से कुछ कोस') - .3, IND, [(T('आगरा से कुछ कोस') - .3, 78.5, 26.8, 1.3), (T('फ़तेहपुर सीकरी.'), 77.9, 27.1, 3.0)],
        layers=[P('आगरा', *AGRA, T('आगरा से कुछ कोस'), None, 44), P('फ़तेहपुर सीकरी', SIKRI[0], SIKRI[1], T('फ़तेहपुर सीकरी.') - .3, None, 44),
                IND.route([AGRA, SIKRI], T('फ़तेहपुर सीकरी.') - .2, 1.4, OXBLOOD)])
A(T('ऊँचे दरवाज़े') - .2, 'diwan_khas', frm=(.5, .5, 1.0), to=(.55, .45, 1.18))
A(T('कहते हैं कि इसी महल') - .2, 'beerbul_bourne', frm=(.5, .5, 1.0), to=(.5, .45, 1.15))
A(T('आज भी उस इमारत') - .2, 'beerbul_dpla', frm=(.5, .45, 1.15), to=(.5, .45, 1.0))
A(T('दरबार में बड़े बड़े विद्वान') - .2, 'circumcision', frm=(.5, .4, 1.6), to=(.5, .45, 1.9))
A(T('और इन सबके बीच, बीरबल') - .2, 'birbal', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.32)
A(T('बीरबल के पास न तलवार') - .2, 'humayun', frm=(.5, .5, 1.4), to=(.5, .45, 1.7))
A(T('उनके पास था बस एक') - .2, 'birbal', frm=(.5, .2, 1.4), to=(.5, .18, 1.7))
A(T('जब भी दरबार में कोई') - .2, 'akbar_court', frm=(.5, .55, 1.5), to=(.5, .5, 1.8))
A(T('और बीरबल हर बार') - .2, 'anup_receives', frm=(.5, .5, 1.0), to=(.55, .5, 1.2), portrait=.5)

# ======================================================== 3. a winter wager
A(CH('सर्दी की एक शर्त') + 1.4, 'taj_daniell', frm=(.9, .55, 2.8), to=(.88, .58, 3.0))
A(T('एक सुबह बादशाह अकबर') - .2, 'diwan_khas', frm=(.6, .3, 1.3), to=(.6, .3, 1.55))
A(T('उन्होंने तालाब के ठंडे') - .2, 'taj_daniell', frm=(.88, .8, 3.0), to=(.86, .82, 3.3))
A(T('उन्होंने दरबारियों से पूछा') - .2, 'akbar_goshawk', frm=(.5, .45, 1.0), to=(.5, .4, 1.1), portrait=.3)
A(T('एक दरबारी बोला') - .2, 'courtier', frm=(.5, .4, 1.0), to=(.5, .3, 1.15), portrait=.32)
A(T('बीरबल ने कहा') - .2, 'birbal', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.32)
A(T('बादशाह को ये बात जँच') - .2, 'akbar_court', frm=(.5, .5, 1.2), to=(.5, .45, 1.4))
A(T('कई दिन तक कोई नहीं') - .2, 'fs_panch', frm=(.5, .5, 1.2), to=(.5, .5, 1.0))
A(T('फिर एक दिन, एक दुबला') - .2, 'river_ascetic', frm=(.5, .5, 1.0), to=(.5, .45, 1.1), portrait=.5, alt='vizier_king')
A(T('उसने हाथ जोड़कर कहा') - .2, 'darwish_king', frm=(.5, .6, 1.2), to=(.5, .62, 1.45), alt='anup_receives')

# ======================================================== 4. a night in the pond
doc.scene(CH('तालाब में एक रात') + 1.4, night_pond)
A(T('किनारे पर दो सिपाही बैठे') - .2, 'courtier', frm=(.5, .5, 1.2), to=(.5, .55, 1.0), portrait=.32)
A(T('घंटे बीतने लगे') - .2, 'night_palaces', frm=(.5, .5, 1.0), to=(.5, .45, 1.15), alt='night_terrace')
A(T('तब उसने दूर, महल की') - .2, 'diwali', frm=(.72, .5, 1.4), to=(.72, .5, 1.8))
doc.scene(T('उसने अपनी नज़र उसी') - .2, night_pond)
A(T('रात कटती गई') - .2, 'night_terrace', frm=(.5, .4, 1.0), to=(.5, .35, 1.15), portrait=.5)
A(T('और आख़िर में, पूरब में') - .2, 'taj_daniell', frm=(.15, .3, 2.4), to=(.2, .35, 2.1))
A(T('वो आदमी काँपता हुआ') - .2, 'river_ascetic', frm=(.5, .6, 1.4), to=(.5, .55, 1.6), alt='vizier_king')

# ======================================================== 5. the lamp is blamed
A(CH('दीये का इल्ज़ाम') + 1.4, 'akbar_court', frm=(.5, .5, 1.0), to=(.5, .5, 1.1), portrait=.5)
A(T('बादशाह हैरान थे') - .2, 'akbar_lion', frm=(.5, .3, 1.0), to=(.5, .27, 1.1), portrait=.3)
A(T('आदमी ने भोलेपन से') - .2, 'diwali', frm=(.75, .45, 1.5), to=(.75, .45, 1.8))
A(T('बस. इतना सुनना था') - .2, 'courtier', frm=(.5, .3, 1.2), to=(.5, .25, 1.4))
A(T('कुछ और दरबारियों ने भी') - .2, 'sansar_court', frm=(.3, .5, 1.3), to=(.4, .5, 1.5))
A(T('बादशाह ने एक पल सोचा') - .2, 'akbar_aged', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.3)
A(T('उस ग़रीब का चेहरा') - .2, 'river_ascetic', frm=(.5, .35, 1.9), to=(.5, .33, 2.2), alt='vizier_king')
A(T('दरबार में बीरबल भी') - .2, 'birbal', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.32)
A(T('पर उनकी आँखों में') - .2, 'birbal', frm=(.55, .17, 1.8), to=(.55, .16, 2.2))

# ======================================================== 6. Birbal's khichdi
A(CH('बीरबल की खिचड़ी') + 1.4, 'beerbul_bourne', frm=(.5, .5, 1.0), to=(.5, .5, 1.12))
A(T('बादशाह ने पूछा, बीरबल') - .2, 'akbar_goshawk', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.3)
A(T('एक सेवक भेजा गया') - .2, 'anup_receives', frm=(.5, .5, 1.1), to=(.5, .5, 1.3))
A(T('दोपहर हो गई') - .2, 'beerbul_dpla', frm=(.5, .45, 1.0), to=(.5, .45, 1.15))
A(T('दूसरा सेवक गया') - .2, 'anup_receives', frm=(.4, .4, 1.4), to=(.4, .4, 1.6))
A(T('अब बादशाह को बेचैनी') - .2, 'akbar_lion', frm=(.5, .25, 1.5), to=(.5, .22, 1.8))
A(T('वो ख़ुद उठे') - .2, 'akbar_horse', frm=(.4, .45, 1.6), to=(.4, .42, 1.9))
A(T('और वहाँ उन्होंने जो देखा') - .2, 'beerbul_bourne', frm=(.5, .6, 1.4), to=(.5, .6, 1.7))
doc.scene(T('आँगन में, ज़मीन पर') - .2, khichdi_pot)
A(T('और नीचे बीरबल आराम से') - .2, 'birbal', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.32)
A(T('बादशाह हँस पड़े') - .2, 'akbar_court', frm=(.45, .35, 1.6), to=(.45, .35, 1.9))
A(T('बीरबल ने बड़े आराम से') - .2, 'birbal', frm=(.5, .2, 1.5), to=(.5, .18, 1.8))
doc.scene(T('जहाँपनाह, अगर महल का') - .2, khichdi_pot)

# ======================================================== 7. justice
A(CH('इंसाफ़') + 1.4, 'akbar_aged', frm=(.5, .35, 1.0), to=(.5, .3, 1.1), portrait=.3)
A(T('जिस दीये की बात पर') - .2, 'diwali', frm=(.72, .5, 1.6), to=(.72, .5, 1.3))
A(T('अकबर ने अपनी ग़लती') - .2, 'akbar_goshawk', frm=(.5, .35, 1.3), to=(.5, .3, 1.55))
A(T('उसी दिन उस ग़रीब') - .2, 'vizier_king', frm=(.5, .35, 1.0), to=(.5, .3, 1.2), portrait=.5)
A(T('कहानी के कुछ रूपों में') - .2, 'circumcision', frm=(.5, .45, 1.2), to=(.5, .45, 1.5))
A(T('और बीरबल? उन्होंने') - .2, 'birbal', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.32)
A(T('ये किस्सा कई अलग') - .2, 'cooks', frm=(.5, .8, 1.3), to=(.5, .8, 1.6))

# ======================================================== 8. the lessons
A(CH('कहानी की सीख') + 1.4, 'akbar_court', frm=(.5, .5, 1.3), to=(.5, .5, 1.1))
A(T('पहली सीख') - .2, 'river_ascetic', frm=(.5, .5, 1.0), to=(.5, .45, 1.1), portrait=.5, alt='vizier_king')
A(T('दूसरी सीख') - .2, 'birbal', frm=(.5, .4, 1.0), to=(.5, .35, 1.1), portrait=.32)
A(T('और तीसरी सीख, अकबर की') - .2, 'akbar_lion', frm=(.5, .4, 1.0), to=(.5, .35, 1.08), portrait=.3)
doc.map(T('बीरबल की असली ज़िंदगी') - .3, IND, [(T('बीरबल की असली ज़िंदगी') - .3, 76, 30, .8), (T('उत्तर पश्चिम की पहाड़ियों'), 74.5, 31.0, .75)],
        layers=[P('आगरा', *AGRA, T('बीरबल की असली ज़िंदगी'), None, 40), P('मलंदरी दर्रा', *MALANDARI, T('उत्तर पश्चिम की पहाड़ियों') - .2, None, 40),
                IND.route([AGRA, DELHI, (74.3, 31.5), (73.0, 33.7), MALANDARI], T('उत्तर पश्चिम की पहाड़ियों') - .3, 2.5, OXBLOOD)])
A(T('कहते हैं कि अकबर ने उनके') - .2, 'akbar_aged', frm=(.5, .3, 1.2), to=(.5, .27, 1.45))
A(T('पर बीरबल की अक़्ल') - .2, 'beerbul_bourne', frm=(.5, .5, 1.0), to=(.5, .45, 1.12))
A(T('तो अब तुम बताओ') - .2, 'diwali', frm=(.5, .5, 1.0), to=(.5, .5, 1.12))
A(T('कमेंट में ज़रूर') - .2, 'birbal', frm=(.5, .4, 1.0), to=(.5, .4, 1.15), portrait=.32)
A(T('ऐसी ही और कहानियों') - .2, 'beerbul_dpla', frm=(.5, .5, 1.0), to=(.5, .48, 1.1))


@doc.screen
def words(c, t):
    # cold open
    note(c, t, .5, T('उस पानी में, गले तक') - .3, 'एक लोककथा')
    statement(c, t, T('महल के पास एक तालाब') + .2, T('उस पानी में, गले तक') - .4, 'आधी रात', sub='बर्फ़ जैसा ठंडा पानी')
    caption(c, t, T('उस पानी में, गले तक') + .3, T('किनारे पर बादशाह के दो') - .4, 'पानी के किनारे एक दुबला-पतला आदमी', 'Jain Ascetic Walking Along a Riverbank, Mughal, c. 1600 · Cleveland Museum of Art, CC0')
    caption(c, t, T('किनारे पर बादशाह के दो') + .3, T('पर वो आदमी बाहर नहीं') - .4, 'एक मुग़ल दरबारी', 'Mughal, c. 1575 · Cleveland Museum of Art, CC0')
    caption(c, t, T('पर वो आदमी बाहर नहीं') + .3, T('उसे लगता है, बस सुबह') - .4, 'रात में जलते दीये', 'Royal Women Celebrating Diwali, c. 1760 · Cleveland Museum of Art, CC0')
    caption(c, t, T('उसे लगता है, बस सुबह') + .3, T('पर उसे नहीं पता') - .4, 'चाँदनी रात', 'A Night Scene of Shiva Puja, c. 1760–70 · Cleveland Museum of Art, CC0')
    caption(c, t, T('पर उसे नहीं पता') + .3, T('और फिर, इस ग़रीब का') - .4, 'रात का शिकार, लालटेन की रोशनी में', 'Mewar, c. 1735–40 · Cleveland Museum of Art, CC0')
    statement(c, t, T('एक हांडी खिचड़ी से') - .1, T('आज की कहानी है') - .3, 'एक हांडी खिचड़ी')
    title_card(c, t, T('आज की कहानी है') + .6, CH('बादशाह और बीरबल') - .2, 'आज की कहानी', 'बीरबल की खिचड़ी')
    # 1
    caption(c, t, CH('बादशाह और बीरबल') + 1.8, T('पर कहानी से पहले') - .4, 'अकबर का दरबार, अकबरनामा', 'Basawan, c. 1590–95 · public domain', 'किस्सा लोककथा है')
    name_card(c, t, T('अकबर और बीरबल, दोनों') + .3, T('जलालुद्दीन मुहम्मद अकबर') - .5, 'बादशाह', 'अकबर', 'मुग़ल बादशाह', 'Govardhan, c. 1630 · public domain', x=1000)
    name_card(c, t, T('जलालुद्दीन मुहम्मद अकबर') + .3, T('और बीरबल का असली नाम') - .5, 'जलालुद्दीन मुहम्मद', 'अकबर', 'राज: 1556 – 1605', 'Akbar and Jahangir, c. 1602–4 · Cleveland Museum of Art, CC0', x=1000)
    name_card(c, t, T('और बीरबल का असली नाम') + .3, T('उनका जन्म पंद्रह सौ') - .5, 'राजा', 'बीरबल', 'असली नाम: महेश दास', 'Mughal portrait · public domain', x=1000)
    year_title(c, t, T('उनका जन्म पंद्रह सौ') - .1, T('वो एक ब्राह्मण कवि थे') - .4, 1528, 'कालपी के पास')
    caption(c, t, T('वो एक ब्राह्मण कवि थे') + .3, T('अकबर ने उन्हें बीरबल नाम') - .4, 'एक राजदरबार (कांगड़ा)', 'Raja Sansar Chand and courtiers, c. 1783 · Cleveland Museum of Art, CC0')
    statement(c, t, T('अकबर ने उन्हें बीरबल नाम') + .3, T('वो बादशाह के सबसे क़रीबी') - .3, 'महेश दास से राजा बीरबल')
    note(c, t, T('पर जो किस्से आज हम'), T('तो आज की कहानी भी') - .3, 'इतिहास नहीं, लोककथा')
    caption(c, t, T('पर जो किस्से आज हम') + .3, T('इतिहासकार इन्हें लोककथाएँ') - .4, 'कहानियों की किताब, तूती-नामा', 'Mughal, c. 1560 · Cleveland Museum of Art, CC0')
    caption(c, t, T('इतिहासकार इन्हें लोककथाएँ') + .3, T('तो आज की कहानी भी') - .4, 'तूती-नामा का एक पन्ना', 'Mughal, c. 1560 · Cleveland Museum of Art, CC0')
    # 2
    caption(c, t, CH('फ़तेहपुर सीकरी का दरबार') + 1.8, T('आगरा से कुछ कोस') - .4, 'फ़तेहपुर सीकरी, पंच महल', 'Photo: Diego Delso, CC BY-SA 3.0')
    caption(c, t, T('ऊँचे दरवाज़े') + .3, T('कहते हैं कि इसी महल') - .4, 'फ़तेहपुर सीकरी, दीवान-ए-ख़ास', 'Photo: Clément Bardot, CC BY-SA 4.0')
    caption(c, t, T('कहते हैं कि इसी महल') + .3, T('आज भी उस इमारत') - .4, 'बीरबल का महल, फ़तेहपुर सीकरी', 'Samuel Bourne, c. 1870 · public domain')
    note(c, t, T('आज भी उस इमारत'), T('दरबार में बड़े बड़े विद्वान') - .3, 'इतिहासकारों को शक')
    caption(c, t, T('दरबार में बड़े बड़े विद्वान') + .3, T('और इन सबके बीच, बीरबल') - .4, 'अकबर के दरबार में एक जश्न, अकबरनामा', 'Dharam Das, c. 1602–3 · Cleveland Museum of Art, CC0')
    caption(c, t, T('बीरबल के पास न तलवार') + .3, T('उनके पास था बस एक') - .4, 'जंग का एक दृश्य, अकबरनामा', 'c. 1590 · Cleveland Museum of Art, CC0')
    statement(c, t, T('उनकी अक़्ल.') - .1, T('जब भी दरबार में कोई') - .3, 'हथियार: अक़्ल')
    statement(c, t, T('बीरबल, तुम क्या कहते') - .1, T('और बीरबल हर बार') - .3, '"बीरबल, तुम क्या कहते हो?"', size=80)
    caption(c, t, T('और बीरबल हर बार') + .3, CH('सर्दी की एक शर्त') - .3, 'राजा के सामने एक दरबारी', 'Ruknuddin, Bikaner, c. 1690 · Cleveland Museum of Art, CC0')
    # 3
    caption(c, t, CH('सर्दी की एक शर्त') + 1.8, T('एक सुबह बादशाह अकबर') - .4, 'आगरा में यमुना का किनारा', 'Thomas Daniell (18वीं सदी) · public domain')
    statement(c, t, T('क्या कोई आदमी इतने') - .1, T('एक दरबारी बोला') - .3, '"पूरी रात, ठंडे पानी में?"', size=84)
    statement(c, t, T('जो आदमी पूरी रात इस') - .1, T('कई दिन तक कोई नहीं') - .3, 'शर्त: पूरी रात पानी में', sub='इनाम: शाही ख़ज़ाने से')
    caption(c, t, T('फिर एक दिन, एक दुबला') + .3, T('उसने हाथ जोड़कर कहा') - .4, 'एक दुबला-पतला आदमी (जैन साधु का चित्र)', 'Mughal, c. 1600 · Cleveland Museum of Art, CC0')
    caption(c, t, T('उसने हाथ जोड़कर कहा') + .3, CH('तालाब में एक रात') - .3, 'राजा के सामने एक फ़क़ीर, तूती-नामा', 'Mughal, c. 1560 · Cleveland Museum of Art, CC0')
    # 4
    caption(c, t, T('किनारे पर दो सिपाही बैठे') + .3, T('घंटे बीतने लगे') - .4, 'एक मुग़ल दरबारी', 'Mughal, c. 1575 · Cleveland Museum of Art, CC0')
    caption(c, t, T('तब उसने दूर, महल की') + .3, T('उसने अपनी नज़र उसी') - .4, 'महल में जलते दीये', 'c. 1760 · Cleveland Museum of Art, CC0')
    statement(c, t, T('एक पहर, दो पहर') - .1, T('और आख़िर में, पूरब में') - .3, 'एक पहर · दो पहर · तीन पहर', size=84)
    statement(c, t, T('उसने शर्त पूरी कर दी') - .1, CH('दीये का इल्ज़ाम') - .3, 'शर्त पूरी')
    # 5
    caption(c, t, CH('दीये का इल्ज़ाम') + 1.8, T('बादशाह हैरान थे') - .4, 'अकबर का दरबार, अकबरनामा', 'Basawan, c. 1590–95 · public domain')
    statement(c, t, T('उसी के सहारे रात कट') - .1, T('बस. इतना सुनना था') - .3, '"एक दीये के सहारे"', size=90)
    statement(c, t, T('जहाँपनाह, ये तो धोखा') - .1, T('कुछ और दरबारियों ने भी') - .3, '"ये तो धोखा है!"')
    statement(c, t, T('इसे इनाम नहीं मिलेगा') - .1, T('उस ग़रीब का चेहरा') - .3, 'इनाम रद्द')
    caption(c, t, T('बादशाह ने एक पल सोचा') + .3, T('इसे इनाम नहीं मिलेगा') - .4, 'बूढ़े अकबर का चित्र', 'c. 1640–50 · Cleveland Museum of Art, CC0')
    # 6
    caption(c, t, CH('बीरबल की खिचड़ी') + 1.8, T('बादशाह ने पूछा, बीरबल') - .4, 'बीरबल का महल', 'Samuel Bourne, c. 1870 · public domain')
    statement(c, t, T('खिचड़ी पक रही है, पकते') - .1, T('दोपहर हो गई') - .3, '"खिचड़ी पक रही है"')
    statement(c, t, T('फिर वही जवाब') - .1, T('अब बादशाह को बेचैनी') - .3, '"खिचड़ी पक रही है"', sub='फिर से')
    caption(c, t, T('वो ख़ुद उठे') + .3, T('और वहाँ उन्होंने जो देखा') - .4, 'घोड़े पर सवार होते अकबर, अकबरनामा', 'attr. Sur Das Gujarati · Cleveland Museum of Art, CC0')
    caption(c, t, T('आँगन में, ज़मीन पर') + .3, T('और नीचे बीरबल आराम से') - .4, 'बीरबल की खिचड़ी', 'स्याही-चित्र (इस वीडियो के लिए बनाया गया)')
    statement(c, t, T('ये खिचड़ी कभी नहीं') - .1, T('बीरबल ने बड़े आराम से') - .3, '"ये कभी नहीं पकेगी!"')
    statement(c, t, T('जहाँपनाह, अगर महल का') + .2, CH('इंसाफ़') - .3, 'दीया गर्मी दे सकता है?', size=90, sub='तो ये खिचड़ी भी पकेगी')
    # 7
    statement(c, t, T('अकबर ने अपनी ग़लती') + .2, T('उसी दिन उस ग़रीब') - .3, 'बादशाह ने ग़लती मानी')
    statement(c, t, T('और उसे उसका पूरा') - .1, T('कहानी के कुछ रूपों में') - .3, 'पूरा इनाम')
    note(c, t, T('कहानी के कुछ रूपों में'), T('और बीरबल? उन्होंने') - .3, 'कहानी के अलग रूप')
    caption(c, t, T('कहानी के कुछ रूपों में') + .3, T('और बीरबल? उन्होंने') - .4, 'अकबर के दरबार में जश्न, अकबरनामा', 'Dharam Das, c. 1602–3 · Cleveland Museum of Art, CC0')
    # 8
    statement(c, t, T('पहली सीख') + .2, T('दूसरी सीख') - .3, 'फ़ैसले से पहले', sub='दूसरे की जगह खड़े होकर सोचो')
    statement(c, t, T('दूसरी सीख') + .2, T('और तीसरी सीख, अकबर की') - .3, 'बहस नहीं, एक तस्वीर', size=90)
    statement(c, t, T('और तीसरी सीख, अकबर की') + .2, T('बीरबल की असली ज़िंदगी') - .3, 'ग़लती मानना', sub='बड़प्पन है')
    year_title(c, t, T('बीरबल की असली ज़िंदगी') - .1, T('पर बीरबल की अक़्ल') - .3, 1586, 'मलंदरी दर्रे की जंग')
    statement(c, t, T('तो अब तुम बताओ') + .3, T('कमेंट में ज़रूर') + 1.5, 'आप क्या करते?', sub='कमेंट में बताइए')
    statement(c, t, T('ऐसी ही और कहानियों') + .2, film.end_time, 'सब्सक्राइब करें', sub='किस्सा-कोठरी')


def USED_AT(name): return name in USED


film.music = dict(calm=[(0, T('आज की कहानी है'))],
                  pulse=[(T('घंटे बीतने लगे'), T('और आख़िर में, पूरब में')), (T('वो ख़ुद उठे'), T('आँगन में, ज़मीन पर'))],
                  hits=[T('एक हांडी खिचड़ी से') + .1, T('इसे इनाम नहीं मिलेगा') + .1, T('आँगन में, ज़मीन पर') + .1],
                  drops=[(T('जहाँपनाह, अगर महल का') - .2, T('ये खिचड़ी भी ज़रूर') + 2.0)])
doc.render(6)
if MISSING: print('MISSING images:', sorted(set(MISSING)))
film.main()
