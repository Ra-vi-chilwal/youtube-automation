"""Short (its own complete mini-tale, same jungle animals): हाथी, बंदर और तीतर — सबसे बड़ा कौन? (Jataka, "Tittira Jataka" /
the partridge, the monkey and the elephant under the banyan). Hook = a riddle question. Twist: the tiny partridge planted the tree.
Instagram-safe (cx ± 280, feet on GS). Ends with the pull line + end card -> 'घमंडी हाथी और नटखट बंदर'."""
import sys, os, math, random
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from cartoon import _grad
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', voice='hf_beta', style='pill', speed=1.0, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
CX = 960

def pop(c, t, t0, txt, x, y, size=80, col='#E8402A', dur=1.0):
    if t0 <= t <= t0 + dur: dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def tree(c, t): jungle_path(c, t, 'day'); bargad(c, CX - 360, GS - 20, .75, t)
def three(c, t, tk=None, **kw):
    hathi(c, CX + 205, GS, .42, t, face=-1, talk=tk == 'h', **kw.get('h', {}))
    monkey(c, CX - 200, GS, .55, t, face=1, talk=tk == 'm', **kw.get('m', {}))
    titar(c, CX - 30, GS, .45, t, face=1, talk=tk == 't', **kw.get('ti', {}))
def flash(c, t, a=90): c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#6A4A22', a))
def s1(c, t):
    tree(c, t); three(c, t, m=dict(eyes='wide', mouth='o'), h=dict(eyes='wide', mouth='o'), ti=dict(eyes='wide'))
    for k, x in enumerate((CX - 170, CX, CX + 170)): pop(c, t, .3 + k * .5, '?', x, 470, 110, '#FFD600', 3.0)
def s2(c, t): tree(c, t); three(c, t)
def s3(c, t):
    tree(c, t); three(c, t, m=dict(arms=('down', 'fist')), h=dict(trunk='up'))
    pop(c, t, T('पहले कौन खाएगा'), 'मैं पहले!', CX - 110, 520, 70, '#E8402A', 1.4); pop(c, t, T('पहले कौन बोलेगा'), 'नहीं, मैं!', CX + 170, 470, 70, '#3A5AA8', 1.4)
def s4(c, t):
    tree(c, t); titar(c, CX - 40, GS + 130, 1.45, t, face=1, talk=sh.talking(t, 'तीतर बोला, जो सबसे', 'सब मानेंगे'))
def s5(c, t): tree(c, t); three(c, t, m=dict(arms=('down', 'scratch')), h=dict(eyes='half'))
def s6(c, t):
    jungle_path(c, t, 'day'); hathi(c, CX + 120, GS + 230, .85, t, face=-1, talk=sh.talking(t, 'हाथी बोला, जब मैं', 'छोटी सी झाड़ी था'))
def s7(c, t):
    jungle_path(c, t, 'day'); flash(c, t); jhadi_k = 1.0
    for dx in (-60, 0, 60): circ(c, CX + dx, GS - 40, 70, '#4E9A3E', 4)
    k = K(t, T('मैं उसके ऊपर से'), 3.0); hathi(c, lerp(CX - 380, CX + 200, k), GS, .32, t, face=1, walk=0 < k < 1, eyes='closed', mouth='open')
    pop(c, t, T('गुदगुदी करती थीं'), 'हि हि हि!', CX, 520, 80, '#E05AA8', 2.0)
def s8(c, t):
    tree(c, t); monkey(c, CX, GS + 280, 1.3, t, face=.2, eyes='closed', mouth='open', talk=sh.talking(t, 'जब मैं बच्चा था, मैं ज़मीन', 'पत्तियाँ खा लेता था'))
def s9(c, t):
    jungle_path(c, t, 'day'); flash(c, t)
    c.drawLine(CX + 60, GS, CX + 60, GS - 120, ink(8, '#7A5032'))
    for (dx, dy) in ((-30, -130), (30, -150), (60, -120), (90, -140)): circ(c, CX + dx + 60, GS + dy, 30, '#4E9A3E', 3)
    monkey(c, CX - 80, GS, .4, t, face=1, arms=('down', 'eat'), eyes='closed', mouth='open')
def s10(c, t):
    tree(c, t); three(c, t, m=dict(eyes='wide')); titar(c, CX, GS, .45, t, face=1, eyes='half')
