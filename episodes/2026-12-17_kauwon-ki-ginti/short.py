"""Short (separate, complete mini-tale, same Akbar-Birbal series): लकीर छोटी करो — Instagram-safe (feet on GS, everything in the central square).
Ends with the pull line + end card (long video's thumbnail) -> 'कौवों की गिनती'."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.17, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
AS = .5                      # actor scale
BX, BS = 960, .55            # takhti (board) x, scale; feet on GS
LINE_T0 = T('तख़्ती पर एक लकीर') + .2
L2_T0 = T('और नीचे एक बहुत') - .1

def l1(t): return min(1.0, max(0.0, (t - LINE_T0) / 1.4))
def l2(t): return min(1.0, max(0.0, (t - L2_T0) / 2.0))
def board(c, t): takhti(c, BX, GS, BS, l1=l1(t), l2=l2(t), t=t)
def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=1.0):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def sparkles(c, t, x, y, r=110, col='#F2C84A'):
    for k in range(6):
        a = t * 1.4 + k * 1.05; sx_, sy_ = x + r * math.cos(a), y + r * .6 * math.sin(a * 1.3)
        c.drawLine(sx_ - 12, sy_, sx_ + 12, sy_, ink(3.5, col)); c.drawLine(sx_, sy_ - 12, sx_, sy_ + 12, ink(3.5, col))
def bulb(c, t, x, y):
    c.drawCircle(x, y, 50, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=24)); circ(c, x, y, 28, '#FFF2A0', 3); rect(c, x - 12, y + 26, x + 12, y + 44, '#9A9AA8', 2.5, r=3)
def akbar(c, t, x=1160, **kw): actor(c, x, GS, AS, AKBAR, t, **{'face': -.4, **kw})
def birbal(c, t, x=760, **kw): actor(c, x, GS, AS, BIRBAL, t, **{'face': .4, **kw})
def chalk_hand(c, x, y): rect(c, x - 6, y - 16, x + 6, y + 16, '#F7F4EC', 2, r=3)

def s1(c, t):     # hook: the board with one line, Birbal smirking, Akbar puzzled
    darbar(c, t); board(c, 9); birbal(c, t, 760, eyes='half', mouth='smirk', arms=('chin', 'down')); akbar(c, t, 1160, eyes='wide', mouth='o')
    pop(c, t, .3, '?', 960, 330, 130, '#D94F4A', 2.4)
def s2(c, t):     # Akbar draws the line
    darbar(c, t); board(c, t)
    akbar(c, t, 1120, arms=('down', 'present'), talk=sh.talking(t, 'एक दिन बादशाह', 'लकीर खींची'))
def s3(c, t):     # "make it shorter"
    darbar(c, t); board(c, t); akbar(c, t, 1150, arms=('down', 'gesture'), talk=sh.talking(t, 'बोले, इस लकीर', 'करके दिखाओ'))
def s4(c, t):     # "but don't touch it!"
    darbar(c, t); board(c, t); akbar(c, t, 1150, arms=('down', ('gesture', 'hat', .5 + .5 * math.sin(t * 10))), brow=1, talk=sh.talking(t, 'पर शर्त ये है', 'छूना भी मत'))
    pop(c, t, T('इसे छूना भी मत') - .1, 'छूना मना!', 960, 330, 80, '#D94F4A', 1.6)
def s5(c, t):     # courtiers scratch their heads
    darbar(c, t); board(c, t)
    actor(c, 740, GS, AS, COURTIER, t, face=.3, arms=('down', 'hat'), eyes='half', mouth='flat')
    actor(c, 1180, GS, AS, HUKUMCHAND, t, face=-.3, arms=('hat', 'down'), eyes='dot', mouth='o')
def s6(c, t):     # "how?" (Hukumchand close-up)
    darbar(c, t); actor(c, 960, GS + 80, .72, HUKUMCHAND, t, face=.1, arms=('hat', 'hat'), brow=1, brow_tilt=1, talk=sh.talking(t, 'बिना छुए, ये', 'कैसे होगी'))
    pop(c, t, T('कैसे होगी') - .1, '???', 960, 330, 90, '#3A7EC8', 1.4)
def s7(c, t):     # Birbal walks in, smiling
    darbar(c, t); board(c, t); k = K(t, T('तभी बीरबल') + .1, 2.0)
    birbal(c, t, lerp(560, 760, ease(k)), walk=0 < k < 1, mouth='smile'); akbar(c, t, 1170, arms=('down', 'chin'))
def s8(c, t):     # Birbal draws a long line below
    darbar(c, t); board(c, t); hx_ = BX - 200 * BS + 400 * BS * l2(t)
    birbal(c, t, 700, arms=('down', 'present'), mouth='smirk', eyes='half'); akbar(c, t, 1180, eyes='wide', mouth='o')
    if 0 < l2(t) < 1: chalk_hand(c, hx_, GS - 320 * BS)
def s9(c, t):     # zoom: now the emperor's line looks short!
    darbar(c, t); board(c, t)
    birbal(c, t, 720, mouth='smile', arms=('gesture', 'down')); akbar(c, t, 1180, eyes='wide', mouth='o', brow=1)
    pop(c, t, T('अपने आप छोटी') - .1, 'छोटी!', 960, 360, 84, '#2E9A4A', 1.8)
def s10(c, t):    # Akbar laughs: वाह बीरबल!
    darbar(c, t); board(c, t)
    birbal(c, t, 760, eyes='closed', mouth='smile', arms=('present', 'present'))
    akbar(c, t, 1150, eyes='closed', mouth='open', arms=('hip', 'gesture'), talk=sh.talking(t, 'वाह बीरबल', 'वाह'))
    pop(c, t, T('बादशाह हँस पड़े'), 'हा हा!', 1150, 400, 70, '#2E9A4A', 1.4)
def s11(c, t):    # lesson
    darbar(c, t); birbal(c, t, 960, face=0, mouth='smile', arms=('gesture', 'down')); sparkles(c, t, 960, 560, 230); bulb(c, t, 1140, 470)
def s12(c, t):    # pull to the long video: Birbal on the rooftop with a crow on his pagdi
    chhat(c, t); actor(c, 960, GS, .55, BIRBAL, t, face=.1, mouth='smile', arms=('down', 'hat'))
    kauwa(c, 964, GS - 540 * .55 + 8, .3, t, face=1, talk=True)
    kauwa(c, 1150, GS, .45, t, face=-1, hop=True)

sh.scene(0, s1, cx=960, zoom=(1.0, 1.06))
sh.scene(T('एक दिन बादशाह') - .1, s2, cx=1000)
sh.scene(T('बोले, इस लकीर') - .1, s3, cx=1000)
sh.scene(T('पर शर्त ये है') - .1, s4, cx=1000, zoom=(1.0, 1.05))
sh.scene(T('सारे दरबारी') - .1, s5, cx=960)
sh.scene(T('बिना छुए, ये') - .1, s6, cx=960, zoom=(1.0, 1.05))
sh.scene(T('तभी बीरबल') - .1, s7, cx=960)
sh.scene(T('उन्होंने खड़िया') - .1, s8, cx=960)
sh.scene(T('अब बादशाह की') - .1, s9, cx=960, zoom=(1.0, 1.08))
sh.scene(T('बादशाह हँस पड़े') - .1, s10, cx=960)
sh.scene(T('दूसरों को छोटा') - .1, s11, cx=960, zoom=(1.0, 1.05))
sh.scene(T('बीरबल और कौवों') - .1, s12, cx=960)
sh.title('लकीर छोटी करो!', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('बीरबल और कौवों') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 40, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
