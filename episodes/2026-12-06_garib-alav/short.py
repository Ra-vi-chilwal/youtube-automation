import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt'); T, E = sh.cue, sh.end
G = 1010

def s1(c, t):    # hook: seth wrapped in ten quilts
    aangan_night(c, t); wrapped(c, 960, 1250, 1.25, KARODIMAL, t, n=10, eyes='wide', mouth='o', brow=1)
def s2(c, t):    # ₹100 board
    godown(c, t); actor(c, 1000, G, .9, KARODIMAL, t, face=-.2, mouth='smirk', arms=('gesture', 'hip'), talk=sh.talking(t, 'सौ रुपये में', 'रज़ाई बेचता था'))
    sign_board(c, 1000, 330, 'एक रज़ाई ₹100', s=.75)
def s3(c, t):    # one torn quilt
    house_inside(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 110))
    for x, s_, sp_ in ((790, .85, RAMU), (960, .6, CHHOTU), (1100, .6, MUNNI)): actor(c, x, G, s_, sp_, t, eyes='half', mouth='flat')
    under_razai(c, [790, 960, 1100], G, .75)
def s4(c, t):    # village alav
    aangan_night(c, t); alav(c, 960, G, .75, t, lit=t > T('और जल उठा') - .1)
    actor(c, 790, G, .6, MUNNI, t, face=.3, mouth='open'); actor(c, 1140, G, .85, FARMER, t, face=-.3, mouth='smile', arms=('present', 'down'))
    c.drawLine(1140 - 230 * .85, G - 380 * .85, 1140 - 70 * .85, G - 280 * .85, ink(14, '#7A4A22'))
def s5(c, t):    # royal alav, ₹10 ticket
    haveli_front(c, t); royal_chair(c, 860, G, .9); alav(c, 1150, G, 1.0, t)
    actor(c, 860, G, .85, KARODIMAL, t, face=.3, eyes='half', mouth='smirk', arms=('hip', 'hip'))
    sign_board(c, 960, 260, 'टिकट ₹10', s=.8)
def s6(c, t):    # the cat
    haveli_front(c, t); royal_chair(c, 860, G, .9); alav(c, 1150, G, 1.0, t)
    actor(c, 860, G, .85, KARODIMAL, t, face=.3, eyes='wide', mouth='o', brow=1)
    tc = T('और बिना टिकट')
    x = lerp(1320, 1080, ease(K(t, T('बस एक बिल्ली'), 1.2))) if t < tc else lerp(1080, 1400, ease(K(t, tc, .9)))
    cat(c, x, G, .8, t, walk=True)
def s7(c, t):    # wrapping up
    haveli_inside(c, t); wrapped(c, 960, G, .9, KARODIMAL, t, n=int(min(10, 11 * K(t, T('फिर सेठ ने लपेटीं'), 1.6))), eyes='wide', mouth='smile')
def s8(c, t):    # rolling down the hill
    hill(c, t); r = 120; k = K(t, T('फिसले'), T('सीधे रामू') - T('फिसले') + .8); x = lerp(1150, 760, k)
    razai_ball(c, x, slope_y(x) - r, r, t, rot=-(1150 - x) / r * 57.3)
def s9(c, t):    # counting
    aangan_night(c, t); n = 10 if t < T('एक, दो') else (9 if t < T('दो, तीन') + .2 else (8 if t < T('और दस') else 0))
    wrapped(c, 960, G, .85, KARODIMAL, t, n=n, eyes='wide', mouth='o')
    actor(c, 740, G, .55, CHHOTU, t, face=.4, mouth='open', arms=('hold', 'hold')); actor(c, 1180, G, .55, MUNNI, t, face=-.4, mouth='open', arms=('hold', 'hold'))
def s10(c, t):   # Munni gives her place, tea
    aangan_night(c, t); alav(c, 800, G, .6, t)
    actor(c, 985 + 3 * math.sin(t * 40), G, .85, KARODIMAL, t, face=-.2, eyes='wide', mouth='smile')
    razai(c, 985, G - 305 * .85, 270 * .85, 265 * .85, '#B8863E', patched=True)
    actor(c, 1160, G, .55, MUNNI, t, face=-.4, mouth='smile', arms=('present', 'down'))
def s11(c, t):   # moral
    chaupal_night(c, t); alav(c, 950, G, .7, t)
    actor(c, 790, G, .55, CHHOTU, t, face=.3, mouth='open'); actor(c, 1130, G, .85, KARODIMAL, t, face=-.3, mouth='smile')
    razai(c, 1130, G - 305 * .85, 270 * .85, 265 * .85, '#B8863E', patched=True)

def s9w(c, t):
    s9(c, t)
sh.scene(0, s1, cx=960, zoom=(1.0, 1.08), cy=520)
sh.scene(T('गाँव का सबसे कंजूस') - .1, s2, cx=1000, cy=560)
sh.scene(T('और गरीब रामू') - .1, s3, cx=950)
sh.scene(T('पर रामू के आँगन') - .1, s4, cx=960)
sh.scene(T('जलकर सेठ ने') - .1, s5, cx=960)
sh.scene(T('कोई नहीं आया') - .1, s6, cx=1000)
sh.scene(T('फिर सेठ ने लपेटीं') - .1, s7, cx=960)
sh.scene(T('फिसले') - .1, s8, cx=960, zoom=(1.0, 1.0))
sh.scene(T('बच्चों ने गिना') - .1, s9w, cx=960)
sh.scene(T('ठिठुरते सेठ को') - .1, s10, cx=1000)
sh.scene(T('गर्मी रज़ाई से नहीं') - .1, s11, cx=960)
sh.title('10 रज़ाई वाला सेठ', until=2.8, sub='गरीब का अलाव')
if __name__ == '__main__':
    if sys.argv[1:] == ['stills']:
        for tt in range(1, 50, 3):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/-home-claude-youtube-automation/01c0d151-a5e7-503f-8ae4-2cd90334bfc3/scratchpad/sh/sh_{tt:02d}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
