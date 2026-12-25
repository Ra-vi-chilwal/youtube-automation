"""Short (its own complete mini-tale, same पंचतंत्र/jungle series): प्यासा कौआ — the thirsty crow and the 10 pebbles.
Hook format of the day (daily_style): गिनती/रेस — a pebble countdown 10→0 drives the Short. Our small kind twist: Kalu shares the water
with a thirsty little sparrow. Instagram-safe: feet on GS, everything inside the central square. Ends with the pull line + end card."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from doc import text as dtext, SERIF
from cartoon import _grad
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', voice='kk2', style='karaoke', speed=1.1, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
def talk(t, a, b=None): return sh.talking(t, a, b)
def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=1.2):
    if t0 <= t <= t0 + dur:
        k = min(1, (t - t0) / .18); dtext(c, txt, x, y, size * (.6 + .4 * k), SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def bulb(c, t, x, y):
    c.drawCircle(x, y, 50, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=24)); circ(c, x, y, 28, '#FFF2A0', 3); rect(c, x - 12, y + 26, x + 12, y + 44, '#9A9AA8', 2.5, r=3)
def qm(c, t, x, y):
    for k in range(3): a = t * 1.8 + k * 2.1; dtext(c, '?', x + 110 * math.cos(a), y + 40 * math.sin(a), 90, SERIF, '#F2C84A', 'center', 240, wght=700)

PX, PS = 1010, .62                       # the pot
TOP = GS - 330 * PS                      # pot mouth (crow's feet)
NT = [T('टप'), T('फिर दूसरा'), T('तीन, चार'), T('चार'), T('पाँच'), T('छह'), T('सात'), T('आठ'), T('नौ'), T('और दस') + .4]
def stones(t): return sum(1 for x in NT if t >= x)
def level(t):
    n = stones(t); k = 0.0
    if n and n < 10: k = min(1, (t - NT[n - 1]) / .5)
    return .16 + .074 * (n - 1 + k) if n else .16
DEV = '०१२३४५६७८९'
def dev(n): return ''.join(DEV[int(ch)] for ch in str(n))
def counter(c, t, x0=748, y=455):
    """10 pebble slots (2 rows of 5, left of the pot): grey = still to drop, green dot = dropped; big number = how many are left"""
    n = stones(t)
    rect(c, x0 - 30, y - 50, x0 + 196, y + 120, '#FFFDF6', 4, r=24)
    for k in range(10):
        x = x0 + (k % 5) * 42; yy = y + (k // 5) * 52
        if k < 10 - n: pathar(c, x, yy + 14, .38, k)
        else: circ(c, x, yy, 12, '#2E8A3E', 2)
    dtext(c, dev(10 - n), x0 + 83, y + 200, 90, SERIF, '#D94F4A', 'center', 255, wght=700)
def crow(c, x, y, s, t, ang=0.0, stone=False, **kw):
    c.save(); c.translate(x, y); c.rotate(ang); kauwa(c, 0, 0, s, t, **kw)
    if stone: pathar(c, (92 if kw.get('face', 1) > 0 else -92) * s, -96 * s, .38 * s / .9, 1)
    c.restore()
def ground_stones(c, t, n_left=None, x0=760):
    n = 10 - stones(t) if n_left is None else n_left
    for k in range(n): pathar(c, x0 + (k % 5) * 38 - 60, GS - (k // 5) * 22 + 4, .45, k)
def hot(c, t):
    for k in range(5):
        x = 720 + k * 120; p = skia.Path(); p.moveTo(x, 760)
        for j in range(5): p.quadTo(x + 16 * math.sin(t * 3 + j), 760 - j * 40 - 20, x, 760 - (j + 1) * 40)
        c.drawPath(p, ink(3, '#FFFFFF', 110))
def garden(c, t): bagicha(c, t, house=False, well_x=-999)
def pot_scene(c, t, **kw):
    garden(c, t); ghada(c, PX, GS, PS, t, level(t), stones(t), **kw); ground_stones(c, t)

def s1(c, t):     # hook: crow on the pot, 10 pebbles, countdown
    garden(c, t); ghada(c, PX, GS, PS, t, .16, 0); ground_stones(c, t, 10)
    crow(c, PX - 10, TOP, .9, t, face=1, eyes='wide', talk=talk(t, 'एक प्यासा कौआ', 'दस कंकड़')); counter(c, t)
def s2(c, t):     # close-up: will he make it?
    garden(c, t); ghada(c, PX, GS + 120, .9, t, .16, 0)
    crow(c, PX - 10, GS + 120 - 330 * .9, 1.3, t, face=1, eyes='wide'); qm(c, t, 960, 380)
def s3(c, t):     # countdown starts: a big stopwatch
    garden(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#1A1030', 140))
    circ(c, 960, 560, 200, '#FFFDF6', 8); rect(c, 935, 330, 985, 365, '#D94F4A', 4, r=6)
    a = (t - T('गिनती शुरू')) * 4; c.drawLine(960, 560, 960 + 160 * math.sin(a), 560 - 160 * math.cos(a), ink(10, '#D94F4A'))
    dtext(c, 'गिनती शुरू!', 960, 860, 90, SERIF, '#FFD600', 'center', 255, wght=700)
def s4(c, t):     # summer: the sun
    _grad(c, '#F2A04A', '#FBE3B0', 0, 1080); sooraj(c, 960, 520, 170, t); rect(c, 0, GS, 1920, 1080, '#C8A468', 4); hot(c, t)
def s5(c, t):     # dry river, dry pond
    sarovar(c, t, 'dry'); hot(c, t); pop(c, t, T('तालाब सूखा'), 'सूखा!', 960, 430, 90, '#E8602A', 1.4)
def s6(c, t):     # Kalu flying, tired
    aasmaan(c, t, 'village'); crow(c, 960 + 40 * math.sin(t), 560, 1.2, t, face=1, fly=True, eyes='half' if False else 'dot')
    oval(c, 1040, 420 + (t * 60) % 40, 1056, 444 + (t * 60) % 40, '#9AD4F4', 2)
def s7(c, t):     # "पानी, पानी!"
    aasmaan(c, t, 'village'); crow(c, 960, 640, 1.6, t, face=1, fly=True, eyes='wide', talk=talk(t, 'पानी, पानी', 'पानी मिले'))
def s8(c, t):     # he sees a pot in a garden
    garden(c, t); ghada(c, PX, GS, PS, t, .16, 0, xray=False); ground_stones(c, t, 10)
    k = K(t, T('तभी उसे एक बगीचे'), 2.4); crow(c, lerp(700, PX - 10, ease(k)), lerp(300, TOP, ease(k)), .9, t, face=1, fly=k < 1)
    pop(c, t, T('मिट्टी का एक घड़ा'), 'घड़ा!', 1050, 430, 90, '#C8683A', 1.4)
def s9(c, t):     # on the pot, peeking in
    garden(c, t); ghada(c, PX, GS, PS, t, .16, 0, xray=False); ground_stones(c, t, 10)
    crow(c, PX - 10, TOP, .9, t, ang=25, face=1)
def s10(c, t):    # water! (x-ray), but very low
    garden(c, t); ghada(c, 960, GS + 160, 1.1, t, .16, 0); sparkles_around(c, t, 960, GS + 140, 120, 30, 5, '#FFFFFF', 12)
    pop(c, t, T('पानी था'), 'पानी!', 960, 430, 90, '#3A7EC8', 1.2); pop(c, t, T('पर बहुत नीचे'), 'पर नीचे...', 960, 430, 80, '#D94F4A', 1.6)
def s11(c, t):    # beak can't reach
    pot_scene(c, t); crow(c, PX - 10, TOP, .9, t, ang=40, face=1, eyes='wide')
    pop(c, t, T('पर चोंच पहुँची'), 'नहीं पहुँची!', 960, 430, 80, '#D94F4A', 1.6)
def s12(c, t):    # shakes the pot: too heavy
    garden(c, t); ghada(c, PX, GS, PS, t, .16, 0, shake=1.0 if t < T('घड़ा बहुत भारी') + 1 else 0); ground_stones(c, t, 10)
    crow(c, PX - 160, GS, .9, t, face=1, eyes='wide', hop=True); pop(c, t, T('उसने घड़ा हिलाया') + .3, 'उफ़्फ़!', 960, 430, 90, '#7A3AA8', 1.4)
def s13(c, t):    # sad
    garden(c, t); crow(c, 960, GS + 60, 1.5, t, face=1, eyes='closed')
    oval(c, 1000, GS - 150 + (t * 70) % 60, 1016, GS - 126 + (t * 70) % 60, '#9AD4F4', 2)
def s14(c, t):    # the pebbles!
    garden(c, t); ground_stones(c, t, 10, 960); crow(c, 760, GS, .9, t, face=1, eyes='wide')
    c.drawCircle(960, GS - 10, 110, fp('#FFE08A', 110, blur=30))
def s15(c, t):    # idea!
    garden(c, t); crow(c, 960, GS + 60, 1.5, t, face=1, eyes='happy', talk=True); bulb(c, t, 1120, 430)
def s16(c, t):    # picks up a pebble, flies to the pot
    pot_scene(c, t); k = K(t, T('उसने एक कंकड़'), 1.6)
    crow(c, lerp(760, PX - 10, ease(k)), lerp(GS, TOP, ease(k)), .9, t, face=1, fly=0 < k < 1, stone=True); counter(c, t)
def drop(c, t):   # the dropping montage: crow on the pot, pebble falls in, counter
    pot_scene(c, t); n = stones(t)
    last = NT[n - 1] if n else -9
    crow(c, PX - 10, TOP, .9, t, face=1, ang=20 if t - last < .4 else 0, stone=t - last > .6, eyes='happy' if level(t) > .7 else 'dot')
    if 0 <= t - last < .5: pathar(c, PX, TOP + 40 + 600 * (t - last) ** 2, .3, n)
    if 0 <= t - last < .6: splash(c, PX, GS - 20 - 280 * PS * level(t), t, last + .4, .6)
    counter(c, t)
    if n: pop(c, t, last, dev(n) if n < 10 else '१०!', 1180, 470, 120, '#2E8A3E', .9)
def tired(c, t):
    pot_scene(c, t); crow(c, PX - 10, TOP, .9, t, face=1, eyes='half' if int(t * 2) % 2 else 'closed'); counter(c, t)
    oval(c, PX + 70, TOP - 140 + (t * 70) % 40, PX + 84, TOP - 118 + (t * 70) % 40, '#9AD4F4', 2)
def full(c, t):   # the water reaches the top — wow
    garden(c, t); ghada(c, 960, GS + 160, 1.1, t, .93, 10); magic_burst(c, t, T('पानी ऊपर'), 960, 560, 1.6, 420)
    sparkles_around(c, t, 960, 520, 220, 90, 9, '#FFFFFF', 16); pop(c, t, T('पानी ऊपर') + .2, 'वाह!', 960, 430, 110, '#3A7EC8', 1.6)
def drink(c, t):
    pot_scene(c, t); crow(c, PX - 10, TOP, .9, t, face=1, ang=35 + 8 * math.sin(t * 8), eyes='closed')
def ahaa(c, t):
    garden(c, t); crow(c, 960, GS + 60, 1.5, t, face=1, eyes='happy', talk=talk(t, 'आहा, ठंडा', 'ठंडा पानी'))
    pop(c, t, T('आहा, ठंडा'), 'आहा!', 1150, 400, 100, '#2E8A3E', 1.4)
def sparrow(c, t):
    pot_scene(c, t); crow(c, PX - 10, TOP, .9, t, face=-1, eyes='wide')
    k = K(t, T('तभी एक छोटी चिड़िया'), 2.0); chidiya(c, lerp(1300, 800, ease(k)), lerp(380, GS, ease(k)), .7, t, fly=k < 1, face=-1, shiver=k >= 1)
def share(c, t):
    pot_scene(c, t); crow(c, PX - 10, TOP, .9, t, face=-1, eyes='happy', talk=talk(t, 'कालू बोला, आओ दोस्त', 'तुम भी पियो'))
    chidiya(c, 800, GS, .7, t, face=1)
def both(c, t):
    pot_scene(c, t); crow(c, PX + 40, TOP, .8, t, face=-1, ang=-30 + 6 * math.sin(t * 8), eyes='closed')
    chidiya(c, PX - 70, TOP, .6, t, face=1)
    for k in range(3): heart_icon(c, 960 + 160 * math.cos(t + k * 2.1), 420 + 30 * math.sin(t * 1.5 + k), .9)
def lesson(c, t):
    garden(c, t); crow(c, 900, GS, 1.0, t, face=1, eyes='happy', talk=talk(t, 'सीख', 'हल हो जाती है')); chidiya(c, 1110, GS, .7, t, face=-1)
    bulb(c, t, 1010, 430)
def pull(c, t):   # pull: the magic well, Chintu and the proud lion (today's long video)
    kuan_jungle(c, t, 'day', well_x=1000, well_s=.6, glow=.8, eyes='happy'); khargosh(c, 760, GS, .5, t, face=1, eyes='happy', mouth='grin', arms='wave')
    sher(c, 1330, GS, .42, t, face=-1, roar=True, brow=1)

sh.scene(0, s1, cx=960)
sh.scene(T('क्या वो पानी तक') - .1, s2, cx=960, zoom=(1.05, 1.12))
sh.scene(T('गिनती शुरू') - .1, s3, cx=960)
sh.scene(T('गर्मी का दिन था') - .1, s4, cx=960)
sh.scene(T('नदी सूखी') - .1, s5, cx=960)
sh.scene(T('कालू कौआ प्यास से') - .1, s6, cx=960)
sh.scene(T('पानी, पानी, कहीं') - .1, s7, cx=960, zoom=(1.0, 1.08))
sh.scene(T('तभी उसे एक बगीचे') - .1, s8, cx=960)
sh.scene(T('कालू झट से घड़े') - .1, s9, cx=980, zoom=(1.0, 1.1))
sh.scene(T('पानी था') - .1, s10, cx=960, zoom=(1.0, 1.06))
sh.scene(T('उसने चोंच डाली') - .1, s11, cx=980)
sh.scene(T('उसने घड़ा हिलाया') - .1, s12, cx=960)
sh.scene(T('कालू उदास हो गया') - .1, s13, cx=980, zoom=(1.0, 1.08))
sh.scene(T('फिर उसकी नज़र') - .1, s14, cx=900)
sh.scene(T('उसके दिमाग़ में') - .1, s15, cx=1000, zoom=(1.0, 1.08))
sh.scene(T('उसने एक कंकड़') - .1, s16, cx=960)
sh.scene(T('टप') - .3, drop, cx=980)
sh.scene(T('पानी थोड़ा ऊपर') - .1, drop, cx=980, zoom=(1.1, 1.18))
sh.scene(T('छह') - .3, drop, cx=980)
sh.scene(T('कालू थक गया') - .1, tired, cx=980, zoom=(1.05, 1.12))
sh.scene(T('नौ') - .3, drop, cx=980)
sh.scene(T('पानी ऊपर') - .1, full, cx=960, zoom=(1.0, 1.06))
sh.scene(T('कालू ने जी भर') - .1, drink, cx=980)
sh.scene(T('आहा, ठंडा') - .1, ahaa, cx=1000)
sh.scene(T('तभी एक छोटी चिड़िया') - .1, sparrow, cx=960)
sh.scene(T('कालू बोला, आओ दोस्त') - .1, share, cx=940)
sh.scene(T('दोनों ने साथ') - .1, both, cx=960, zoom=(1.0, 1.1))
sh.scene(T('सीख') - .1, lesson, cx=1000)
sh.scene(T('अब चतुर खरगोश') - .1, pull, cx=1020)
sh.title('प्यासा कौआ: 10 कंकड़!', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('अब चतुर खरगोश') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 90, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'short_music.mp3'))
