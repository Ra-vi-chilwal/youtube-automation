import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt'); T, E = sh.cue, sh.end
G = 1010
BLAST = T('और फिर धड़ाम')
def hold_m(c, x, y, s, t, mode='gold'): magic_matka(c, x + 12, y - 150 * s, .5, t, mode)

def s1(c, t):    # the magic pot
    house_inside(c, t); magic_matka(c, 960, 880, 1.2, t)
def s2(c, t):    # one roti -> two, shared
    house_inside(c, t); magic_matka(c, 900, G, .8, t)
    actor(c, 1150, G, .6, CHUTKI, t, face=-.4, arms=('hat', 'hat'), talk=False, mouth='open')
    if t > T('तो दो रोटियाँ'): [roti(c, 820 + k * 160, 760, .8) for k in range(2)]
    else: roti(c, 900, 700, .8)
def s3(c, t):    # seth grabs it
    village(c, t); pots_row(c, 1180, G, 3, .8)
    actor(c, 820, G, .6, CHUTKI, t, face=.4, eyes='wide', mouth='o', arms=('present', 'present'))
    actor(c, 1120, G, .9, SETH, t, face=-.3, eyes='closed', mouth='open', arms=('hold', 'hold')); hold_m(c, 1120, G, .9, t, 'plain')
def s4(c, t):    # the whole box, sau guna
    house_inside(c, t, rich=True); magic_matka(c, 1180, G, .7, t)
    actor(c, 880, G, .9, SETH, t, face=.4, eyes='wide', arms=('hold', 'hold'), talk=sh.talking(t, 'सौ गुना कर'))
    treasure_box(c, 880, G - 170 * .9, .7)
    speech(c, t, T('सौ गुना कर'), E('सौ गुना कर') + .5, 'सौ गुना कर!', 960, 300)
def s5(c, t):    # red, shake, blast
    house_inside(c, t, rich=True)
    actor(c, 800, G, .9, SETH, t, face=.4, eyes='wide', mouth='o', brow=1)
    if t > BLAST + .3: mud_on(c, 800, G, .9, t, .8)
    magic_matka(c, 1130, G, .75, t, 'red', 1.0 if t < BLAST else 0)
    mud_blast(c, 1130, 860, t, BLAST)
    k = (t - BLAST) / .5
    if 0 <= k <= 1: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFF8E0', 255 * (1 - k)))
def s6(c, t):    # muddy seth close
    house_inside(c, t, rich=True)
    actor(c, 960 + 3 * math.sin(t * 40), 1250, 1.4, SETH, t, face=.1, eyes='wide', mouth='flat', brow=1); mud_on(c, 960, 1250, 1.4, t, .6)
def s7(c, t):    # matka rolls home
    village_lane(c, t); rolling_matka(c, t, T('और मटका लुढ़कता') - .2, T('चुटकी के घर चला गया') + 1.2, 700, 1350)
def s8(c, t):    # dil dekhta hai
    village(c, t); actor(c, 960, 1150, 1.0, CHUTKI, t, face=.1, mouth='smile', arms=('hold', 'hold'), talk=sh.talking(t, 'क्योंकि ये मटका', 'दिल देखता है'))
    hold_m(c, 960, 1150, 1.0, t)
    speech(c, t, T('क्योंकि ये मटका'), E('दिल देखता है') + .4, 'दिल देखता है!', 960, 330)
def s9(c, t):
    village(c, t); actor(c, 820, G, .6, CHUTKI, t, face=.3, arms=('hold', 'hold')); hold_m(c, 820, G, .6, t)
    actor(c, 1120, G, .9, KUMHAR, t, face=-.3, mouth='smile', arms=('down', 'gesture'))

sh.scene(0, s1, cx=960, zoom=(1.0, 1.1), cy=540)
sh.scene(T('ग़रीब चुटकी ने') - .1, s2, cx=1000)
sh.scene(T('पर लालची सेठ') - .1, s3, cx=980)
sh.scene(T('सेठ ने सोने की') - .1, s4, cx=1000)
sh.scene(T('मटका लाल हुआ') - .1, s5, cx=980)
sh.scene(T('सोने की जगह') - .1, s6, cx=960, cy=560)
sh.scene(T('और मटका लुढ़कता') - .1, s7, cx=1000, cy=540, zoom=(1.0, 1.0))
sh.scene(T('क्योंकि ये मटका') - .1, s8, cx=960)
sh.scene(T('पूरी कहानी') - .1, s9, cx=970)
sh.title('जादुई मटका', until=2.8, sub='और लालची सेठ')
if __name__ == '__main__':
    if sys.argv[1:] == ['stills']:
        for tt in (1, 5, 9, 13, 17, 20, 24, 28, 32, 36):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh_{tt}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
