"""Short (separate, complete mini-story): गुल्लक में सिक्का कौन डालता था? — Instagram-safe layout (feet on GS, everything in the central square)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.16, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
SG = .62; SD = .82

def day(c, t): ghar_kamra(c, t)
def night(c, t):
    hut_room_night(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', 70))
def golu(c, t, x, **kw): actor(c, x, GS, SG, GOLU, t, **kw)
def dadaji(c, t, x, **kw): actor(c, x, GS, SD, DADAJI, t, **kw)
def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=.9):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def qmark(c, t, x, y): dtext(c, '?', x, y + 6 * math.sin(t * 6), 110, SERIF, '#3A7EC8', 'center', 255, wght=700)
def heart(c, x, y, s=1.0):
    p = skia.Path(); p.moveTo(x, y + 26 * s); p.cubicTo(x - 50 * s, y - 6 * s, x - 26 * s, y - 40 * s, x, y - 16 * s)
    p.cubicTo(x + 26 * s, y - 40 * s, x + 50 * s, y - 6 * s, x, y + 26 * s); p.close(); shape(c, p, '#E8506A', 3)
def held_gullak(c, t, x, shake=False):
    gullak(c, x - 208 * SG + (12 * math.sin(t * 30) if shake else 0), GS - 338 * SG + 40, .7)
def table_gullak(c, t, x=1120):
    small_table(c, x, GS, .8); gullak(c, x, GS - 160 - 4, .7)
def sparkles(c, t, x, y, r=110):
    for k in range(6):
        a = t * 1.4 + k * 1.05; sx_, sy_ = x + r * math.cos(a), y + r * .6 * math.sin(a * 1.3)
        c.drawLine(sx_ - 12, sy_, sx_ + 12, sy_, ink(3.5, '#F2C84A')); c.drawLine(sx_, sy_ - 12, sx_, sy_ + 12, ink(3.5, '#F2C84A'))
def lamp(c, x=1180, y=GS - 170):
    c.drawCircle(x, y - 40, 140, fp('#FFC85A', 80, blur=40)); circ(c, x, y, 16, '#C8683A', 3); circ(c, x, y - 22, 9, '#FFC85A', 2)

def s1(c, t):     # hook: Golu with his gullak, a glowing coin and a question
    day(c, t); golu(c, t, 960, face=0, eyes='wide', mouth='o', arms=('present', 'down')); held_gullak(c, t, 960)
    coin(c, 1150, 520 + 10 * math.sin(t * 4), 1.0, t); qmark(c, t, 760, 520)
def s2(c, t):     # every morning he shakes it: chhan chhan
    day(c, t); golu(c, t, 960, face=.1, eyes='closed', mouth='open', arms=('present', 'down')); held_gullak(c, t, 960, shake=True)
    pop(c, t, T('छन छन') - .05, 'छन छन!', 1120, 395, 70, '#E8602A', 1.2)
def s3(c, t):     # one more coin!
    day(c, t); golu(c, t, 920, face=.3, eyes='wide', mouth='open', arms=('present', 'gesture')); held_gullak(c, t, 920)
    coin(c, 1120, 560, 1.1, t); pop(c, t, T('एक सिक्का और'), '+1', 1160, 420, 70, '#2E9A4A', 1.2)
def s4(c, t):     # "my gullak is magic!"
    day(c, t); actor(c, 960, GS - 30 * abs(math.sin(t * 6)), SG, GOLU, t, face=0, eyes='closed', mouth='open', arms=('present', 'hat'),
                     talk=sh.talking(t, 'वाह! मेरी गुल्लक', 'जादुई है'))
    gullak(c, 960 - 208 * SG, GS - 30 * abs(math.sin(t * 6)) - 338 * SG + 40, .7); sparkles(c, t, 830, 640)
def s5(c, t):     # one night he pretends to sleep
    night(c, t); golu(c, t, 900, face=.4, eyes='half', mouth='flat', arms=('hold', 'hold'))
    khaat(c, 900, GS, .65); razai(c, 900, GS - 220, w=300, h=150, col='#3A7EC8', patched=False)
    table_gullak(c, t); pop(c, t, T('सोने का नाटक') + .3, 'Zzz...', 760, 420, 60, '#9AB0E0', 1.8)
def s6(c, t):     # midnight: the door opens, someone tiptoes in (a dark shadow)
    night(c, t); khaat(c, 760, GS, .65)
    golu(c, t, 760, face=.5, eyes='half', mouth='o', arms=('hold', 'hold')); razai(c, 760, GS - 220, w=300, h=150, col='#3A7EC8')
    k = K(t, T('दरवाज़ा खुला') + .2, 2.0); x = lerp(1260, 1110, ease(k))
    c.saveLayer(None, None); dadaji(c, t, x, face=-.4, arms=('down', 'down'), walk=0 < k < 1)
    sp_ = skia.Paint(Color=skia.Color(10, 14, 40, 235)); sp_.setBlendMode(skia.BlendMode.kSrcATop); c.drawRect(skia.Rect(0, 0, 1920, 1080), sp_)
    c.restore(); pop(c, t, T('दरवाज़ा खुला'), 'चर्र...', 1150, 400, 64, '#C8D0F0', 1.4)
def s7(c, t):     # who? Dadaji!
    night(c, t); lamp(c, 1260); dadaji(c, t, 1050, face=-.3, eyes='wide', mouth='o', arms=('down', 'chin'))
    pop(c, t, T('दादाजी', 1), 'दादाजी!', 960, 405, 90, '#F2C84A', 1.4)
def s8(c, t):     # Dadaji drops a coin into the gullak
    night(c, t); lamp(c, 1300); dadaji(c, t, 880, face=.4, mouth='smile', arms=('down', 'gesture'))
    table_gullak(c, t, 1120)
    k = K(t, T('गुल्लक में सिक्का डाला') - .2, 1.0)
    if k < 1: coin(c, 1120, lerp(GS - 400, GS - 300, ease(k)), .6, t)
    else: pop(c, t, T('गुल्लक में सिक्का डाला') + .8, 'टन!', 1220, 420, 70, '#E8602A', 1.0)
def s9(c, t):     # Golu jumps up: caught you!
    night(c, t); lamp(c, 1320); table_gullak(c, t, 1160)
    dadaji(c, t, 1080, face=-.3, eyes='wide', mouth='o', brow=1, arms=('hat', 'hat'))
    actor(c, 820, GS - 50 * abs(math.sin(t * 7)), SG, GOLU, t, face=.4, eyes='wide', mouth='open', arms=('gesture', 'gesture'), talk=sh.talking(t, 'पकड़ लिया'))
    pop(c, t, T('पकड़ लिया'), 'पकड़ लिया!', 960, 390, 80, '#D94F4A', 1.4)
def s10(c, t):    # "you gave Dadi water today" — a good deed = one coin
    night(c, t); lamp(c, 1320)
    dadaji(c, t, 1080, face=-.4, eyes='closed' if t < T('तुमने आज') else 'dot', mouth='open' if t < T('तुमने आज') else None, arms=('present', 'down'),
           talk=sh.talking(t, 'तुमने आज दादी', 'एक सिक्का'))
    golu(c, t, 830, face=.4, mouth='smile', arms=('down', 'down'))
    coin(c, 1080 - 208 * SD, GS - 338 * SD - 20, .55, t)
    if t > T('हर अच्छे काम'): pop(c, t, T('हर अच्छे काम'), 'अच्छा काम = एक सिक्का', 960, 400, 46, '#F2C84A', 2.4)
def s11(c, t):    # the hug
    night(c, t); lamp(c, 1320)
    dadaji(c, t, 1010, face=-.4, eyes='closed', mouth='smile', arms=('hold', 'hold'))
    golu(c, t, 900, face=.5, eyes='closed', mouth='smile', arms=('hold', 'hold'))
    for k in range(3): a = t * 1.2 + k * 2.1; heart(c, 960 + 150 * math.cos(a), 360 + 30 * math.sin(a * 1.3), 1.0)
def s12(c, t):    # lesson
    day(c, t); c.drawCircle(960, 600, 200, fp('#FFE08A', 60, blur=30))
    dadaji(c, t, 1090, face=-.3, mouth='smile', arms=('present', 'down'))
    golu(c, t, 850, face=.3, mouth='smile', arms=('down', 'present')); held_gullak(c, t, 850)
    sparkles(c, t, 960, 380, 160)

sh.scene(0, s1, cx=960, zoom=(1.0, 1.08))
sh.scene(T('हर सुबह गोलू') - .1, s2, cx=960)
sh.scene(T('एक सिक्का और') - .1, s3, cx=960)
sh.scene(T('गोलू बोला') - .1, s4, cx=960)
sh.scene(T('एक रात गोलू') - .1, s5, cx=960)
sh.scene(T('आधी रात को') - .1, s6, cx=960)
sh.scene(T('कौन? दादाजी') - .1, s7, cx=980, zoom=(1.0, 1.0))
sh.scene(T('दादाजी ने गुल्लक') - .1, s8, cx=990)
sh.scene(T('गोलू उछल पड़ा') - .1, s9, cx=960)
sh.scene(T('दादाजी हँसे') - .1, s10, cx=960)
sh.scene(T('गोलू ने दादाजी को') - .1, s11, cx=960)
sh.scene(T('अच्छे काम करते') - .1, s12, cx=970, zoom=(1.0, 1.05))
sh.title('गुल्लक में सिक्का कौन डालता था?', until=2.6)
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 40, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
