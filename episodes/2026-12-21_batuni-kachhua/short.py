"""Short (separate, complete mini-tale, same Panchatantra/animal series): खरगोश और कछुआ की रेस — Instagram-safe
(feet on GS, everything within cx ± 280). Ends with the pull line + end card (long video's thumbnail) -> 'बातूनी कछुआ और दो हंस'."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from cartoon import _grad
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.18, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
KS, RS = .6, .64                     # tortoise / rabbit scale

def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=.9):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def sparkles(c, t, x, y, r=110, col='#F2C84A'):
    for k in range(6):
        a = t * 1.4 + k * 1.05; sx_, sy_ = x + r * math.cos(a), y + r * .6 * math.sin(a * 1.3)
        c.drawLine(sx_ - 12, sy_, sx_ + 12, sy_, ink(3.5, col)); c.drawLine(sx_, sy_ - 12, sx_, sy_ + 12, ink(3.5, col))
def start_line(c, x):
    for k in range(8): rect(c, x - 6, GS - 70 + k * 18, x + 6, GS - 52 + k * 18, '#FFFFFF' if k % 2 else '#2A1D12', 1.5)
def track(c, t): jungle_path(c, t)
def tree_bg(c, t): jungle_path(c, t); bargad(c, 1080, GS + 10, .45, t)
def kam(c, x, t, **kw): kachhua(c, x, GS, KS, t, **{**dict(face=1), **kw})
def rab(c, x, t, **kw): khargosh(c, x, GS, RS, t, **{**dict(face=1), **kw})
def speed(c, t, x, y, d=-1):
    for k in range(5):
        xx = x + d * ((t * 900 + k * 120) % 360); c.drawLine(xx, y + k * 22 - 50, xx + d * 90, y + k * 22 - 50, ink(4, '#FFFFFF', 210))
def dust(c, t, x, y):
    for k in range(5):
        u = (t * 1.6 + k / 5) % 1; circ(c, x - 120 * u, y - 20 - 30 * u, 14 + 20 * u, '#E8D8B8', 2)

def s1(c, t):     # hook: rabbit grinning, tortoise ready at the start line
    track(c, t); start_line(c, 1150); rab(c, 1060, t, face=1, mouth='grin', arms='hip'); kam(c, 790, t, brow=.6)
def s2(c, t):
    track(c, t); start_line(c, 1150)
    rab(c, 1060, t, face=-1, arms='point', talk=sh.talking(t, 'घमंडी खरगोश बोला', 'रेस लगा')); kam(c, 770, t, eyes='dot', mouth='flat')
def s3(c, t):     # 1, 2, 3
    track(c, t); start_line(c, 1150); t0 = T('एक, दो, तीन')
    rab(c, 1060, t, face=1, arms='up', mouth='grin'); kam(c, 790, t, brow=.8, mouth='flat')
    pop(c, t, t0, 'एक!', 960, 410, 90, '#D94F4A', .5); pop(c, t, t0 + .45, 'दो!', 960, 410, 90, '#E8A020', .5); pop(c, t, t0 + .9, 'तीन!', 960, 410, 100, '#2E8A3E', .8)
def s4(c, t):     # rabbit zooms off
    track(c, t); t0 = T('खरगोश सर्र से'); k = K(t, t0, .9); x = lerp(1000, 1500, k * k)
    kam(c, 790, t, eyes='wide', mouth='o'); rab(c, x, t, pose='run', mouth='grin'); speed(c, t, x - 100, GS - 140); dust(c, t, x - 40, GS)
    pop(c, t, t0 + .1, 'सर्र!', 1050, 410, 90, '#3A7EC8', 1.0)
def s5(c, t):     # tortoise walks slowly, never stops
    track(c, t); t0 = T('कछुआ धीरे धीरे'); x = lerp(800, 1050, K(t, t0, 4.0))
    kam(c, x, t, walk=True, brow=.6, mouth='smile'); pop(c, t, t0 + .8, 'टुक... टुक...', 960, 410, 70, '#2E8A3E', 2.2)
def s6(c, t):     # rabbit at the tree looks back and laughs
    tree_bg(c, t); rab(c, 960, t, face=-1, arms='point', talk=sh.talking(t, 'हा हा', 'बहुत पीछे है'), eyes='happy')
    pop(c, t, T('हा हा') , 'हा हा!', 960, 410, 80, '#2E9A4A', 1.0)
def s7(c, t):     # nap
    tree_bg(c, t); tz = T('और वो पेड़ के नीचे')
    if t < tz: rab(c, 960, t, face=-1, arms='up', mouth='o', talk=sh.talking(t, 'थोड़ा सो लेता', 'लेता हूँ'))
    else: khargosh(c, 960, GS, RS, t, face=1, pose='sleep'); zzz(c, 1040, GS - 140, t)
def s8(c, t):     # tortoise walks past the sleeping rabbit
    tree_bg(c, t); khargosh(c, 960, GS, RS, t, face=1, pose='sleep'); zzz(c, 1040, GS - 140, t)
    t0 = T('कछुआ चलता रहा'); x = lerp(720, 1180, K(t, t0, 3.6)); kam(c, x, t, walk=True, mouth='smile')
def s9(c, t):     # rabbit wakes: the tortoise is near the line!
    track(c, t); finish_line(c, 1110, GS, .55, t)
    rab(c, 820, t, face=1, eyes='wide', mouth='o', arms='up'); kam(c, 1040, t, walk=True, mouth='grin')
    pop(c, t, T('खरगोश जागा') + .3, '?!', 820, 410, 100, '#3A7EC8', 1.4)
def s10(c, t):    # he runs, but too late
    track(c, t); t0 = T('वो भागा'); x = lerp(700, 980, K(t, t0, 1.6)); fl = K(t, t0 + .5, .6)
    finish_line(c, 1110, GS, .55, t, broken=fl); kam(c, lerp(1060, 1150, K(t, t0 + .3, 1.2)), t, walk=fl < 1, mouth='grin', eyes='happy')
    rab(c, x, t, pose='run', mouth='o', eyes='wide', sweat=True); speed(c, t, x - 90, GS - 140)
def s11(c, t):    # tortoise wins
    track(c, t); finish_line(c, 1150, GS, .55, t, broken=1)
    kam(c, 1000, t, crown='#F2C84A', mouth='grin', eyes='happy'); rab(c, 790, t, face=1, mouth='sad', arms='down')
    sparkles(c, t, 1020, GS - 160, 150); pop(c, t, T('कछुआ जीत गया') + .2, 'जीत गया!', 960, 410, 90, '#E8A020', 1.6)
def s12(c, t):    # lesson
    track(c, t); kam(c, 1030, t, crown='#F2C84A', mouth='smile'); rab(c, 820, t, face=1, mouth='smile', arms='wave'); sparkles(c, t, 960, GS - 200, 200)
def s13(c, t):    # pull to the long video: Kambu flying with the two swans
    aasmaan(c, t, 'jungle'); udaan(c, 960, 520, .45, t, gap=500)

sh.scene(0, s1, cx=960, zoom=(1.0, 1.06))
sh.scene(T('घमंडी खरगोश बोला') - .1, s2, cx=930)
sh.scene(T('एक, दो, तीन') - .1, s3, cx=940)
sh.scene(T('खरगोश सर्र से') - .1, s4, cx=1000)
sh.scene(T('कछुआ धीरे धीरे') - .1, s5, cx=930)
sh.scene(T('खरगोश ने पीछे') - .1, s6, cx=980)
sh.scene(T('थोड़ा सो लेता') - .1, s7, cx=990)
sh.scene(T('कछुआ चलता रहा') - .1, s8, cx=960)
sh.scene(T('खरगोश जागा') - .1, s9, cx=960)
sh.scene(T('वो भागा') - .1, s10, cx=960)
sh.scene(T('कछुआ जीत गया') - .1, s11, cx=960, zoom=(1.0, 1.08))
sh.scene(T('धीरे चलो, पर') - .1, s12, cx=930, zoom=(1.0, 1.05))
sh.scene(T('बातूनी कछुए की') - .1, s13, cx=960)
sh.title('खरगोश और कछुआ', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('बातूनी कछुए की') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 40, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
