"""Short (separate, complete mini-story): चाँद किसने चुराया? — Instagram-safe layout (feet on GS, everything in the central square)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.16); T, E = sh.cue, sh.end
MX, MY = 1150, 395           # where the moon sits in the sky (inside the Instagram square, above the heads)

def night(c, t, cloud_x=None, moon=True):
    hut_yard(c, t, night=True, peg=False)
    if moon:
        c.drawCircle(MX, MY, 90, fp('#F4F0DC', 70, blur=34)); circ(c, MX, MY, 45, '#F4F0DC', 3)
        circ(c, MX - 12, MY - 8, 7, '#E0DCC4', 0.1); circ(c, MX + 14, MY + 12, 5, '#E0DCC4', 0.1)
    if cloud_x is not None: cloud(c, cloud_x, MY + 6, .55, col='#9AA4C0')
def munni(c, t, x=860, **kw): actor(c, x, GS, .62, MUNNI, t, **kw)
def dada(c, t, x=1150, **kw): actor(c, x, GS, .85, DADAJI, t, **kw)
def slide(t0, t1, x0, x1): return lambda t: lerp(x0, x1, ease(K(t, t0, t1 - t0)))

def s1(c, t):    # hook: the moon is gone
    night(c, t, MX); munni(c, t, 880, face=.4, eyes='wide' if t > T('चाँद ग़ायब') else 'dot', mouth='o', arms=('chin', 'down'))
def s2(c, t):    # blames the cat
    night(c, t, MX); munni(c, t, 820, face=.4, brow=1, brow_tilt=1, mouth='flat', arms=('hip', 'gesture'), talk=sh.talking(t, 'तुमने चाँद खाया'))
    cat(c, 1080, GS, 1.2, t)
    if t > T('बिल्ली बोली'): speech(c, t, T('बिल्ली बोली'), E('म्याऊँ') + .7, 'म्याऊँ!', 1130, 600, size=50, tail=(-.2, 1))
def s3(c, t):    # dadaji's laddoos
    night(c, t, None, moon=False); munni(c, t, 820, face=.4, eyes='wide', mouth='o', arms=('present', 'down'), talk=sh.talking(t, 'कहीं ये चाँद', 'तो नहीं'))
    laughing = t > T('ज़ोर से हँसे')
    dada(c, t, 1130, face=-.4, eyes='closed' if laughing else 'dot', mouth='open' if laughing else 'smile', arms=('present', 'down'))
    laddoo_plate(c, 1130 - 205 * .85, GS - 285 * .85, .75)
def s4(c, t):    # looks into the bucket
    night(c, t, slide(T('तभी मुन्नी ने'), T('अरे! चाँद तो'), MX, MX + 90)(t))
    munni(c, t, 860, face=.5, eyes='wide' if t > T('अरे! चाँद तो') else 'dot', mouth='o' if t > T('अरे! चाँद तो') else 'smile', arms=('hold', 'down'))
    balti(c, 1060, GS, 1.0, moon=t > T('अरे! चाँद तो') - .3, t=t)
def s5(c, t):    # "I caught the moon!"
    night(c, t, MX + 90); munni(c, t, 900, face=.4, eyes='closed', mouth='open', arms=('present', 'present'), talk=sh.talking(t, 'मैंने चाँद', 'पकड़ लिया'))
    balti(c, 772, GS - 190, .6, moon=True, t=t)
    dada(c, t, 1170, face=-.4, mouth='smile')
def s6(c, t):    # the cloud moves away, the real moon smiles
    cx_ = slide(T('ऊपर इशारा'), T('असली चाँद') + .3, MX + 90, MX + 380)(t)
    night(c, t, cx_)
    if t > T('असली चाँद') - .2:   # the moon smiles
        p = skia.Path(); p.moveTo(MX - 18, MY + 12); p.quadTo(MX, MY + 26, MX + 18, MY + 12); c.drawPath(p, ink(4))
        circ(c, MX - 14, MY - 8, 5, INK, 0.1); circ(c, MX + 14, MY - 8, 5, INK, 0.1)
    dada(c, t, 800, face=.4, mouth='smile', arms=('down', 'gesture'))
    munni(c, t, 1000, face=.3, eyes='wide', mouth='o', arms=('chin', 'down'))
    balti(c, 1000 - 110, GS, .6, moon=True, t=t)
def s7(c, t):    # dadaji explains
    night(c, t, MX + 380)
    p = skia.Path(); p.moveTo(MX - 18, MY + 12); p.quadTo(MX, MY + 26, MX + 18, MY + 12); c.drawPath(p, ink(4))
    circ(c, MX - 14, MY - 8, 5, INK, 0.1); circ(c, MX + 14, MY - 8, 5, INK, 0.1)
    dada(c, t, 800, face=.4, arms=('gesture', 'down'), talk=sh.talking(t, 'चाँद कहीं नहीं', 'बादल के पीछे था'))
    munni(c, t, 1020, face=-.3, mouth='smile')
def s8(c, t):    # sorry, cat (lesson)
    night(c, t, MX + 380)
    munni(c, t, 860, face=.4, mouth='smile', arms=('present', 'down')); cat(c, 1060, GS, 1.2, t)
    speech(c, t, T('बिना देखे'), E('मत लगाओ') + .5, 'सॉरी बिल्ली!', 1120, 560, size=50, tail=(-.3, 1))
def s9(c, t):    # outro
    night(c, t, None); dada(c, t, 820, face=.3, mouth='smile'); munni(c, t, 1020, face=-.2, mouth='smile'); cat(c, 1170, GS, .9, t)
    p = skia.Path(); p.moveTo(MX - 18, MY + 12); p.quadTo(MX, MY + 26, MX + 18, MY + 12); c.drawPath(p, ink(4))

sh.scene(0, s1, cx=980, zoom=(1.0, 1.06))
sh.scene(T('बिल्ली को घूरा') - .1, s2, cx=960)
sh.scene(T('फिर दिखे') - .1, s3, cx=975)
sh.scene(T('तभी मुन्नी ने') - .1, s4, cx=960, zoom=(1.0, 1.1))
sh.scene(T('वो चिल्लाई') - .1, s5, cx=1000)
sh.scene(T('दादा जी ने ऊपर') - .1, s6, cx=975, zoom=(1.0, 1.0))
sh.scene(T('चाँद कहीं नहीं') - .1, s7, cx=975)
sh.scene(T('बिना देखे') - .1, s8, cx=960)
sh.scene(T('और कहानियों के लिए') - .1, s9, cx=985, zoom=(1.0, 1.04))
sh.title('चाँद किसने चुराया?', until=2.6)
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([int(v) for v in sys.argv[2:]] or range(1, 45, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:02d}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
