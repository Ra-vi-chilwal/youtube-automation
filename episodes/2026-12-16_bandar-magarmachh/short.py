"""Short (separate, complete mini-tale, same jungle/monkey series): टोपीवाला और बंदर — Instagram-safe (feet on GS, everything in the central square).
Ends with the pull line + end card (long video's thumbnail) -> 'बंदर और मगरमच्छ'."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from cartoon import _grad
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.18, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
TW = .5                                     # topiwala scale
BX, BS = 960, .6                            # banyan x, scale (feet line GS)
SEATS = [(BX - 235, GS - 312), (BX - 115, GS - 300), (BX + 115, GS - 300), (BX + 235, GS - 312)]   # on the two side branches, inside cx ± 280
MS = .48                                    # monkey scale on the branches
BARE = dict(TOPIWALA, topi=None)

def bg(c, t): jungle_path(c, t); bargad(c, BX, GS, BS, t)
def path_bg(c, t): jungle_path(c, t)
def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=.9):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def sparkles(c, t, x, y, r=110, col='#F2C84A'):
    for k in range(6):
        a = t * 1.4 + k * 1.05; sx_, sy_ = x + r * math.cos(a), y + r * .6 * math.sin(a * 1.3)
        c.drawLine(sx_ - 12, sy_, sx_ + 12, sy_, ink(3.5, col)); c.drawLine(sx_, sy_ - 12, sx_, sy_ + 12, ink(3.5, col))
def bulb(c, t, x, y):
    c.drawCircle(x, y, 50, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=24)); circ(c, x, y, 28, '#FFF2A0', 3); rect(c, x - 12, y + 26, x + 12, y + 44, '#9A9AA8', 2.5, r=3)
def monkeys(c, t, caps=True, arms=('down', 'down'), mouth='grin', eyes='happy', hop=0.0, which=range(4)):
    for k in which:
        x, y = SEATS[k]
        monkey(c, x, y - hop * 14 * abs(math.sin(t * 7 + k)), MS, t, face=1 if x < BX else -1, pose='sit', cap=TOPI_COLS[k * 2] if caps else None,
               arms=arms, mouth=mouth, eyes=eyes, phase=k * 1.3)
def walla(c, t, x, spec=TOPIWALA, **kw): actor(c, x, GS, TW, spec, t, **kw)
def basket(c, x, n=8): topi_tokri(c, x, GS, .55, n=n, t=0)
def head_basket(c, x, y, n=8): topi_tokri(c, x, y - 530 * TW, .5, n=n)

def s1(c, t):     # hook: monkeys in the tree wearing the caps, the cap-seller puzzled below
    bg(c, t); monkeys(c, t, hop=1); walla(c, t, 1110, BARE, face=-.3, eyes='wide', mouth='o', arms=('down', 'hat')); basket(c, 830, 0)
def s2(c, t):     # walking with a basket of caps on his head
    path_bg(c, t); k = K(t, T('एक टोपीवाला'), 3.0); x = lerp(760, 1080, ease(k))
    walla(c, t, x, face=.4, walk=0 < k < 1, arms=('hat', 'down'), talk=False); head_basket(c, x, GS)
def s3(c, t):     # tired, sleeps under the banyan
    bg(c, t); basket(c, 830)
    walla(c, t, 1110, face=-.2, eyes='closed', mouth='smile'); zzz(c, 1180, 520, t)
def s4(c, t):     # wakes up: the basket is empty!
    bg(c, t); basket(c, 830, 0)
    walla(c, t, 1110, face=-.4, eyes='wide', mouth='o', arms=('present', 'down')); pop(c, t, T('टोकरी ख़ाली') - .05, '?!', 840, 560, 110, '#3A7EC8', 1.4)
def s5(c, t):     # monkeys wearing his caps
    bg(c, t); monkeys(c, t, hop=1)
    walla(c, t, 1110, BARE if False else TOPIWALA, face=-.3, eyes='wide', mouth='o')
def s6(c, t):     # he shows his fist -> monkeys show their fists
    bg(c, t); tm = T('बंदरों ने भी मुट्ठी')
    walla(c, t, 1110, face=-.3, brow=1, mouth='flat', arms=('down', ('gesture', 'hat', .5 + .5 * math.sin(t * 12))))
    monkeys(c, t, arms=('down', 'fist') if t >= tm else ('down', 'down'), mouth='open' if t >= tm else 'grin', eyes='dot')
def s7(c, t):     # he scratches his head -> monkeys scratch their heads
    bg(c, t); tm = T('बंदरों ने भी सिर')
    walla(c, t, 1110, face=-.3, mouth='flat', eyes='half', arms=('down', 'hat'))
    monkeys(c, t, arms=('down', 'scratch') if t >= tm else ('down', 'down'), mouth='o' if t >= tm else 'grin', eyes='dot')
def s8(c, t):     # idea!
    bg(c, t); monkeys(c, t, arms=('down', 'scratch'), mouth='o', eyes='dot')
    walla(c, t, 1110, face=-.1, mouth='smile', arms=('down', 'gesture'), talk=sh.talking(t, 'अरे, ये तो', 'नक़ल करते हैं')); bulb(c, t, 1110, 470)
def s9(c, t):     # he throws his own cap down
    bg(c, t); t0 = T('उसने अपनी टोपी') + .5; k = K(t, t0, .7)
    monkeys(c, t, mouth='o', eyes='wide')
    if t < t0: walla(c, t, 1110, face=-.2, mouth='smile', arms=('down', 'hat'))
    else:
        walla(c, t, 1110, BARE, face=-.2, mouth='grin', arms=('down', 'present'))
        cap_icon(c, lerp(1050, 960, k), lerp(560, GS - 6, k * k), .7, '#F2F0E8', rot=k * 360)
def s10(c, t):    # all the monkeys throw their caps down too
    bg(c, t); t0 = T('टोपियाँ फेंक दीं') - .4
    monkeys(c, t, caps=t < t0, arms=('down', 'throw') if t >= t0 else ('down', 'up'), mouth='open', eyes='wide')
    if t >= t0:
        for k_, (x, y) in enumerate(SEATS):
            u = K(t, t0 + k_ * .12, .7); cap_icon(c, lerp(x, 820 + k_ * 50, u), lerp(y - 110 * MS, GS - 6, u * u), .7, TOPI_COLS[k_ * 2], rot=u * 300)
    cap_icon(c, 960, GS - 6, .7, '#F2F0E8')
    walla(c, t, 1110, BARE, face=-.2, mouth='grin', eyes='happy', arms=('hat', 'hat'))
    pop(c, t, t0 + .5, 'धप धप!', 960, 600, 80, '#E8602A', 1.2)
def s11(c, t):    # he picks them up and walks away laughing
    bg(c, t); monkeys(c, t, caps=False, arms=('down', 'wave'), mouth='o', eyes='dot')
    t0 = T('टोपीवाला हँसता'); k = K(t, t0 + .3, 2.4); x = lerp(1060, 1240, ease(k))
    walla(c, t, x, face=.5, walk=0 < k < 1, mouth='open', eyes='happy', arms=('hat', 'down')); head_basket(c, x, GS)
    pop(c, t, t0 + .2, 'हा हा!', 1080, 470, 70, '#2E9A4A', 1.4)
def s12(c, t):    # lesson
    bg(c, t); monkeys(c, t, caps=False, mouth='smile', eyes='dot')
    walla(c, t, 1000, face=0, mouth='smile', arms=('down', 'gesture')); head_basket(c, 1000, GS); sparkles(c, t, 1000, 560, 230)
def s13(c, t):    # pull to the long video: Chanchal on his jamun tree waves
    nadi(c, t); monkey(c, NADI_LOW[0] + 20, GS - 30, .7, t, face=1, pose='sit', arms=('down', 'wave'), mouth='grin')
    magar(c, 1050, WL, .5, t, face=-1, mood='smile', water=WL + 6)

sh.scene(0, s1, cx=960, zoom=(1.0, 1.06))
sh.scene(T('एक टोपीवाला') - .1, s2, cx=920)
sh.scene(T('थक कर वो') - .1, s3, cx=975)
sh.scene(T('जागा, तो') - .1, s4, cx=975)
sh.scene(T('पेड़ पर बंदर') - .1, s5, cx=960, zoom=(1.0, 1.08))
sh.scene(T('उसने मुट्ठी') - .1, s6, cx=965)
sh.scene(T('उसने सिर खुजाया') - .1, s7, cx=965)
sh.scene(T('अरे, ये तो') - .1, s8, cx=965, zoom=(1.0, 1.05))
sh.scene(T('उसने अपनी टोपी') - .1, s9, cx=965)
sh.scene(T('और सारे बंदरों') - .1, s10, cx=965)
sh.scene(T('टोपीवाला हँसता') - .1, s11, cx=1050)
sh.scene(T('गुस्सा नहीं') - .1, s12, cx=965, zoom=(1.0, 1.05))
sh.scene(T('बंदर और मगरमच्छ') - .1, s13, cx=900)
sh.title('टोपीवाला और बंदर', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('बंदर और मगरमच्छ') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 40, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
