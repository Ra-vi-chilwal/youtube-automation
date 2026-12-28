"""Short (HORROR DAY 1, its own complete mini-tale): भूलपुर स्टेशन — the last train stops at a station that is on no map.
Original story. Question hook. Instagram-safe (everything inside cx ± 280, set y 240..845). Ends with the pull line + end card -> 'सूनी हवेली'."""
import sys, os, math, random
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from cartoon import _grad, _mist
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', voice='hf_alpha', style='pill', speed=1.0, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
CX = 650; SEAT = GS - 40; AS = .5

def pop(c, t, t0, txt, x, y, size=80, col='#E8E0D0', dur=1.0):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def meera(c, t, x, seated=True, **kw): actor(c, x, SEAT if seated else GS, AS, MEERA, t, **{'face': .4, **kw})
def baba(c, t, x, seated=True, glow=0.0, **kw):
    if glow: c.drawCircle(x, (SEAT if seated else GS) - 220 * AS, 200, fp('#9AD0FF', 70 * glow, blur=40))
    actor(c, x, SEAT if seated else GS, AS, TRAIN_BABA, t, **{'face': -.4, **kw})
def dibba(c, t, mode='night', scx=CX, **kw): train_dibba(c, t, mode, cx=scx, **kw)
def rail_gadi(c, t, x0, x1, t0, dur, stop=False, steam=False, lights=True, mode='night', platform=False):
    """the old train from outside: a dark engine + 2 coaches with lit windows; moves from x0 to x1"""
    if platform: bhoolpur(c, t, CX, eyes=0, crowd=False, wave=False)
    else: train_bahar(c, 0, mode, 0)
    k = K(t, t0, dur); x = lerp(x0, x1, ease(k) if stop else k)
    for j in range(3):
        bx = x - j * 520
        rect(c, bx - 250, 520, bx + 250, 760, '#1E3A2E' if j else '#14141A', 5, r=16)
        if j:
            for w in range(4):
                rect(c, bx - 210 + w * 110, 560, bx - 130 + w * 110, 640, '#FFE8A0' if lights else '#2A3A4A', 3, r=6)
                if lights: c.drawRect(skia.Rect(bx - 210 + w * 110, 560, bx - 130 + w * 110, 640), fp('#FFD27A', 80, blur=10))
        else:
            rect(c, bx + 120, 420, bx + 180, 520, '#14141A', 4); c.drawCircle(bx + 250, 660, 70, fp('#FFF4C8', 160, blur=30)); circ(c, bx + 236, 660, 20, '#FFF4C8', 3)
        for wx in (-160, 160): circ(c, bx + wx, 780, 44, '#0A0A0E', 4); circ(c, bx + wx, 780, 14, '#6A6A72', 2)
    if steam:
        for j in range(6): c.drawCircle(x + 150 + j * 30, 400 - j * 50 - 20 * math.sin(t * 2 + j), 40 + j * 16, fp('#C8D0D8', 140, blur=14))
    rect(c, -20, 800, 1940, 830, '#3A3A40', 0)
    for j in range(30): c.drawLine(j * 70 - (t * 300 % 70) * (not stop), 800, j * 70 + 30, 830, ink(6, '#2A2018'))
def fb(c):
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#6A4A22', 120))
    for (x0, x1) in ((0, CX - 240), (CX + 240, 1920)): c.drawRect(skia.Rect(x0, 0, x1, 1080), fp('#120A04', 150, blur=60))
def mutthi(c, t, k=1.0, glow=0.0):
    """close-up: Meera's hand opens; the old ticket lies on her palm"""
    _grad(c, '#2A3A30', '#141C18', 0, 1080)
    p = skia.Path(); p.moveTo(CX - 120, 1100); p.lineTo(CX - 80, 700); p.lineTo(CX + 120, 700); p.lineTo(CX + 170, 1100); p.close(); shape(c, p, '#7A3A5A', 5)
    oval(c, CX - 190, 520, CX + 190, 760, SKIN, 5)
    a = ease(k)
    for j in range(4):
        fx = CX - 135 + j * 90
        if a < .5: oval(c, fx - 38, 470, fx + 38, 600, SKIN, 4)                       # curled fingers (closed fist)
        else: oval(c, fx - 32, lerp(470, 330, (a - .5) * 2) - 40, fx + 32, 580, SKIN, 4)   # fingers opening upwards
    oval(c, CX + 150, 560, CX + 250, 640, SKIN, 4)                                     # thumb
    if a >= .5: tikat(c, CX, 620, 1.2, t, glow)

def s1(c, t):    # hook: the station that is on no map
    bhoolpur(c, t, CX, eyes=.8, wave=True)
