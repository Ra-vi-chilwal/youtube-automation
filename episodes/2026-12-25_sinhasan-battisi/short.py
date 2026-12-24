"""Short (its own complete mini-tale, same राजा-महाराजा series): तेनाली की बिल्ली — the cat that runs from milk.
Classic Tenali tale (king gives cats + cows; Tenali's cat once got hot milk and now refuses milk); kid-friendly: the cat only says "ऊई गरम!",
and Tenali's cow milk went to the village kids while his quick cat caught all the mice (our gentle twist, noted in notes.txt).
Hook = the funniest moment first (cat runs from the bowl), then "एक महीना पीछे". Instagram-safe: feet on GS, everything inside the central square.
Ends with the pull line + end card (long video's thumbnail)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', voice='kk3', style='classic', speed=1.1, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
AS = .46
def talk(t, a, b=None): return sh.talking(t, a, b)
def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=1.2):
    if t0 <= t <= t0 + dur:
        k = min(1, (t - t0) / .18); dtext(c, txt, x, y, size * (.6 + .4 * k), SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def bulb(c, t, x, y):
    c.drawCircle(x, y, 50, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=24)); circ(c, x, y, 28, '#FFF2A0', 3); rect(c, x - 12, y + 26, x + 12, y + 44, '#9A9AA8', 2.5, r=3)
def qm(c, t, x, y):
    for k in range(3): a = t * 1.8 + k * 2.1; dtext(c, '?', x + 110 * math.cos(a), y + 40 * math.sin(a), 90, SERIF, '#F2C84A', 'center', 240, wght=700)
def run_cat(c, t, t0, x0=1010, x1=640, s=.75):     # Tenali's cat bolts away from the bowl
    k = K(t, t0, 1.0); billi(c, lerp(x0, x1, ease(k)), GS, s, t, walk=0 < k < 1, face=-1, scared=k > 0)
def sepia(c): c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#C8A060', 70))

def s1(c, t):     # hook: the king puts milk down, the cat runs off
    darbar(c, t); milk_bowl(c, 980, GS, .8)
    actor(c, 1110, GS, AS, KRISHNADEV, t, face=-.4, arms=('down', 'present'), eyes='wide' if t > T('उल्टा भाग') else 'dot', mouth='o' if t > T('उल्टा भाग') else None)
    run_cat(c, t, T('म्याऊँ करके') - .2, 870, 720)
    pop(c, t, T('म्याऊँ करके'), 'म्याऊँ!', 900, 560, 90, '#D94F4A', 1.6)
def s2(c, t):     # close-up: scared cat + bowl
    darbar(c, t); milk_bowl(c, 1060, GS, .8); billi(c, 860, GS, .9, t, face=-1, scared=True); qm(c, t, 960, 600)
def s3(c, t):     # rewind swirl
    darbar(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#1A1030', 150))
    for k in range(5):
        r = 80 + ((t * 160 + k * 70) % 350); c.drawCircle(960, 560, r, ink(10, '#F2C84A', 200 - r / 2))
    dtext(c, 'एक महीना', 960, 520, 78, SERIF, '#FFFFFF', 'center', 255, wght=700); dtext(c, 'पहले...', 960, 620, 78, SERIF, '#F2C84A', 'center', 255, wght=700)
def s4(c, t):     # mice everywhere in the palace
    shahi_kamra(c, t)
    for k in range(4): chuha(c, 640 + ((t * 260 + k * 170) % 700), GS - (k % 2) * 30, .8, t + k, face=1)
    actor(c, 960, GS, AS, SERVANT, t, eyes='wide', mouth='open', arms=('hat', 'hat'), bob=10 * abs(math.sin(t * 8)))
    pop(c, t, T('चूहों ने') + .2, 'चूहे!', 960, 560, 90, '#D94F4A', 1.4)
def s5(c, t):     # king gives a cat and a cow to every courtier
    darbar(c, t); cow(c, 700, GS, .42, t)
    actor(c, 1150, GS, AS, KRISHNADEV, t, face=-.4, arms=('down', 'present'), talk=talk(t, 'राजा कृष्णदेवराय ने', 'गाय भी'))
    actor(c, 900, GS, AS, TENALI, t, face=.4, arms=('down', 'down')); billi(c, 1010, GS, .55, t, face=-1)
def s6(c, t):     # the king's order (close-up) + a dream of a fat cat catching mice
    darbar(c, t); actor(c, 960, GS + 60, .62, KRISHNADEV, t, face=0, arms=('down', 'gesture'), talk=talk(t, 'राजा बोले, गाय का', 'चूहे पकड़े'))
    circ(c, 1100, 400, 110, '#FFFDF6', 5); moti_billi(c, 1090, 440, .55, t, sleep=False); chuha(c, 1150, 440, .45, t)
def s7(c, t):     # a month later: the cats are brought in
    darbar(c, t); dtext(c, 'एक महीने बाद', 960, 300, 64, SERIF, '#FFF2D0', 'center', 255, wght=700)
    for k, (sp_, x) in enumerate(((COURTIER, 760), (COURTIER2, 960), (SERVANT, 1160))):
        dx = 80 * (1 - ease(K(t, T('एक महीने बाद'), 1.4)))
        actor(c, x + dx, GS, AS * .9, sp_, t, walk=dx > 1, face=-.3, phase=k); moti_billi(c, x + 60 + dx, GS, .35, t, sleep=k != 1)
def s8(c, t):     # Rajpurohit's cat: so fat it sleeps
    darbar(c, t); moti_billi(c, 1030, GS, .8, t)
    actor(c, 820, GS, AS, RAJPUROHIT, t, face=.4, arms=('hip', 'hip'), mouth='smile')
    pop(c, t, T('इतनी मोटी'), 'मोटी!', 1020, 600, 80, '#F2C84A', 1.4)
def s9(c, t):     # Tenali's cat: thin and quick, hopping
    darbar(c, t); actor(c, 880, GS, AS, TENALI, t, face=.4, arms=('down', 'gesture'))
    billi(c, 1050 + 40 * math.sin(t * 3), GS - 40 * abs(math.sin(t * 4)), .7, t, walk=True, face=-1)
    sparkles_around(c, t, 1050, GS - 80, 90, 50, 5, '#FFFFFF', 12)
def s10(c, t):    # the king, cross
    darbar(c, t); actor(c, 1080, GS, AS * 1.1, KRISHNADEV, t, face=-.4, brow=1, arms=('hip', 'gesture'), talk=talk(t, 'राजा बोले, तेनाली', 'नहीं दिया'))
    actor(c, 820, GS, AS, TENALI, t, face=.4, arms=('down', 'down')); billi(c, 920, GS, .5, t, face=1)
def s11(c, t):    # Tenali, calm
    darbar(c, t); actor(c, 940, GS + 40, .6, TENALI, t, face=.2, arms=('chin', 'down'), talk=talk(t, 'तेनाली बोला, महाराज, ये', 'पीती ही नहीं'))
    billi(c, 1130, GS, .6, t, face=-1)
def s12(c, t):    # the test: bowl down, cat bolts
    darbar(c, t); milk_bowl(c, 980, GS, .8)
    actor(c, 1110, GS, AS, KRISHNADEV, t, face=-.4, arms=('down', 'present'), eyes='wide' if t > T('बिल्ली भाग गई') else 'dot')
    run_cat(c, t, T('बिल्ली भाग गई') - .2, 920, 680); pop(c, t, T('बिल्ली भाग गई'), 'भागी!', 900, 560, 90, '#D94F4A', 1.4)
def s13(c, t):    # flashback: day one at Tenali's home, hot milk
    hut_yard(c, t, hay=False); sepia(c); milk_bowl(c, 1000, GS, .8); bhaap(c, 1000, GS - 40, t, 4, 240)
    actor(c, 820, GS, AS, TENALI, t, face=.4, arms=('down', 'present')); billi(c, 1150, GS, .6, t, face=-1)
    dtext(c, 'पहला दिन', 960, 300, 60, SERIF, '#FFF2D0', 'center', 255, wght=700)
def s14(c, t):    # close-up: "ऊई गरम!"
    hut_yard(c, t, hay=False); sepia(c); milk_bowl(c, 1040, GS, 1.0); bhaap(c, 1040, GS - 50, t, 4, 240)
    hot = t > T('ऊई गरम')
    billi(c, 900 - (60 if hot else 0), GS - (30 * abs(math.sin(t * 10)) if hot else 0), 1.0, t, face=1, scared=hot)
    pop(c, t, T('ऊई गरम'), 'ऊई गरम!', 960, 560, 86, '#E8602A', 1.8)
def s15(c, t):    # ever since: sees milk, runs
    shahi_kamra(c, t); milk_bowl(c, 1080, GS, .7)
    k = (t - T('और तब से')) % 2.0; billi(c, lerp(1000, 790, min(1, k / .8)), GS, .65, t, walk=k < .8, face=-1, scared=True)
def s16(c, t):    # king: then where did the milk go?
    darbar(c, t); actor(c, 1000, GS + 40, .58, KRISHNADEV, t, face=-.2, arms=('gesture', 'down'), talk=talk(t, 'राजा बोले, तो गाय', 'कहाँ गया')); qm(c, t, 1000, 470)
def s17(c, t):    # the village kids drink the cow's milk
    village(c, t); cow(c, 1150, GS, .32, t)
    for k, (sp_, x) in enumerate(((BOY, 800), (GIRL, 900), (BOY, 1000))):
        actor(c, x, GS, .32, sp_, t, face=.2, arms=('down', 'hold'), eyes='closed' if k == 1 else 'dot', phase=k)
        milk_glass(c, x + 44 * .32 + 10, GS - 214 * .32 + 30, .4); milk_moustache(c, x, GS, .32, 0) if t > T('बच्चों ने पिया') else None
    actor(c, 700, GS, AS * .9, TENALI, t, face=.4, arms=('down', 'gesture'))
def s18(c, t):    # Tenali's quick cat catches the mice
    shahi_kamra(c, t); k = (t - T('इसने महल')) * 1.0
    for j in range(3): chuha(c, 760 + ((k * 300 + j * 120) % 480), GS, .7, t + j, face=1)
    billi(c, 700 + ((k * 300) % 500), GS, .7, t, walk=True, face=1)
    pop(c, t, T('सारे चूहे'), 'पकड़ लिया!', 960, 520, 76, '#2E8A3E', 1.6)
def s19(c, t):    # the fat cats just sleep (a mouse dances on one)
    darbar(c, t); moti_billi(c, 860, GS, .6, t); moti_billi(c, 1110, GS, .6, t + 1)
    chuha(c, 870, GS - 70 - 20 * abs(math.sin(t * 6)), .55, t, face=1 if int(t) % 2 else -1, run=False)
def s20(c, t):    # the king laughs, Tenali gets a reward
    darbar(c, t); phool_barsat(c, t, T('राजा ठहाका'), 30, 3, 900)
    actor(c, 1130, GS, AS, KRISHNADEV, t, face=-.4, eyes='closed', mouth='open', arms=('down', 'present'), bob=8 * abs(math.sin(t * 9)))
    actor(c, 850, GS, AS, TENALI, t, face=.4, arms=('down', 'hold'), mouth='smile'); thaili(c, 850 + 44 * AS, GS - 214 * AS + 20, .5)
    billi(c, 960, GS, .45, t, face=1)
def s21(c, t):    # lesson
    village(c, t); actor(c, 960, GS, .55, TENALI, t, face=0, arms=('gesture', 'down'), talk=talk(t, 'सीख', 'वही दो')); bulb(c, t, 1150, 470)
    billi(c, 760, GS, .55, t, face=1)
def s22(c, t):    # pull: the talking putli at Vikramaditya's throne (today's long video)
    mahal_aangan(c, t); simhasan(c, 900, GS, .5, t, glow=.7, first_gone=True, first_lit=1); putli(c, 1130, GS, .32, t, talk=False, face=-.3)

sh.scene(0, s1, cx=950, zoom=(1.0, 1.05))
sh.scene(T('दूध से डरने') - .1, s2, cx=960, zoom=(1.05, 1.15))
sh.scene(T('चलो, एक महीना') - .1, s3, cx=960)
sh.scene(T('विजयनगर में') - .1, s4, cx=960)
sh.scene(T('राजा कृष्णदेवराय ने') - .1, s5, cx=940)
sh.scene(T('राजा बोले, गाय का') - .1, s6, cx=1000, zoom=(1.0, 1.08))
sh.scene(T('एक महीने बाद') - .1, s7, cx=960)
sh.scene(T('राजपुरोहित की') - .1, s8, cx=930)
sh.scene(T('पर तेनाली की') - .1, s9, cx=960)
sh.scene(T('राजा बोले, तेनाली') - .1, s10, cx=950)
sh.scene(T('तेनाली बोला, महाराज, ये') - .1, s11, cx=1000, zoom=(1.0, 1.08))
sh.scene(T('राजा ने दूध का') - .1, s12, cx=950)
sh.scene(T('असल में') - .1, s13, cx=980)
sh.scene(T('बिल्ली ने मुँह') - .1, s14, cx=960, zoom=(1.05, 1.15))
sh.scene(T('और तब से') - .1, s15, cx=960)
sh.scene(T('राजा बोले, तो गाय') - .1, s16, cx=1000)
sh.scene(T('तेनाली बोला, महाराज, वो') - .1, s17, cx=920)
sh.scene(T('और ये बिल्ली') - .1, s18, cx=960)
sh.scene(T('मोटी बिल्लियाँ तो') - .1, s19, cx=980)
sh.scene(T('राजा ठहाका') - .1, s20, cx=990)
sh.scene(T('सीख') - .1, s21, cx=960, zoom=(1.0, 1.05))
sh.scene(T('अब बोलने वाली') - .1, s22, cx=980)
sh.title('दूध से डरती बिल्ली?', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('अब बोलने वाली') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 87, 4)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'short_music.mp3'))
