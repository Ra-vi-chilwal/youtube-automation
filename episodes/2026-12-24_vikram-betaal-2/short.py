"""Short (separate, complete mini-tale, same Vikram-Betaal series): शेर में जान डालने वाला, सबसे मूर्ख क्यों?
(बैताल पच्चीसी की 'शेर को ज़िंदा करने वाले' कथा — told kid-friendly: nobody gets hurt, everyone ends up up the tree).
Instagram-safe (feet on GS, everything in the central square). Ends with the pull line + end card (long video's thumbnail)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', voice='hm_omega', style='sticker', speed=1.18, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
AS = .42
FR = ((PADHAKU1, 700), (PADHAKU2, 830), (PADHAKU3, 960), (SAMAJHDAR, 1090))
BR = 545        # feet on the tree branch (jungle_ped branch from x 680 to 1000)

def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=1.0):
    if t0 <= t <= t0 + dur: dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def bulb(c, t, x, y):
    c.drawCircle(x, y, 50, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=24)); circ(c, x, y, 28, '#FFF2A0', 3); rect(c, x - 12, y + 26, x + 12, y + 44, '#9A9AA8', 2.5, r=3)
def kitab(c, x, y, s):
    rect(c, x - 40 * s, y - 70 * s, x + 40 * s, y + 30 * s, '#B3262A', 3.4, r=4); rect(c, x - 30 * s, y - 60 * s, x + 30 * s, y - 40 * s, '#F2C84A', 2)
def friend(c, t, k, x, y=GS, s=AS, **kw):
    sp_ = FR[k][0]; actor(c, x, y, s, sp_, t, phase=k, **kw)
    if k < 3 and kw.get('arms', ('down', 'down'))[1] in ('hold', 'present'):
        hx_, hy_ = {'hold': (44, -214), 'present': (208, -338)}[kw['arms'][1]]; kitab(c, x + hx_ * s, y + hy_ * s, s)
def lion_x(): return 1060

def s1(c, t):     # hook: the roaring lion, three scholars + the wise one up the tree
    jungle_ped(c, t, by=530); sher(c, 1110, GS, .42, t, face=-1, roar=True); roar_lines(c, 1110 - 260 * .42 - 20, GS - 300 * .42, t, dir=-1)
    for k, x in enumerate((730, 800, 870, 940)): friend(c, t, k, x, BR, .3, eyes='wide', mouth='o', arms=('hat', 'hat') if k < 3 else ('down', 'down'))
    pop(c, t, .3, '?', 1100, 560, 120, '#F2C84A', 2.4)
def s2(c, t):     # four friends walking through the jungle
    jungle_path(c, t, 'day'); dx = 120 * K(t, T('चार दोस्त जंगल'), 3.0)
    for k, (sp_, x) in enumerate(FR): friend(c, t, k, x - 60 + dx, walk=True, face=.4, arms=('down', 'hold') if k < 3 else ('down', 'down'))
    betaal(c, 1180, 560, .3, t, talk=False)
def s3(c, t):     # three bookworms + one simple, wise friend
    jungle_path(c, t, 'day')
    for k, (sp_, x) in enumerate(FR):
        lit = (k < 3 and t < T('और एक समझदार')) or (k == 3 and t >= T('और एक समझदार'))
        if lit: c.drawCircle(x, GS - 180, 110, fp('#FFE08A', 120, blur=30))
        friend(c, t, k, x, face=0, arms=('down', 'present') if k < 3 else ('down', 'chin'), mouth='smile')
def s4(c, t):     # the bones on the path
    jungle_path(c, t, 'day'); sher(c, 1040, GS, .45, t, face=-1, stage='bones')
    for k, x in enumerate((700, 800)): friend(c, t, k, x, face=.5, eyes='wide', mouth='o')
    pop(c, t, T('शेर की हड्डियाँ'), 'हड्डियाँ!', 960, 560, 80, '#F2C84A', 1.8)
def s5(c, t):     # 1st: joins the bones (sparkles)
    jungle_path(c, t, 'day'); sher(c, 1060, GS, .45, t, face=-1, stage='bones'); sparkles_around(c, t, 1030, GS - 120, 150, 70, 8, '#FFF6C8', 14)
    friend(c, t, 0, 760, face=.5, arms=('down', 'gesture'), talk=sh.talking(t, 'पहला बोला', 'जोड़ दूँगा'))
def s6(c, t):     # 2nd: puts on the skin (grey, lifeless)
    jungle_path(c, t, 'day'); on = t > T('खाल लगा दूँगा') + .3
    sher(c, 1060, GS, .45, t, face=-1, stage='skin' if on else 'bones')
    if on: sparkles_around(c, t, 1030, GS - 140, 160, 80, 8, '#FFFFFF', 14)
    friend(c, t, 1, 760, face=.5, arms=('down', 'gesture'), talk=sh.talking(t, 'दूसरा बोला', 'खाल लगा दूँगा'))
def s7(c, t):     # 3rd: about to give it life
    jungle_path(c, t, 'day'); sher(c, 1060, GS, .45, t, face=-1, stage='skin')
    c.drawCircle(1040, GS - 150, 170, fp('#FFE08A', 80 + 60 * math.sin(t * 6), blur=40))
    friend(c, t, 2, 760, face=.5, arms=('gesture', 'gesture'), talk=sh.talking(t, 'तीसरा बोला', 'जान डाल दूँगा'))
def s8(c, t):     # 4th shouts STOP and climbs the tree
    jungle_ped(c, t, by=530); sher(c, 1120, GS, .42, t, face=-1, stage='skin')
    t0 = T('और पेड़ पर चढ़ गया'); k = K(t, t0 - .2, 1.2)
    friend(c, t, 3, lerp(860, 900, k), lerp(GS, BR, ease(k)), lerp(AS, .3, k), face=-.3, eyes='wide', mouth='open',
           arms=('hat', 'hat') if k > 0 else ('down', 'gesture'), talk=sh.talking(t, 'चौथा चिल्लाया', 'ये शेर है'))
    pop(c, t, T('चौथा चिल्लाया'), 'रुको!', 960, 560, 100, '#D94F4A', 1.6)
def s9(c, t):     # the lion roars, the three run up the tree too (funny)
    jungle_ped(c, t, by=530); t0 = T('शेर दहाड़ा')
    sher(c, 1110, GS, .42, t, face=-1, roar=True); roar_lines(c, 1110 - 260 * .42 - 20, GS - 300 * .42, t, dir=-1)
    friend(c, t, 3, 900, BR, .3, face=-.3, mouth='o')
    for k in range(3):
        kk = K(t, T('और तीनों भी पेड़ पर') + k * .25, .9)
        friend(c, t, k, lerp(980 - k * 40, 730 + k * 60, kk), lerp(GS, BR, ease(kk)), lerp(AS, .3, kk), face=-.4, eyes='wide', mouth='open', arms=('hat', 'hat'))
    pop(c, t, t0, 'दहाड़!', 1150, 560, 90, '#F2C84A', 1.4)
def s10(c, t):    # Betaal asks
    forest_night(c, t)
    for k, x in enumerate((750, 890, 1030, 1170)):
        friend(c, t, k, x, s=.36, face=0); dtext(c, '?', x, 600 + 8 * math.sin(t * 3 + k), 70, SERIF, '#F2C84A', 'center', 255, wght=700)
    betaal(c, 960, 500, .28, t, talk=sh.talking(t, 'बताओ राजा', 'मूर्ख कौन'))
def s11(c, t):    # Vikram answers
    forest_night(c, t); betaal_ride(c, 1000, GS, .62, t, talk=False)
    actor(c, 1000, GS, .62, VIKRAM, t, face=.2, arms=('down', 'gesture'), talk=sh.talking(t, 'विक्रम बोले', 'विक्रम बोले, जान डालने वाला'))
    pop(c, t, T('विक्रम बोले') + .4, 'तीसरा!', 1000, 470, 90, '#F2C84A', 1.8)
def s12(c, t):    # Betaal laughs and flies off
    forest_night(c, t); t0 = T('और उड़ा') - .2; k = min(1.0, max(0.0, (t - t0) / 1.4))
    actor(c, 960, GS, .56, VIKRAM, t, face=.3, eyes='wide' if k > 0 else 'dot', mouth='o' if k > 0 else 'smile', arms=('down', 'hat') if k > 0 else ('down', 'down'))
    bx = lerp(960 - 165 * .56, 1250, k); by = lerp(GS - 262 * .56, 300, k) - 120 * math.sin(math.pi * k)
    betaal(c, bx, by, .39, t, talk=sh.talking(t, 'बेताल हँसा', 'और उड़ा'))
    pop(c, t, T('बेताल हँसा'), 'हा हा हा!', 1000, 470, 80, '#E4F3EC', 1.6)
def s13(c, t):    # lesson
    jungle_path(c, t, 'day'); friend(c, t, 3, 960, s=.5, face=0, mouth='smile', arms=('gesture', 'down')); bulb(c, t, 1140, 480)
def s14(c, t):    # pull: today's long video (Madhu waking up, Vaman beside her)
    vaman_jhopdi(c, t); palang(c, 900, GS, .95, t, k=1.0); actor(c, 1150, GS, .5, VAMAN, t, face=-.4, mouth='smile')

sh.scene(0, s1, cx=930, zoom=(1.0, 1.06))
sh.scene(T('चार दोस्त जंगल') - .1, s2, cx=930)
sh.scene(T('तीन पढ़ाकू') - .1, s3, cx=895, zoom=(1.0, 1.04))
sh.scene(T('रास्ते में शेर की') - .1, s4, cx=900)
sh.scene(T('पहला बोला') - .1, s5, cx=920)
sh.scene(T('दूसरा बोला') - .1, s6, cx=920)
sh.scene(T('तीसरा बोला') - .1, s7, cx=920, zoom=(1.0, 1.05))
sh.scene(T('चौथा चिल्लाया') - .1, s8, cx=930)
sh.scene(T('शेर दहाड़ा') - .1, s9, cx=930)
sh.scene(T('बताओ राजा') - .1, s10, cx=960)
sh.scene(T('विक्रम बोले') - .1, s11, cx=960)
sh.scene(T('बेताल हँसा') - .1, s12, cx=1000)
sh.scene(T('पढ़ाई के साथ') - .1, s13, cx=960, zoom=(1.0, 1.05))
sh.scene(T('मधुमालती की पूरी कहानी') - .1, s14, cx=960)
sh.title('सबसे मूर्ख कौन?', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('मधुमालती की पूरी कहानी') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 40, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'short_music.mp3'))
