"""Short (separate, complete mini-story): कंजूस गोलू के लड्डू — Instagram-safe layout (feet on GS, everything in the central square)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.14, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
S_ = .62

def yard(c, t): golu_tree(c, t)
def laddoo(c, x, y, r=22, rot=0.0):
    circ(c, x, y, r, '#E0A040', 3); c.drawCircle(x - r * .3 + 4 * math.cos(rot), y - r * .3 + 4 * math.sin(rot), r * .18, fp('#FFF6C8', 200))
    for k in range(3): circ(c, x + r * .5 * math.cos(rot + k * 2.1), y + r * .5 * math.sin(rot + k * 2.1), 2.5, '#B87820', 0.1)
def plate(c, x, y, s=1.0, n=5):
    """thali with n laddoos; x,y = plate centre"""
    oval(c, x - 90 * s, y - 18 * s, x + 90 * s, y + 18 * s, '#D8D8DE', 4)
    pos = ((-44, -22), (0, -24), (44, -22), (-22, -56), (22, -56))
    for k in range(n): laddoo(c, x + pos[k][0] * s, y + pos[k][1] * s, 22 * s)
def golu(c, t, x, **kw): actor(c, x, GS, S_, GOLU, t, **kw)
def pinki(c, t, x, **kw): actor(c, x, GS, S_, PINKI, t, **kw)
def nani(c, t, x, **kw): actor(c, x, GS, .82, NANI, t, **kw)
def held(c, x, n=5, side=-1): plate(c, x + side * 208 * S_, GS - 330 * S_ - 10, .8, n)
def blush(c, x, face=0.0):
    for dx in (-46, 46): c.drawCircle(x + (dx + face * 34) * S_, GS - 470 * S_ + 30 * S_, 16 * S_ * 1.4, fp('#F27A8A', 150, blur=4))

def s1(c, t):    # hook: Golu hugging five laddoos
    yard(c, t)
    golu(c, t, 960, face=0, mouth='smirk', eyes='half', arms=('present', 'down'), sparkle=1); held(c, 960)
def s2(c, t):    # Nani gives five laddoos
    yard(c, t)
    k = K(t, T('गोलू को नानी ने') + .4, 1.0)
    nani(c, t, 800, face=.4, mouth='smile', arms=('down', 'present'), talk=False)
    golu(c, t, 1080, face=-.3, eyes='wide', mouth='open', arms=('present', 'down'))
    plate(c, lerp(800 + 208 * .82, 1080 - 208 * S_, ease(k)), GS - 330 * S_ - 10, .8)
def s3(c, t):    # Pinki asks
    yard(c, t)
    pinki(c, t, 800, face=.4, mouth='open', arms=('chin', 'gesture'), talk=sh.talking(t, 'भैया, एक मुझे', 'दो ना'))
    golu(c, t, 1080, face=-.3, mouth='smile', arms=('present', 'down')); held(c, 1080)
    speech(c, t, T('भैया, एक मुझे'), E('दो ना') + .4, 'एक मुझे भी दो ना!', 900, 400, size=46, tail=(-.4, 1))
def s4(c, t):    # Golu: no!
    yard(c, t)
    pinki(c, t, 800, face=.4, eyes='half', mouth='flat', brow_tilt=1)
    golu(c, t, 1080, face=.5, mouth='flat', brow=1, brow_tilt=-1, arms=('down', 'present'), talk=sh.talking(t, 'नहीं! पाँचों', 'मेरे हैं')); held(c, 1080, side=1)
    speech(c, t, T('नहीं! पाँचों'), E('मेरे हैं') + .5, 'नहीं! पाँचों मेरे!', 1000, 400, size=46, tail=(.3, 1))
def s5(c, t):    # hides behind the tree
    yard(c, t)
    k = K(t, T('और पेड़ के पीछे'), 1.6)
    x = lerp(960, 1170, ease(k))
    golu(c, t, x, face=.4, mouth='smirk', eyes='half', arms=('present', 'down'), walk=0 < k < 1); held(c, x)
def s6(c, t):    # meow! the cat leaps
    yard(c, t)
    t0 = T('तभी, म्याऊँ'); tj = T('एक मोटी बिल्ली ने'); k = K(t, tj, 1.0)
    golu(c, t, 1150, face=-.3, eyes='wide' if t > t0 else 'half', mouth='o' if t > t0 else 'smile', brow=1 if t > t0 else 0, arms=('present', 'down'))
    if k < .9: held(c, 1150)
    cx_, cy_ = lerp(760, 1020, k), GS - 240 * math.sin(math.pi * min(1, k)) - 10 * (k >= 1)
    cat(c, cx_, cy_ if k < 1 else GS - 150, .8, t)
    speech(c, t, t0, t0 + 1.2, 'म्याऊँ!', 820, 400, size=56, tail=(-.2, 1))
def rolling(c, t, t0, done=False):
    xs = (1000, 960, 920, 880, 840)
    for i in range(5):
        k = 1.0 if done else K(t, t0 + i * .15, 2.4)
        x = lerp(1020 + i * 18, 820 + i * 26, ease(k)); laddoo(c, x, GS - 20, 22, rot=-(x / 22))
def s7(c, t):    # laddoos roll... to Pinki's feet
    yard(c, t)
    t0 = T('लड्डू लुढ़कते गए')
    oval(c, 990, GS - 14, 1130, GS + 14, '#D8D8DE', 4)
    golu(c, t, 1140, face=-.4, eyes='wide', mouth='o', arms=('hat', 'hat'))
    cat(c, 1060, GS, .7, t)
    pinki(c, t, 740, face=.4, eyes='wide', mouth='o')
    rolling(c, t, t0)
def s8(c, t):    # Pinki picks them up and gives them back
    yard(c, t)
    t0 = T('और गोलू को लौटा'); k = K(t, t0, 1.2)
    pinki(c, t, lerp(760, 880, ease(k)), face=.4, mouth='smile', arms=('down', 'present'), walk=0 < k < 1)
    plate(c, lerp(760, 880, ease(k)) + 208 * S_, GS - 330 * S_ - 10, .8)
    golu(c, t, 1140, face=-.3, eyes='wide', mouth='o', arms=('down', 'down'))
def s9(c, t):    # Golu shy, shares
    yard(c, t)
    pinki(c, t, 800, face=.4, mouth='smile')
    golu(c, t, 1080, face=-.3, eyes='half' if t < T('बोला, ये लो') else 'dot', mouth='smile', arms=('present', 'down'),
         talk=sh.talking(t, 'ये लो, दो तुम्हारे', 'एक नानी का')); held(c, 1080)
    blush(c, 1080, -.3)
    speech(c, t, T('ये लो, दो तुम्हारे'), E('दो मेरे') + .2, 'दो तुम्हारे, दो मेरे...', 940, 400, size=44, tail=(.3, 1))
    speech(c, t, T('और एक नानी का'), E('एक नानी का') + .7, '...और एक नानी का!', 940, 400, size=44, tail=(.3, 1))
def s10(c, t):   # all three eat, laughing
    yard(c, t)
    nani(c, t, 790, face=.3, eyes='closed', mouth='open'); laddoo(c, 790 + 40 * .82, GS - 330 * .82, 20)
    pinki(c, t, 960, face=.2, eyes='closed', mouth='open'); laddoo(c, 960 + 30 * S_, GS - 330 * S_, 18)
    golu(c, t, 1120, face=-.2, eyes='closed', mouth='open'); laddoo(c, 1120 + 30 * S_, GS - 330 * S_, 18)
    cat(c, 1020, GS + 20, .5, t)
def s11(c, t):   # lesson + outro
    yard(c, t)
    c.drawCircle(960, 560, 180, fp('#FFE08A', 60, blur=30))
    pinki(c, t, 860, face=.2, mouth='smile'); golu(c, t, 1060, face=-.2, mouth='smile', arms=('present', 'down')); held(c, 1060, n=2)

sh.scene(0, s1, cx=960, zoom=(1.0, 1.08))
sh.scene(T('गोलू को नानी ने') - .1, s2, cx=940)
sh.scene(T('पिंकी बोली') - .1, s3, cx=940)
sh.scene(T('गोलू बोला, नहीं') - .1, s4, cx=940)
sh.scene(T('और पेड़ के पीछे') - .1, s5, cx=1060)
sh.scene(T('तभी, म्याऊँ') - .1, s6, cx=960)
sh.scene(T('लड्डू लुढ़कते गए') - .1, s7, cx=940)
sh.scene(T('पिंकी ने पाँचों') - .1, s8, cx=960)
sh.scene(T('गोलू शरमा गया') - .1, s9, cx=940)
sh.scene(T('तीनों ने हँसकर') - .1, s10, cx=960)
sh.scene(T('बाँटने से मिठास') - .1, s11, cx=960, zoom=(1.0, 1.04))
sh.title('कंजूस गोलू के लड्डू', until=2.6)
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 45, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