def s11(c, t): tree(c, t); titar(c, CX - 40, GS + 130, 1.45, t, face=1, mouth='smile', eyes='closed')
def s12(c, t):
    jungle_path(c, t, 'day'); flash(c, t)
    k = K(t, T('और उसका बीज'), 1.2); titar(c, CX - 200, GS, .45, t, face=1)
    circ(c, lerp(CX - 140, CX + 120, k), lerp(GS - 100, GS - 6, k), 12, '#7A5032', 2)
def s13(c, t):
    g = ease(K(t, T('ये पूरा पेड़') - .3, 2.0)); jungle_path(c, t, 'day')
    c.save(); c.translate(CX, GS + 40); c.scale(.15 + .6 * g, .15 + .6 * g); bargad(c, 0, 0, 1.0, t); c.restore()
    titar(c, CX + 220, GS, .45, t, face=-1, talk=sh.talking(t, 'ये पूरा पेड़', 'बीज से उगा है'))
    sparkles_around(c, t, CX, 450, 260, 200, 8, '#FFFFFF', 14)
def s14(c, t):
    tree(c, t); hathi(c, CX + 140, GS, .42, t, face=-1, eyes='wide', mouth='o'); monkey(c, CX - 140, GS, .55, t, face=1, eyes='wide', mouth='o')
    pop(c, t, T('मुँह खोले देखते'), 'क्या?!', CX, 480, 100, '#E8402A', 1.6)
def s15(c, t):
    tree(c, t); hathi(c, CX + 170, GS + 10, .42, t, face=-1, eyes='closed', trunk='down'); monkey(c, CX - 170, GS + 10, .55, t, face=1, eyes='closed', arms=('chest', 'chest'))
    titar(c, CX, GS, .45, t, face=1, hop=True); sparkles_around(c, t, CX, 600, 120, 80, 6, '#FFE45A', 12)
def s16(c, t):
    tree(c, t); three(c, t, m=dict(eyes='closed', mouth='open'), h=dict(eyes='closed', trunk='up'), ti=dict(hop=True)); singing_notes(c, t, CX, 450, 3, '#E8402A')
def s17(c, t):
    tree(c, t); titar(c, CX - 120, GS, .5, t, face=1, talk=sh.talking(t, 'सीख, बड़ा वो नहीं', 'अनुभव हो')); hathi(c, CX + 160, GS, .42, t, face=-1)
def s18(c, t):
    tapu_nadi(c, t, 'day', tree_x=CX + 150, tree_s=.6); hathi(c, CX - 120, GS + 180, .5, t, face=1); monkey(c, CX - 160, GS - 140, .45, t, face=1, arms=('down', 'wave'))

sh.scene(0, s1, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('एक बरगद के पेड़') - .1, s2, cx=CX)
sh.scene(T('पर रोज़ झगड़ा') - .1, s3, cx=CX, zoom=(1.0, 1.08))
sh.scene(T('तीतर बोला, जो सबसे') - .1, s4, cx=CX)
sh.scene(T('पर सबसे बड़ा है कौन') - .1, s5, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('हाथी बोला, जब मैं') - .1, s6, cx=CX)
sh.scene(T('मैं उसके ऊपर से') - .1, s7, cx=CX)
sh.scene(T('बंदर हँसा') - .1, s8, cx=CX)
sh.scene(T('मैं ज़मीन पर बैठे') - .1, s9, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('अब दोनों ने तीतर') - .1, s10, cx=CX)
sh.scene(T('तीतर मुस्कुराया') - .1, s11, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('बहुत पहले, मैंने दूर') - .1, s12, cx=CX)
sh.scene(T('ये पूरा पेड़') - .1, s13, cx=CX)
sh.scene(T('हाथी और बंदर, मुँह') - .1, s14, cx=CX)
sh.scene(T('फिर दोनों ने सिर') - .1, s15, cx=CX, zoom=(1.0, 1.08))
sh.scene(T('और उस दिन के बाद') - .1, s16, cx=CX)
sh.scene(T('सीख, बड़ा वो नहीं') - .1, s17, cx=CX)
sh.scene(T('अब गज्जू और चिंटू') - .1, s18, cx=CX)
sh.title('सबसे बड़ा कौन?', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('अब गज्जू और चिंटू') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh2', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 95, 4)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh2/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'short_music.mp3'))
