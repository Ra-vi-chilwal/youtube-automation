"""Short (its own complete mini-tale, same अकबर-बीरबल series): बैंगन की तारीफ़ — Birbal praises the brinjal, then runs it down a week later:
"मैं आपका नौकर हूँ, बैंगन का नहीं!". Hook format of the day (daily_style): the character speaks to the viewer first (Birbal to camera).
Instagram-safe: feet on GS, everything inside the central square. Ends with the pull line + end card to today's video (कुएँ का पानी किसका?)."""
import sys, os, math, random
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from doc import text as dtext, SERIF
from cartoon import _grad
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', voice='kk3', style='pill', speed=1.1, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
def talk(t, a, b=None): return sh.talking(t, a, b)
def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=1.2):
    if t0 <= t <= t0 + dur:
        k = min(1, (t - t0) / .18); dtext(c, txt, x, y, size * (.6 + .4 * k), SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def bulb(c, t, x, y):
    c.drawCircle(x, y, 50, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=24)); circ(c, x, y, 28, '#FFF2A0', 3); rect(c, x - 12, y + 26, x + 12, y + 44, '#9A9AA8', 2.5, r=3)
def qm(c, t, x, y, col='#3A7EC8'):
    for k in range(3): a = t * 1.8 + k * 2.1; dtext(c, '?', x + 110 * math.cos(a), y + 40 * math.sin(a), 90, SERIF, col, 'center', 240, wght=700)

TX = 1510                                   # the throne in darbar()
def court(c, t): darbar(c, t)
def meal(c, t, x=960, n=1, empty=False, push=0.0):
    small_table(c, x + push, GS, .8); thali(c, x + push, GS - 200 * .8 - 20, .7, t, n=n, empty=empty)
def akbar(c, t, x=960, s=.72, **kw): actor(c, x, GS, s, AKBAR, t, **kw)
def birbal(c, t, x=960, s=.72, **kw): actor(c, x, GS, s, BIRBAL, t, **kw)
def big_b(c, t, x, y, s, **kw): baingan(c, x, y + 10 * math.sin(t * 2.2), s, t, **kw)
def day_card(c, t, word, k, x=960):
    x = 1080; rect(c, x - 140, 370, x + 140, 460, '#FFFDF6', 5, r=20); dtext(c, word, x, 435, 62, SERIF, '#B3262A', 'center', 255, wght=700)

def s1(c, t):     # hook: Birbal to camera, crowned brinjal beside him
    court(c, t); birbal(c, t, 900, 1.0, face=.1, mouth=None, talk=talk(t, 'नमस्ते बच्चो', 'मैं बीरबल'), arms=('down', 'gesture'))
    big_b(c, t, 1150, 520, .9, crown=True, face=True)
def s2(c, t):
    court(c, t); birbal(c, t, 860, 1.0, face=.2, mouth=None, talk=talk(t, 'आज मैं तुम्हें', 'और बुराई भी'), arms=('chin', 'down'))
    big_b(c, t, 1140, 560, .8, face=True, sad=t > T('और बुराई भी'))
    pop(c, t, T('तारीफ़ भी की') - .1, 'तारीफ़!', 1050, 400, 90, '#2E8A3E', 1.5); pop(c, t, T('और बुराई भी') - .1, 'बुराई!', 1050, 400, 90, '#D94F4A', 1.6)
def s3(c, t):     # one day, Akbar's lunch
    court(c, t); akbar(c, t, 960, .72, face=.2, mouth='smile', eyes='wide'); meal(c, t, 1120)
def s4(c, t):
    court(c, t); akbar(c, t, 880, .9, face=.2, eyes='closed', mouth=None, talk=talk(t, 'वाह बीरबल', 'कमाल की सब्ज़ी है'), arms=('down', 'chin'))
    big_b(c, t, 1120, 560, .55, rot=60, bharva=True); pop(c, t, T('वाह बीरबल'), 'वाह!', 1080, 400, 100, '#2E8A3E', 1.4)
def s5(c, t):
    court(c, t); birbal(c, t, 880, .9, face=.2, mouth=None, talk=talk(t, 'मैंने झट से कहा', 'जी जहाँपनाह'), arms=('down', 'present'))
    akbar(c, t, 1180, .7, face=-.4, mouth='smile')
def s6(c, t):     # wow: king of vegetables
    court(c, t); magic_burst(c, t, T('बैंगन तो सब्ज़ियों का राजा') + .2, 960, 560, 1.6, 600, '#FFE08A')
    big_b(c, t, 960, 600, 1.4, crown=t > T('सब्ज़ियों का राजा') + .1, face=True); sparkles_around(c, t, 960, 520, 220, 220, 10, '#FFF6C8', 16, 3)
    pop(c, t, T('सब्ज़ियों का राजा'), 'राजा!', 960, 800, 110, '#C88A10', 1.6)