def s2(c, t):
    bhoolpur(c, t, CX, eyes=0, crowd=False, board_y=480); pop(c, t, T('तो क्या आप'), '?', CX, 620, 220, '#5AFF8A', 2.2)
def s3(c, t):    # Meera in the empty compartment
    dibba(c, t, scx=CX + 250); meera(c, t, CX, eyes='dot', mouth='smile'); bench_front(c, t, CX + 250, -1)
def s4(c, t): rail_gadi(c, t, CX - 100, CX + 1500, T('उस रात, मैं') - .1, 9.0)
def s5(c, t):
    dibba(c, t, scx=CX); pop(c, t, T('पूरा डिब्बा ख़ाली') + .6, 'ख़ाली...', CX, 380, 80, '#C8D8D0', 1.6)
def s6(c, t):
    dibba(c, t, scx=CX - 250); baba(c, t, CX, mouth='smile'); bench_front(c, t, CX - 250, 1)
def s7(c, t):
    dibba(c, t); meera(c, t, CX - 250, mouth='smile'); baba(c, t, CX + 250, talk=sh.talking(t, 'बाबा ने धीरे', 'मत उतरना')); bench_front(c, t, CX, -1); bench_front(c, t, CX, 1)
def s8(c, t):
    dibba(c, t, scx=CX - 250); actor(c, CX, GS + 300, .95, TRAIN_BABA, t, face=-.1, talk=sh.talking(t, 'बेटी, अगले', 'मत उतरना'), eyes='half')
def s9(c, t):
    dibba(c, t, scx=CX - 250, light=.7); tikat(c, CX, 560, 2.0, t)
def s10(c, t):
    dibba(c, t, scx=CX - 250, light=.6); tikat(c, CX, 560, 2.4, t, glow=.6)
def s11(c, t):
    _grad(c, '#1A2A22', '#0A100C', 0, 1080); ghadi_333(c, CX, 540, 2.6, t, 1, 12.0)
    pop(c, t, T('ठीक बारह बजे') + .2, 'टन...', CX, 300, 80, '#C8D8D0', 1.2)
def s12(c, t): rail_gadi(c, t, -400, CX + 300, T('ट्रेन एक अँधेरे') - .2, 3.0, stop=True, lights=True, platform=True)
def s13(c, t): bhoolpur(c, t, CX, eyes=0, crowd=False, fog=.6, board_y=420)
def s14(c, t): bhoolpur(c, t, CX, eyes=0, wave=False, board=False)
def s15(c, t): bhoolpur(c, t, CX, eyes=ease(K(t, T('सबकी आँखें'), 1.0)), wave=False, board=False)
def s16(c, t): bhoolpur(c, t, CX, eyes=1, wave=True, board=False)
def s17(c, t):
    bhoolpur(c, t, CX, eyes=1, wave=True, board=False)
    pop(c, t, T('आओ मीरा'), 'आओ...', CX - 90, 330, 80, '#5AFF8A', 1.6); pop(c, t, T('तुम्हारा घर'), 'आओ...', CX + 110, 280, 80, '#5AFF8A', 1.6)
def s18(c, t):
    dibba(c, t, 'station', speed=0, scx=CX); k = K(t, T('मेरे पैर, अपने'), 3.5)
    actor(c, lerp(CX - 200, CX + 160, ease(k)), GS, AS, MEERA, t, face=.6, eyes='half', mouth='flat', walk=0 < k < 1, arms=('present', 'down'))
def s19(c, t):
    dibba(c, t, 'station', speed=0, scx=CX); actor(c, CX + 140, GS, AS, MEERA, t, face=-.5, eyes='wide', mouth='o', arms=('down', 'present'))
    baba(c, t, CX - 140, seated=False, face=.5, arms=('down', 'present'), mouth='flat', glow=.5)
def s20(c, t):
    dibba(c, t, 'station', speed=0, scx=CX + 300, light=.8)
    c.drawCircle(CX, 560, 300, fp('#9AD0FF', 60, blur=60)); actor(c, CX, GS + 300, .95, TRAIN_BABA, t, face=0, talk=sh.talking(t, 'नहीं बेटी', 'बैठी रहो'), eyes='half')
def s21(c, t):
    rail_gadi(c, t, CX + 300, 2400, T('सीटी बजी') + .3, 5.0, steam=True)
    pop(c, t, T('सीटी बजी'), 'कू ऊ ऊ!', CX, 330, 90, '#FFFFFF', 1.6)
