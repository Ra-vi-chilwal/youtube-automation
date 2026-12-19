"""Short (separate, complete mini-tale, same राजा-महाराजा / तेनालीराम series): रसगुल्ले की जड़ (classic Tenali folk tale).
Instagram-safe (feet on GS, everything within cx ± 280, inside the central square). Ends with the pull line + end card (long video's thumbnail)."""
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
def bulb(c, t, x, y):
    c.drawCircle(x, y, 50, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=24)); circ(c, x, y, 28, '#FFF2A0', 3); rect(c, x - 12, y + 26, x + 12, y + 44, '#9A9AA8', 2.5, r=3)
def arrow(c, x0, x1, y):
    c.drawLine(x0, y, x1, y, ink(7, '#B3262A')); poly(c, [(x1, y - 16), (x1 + 26, y), (x1, y + 16)], '#B3262A', 2)
def sugar(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-70, 0); p.quadTo(0, -110, 70, 0); p.close(); shape(c, p, '#FFFDF6', 3.4)
    for k in range(6): rect(c, -40 + k * 14, -30 - (k % 3) * 14, -30 + k * 14, -20 - (k % 3) * 14, '#EDEAE0', 1.4)
    c.restore()
def hand(x, s=AS, arm='present', side=1): return x + side * {'present': 208, 'hold': 44, 'gesture': 152}[arm] * s, GS - {'present': 338, 'hold': 214, 'gesture': 352}[arm] * s

KX = 1400   # the king stands in front of the throne (darbar throne is at x 1360..1680)
def s1(c, t):     # hook: guest with the rasgulla bowl, big ?
    darbar(c, t)
    actor(c, 1300, GS, .56, MEHMAAN, t, face=-.2, eyes='wide', mouth='o', arms=('down', 'present'))
    rasgulla_katori(c, *hand(1300, .56), .5, t=t)
    pop(c, t, .2, '?', 1180, 560, 120, '#F2C84A', 2.6)
def s2(c, t):     # a foreign guest arrives in Vijayanagara
    darbar(c, t); t0 = T('राजा कृष्णदेवराय के'); k = min(1.0, max(0.0, (t - t0) / 1.6))
    actor(c, 1560, GS, AS, KRISHNADEV, t, face=-.4, mouth='smile', arms=('down', 'gesture'))
    actor(c, lerp(1120, 1290, ease(k)), GS, AS, MEHMAAN, t, face=.4, walk=0 < k < 1, arms=('down', 'down'))
def s3(c, t):     # the king serves rasgullas
    darbar(c, t)
    actor(c, 1560, GS, AS, KRISHNADEV, t, face=-.4, arms=('down', 'present'), mouth='smile')
    actor(c, 1260, GS, AS, MEHMAAN, t, face=.4, mouth='open' if int(t * 4) % 2 else 'smile', arms=('down', 'present'))
    rasgulla_katori(c, *hand(1260, AS), .45, t=t)
def s4(c, t):     # "now I want the ROOT of the rasgulla!"
    darbar(c, t)
    actor(c, 1400, GS, .56, MEHMAAN, t, face=0, arms=('gesture', 'present'), talk=sh.talking(t, 'और बोले, वाह', 'जड़ चाहिए'))
    rasgulla_katori(c, *hand(1400, .56), .45, t=t)
    pop(c, t, T('रसगुल्ले की जड़ चाहिए'), 'जड़?!', 1400, 330, 100, '#D94F4A', 1.6)
def s5(c, t):     # the whole court silent
    darbar(c, t)
    for k, (sp_, x) in enumerate(((COURTIER, 1180), (KRISHNADEV, 1400), (COURTIER2, 1620))):
        actor(c, x, GS, .42, sp_, t, face=0, eyes='wide', mouth='flat', phase=k)
        dtext(c, '?', x, 560 + 8 * math.sin(t * 3 + k), 80, SERIF, '#F2C84A', 'center', 255, wght=700)
def s6(c, t):     # Rajpurohit: there's no such thing!
    darbar(c, t)
    actor(c, 1400, GS, .56, RAJPUROHIT, t, face=-.2, arms=('down', 'gesture'), brow=-.3, talk=sh.talking(t, 'राजपुरोहित बोले', 'होती ही नहीं'))
    pop(c, t, T('होती ही नहीं'), 'होती ही नहीं!', 1400, 330, 80, '#D94F4A', 1.4)