def s7(c, t):
    court(c, t); birbal(c, t, 800, .8, face=.4, mouth=None, talk=talk(t, 'देखिए, इसके सिर', 'हरा ताज भी है'), arms=('down', 'present'))
    big_b(c, t, 1110, 560, .85, crown=True, face=True)
def s8(c, t):
    court(c, t); akbar(c, t, 960, .95, face=0, eyes='closed', mouth='open', arms=('hat', 'hat'))
    for k in range(3): heart_icon(c, 960 + 160 * math.cos(t + k * 2.1), 330 + 30 * math.sin(t * 1.5 + k), .9)
def s9(c, t):
    court(c, t); akbar(c, t, 900, .95, face=.2, mouth=None, brow=1, talk=talk(t, 'आज से रोज़', 'बैंगन बनेगा'), arms=('down', 'gesture'))
    pop(c, t, T('बैंगन बनेगा') - .2, 'रोज़!', 1150, 400, 100, '#7A3E8E', 1.6)
DAYS = [('सोमवार', 'सोमवार बैंगन', 'smile', 'dot'), ('मंगलवार', 'मंगलवार बैंगन', 'flat', 'half'), ('बुधवार', 'बुधवार बैंगन', 'flat', 'half')]
def day_scene(i):
    w, ph, m, e = DAYS[i]
    def f(c, t):
        court(c, t); akbar(c, t, 830, .72, face=.3, mouth=m, eyes=e, brow_tilt=i * .5); meal(c, t, 1100, n=1 + i); day_card(c, t, w, i)
    return f
