import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt'); T, E = sh.cue, sh.end
G = 1010

def board100(c): sign_board(c, 1530, 470, 'शहर वाला पिज़्ज़ा', sub='सिर्फ़ ₹100', s=.8)
def fly(c, t, t0, t1, x0, y0, x1, y1, bs=.5, hs=.75):
    k = ease(K(t, t0, t1 - t0)); bx = lerp(x0, x1, k); by = lerp(y0, y1, k) + 10 * math.sin(t * 2)
    fy = by + 300 * bs + 640 * hs
    for dx in (-1, 1): c.drawLine(bx + dx * 70 * bs, by + 240 * bs, bx + dx * 90 * hs, fy - 560 * hs, ink(4))
    actor(c, bx, fy, hs, HALWAI, t, face=.2, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'), walk=True, phase=1)
    dough_balloon(c, bx, by, bs, t)
def sack(c, x, y, tip):
    from doc import text as dtext, SERIF
    c.save(); c.translate(x, y); c.rotate(-70 * tip)
    p = skia.Path(); p.moveTo(-80, 0); p.lineTo(-90, -200); p.quadTo(0, -230, 90, -200); p.lineTo(80, 0); p.close(); shape(c, p, '#D8C49E', 5)
    dtext(c, 'ख़मीर', 0, -80, 44, SERIF, '#7A1E12', 'center', 255, wght=700); c.restore()

def s1(c, t):    # the ₹100 board
    chauraha(c, t); actor(c, 1530, G - 60, .9, HALWAI, t, face=-.3, mouth='smirk', arms=('hip', 'gesture')); halwai_counter(c, t); board100(c)
def s2(c, t):    # laddoo-sized pizza
    chauraha(c, t); actor(c, 1530, G - 60, .9, HALWAI, t, face=-.3, mouth='smirk', arms=('present', 'down')); halwai_counter(c, t)
    c.drawCircle(1380, 770, 70, fp('#FFF2A8', 120 + 40 * math.sin(t * 5), blur=20)); tiny_pizza(c, 1380, 770, 1.3)
    speech(c, t, T('और पिज़्ज़ा इतना छोटा'), E('जितना एक लड्डू') + .4, 'ये पिज़्ज़ा है या बटन?', 1430, 330, size=46)
def s3(c, t):    # dadi's tawa pizza
    house_inside(c, t); actor(c, 760, G, .85, DADI, t, face=.4, arms=('present', 'down'), mouth='smile')
    chulha(c, 1080, G, .9, t)
    if t > T('देसी पिज़्ज़ा बनाया') - .2: pizza(c, 1080, G - 160, .85, t)
def s3b(c, t):   # everybody eats free
    village(c, t)
    for x, sp_, s_ in ((700, OLD_MAN, .85), (900, GOLU, .6), (1060, PINKI, .6), (1230, WOMAN, .85)):
        actor(c, x, G, s_, sp_, t, face=.2, eyes='closed', mouth='open', arms=('present', 'down')); pizza(c, x - 150 * s_ / .9, G - 330 * s_, .5, t, steam=False)
def s4(c, t):    # jealous halwai
    chauraha(c, t); actor(c, 960, 1250, 1.4, HALWAI, t, face=-.1, eyes='half', mouth='smirk', arms=('chin', 'gesture'), sparkle=1, talk=sh.talking(t, 'मैं बनाऊँगा', 'सबसे बड़ा पिज़्ज़ा'))
    speech(c, t, T('मैं बनाऊँगा'), E('सबसे बड़ा पिज़्ज़ा') + .4, 'सबसे बड़ा पिज़्ज़ा!', 960, 270)
def s5(c, t):    # whole sack of yeast
    mela(c, t); actor(c, 790, G, .9, HALWAI, t, face=.4, mouth='smirk', arms=('present', 'down'))
    dough(c, 1010, G, .6, t); sack(c, 1180, G, ease(K(t, T('डाल दी पूरी बोरी') - .3, 1.2)))
    speech(c, t, T('दादी ने कहा था'), E('चुटकी भर ख़मीर') + .3, 'बस चुटकी भर!', 960, 300)
    speech(c, t, T('डाल दी पूरी बोरी'), E('डाल दी पूरी बोरी') + .5, 'पूरी बोरी!', 960, 300)
def s6(c, t):    # rising, balloon
    mela(c, t); actor(c, 720, G, .9, HALWAI, t, face=.4, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'))
    tb = T('और बन गया गुब्बारा')
    if t < tb: dough(c, 1000, G, lerp(.7, 4.5, ease(K(t, T('आटा फूलता गया'), tb - T('आटा फूलता गया')))), t, 1)
    else: dough_balloon(c, 1000, lerp(700, 420, ease(K(t, tb, 1.2))), lerp(.5, .65, ease(K(t, tb, 1.2))), t)
def s7(c, t):    # up and away
    mela(c, t); fly(c, t, T('हलवाई हवा में उड़ा') - .2, T('और सीधा तालाब') + .3, 960, 230, 960, -500, bs=.55, hs=.8)
def s8(c, t):    # splash
    talab(c, t); fly(c, t, T('और सीधा तालाब') - .1, T('छपाक'), 850, -400, 850, 330, bs=.4, hs=.5); splash(c, 850, 790, t, T('छपाक'), 1.2)
    k = (t - T('छपाक')) / .4
    if 0 <= k <= 1: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFF8E0', 255 * (1 - k)))
def s9(c, t):    # dough, fish
    talab(c, t); actor(c, 960 + 3 * math.sin(t * 40), 1250, 1.4, HALWAI, t, face=.1, eyes='wide', mouth='o', brow=1); flour_on(c, 960, 1250, 1.4, t, .8)
    if t > T('कान में एक मछली') - .1: fish(c, 1130, 590, 1.4, t)
def s10(c, t):   # the whole village's pizza
    mela(c, t); actor(c, 760, 860, .6, GOLU, t, face=.4, mouth='open'); actor(c, 1160, 860, .6, PINKI, t, face=-.4, mouth='open')
    pizza_line(c, 960, t)
def s11(c, t):
    village(c, t); actor(c, 800, G, .6, GOLU, t, face=.3, arms=('present', 'down')); pizza(c, 760, G - 230, .45, t, steam=False)
    actor(c, 1130, G, .9, HALWAI, t, face=-.3, mouth='smile', arms=('down', 'gesture'))

sh.scene(0, s1, cx=1530, zoom=(1.0, 1.08), cy=560)
sh.scene(T('और पिज़्ज़ा इतना छोटा') - .1, s2, cx=1400, zoom=(1.1, 1.3), cy=640)
sh.scene(T('तब दादी ने तवे') - .1, s3, cx=930)
sh.scene(T('और पूरे गाँव को') - .1, s3b, cx=960)
sh.scene(T('जलकर हलवाई बोला') - .1, s4, cx=960, cy=560)
sh.scene(T('दादी ने कहा था') - .1, s5, cx=980)
sh.scene(T('आटा फूलता गया') - .1, s6, cx=870)
sh.scene(T('हलवाई हवा में उड़ा') - .1, s7, cx=960, zoom=(1.0, 1.0))
sh.scene(T('और सीधा तालाब') - .1, s8, cx=850, zoom=(1.0, 1.0))
sh.scene(T('सिर पर आटा') - .1, s9, cx=1000, cy=560)
sh.scene(T('फिर पूरे गाँव ने') - .1, s10, cx=960)
sh.scene(T('पूरी कहानी') - .1, s11, cx=960)
sh.title('गाँव में पिज़्ज़ा', until=2.8, sub='और लालची हलवाई')
if __name__ == '__main__':
    if sys.argv[1:] == ['stills']:
        for tt in range(1, 46, 3):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh_{tt}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