def s22(c, t):
    dibba(c, t, 'dawn'); meera(c, t, CX - 250, eyes='half', mouth='flat'); bench_front(c, t, CX, -1); bench_front(c, t, CX, 1)
    k = K(t, T('सुबह टीटी आया'), 2.0); actor(c, lerp(CX + 420, CX + 120, ease(k)), GS, AS, TT, t, face=-.5, walk=0 < k < 1)
def s23(c, t):
    dibba(c, t, 'dawn'); meera(c, t, CX - 250, talk=sh.talking(t, 'रात वाले बाबा', 'कहाँ गए'), arms=('down', 'gesture')); bench_front(c, t, CX, -1); bench_front(c, t, CX, 1)
    actor(c, CX + 120, GS, AS, TT, t, face=-.5, mouth='flat')
def s24(c, t):
    dibba(c, t, 'dawn', scx=CX - 400); actor(c, CX, GS + 300, .95, dict(TT, skin='#E8E2D8', skin_d='#C8C2B8'), t, face=0, eyes='wide', mouth='o', talk=sh.talking(t, 'कौन से बाबा'))
def s25(c, t):
    bhoolpur(c, t, CX, eyes=0, crowd=False, fog=1.0, board_y=360)
    k = K(t, T('पचास साल पहले') + .5, 4.0)
    faded(c, 1 - .7 * k, lambda cc: actor(cc, lerp(CX - 120, CX + 160, k), GS - 60 * k, lerp(.5, .32, k), TRAIN_BABA, t, face=.6, walk=True))
    fb(c)
def s26(c, t): bhoolpur(c, t, CX, eyes=0, crowd=False, fog=1.4, board_y=360); fb(c)
def s27(c, t): mutthi(c, t, K(t, T('मैंने अपनी मुट्ठी') + .3, 1.6))
def s28(c, t): mutthi(c, t, 1.0, glow=.9)
def s29(c, t): haveli_bahar(c, t, rain_a=90)

sh.scene(0, s1, cx=CX, zoom=(1.0, 1.08))
sh.scene(T('जो किसी नक़्शे') - .1, s2, cx=CX, zoom=(1.1, 1.0))
sh.scene(T('मेरा नाम मीरा') - .1, s3, cx=CX)
sh.scene(T('उस रात, मैं') - .1, s4, cx=CX)
sh.scene(T('पूरा डिब्बा ख़ाली') - .1, s5, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('बस सामने की सीट') - .1, s6, cx=CX)
sh.scene(T('बाबा ने धीरे') - .1, s7, cx=CX)
sh.scene(T('बेटी, अगले') - .1, s8, cx=CX, zoom=(1.0, 1.06))
sh.scene(T('मैंने उनका टिकट') - .1, s9, cx=CX)
sh.scene(T('उन्नीस सौ पचहत्तर') - .1, s10, cx=CX, zoom=(1.0, 1.15))
sh.scene(T('ठीक बारह बजे') - .1, s11, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('ट्रेन एक अँधेरे') - .1, s12, cx=CX)
sh.scene(T('बोर्ड पर लिखा') - .1, s13, cx=CX, zoom=(1.0, 1.12))
sh.scene(T('प्लेटफ़ॉर्म पर') - .1, s14, cx=CX)
sh.scene(T('सबकी आँखें') - .1, s15, cx=CX, zoom=(1.0, 1.15))
sh.scene(T('और सब, हाथ') - .1, s16, cx=CX, zoom=(1.1, 1.2))
sh.scene(T('आओ मीरा') - .1, s17, cx=CX, zoom=(1.15, 1.3))
sh.scene(T('मेरे पैर, अपने') - .1, s18, cx=CX)
sh.scene(T('तभी बाबा ने') - .1, s19, cx=CX, zoom=(1.0, 1.08))
sh.scene(T('नहीं बेटी') - .1, s20, cx=CX, zoom=(1.0, 1.06))
sh.scene(T('सीटी बजी') - .1, s21, cx=CX)
sh.scene(T('सुबह टीटी आया') - .1, s22, cx=CX)
sh.scene(T('मैंने पूछा, रात') - .1, s23, cx=CX)
sh.scene(T('टीटी का चेहरा') - .1, s24, cx=CX, zoom=(1.0, 1.08))
sh.scene(T('पचास साल पहले') - .1, s25, cx=CX)
sh.scene(T('और फिर, कभी') - .1, s26, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('मैंने अपनी मुट्ठी') - .1, s27, cx=CX)
sh.scene(T('उसमें, उन्नीस') - .1, s28, cx=CX, zoom=(1.0, 1.15))
sh.scene(T('अब सूनी हवेली') - .1, s29, cx=CX)
sh.title('भूलपुर स्टेशन!', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('अब सूनी हवेली') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 90, 4)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'short_music.mp3'))