def rain(c, t):   # seven days of brinjal
    court(c, t); akbar(c, t, 960, .8, face=0, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'))
    r = random.Random(4); t0 = T('पूरे सात दिन')
    for k in range(16):
        d = r.uniform(0, 1.6); u = t - t0 - d
        if u > 0: baingan(c, 960 + r.uniform(-260, 260), min(820, -100 + 700 * u * u + 200 * u), .35, t, rot=r.uniform(-60, 60))
    pop(c, t, t0 + .3, '७ दिन!', 960, 800, 120, '#7A3E8E', 2.4)
def push_plate(c, t):
    court(c, t); t0 = T('थाली सरका दी'); k = ease(K(t, t0 - .2, .6))
    akbar(c, t, 820, .78, face=.3, mouth='flat', eyes='half', brow=1, arms=('down', 'push' if k > 0 else 'down')); meal(c, t, 1080, n=1, push=160 * k)
    pop(c, t, t0 + .2, 'सर्र!', 1120, 430, 90, '#D94F4A', 1.2)
def bas(c, t):
    court(c, t); akbar(c, t, 900, .95, face=.2, mouth=None, brow=1, talk=talk(t, 'बस! बैंगन बेकार', 'सब्ज़ी है, बीरबल'), arms=('gesture', 'down'))
    big_b(c, t, 1150, 600, .55, face=True, sad=True)
def birbal_yes(c, t):
    court(c, t); birbal(c, t, 880, .9, face=.2, mouth=None, talk=talk(t, 'मैंने तुरंत कहा', 'बिल्कुल जहाँपनाह'), arms=('down', 'present'))
    akbar(c, t, 1180, .7, face=-.4, eyes='half', mouth='flat')
def besvad(c, t):
    court(c, t); t0 = T('बेस्वाद और बेकार'); k = K(t, t0, .8)
    big_b(c, t, 960, 600, 1.3, face=True, sad=True)
    if k < 1: baingan(c, 960, 600, 1.3, t, crown=False)
    c.save(); c.translate(960 + 260 * ease(k), 420 + 380 * k * k); c.rotate(140 * k)
    poly(c, [(-80, 20), (-80, -40), (-40, -10), (0, -60), (40, -10), (80, -40), (80, 20)], '#F2C84A', 4); c.restore()
    pop(c, t, t0 + .2, 'बेस्वाद!', 960, 820, 100, '#D94F4A', 1.6)
def begun(c, t):  # the pun: बैंगन = बे-गुन
    court(c, t); birbal(c, t, 800, .8, face=.4, eyes='half', mouth='smirk', arms=('chin', 'down')); big_b(c, t, 1120, 650, .6, face=True, sad=True)
    t0 = T('बे गुन'); a = min(1, max(0, (t - t0 + .2) / .3))
    if a > 0:
        rect(c, 940, 370, 1230, 470, '#FFFDF6', 5, r=24); dtext(c, 'बे-गुन!', 1085, 448, 74, SERIF, '#7A3E8E', 'center', 255 * a, wght=700)
def shock(c, t):
    court(c, t); akbar(c, t, 960, 1.0, face=0, eyes='wide', mouth='o', brow=1, arms=('hat', 'down')); qm(c, t, 960, 360, '#D94F4A')
def akbar_ask(c, t):
    court(c, t); akbar(c, t, 1080, .9, face=-.3, mouth=None, brow=1, talk=talk(t, 'बीरबल, पिछले हफ़्ते', 'तारीफ़ कर रहे थे'), arms=('gesture', 'down'))
    birbal(c, t, 800, .7, face=.4, eyes='half', mouth='smirk')
def smirk(c, t):
    court(c, t); birbal(c, t, 960, 1.05, face=0, eyes='half', mouth='smirk', arms=('chin', 'down')); sparkles_around(c, t, 960, 420, 200, 120, 7, '#FFF6C8', 14, 2)
def naukar(c, t):  # the twist line, Birbal to the king (and to us)
    court(c, t); magic_burst(c, t, T('मैं आपका नौकर हूँ') + .1, 960, 500, 1.6, 600, '#FFE08A')
    birbal(c, t, 900, 1.0, face=.1, mouth=None, talk=talk(t, 'जहाँपनाह, मैं आपका', 'बैंगन का नहीं'), arms=('down', 'gesture')); bulb(c, t, 1160, 420)
def laugh(c, t):
    court(c, t); bb = abs(math.sin(t * 9)) * 8
    for x, sp_, s_ in ((700, COURTIER, .62), (1220, COURTIER2, .62)): actor(c, x, GS - bb, s_, sp_, t, eyes='closed', mouth='open', face=.3 if x < 960 else -.3)
    actor(c, 960, GS - bb, .78, AKBAR, t, eyes='closed', mouth='open', arms=('down', 'hat')); pop(c, t, T('पूरा दरबार हँसी') + .2, 'हा हा हा!', 960, 800, 100, '#2E8A3E', 2.0)
def lesson(c, t):
    court(c, t); birbal(c, t, 820, .82, face=.3, mouth=None, talk=talk(t, 'सीख', 'बैंगन भी नहीं'), arms=('down', 'present'))
    big_b(c, t, 1120, 620, .6, face=True); bulb(c, t, 1120, 400)
def pull(c, t):   # today's long video: the magic well, Birbal and Govardhan
    haripur_khet(c, t, 'day', 'gold', 980, .62, 1.0, tree=False, huts=False)
    actor(c, 760, GS, .55, BIRBAL, t, face=.4, mouth='smile', eyes='half', arms=('down', 'present')); actor(c, 1200, GS, .55, GOVARDHAN, t, face=-.4, eyes='wide', mouth='o', brow=1)

sh.scene(0, s1, cx=980)
sh.scene(T('आज मैं तुम्हें') - .1, s2, cx=980, zoom=(1.0, 1.08))
sh.scene(T('हुआ यूँ, कि एक दिन') - .1, s3, cx=1020)
sh.scene(T('वाह बीरबल') - .1, s4, cx=980, zoom=(1.0, 1.08))
sh.scene(T('मैंने झट से कहा') - .1, s5, cx=1020)
sh.scene(T('बैंगन तो सब्ज़ियों का राजा') - .1, s6, cx=960)
sh.scene(T('देखिए, इसके सिर') - .1, s7, cx=960, zoom=(1.0, 1.08))
sh.scene(T('बादशाह इतने ख़ुश हुए') - .1, s8, cx=960)
sh.scene(T('हुक्म दे दिया') - .1, s9, cx=1000, zoom=(1.0, 1.08))
for i, (w, ph, m, e) in enumerate(DAYS): sh.scene(T(ph) - .1, day_scene(i), cx=970, zoom=(1.0 + .03 * i, 1.04 + .04 * i))
sh.scene(T('पूरे सात दिन') - .1, rain, cx=960)
sh.scene(T('आठवें दिन बादशाह') - .1, push_plate, cx=980)
sh.scene(T('बस! बैंगन बेकार') - .1, bas, cx=1000, zoom=(1.0, 1.1))
sh.scene(T('मैंने तुरंत कहा') - .1, birbal_yes, cx=1020)
sh.scene(T('बेस्वाद और बेकार') - .1, besvad, cx=980)
sh.scene(T('तभी तो इसका नाम') - .1, begun, cx=960)
sh.scene(T('बादशाह चौंक गए') - .1, shock, cx=960, zoom=(1.0, 1.1))
sh.scene(T('बीरबल, पिछले हफ़्ते') - .1, akbar_ask, cx=960)
sh.scene(T('मैं मुस्कुराया') - .1, smirk, cx=960, zoom=(1.0, 1.12))
sh.scene(T('जहाँपनाह, मैं आपका') - .1, naukar, cx=980)
sh.scene(T('पूरा दरबार हँसी') - .1, laugh, cx=960)
sh.scene(T('सीख') - .1, lesson, cx=980)
sh.scene(T('अब बीरबल और कुएँ') - .1, pull, cx=980)
sh.title('बैंगन: राजा या बेकार?', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('अब बीरबल और कुएँ') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 90, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'short_music.mp3'))
