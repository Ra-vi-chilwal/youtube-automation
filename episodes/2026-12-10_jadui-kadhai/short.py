"""Short (separate, complete mini-story): दूध किसने पिया? — Instagram-safe layout (feet on GS, everything in the central square)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.16, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
S_ = .62; SM = .82
TX = 760                      # table x

def room(c, t): ghar_kamra(c, t)
def table(c, t, full=1.0, glass=True):
    small_table(c, TX, GS, .85)
    if glass: milk_glass(c, TX + 40, GS - 200 * .85, .8, full)
def monu(c, t, x, stache=False, **kw):
    actor(c, x, GS, S_, MONU, t, **kw)
    if stache: milk_moustache(c, x, GS, S_, kw.get('face', 0))
def maa(c, t, x, **kw): actor(c, x, GS, SM, MONU_MAA, t, **kw)
def kitty(c, t, x, **kw): cat(c, x, GS, .8, t, **kw)
def blush(c, x, face=0.0):
    for dx in (-46, 46): c.drawCircle(x + (dx + face * 34) * S_, GS - 470 * S_ + 30 * S_, 16 * S_ * 1.4, fp('#F27A8A', 150, blur=4))
def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=.9):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def heart(c, x, y, s=1.0):
    p = skia.Path(); p.moveTo(x, y + 26 * s); p.cubicTo(x - 50 * s, y - 6 * s, x - 26 * s, y - 40 * s, x, y - 16 * s)
    p.cubicTo(x + 26 * s, y - 40 * s, x + 50 * s, y - 6 * s, x, y + 26 * s); p.close(); shape(c, p, '#E8506A', 3)
def qmark(c, t, x, y):
    dtext(c, '?', x, y + 6 * math.sin(t * 6), 110, SERIF, '#3A7EC8', 'center', 255, wght=700)

def s1(c, t):    # hook: innocent Monu (with a milk moustache!) and the cat, empty glass
    room(c, t); table(c, t, 0)
    monu(c, t, 1000, stache=True, face=-.1, eyes='half', mouth='smile', arms=('hold', 'hold'))
    kitty(c, t, 1170); qmark(c, t, 1240, 640)
def s2(c, t):    # Maa puts the glass on the table and goes out
    room(c, t); table(c, t, 1.0)
    k = K(t, T('और बाहर चली गईं') - .2, 1.6)
    maa(c, t, lerp(940, 1300, ease(k)), face=.3 if k > 0 else -.3, mouth='smile', arms=('present', 'down') if k == 0 else ('down', 'down'), walk=0 < k < 1)
    kitty(c, t, 640)
def s3(c, t):    # this way, that way... gulp gulp gulp
    room(c, t)
    tg = T('और गट गट गट')
    look = -.6 if t < T('उधर देखा') else .6
    if t < tg - .3:
        table(c, t, 1.0)
        monu(c, t, 960, face=look, eyes='half', mouth='smirk', brow_tilt=-1, arms=('down', 'down'))
    else:
        table(c, t, glass=False)
        k = min(1, (t - tg) / 1.6)
        monu(c, t, 960, stache=t > tg + 1.4, face=0, eyes='closed', mouth='o', arms=('chin', 'chin'))
        c.save(); c.translate(985, GS - 372 * S_); c.rotate(-120 + 15 * k); milk_glass(c, 0, 60, .5, 1 - k); c.restore()
        for i, (px, py) in enumerate(((730, 640), (1110, 560), (760, 480))): pop(c, t, tg + .45 * i, 'गट!', px, py, 76)
def s4(c, t):    # Maa returns: who drank the milk?
    room(c, t); table(c, t, 0)
    k = K(t, T('माँ लौटीं') - .1, 1.0)
    maa(c, t, lerp(1300, 1180, ease(k)), face=-.4, mouth='open', brow=1, arms=('down', 'hip'), walk=0 < k < 1,
        talk=sh.talking(t, 'मोनू, दूध किसने'))
    monu(c, t, 940, stache=True, face=.3, eyes='wide', mouth='o')
    speech(c, t, T('मोनू, दूध किसने'), E('मोनू, दूध किसने') + .5, 'दूध किसने पिया?', 920, 400, size=40, tail=(.9, .6))
def s5(c, t):    # Monu points at the cat
    room(c, t); table(c, t, 0)
    monu(c, t, 900, stache=True, face=.4, mouth='open', brow=1, arms=('down', 'present'), talk=sh.talking(t, 'बिल्ली ने, माँ'))
    kitty(c, t, 1160)
    speech(c, t, T('बिल्ली ने, माँ'), E('बिल्ली ने, माँ') + .6, 'बिल्ली ने, माँ!', 900, 400, size=42, tail=(0, .5))
def s6(c, t):    # the cat: meow?
    room(c, t); table(c, t, 0)
    kitty(c, t, 1000); qmark(c, t, 1100, 640)
    monu(c, t, 820, stache=True, face=.4, eyes='half', mouth='smirk', arms=('down', 'present'))
    speech(c, t, T('बिल्ली बोली, म्याऊँ'), E('बिल्ली बोली, म्याऊँ') + .9, 'म्याऊँ???', 1060, 600, size=50, tail=(.2, 1))
def s7(c, t):    # Maa laughs: then how is the cat's moustache on YOUR mouth?
    room(c, t); table(c, t, 0)
    maa(c, t, 1150, face=-.4, eyes='closed' if t < T('तो बिल्ली की मूँछ') else 'dot', mouth='open', arms=('down', 'present'),
        talk=sh.talking(t, 'तो बिल्ली की मूँछ', 'मुँह पर कैसे आई'))
    monu(c, t, 880, stache=True, face=.3, eyes='wide', mouth='o')
def s8(c, t):    # close-up: the milk moustache
    room(c, t)
    monu(c, t, 960, stache=True, face=0, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'))
    c.drawCircle(960, GS - 400 * S_, 120, fp('#FFF6C8', 40 + 30 * math.sin(t * 8), blur=30))
def s9(c, t):    # Monu, shy: sorry Maa
    room(c, t); table(c, t, 0)
    monu(c, t, 900, stache=True, face=.3, eyes='half', mouth='flat', brow_tilt=1, arms=('hold', 'hold'), talk=sh.talking(t, 'सॉरी माँ', 'मैंने पिया था'))
    blush(c, 900, .3)
    maa(c, t, 1150, face=-.4, mouth='smile', arms=('down', 'hip'))
    speech(c, t, T('सॉरी माँ'), E('मैंने पिया था') + .4, 'सॉरी माँ!', 880, 400, size=42, tail=(0, .5))
def s10(c, t):   # hug + well done
    room(c, t)
    maa(c, t, 1020, face=-.3, eyes='closed', mouth='open', arms=('present', 'present'), talk=sh.talking(t, 'सच बोलने के लिए', 'शाबाश'))
    monu(c, t, 900, stache=True, face=.3, eyes='closed', mouth='smile', arms=('present', 'present'))
    for k in range(3):
        a = t * 1.2 + k * 2.1; hx_, hy_ = 960 + 160 * math.cos(a), 500 + 40 * math.sin(a * 1.3)
        heart(c, hx_, hy_, 1.0)
def s11(c, t):   # lesson: the lie-moustache never hides (cat gets its own bowl)
    room(c, t)
    c.drawCircle(960, 560, 180, fp('#FFE08A', 60, blur=30))
    maa(c, t, 1130, face=-.3, mouth='smile')
    monu(c, t, 860, stache=True, face=.3, mouth='smile', arms=('present', 'down'))
    milk_bowl(c, 1000, GS, .8); cat(c, 1010, GS, .7, t)

sh.scene(0, s1, cx=1040, zoom=(1.0, 1.08))
sh.scene(T('माँ ने मेज़ पर') - .1, s2, cx=980)
sh.scene(T('मोनू ने इधर देखा') - .1, s3, cx=900)
sh.scene(T('माँ लौटीं') - .1, s4, cx=1040)
sh.scene(T('मोनू ने बिल्ली की तरफ़') - .1, s5, cx=1020)
sh.scene(T('बिल्ली बोली, म्याऊँ') - .1, s6, cx=940, zoom=(1.0, 1.12))
sh.scene(T('माँ हँस पड़ीं') - .1, s7, cx=1010)
sh.scene(T('मोनू के होंठों पर') - .1, s8, cx=960, zoom=(1.15, 1.45), cy=620)
sh.scene(T('मोनू शरमा गया') - .1, s9, cx=1020)
sh.scene(T('माँ ने गले लगाया') - .1, s10, cx=960)
sh.scene(T('झूठ की मूँछ') - .1, s11, cx=990, zoom=(1.0, 1.05))
sh.title('दूध किसने पिया?', until=2.6)
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 45, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
