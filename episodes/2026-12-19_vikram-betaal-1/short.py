"""Short (separate, complete mini-tale, same Vikram-Betaal series): सबसे कोमल रानी कौन? (बैताल पच्चीसी की 'तीन कोमल रानियाँ')
Instagram-safe (feet on GS, everything in the central square). Ends with the pull line + end card (long video's thumbnail)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.18, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
AS = .5

def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=1.0):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def hands(x, s=AS): return (x - 208 * s, GS - 338 * s), (x + 208 * s, GS - 338 * s)
def blisters(c, x, s=AS, seed=1):
    for (hx_, hy_) in hands(x, s): chhale(c, hx_, hy_, s * 1.6, n=5, seed=seed, spread=22)
def night(c, t): palace_terrace(c, t, mode='night'); _moon_(c)
def _moon_(c): c.drawCircle(1130, 260, 80, fp('#F4F0DC', 60, blur=30)); circ(c, 1130, 260, 42, '#F4F0DC', 3)
def bulb(c, t, x, y):
    c.drawCircle(x, y, 50, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=24)); circ(c, x, y, 28, '#FFF2A0', 3); rect(c, x - 12, y + 26, x + 12, y + 44, '#9A9AA8', 2.5, r=3)

def s1(c, t):     # hook: queen with moonlight blisters, Betaal floating, ?
    night(c, t); chandni(c, 960, GS, 300)
    actor(c, 960, GS, AS, RANI2, t, face=0, eyes='wide', mouth='o', arms=('present', 'present')); blisters(c, 960)
    betaal(c, 1180, GS - 130, .45, t)
    pop(c, t, .2, '?', 760, 560, 120, '#F2C84A', 2.6)
def s2(c, t):     # Betaal on Vikram's shoulder tells the story
    forest_night(c, t); betaal_ride(c, 980, GS, .56, t, talk=sh.talking(t, 'बेताल बोला', 'बहुत ही कोमल'))
    actor(c, 980, GS, .56, VIKRAM, t, face=.3, mouth='flat')
    for k, (sp_, x) in enumerate(((RANI1, 760), (RANI2, 960), (RANI3, 1160))):
        if t > T('एक राजा की तीन') + k * .35: pass
def s2b(c, t):    # the three queens
    palace_terrace(c, t)
    for k, (sp_, x) in enumerate(((RANI1, 760), (RANI2, 960), (RANI3, 1160))):
        actor(c, x, GS, .42, sp_, t, face=(-1 + k) * -.3, mouth='smile', phase=k)
def s3(c, t):     # a lotus petal falls on queen 1's foot
    palace_terrace(c, t); t0 = T('कमल की पंखुड़ी गिरी'); k = min(1.0, max(0.0, (t - t0) / 1.2))
    hit = k >= 1
    actor(c, 960, GS, AS, RANI1, t, face=0, eyes='wide' if hit else 'dot', mouth='o' if hit else 'smile', arms=('hat', 'hat') if hit else ('down', 'down'))
    pankhudi(c, 1010, lerp(300, GS - 10, k), .6, rot=40 * math.sin(t * 3) * (1 - k))
    if hit: circ(c, 1010, GS - 14, 14, '#B87AC8', 2)
    pop(c, t, T('और चोट लग गई'), 'ऊई!', 1160, 580, 90, '#D94F4A', 1.4)
def s4(c, t):     # moonlight -> blisters on queen 2
    night(c, t); t0 = T('दूसरी रानी पर चाँदनी'); a = min(1.0, max(0.0, (t - t0) / 1.0))
    chandni(c, 960, GS, 300, a)
    on = t > T('और हाथों पर छाले')
    actor(c, 960, GS, AS, RANI2, t, face=0, eyes='wide' if on else 'half', mouth='o' if on else 'smile', arms=('present', 'present'))
    if on: blisters(c, 960, seed=2)
def s5(c, t):     # far-away pestle sound -> blisters on queen 3
    palace_terrace(c, t, mode='night'); musal_okhli(c, 1180, GS - 160, .32, t)
    on = t > T('और उसे भी छाले')
    actor(c, 900, GS, AS, RANI3, t, face=.3, eyes='wide', mouth='o', arms=('present', 'present') if on else ('hat', 'hat'))
    if on: blisters(c, 900, seed=3)
    if int(t * 2.5) % 2 and not on: dtext(c, 'धम!', 1180, 560, 70, SERIF, '#F2C84A', 'center', 230, wght=700)
def s6(c, t):     # Betaal asks: who is the most delicate?
    forest_night(c, t)
    for k, (sp_, x) in enumerate(((RANI1, 760), (RANI2, 960), (RANI3, 1160))):
        actor(c, x, GS, .4, sp_, t, face=0, phase=k); dtext(c, '?', x, 560 + 8 * math.sin(t * 3 + k), 80, SERIF, '#F2C84A', 'center', 255, wght=700)
    betaal(c, 960, 470, .3, t, talk=sh.talking(t, 'बताओ राजा', 'सबसे कोमल कौन'))
def s7(c, t):     # Vikram answers: the third!
    forest_night(c, t); betaal_ride(c, 1000, GS, .62, t, talk=False)
    actor(c, 1000, GS, .62, VIKRAM, t, face=.2, arms=('down', 'gesture'), talk=sh.talking(t, 'विक्रम बोले', 'छुआ ही नहीं'))
    pop(c, t, T('तीसरी रानी'), 'तीसरी!', 1000, 470, 90, '#F2C84A', 1.8)
def s8(c, t):     # Betaal laughs and flies away
    forest_night(c, t); t0 = T('और उड़ गया') - .2; k = min(1.0, max(0.0, (t - t0) / 1.4))
    actor(c, 960, GS, .56, VIKRAM, t, face=.3, eyes='wide' if k > 0 else 'dot', mouth='o' if k > 0 else 'smile', arms=('down', 'hat') if k > 0 else ('down', 'down'))
    bx = lerp(960 - 165 * .56, 1250, k); by = lerp(GS - 262 * .56, 300, k) - 120 * math.sin(math.pi * k)
    betaal(c, bx, by, .39, t, talk=sh.talking(t, 'बेताल हँसा', 'तुम बोल पड़े'))
    pop(c, t, T('बेताल हँसा'), 'हा हा हा!', 1000, 470, 80, '#E4F3EC', 1.6)
def s9(c, t):     # lesson
    forest_night(c, t); actor(c, 960, GS, .56, VIKRAM, t, face=0, mouth='smile', arms=('gesture', 'down')); bulb(c, t, 1140, 470)
def s10(c, t):    # pull: the Betaal tree
    betaal_tree(c, t); actor(c, 960, GS, .5, VIKRAM, t, face=.4, mouth='smile', arms=('down', 'hat'))

sh.scene(0, s1, cx=960, zoom=(1.0, 1.06))
sh.scene(T('बेताल बोला') - .1, s2, cx=960)
sh.scene(T('एक राजा की तीन') - .1, s2b, cx=960, zoom=(1.0, 1.05))
sh.scene(T('पहली रानी के पैर') - .1, s3, cx=1000)
sh.scene(T('दूसरी रानी पर चाँदनी') - .1, s4, cx=960, zoom=(1.0, 1.05))
sh.scene(T('तीसरी ने दूर से') - .1, s5, cx=1000)
sh.scene(T('बताओ राजा') - .1, s6, cx=960)
sh.scene(T('विक्रम बोले') - .1, s7, cx=960)
sh.scene(T('बेताल हँसा') - .1, s8, cx=1000)
sh.scene(T('ध्यान से सुनो') - .1, s9, cx=960, zoom=(1.0, 1.05))
sh.scene(T('बेताल के पहले सवाल') - .1, s10, cx=1090)
sh.title('सबसे कोमल रानी कौन?', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('बेताल के पहले सवाल') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 40, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