def s7(c, t):     # Tenali smiles and brings a covered basket
    darbar(c, t); t0 = T('तब तेनालीराम'); k = min(1.0, max(0.0, (t - t0) / 1.6))
    x = lerp(1150, 1330, ease(k))
    actor(c, x, GS, AS, TENALI, t, face=.4, walk=0 < k < 1, mouth='smile', arms=('hold', 'hold'))
    ganna_tokri(c, x + 10, GS - 120 * AS, .45, open_=False, t=t)
    actor(c, 1600, GS, .46, KRISHNADEV, t, face=-.4, eyes='wide')
def s8(c, t):     # the basket opens: sugarcane!
    darbar(c, t); op = t > T('टोकरी खुली') + .5
    ganna_tokri(c, 1400, GS, .75, open_=op, t=t)
    actor(c, 1170, GS, .46, TENALI, t, face=.4, mouth='smile', arms=('down', 'gesture'))
    actor(c, 1630, GS, .46, MEHMAAN, t, face=-.4, eyes='wide' if op else 'dot', mouth='o' if op else 'smile')
    pop(c, t, T('उसमें था, गन्ना'), 'गन्ना!', 1400, 330, 110, '#3E8A44', 1.8)
def s9(c, t):     # sugarcane -> sugar -> rasgulla
    darbar(c, t)
    actor(c, 1590, GS, .46, TENALI, t, face=-.3, arms=('present', 'down'), talk=sh.talking(t, 'तेनाली बोले', 'इसकी जड़'))
    y = 560; a1 = t > T('गन्ने से चीनी'); a2 = t > T('और चीनी से')
    ganna(c, 1170, y + 80, .26, rot=8)
    if a1: arrow(c, 1205, 1230, y); sugar(c, 1300, y + 40, .55)
    if a2: arrow(c, 1350, 1375, y); rasgulla_katori(c, 1450, y + 60, .42, t=t)
def s10(c, t):    # everyone happy
    darbar(c, t)
    for k, (sp_, x, f) in enumerate(((MEHMAAN, 1180, .4), (TENALI, 1400, 0), (KRISHNADEV, 1620, -.4))):
        actor(c, x, GS - 8 * abs(math.sin(t * 8 + k)), .44, sp_, t, face=f, eyes='closed', mouth='open', arms=('hat', 'hat') if k != 1 else ('down', 'down'), phase=k)
def s11(c, t):    # lesson
    darbar(c, t); actor(c, 1400, GS, .56, TENALI, t, face=0, mouth='smile', arms=('chin', 'down')); bulb(c, t, 1580, 470)
def s12(c, t):    # pull: the thieves at Tenali's well at night
    bagicha(c, t, night=True, lit=True, well_x=960)
    k = (math.sin(t * 2.4) + 1) / 2; kuan_balti(c, 960, 900, .95, k)
    actor(c, 820, GS + 60, .42, CHOR_MOTA, t, face=.4, arms=('hat', 'hat'), phase=1)
    actor(c, 1110, GS + 60, .42, CHOR_PATLA, t, face=-.4, arms=('hat', 'hat'))

sh.scene(0, s1, cx=1250, zoom=(1.0, 1.06))
sh.scene(T('राजा कृष्णदेवराय के') - .1, s2, cx=1400)
sh.scene(T('विदेशी मेहमान ने') - .1, s3, cx=1400)
sh.scene(T('और बोले, वाह') - .1, s4, cx=1400, zoom=(1.0, 1.05))
sh.scene(T('सब चुप') - .1, s5, cx=1400)
sh.scene(T('राजपुरोहित बोले') - .1, s6, cx=1400)
sh.scene(T('तब तेनालीराम') - .1, s7, cx=1400)
sh.scene(T('टोकरी खुली') - .1, s8, cx=1400, zoom=(1.0, 1.06))
sh.scene(T('तेनाली बोले') - .1, s9, cx=1400)
sh.scene(T('सब ख़ुश') - .1, s10, cx=1400)
sh.scene(T('ठंडे दिमाग़ से') - .1, s11, cx=1430, zoom=(1.0, 1.05))
sh.scene(T('तेनालीराम और चोरों') - .1, s12, cx=960)
sh.title('रसगुल्ले की जड़?', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('तेनालीराम और चोरों') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 40, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
