"""Short (separate, complete mini-story): दादी का चश्मा कहाँ गया? — Instagram-safe layout (feet on GS, everything in the central square)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.17, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
S_ = .62; SD = .82

def yard(c, t): hut_yard(c, t, hay=False, peg=False)
def dadi(c, t, x, **kw):
    actor(c, x, GS, SD, DADI_NOSPECS, t, **kw); specs_on_head(c, x, GS, SD, kw.get('face', 0))
def chintu(c, t, x, **kw): actor(c, x, GS, S_, CHINTU, t, **kw)
def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=.9):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def qmark(c, t, x, y): dtext(c, '?', x, y + 6 * math.sin(t * 6), 110, SERIF, '#3A7EC8', 'center', 255, wght=700)
def heart(c, x, y, s=1.0):
    p = skia.Path(); p.moveTo(x, y + 26 * s); p.cubicTo(x - 50 * s, y - 6 * s, x - 26 * s, y - 40 * s, x, y - 16 * s)
    p.cubicTo(x + 26 * s, y - 40 * s, x + 50 * s, y - 6 * s, x, y + 26 * s); p.close(); shape(c, p, '#E8506A', 3)
def glow_specs(c, t, x, s=SD):
    c.drawCircle(x, GS - 511 * s, 70 + 8 * math.sin(t * 8), fp('#FFF2A0', 90, blur=24))
def basket_cat(c, t, x, peek=0.0):
    if peek > 0:
        c.save(); c.translate(x - 66 * .8, GS - 70 - 60 * peek); cat(c, 0, 0, .8, t); c.restore()
    tokra(c, x, GS, .8)

def s1(c, t):    # hook: Dadi squinting, the specs are on her head all along
    yard(c, t); khaat(c, 760, GS, .7)
    dadi(c, t, 960, face=0, eyes='half', mouth='o', brow_tilt=1, arms=('gesture', 'gesture')); qmark(c, t, 1150, 520)
def s2(c, t):    # Dadi blames Chintu
    yard(c, t)
    dadi(c, t, 1090, face=-.4, eyes='half', mouth='open', brow=1, brow_tilt=-1, arms=('present', 'hip'), talk=sh.talking(t, 'चिंटू! तूने मेरा', 'छुपाया है ना'))
    chintu(c, t, 840, face=.4, eyes='wide', mouth='o')
def s3(c, t):    # Chintu: not me! I'll find it
    yard(c, t)
    dadi(c, t, 1110, face=-.4, eyes='half', mouth='flat', brow_tilt=-1, arms=('hip', 'hip'))
    chintu(c, t, 860, face=.4 * math.sin(t * 9) if t < T('मैं ढूँढता') else .3, mouth='open', arms=('down', 'present'),
           talk=sh.talking(t, 'नहीं दादी', 'मैं ढूँढता हूँ'))
def s4(c, t):    # under the cot
    yard(c, t); khaat(c, 1010, GS, .75)
    chintu(c, t, 760, face=.6, eyes='half', mouth='o', arms=('down', 'present')); qmark(c, t, 1060, 640)
def s5(c, t):    # in the cat's basket: meow!
    yard(c, t)
    tc = T('म्याऊँ'); basket_cat(c, t, 1080, min(1, max(0, (t - tc + .3) / .3)))
    chintu(c, t, 820, face=.5, eyes='wide' if t > tc else 'dot', mouth='o' if t > tc else 'smile', arms=('down', 'present'))
    speech(c, t, tc, E('म्याऊँ') + .7, 'म्याऊँ!', 1110, 560, size=40, tail=(-.3, 1))
def s6(c, t):    # near the tulsi: not there either
    yard(c, t); tulsi_chaura(c, 1100, GS, .9)
    chintu(c, t, 850, face=.3, eyes='half', mouth='flat', brow_tilt=1, arms=('hip', 'hip'))
def s7(c, t):    # Chintu looks at Dadi... and bursts out laughing
    yard(c, t)
    tl = T('और ज़ोर से हँस')
    dadi(c, t, 1100, face=-.3, eyes='half', mouth='flat', arms=('hip', 'hip'))
    chintu(c, t, 860, face=.4, eyes='closed' if t > tl else 'wide', mouth='open' if t > tl else 'o', arms=('hold', 'hold') if t > tl else ('down', 'down'))
    if t > tl: pop(c, t, tl, 'हा हा हा!', 860, 470, 56, '#E8602A', 1.6)
def s8(c, t):    # "your specs are on your head!"
    yard(c, t)
    glow_specs(c, t, 1080)
    dadi(c, t, 1080, face=-.3, eyes='half', mouth='o', arms=('down', 'down'))
    chintu(c, t, 850, face=.4, mouth='open', arms=('down', 'gesture'), talk=sh.talking(t, 'दादी, आपका चश्मा', 'सिर पर है'))
    k = .5 + .5 * math.sin(t * 8)
    poly(c, [(1210, 335 + 10 * k), (1160, 380 + 10 * k), (1230, 370 + 10 * k)], '#D94F4A', 3)
def s9(c, t):    # Dadi touches her head: arey!
    yard(c, t)
    ta = T('अरे'); glow_specs(c, t, 980)
    dadi(c, t, 980, face=0, eyes='wide' if t > ta else 'half', mouth='o', brow=1 if t > ta else 0, arms=('down', 'hat'))
    pop(c, t, ta, 'अरे!', 1150, 580, 70, '#D94F4A', 1.2)
def s10(c, t):   # both laugh
    yard(c, t)
    dadi(c, t, 1080, face=-.3, eyes='closed', mouth='open', arms=('hold', 'hold'))
    chintu(c, t, 850, face=.3, eyes='closed', mouth='open', arms=('hold', 'hold'))
def s11(c, t):   # sorry Chintu, have a laddoo
    yard(c, t)
    dadi(c, t, 1080, face=-.4, mouth='smile', arms=('present', 'down'), talk=sh.talking(t, 'सॉरी चिंटू', 'लड्डू खा'))
    laddoo_plate(c, 1080 - 208 * SD, GS - 338 * SD + 6, .55)
    chintu(c, t, 840, face=.4, eyes='wide', mouth='open', sparkle=1)
def s12(c, t):   # lesson
    yard(c, t)
    c.drawCircle(960, 600, 200, fp('#FFE08A', 60, blur=30))
    dadi(c, t, 1090, face=-.3, mouth='smile', arms=('present', 'down'))
    chintu(c, t, 850, face=.3, mouth='smile', arms=('down', 'present'))
    for k in range(3):
        a = t * 1.2 + k * 2.1; heart(c, 970 + 170 * math.cos(a), 360 + 40 * math.sin(a * 1.3), 1.0)

sh.scene(0, s1, cx=960, zoom=(1.0, 1.08))
sh.scene(T('चिंटू! तूने मेरा') - .1, s2, cx=970)
sh.scene(T('नहीं दादी') - .1, s3, cx=980)
sh.scene(T('खाट के नीचे') - .4, s4, cx=900)
sh.scene(T('बिल्ली की टोकरी') - .1, s5, cx=950)
sh.scene(T('तुलसी के पास') - .1, s6, cx=970)
sh.scene(T('फिर चिंटू ने दादी') - .1, s7, cx=980)
sh.scene(T('दादी, आपका चश्मा') - .1, s8, cx=970, zoom=(1.0, 1.1))
sh.scene(T('दादी ने सिर पर') - .1, s9, cx=980, zoom=(1.05, 1.25), cy=560)
sh.scene(T('दादी भी हँस') - .1, s10, cx=965)
sh.scene(T('सॉरी चिंटू') - .1, s11, cx=960)
sh.scene(T('किसी पर शक') - .1, s12, cx=970, zoom=(1.0, 1.05))
sh.title('दादी का चश्मा कहाँ गया?', until=2.6)
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 40, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
