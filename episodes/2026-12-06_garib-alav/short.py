"""Short (separate, complete mini-story): पैसों का पेड़? — Instagram-safe layout (feet on GS, everything in the central square)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.14); T, E = sh.cue, sh.end
TX = 1040          # where things are sown / the tree grows

def yard(c, t): courtyard(c, t)
def kid(c, t, x=860, **kw): actor(c, x, GS, .62, CHHOTU, t, **kw)
def dada(c, t, x=1180, **kw): actor(c, x, GS, .85, DADAJI, t, **kw)

def s1(c, t):    # hook: does money grow on trees?
    yard(c, t); kid(c, t, 900, face=.3, eyes='wide', mouth='o', arms=('chin', 'down'), sparkle=1)
    for k in range(3): circ(c, 1040 + k * 55, 470 - 25 * k + 8 * math.sin(t * 3 + k), 22, '#F2C84A', 3)
def s2(c, t):    # sows a coin
    yard(c, t); kid(c, t, 900, face=.4, mouth='smile', arms=('present', 'down'), talk=sh.talking(t, 'आज़मा के', 'देखते हैं'))
    mound(c, TX, GS, 1.0, coin=True, t=t)
    if t > T('और रोज़ पानी'): lota(c, 1090, GS - 300, 1.0, t, pour=True)
def s3(c, t):    # weeks pass, nothing
    yard(c, t); mound(c, TX, GS, 1.0, coin=True, t=t)
    kid(c, t, 880, face=.4, eyes='half' if t > T('कुछ नहीं उगा') else 'dot', mouth='flat' if t > T('कुछ नहीं उगा') else 'smile',
        brow_tilt=1 if t > T('छोटू उदास') else 0)
    sun = 1 if t < T('दो हफ़्ते') else 2
    for k in range(sun): circ(c, 760 + k * 140, 330, 50, '#FFE08A', 4)
def s4(c, t):    # dadaji gives a mango seed
    yard(c, t); kid(c, t, 820, face=.4, eyes='wide', mouth='o')
    dada(c, t, 1120, face=-.4, mouth='smile', arms=('present', 'down'), talk=sh.talking(t, 'इसे बोओ', 'बेटा'))
    oval(c, 1120 - 150 * .85 - 22, GS - 300 * .85 - 14, 1120 - 150 * .85 + 22, GS - 300 * .85 + 14, '#D8B87A', 3)
def s5(c, t):    # sows, waters, sprout grows into a tree
    yard(c, t); t0 = T('पौधा निकला'); t1 = T('बन गया आम का पेड़')
    g = 0 if t < t0 else min(1, .06 + .94 * K(t, t0, t1 - t0 + .5))
    mango_tree(c, TX, GS, g, t)
    if g < .3: mound(c, TX, GS, .8)
    kid(c, t, 830, face=.4, mouth='smile' if g < 1 else 'open', eyes='wide' if g >= 1 else 'dot', arms=('present', 'down'))
    if t < t0 + 1.5: lota(c, 1080, GS - 260, .8, t, pour=True)
def s6(c, t):    # sells mangoes, gullak full
    yard(c, t); mango_tree(c, 1110, GS, .85, t, fruit=True)
    kid(c, t, 840, face=.3, mouth='open', arms=('present', 'down')); mango_basket(c, 1000, GS, .75)
    gullak(c, 730, GS, .9);
    if t > T('और गुल्लक भर गई'): coins_out(c, 730, GS - 130, 1.2)
def s7(c, t):    # punchline
    yard(c, t); mango_tree(c, 960, GS - 40, .8, t, fruit=True)
    kid(c, t, 820, face=.4, eyes='closed', mouth='open', arms=('hat', 'down'), talk=sh.talking(t, 'दादा जी, पैसे', 'पेड़ पर ही उगे'))
    dada(c, t, 1130, face=-.4, mouth='smile', arms=('gesture', 'down'), talk=sh.talking(t, 'हाँ बेटा', 'मेहनत वाले पेड़ पर'))
    if T('दादा जी बोले') - .1 < t: speech(c, t, T('हाँ बेटा'), E('मेहनत वाले पेड़ पर') + .6, 'मेहनत वाला पेड़!', 960, 330, size=50)
def s8(c, t):    # outro
    yard(c, t); mango_tree(c, 960, GS - 40, .8, t, fruit=True)
    kid(c, t, 820, face=.3, mouth='smile', arms=('present', 'down')); dada(c, t, 1120, face=-.3, mouth='smile')
    mango_basket(c, 960, GS, .7)

sh.scene(0, s1, cx=960, zoom=(1.0, 1.06))
sh.scene(T('छोटू ने सोचा') - .1, s2, cx=960)
sh.scene(T('एक हफ़्ता बीता') - .1, s3, cx=960)
sh.scene(T('तब दादा जी ने') - .1, s4, cx=970)
sh.scene(T('छोटू ने गुठली बोई') - .1, s5, cx=960, zoom=(1.0, 1.0))
sh.scene(T('गर्मी में छोटू') - .1, s6, cx=960)
sh.scene(T('छोटू हँसा') - .1, s7, cx=975)
sh.scene(T('और कहानियों के लिए') - .1, s8, cx=970, zoom=(1.0, 1.04))
sh.title('पैसों का पेड़?', until=2.6)
if __name__ == '__main__':
    if sys.argv[1:] == ['stills']:
        for tt in range(1, 45, 3):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/-home-claude-youtube-automation/01c0d151-a5e7-503f-8ae4-2cd90334bfc3/scratchpad/sh/sh_{tt:02d}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
