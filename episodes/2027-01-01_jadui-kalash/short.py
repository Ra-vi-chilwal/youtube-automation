"""Short (its own complete mini-tale, same राजा-महाराजा series): तेनाली और सात रंगों वाली चिड़िया — a bird-catcher sells king
Krishnadevaraya a 'rare' seven-colour bird; Tenali sprinkles water, the paint runs off: a plain grey pigeon. Hook = Tenali talks
to the viewer first. Instagram-safe (cx ± 280, feet on GS). Ends with the pull line + end card -> 'जादुई कलश'."""
import sys, os, math, random
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from cartoon import _grad
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', voice='hf_beta', style='classic', speed=1.0, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
CX = 960
CUY = GS + 300

def pop(c, t, t0, txt, x, y, size=80, col='#E8402A', dur=1.0):
    if t0 <= t <= t0 + dur: dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def court(c, t): darbar(c, t)
def paint_at(t):                       # colours wash off after the water
    tw = T('लाल रंग बह गया'); return 1.0 - min(1.0, max(0.0, (t - tw + .3) / 2.4))
def cage_bird(c, t, x, y, s, drip=None, **kw):
    pinjra(c, x, y, s, t, bird=False)
    kabootar(c, x - 10 * s, y - 14 * s, .55 * s, t, paint=paint_at(t), drip=drip if drip is not None else (1.0 if 0 < paint_at(t) < 1 else 0), **kw)
def tenali(c, t, x, y, s, a=None, b=None, **kw): actor(c, x, y, s, TENALI, t, talk=bool(a) and sh.talking(t, a, b), **kw)
def king(c, t, x, y, s, a=None, b=None, **kw): actor(c, x, y, s, KRISHNADEV, t, talk=bool(a) and sh.talking(t, a, b), **kw)
def bah(c, t, x, y, s, a=None, b=None, **kw): actor(c, x, y, s, BAHELIYA, t, talk=bool(a) and sh.talking(t, a, b), **kw)
def qs(c, t, t0):
    for k, x in enumerate((CX - 170, CX, CX + 170)): pop(c, t, t0 + k * .4, '?', x, 420, 110, '#FFD600', 3.0)

def s1(c, t):
    court(c, t); tenali(c, t, CX - 110, CUY, 1.25, 'नमस्ते! मैं हूँ तेनाली', 'सात रंगों वाली', face=.3, arms=('down', 'gesture'))
    cage_bird(c, t, CX + 190, GS - 60, .75)
def s2(c, t):
    court(c, t); c.drawCircle(CX, 560, 300, fp('#FFE070', 120, blur=60)); cage_bird(c, t, CX, GS + 40, 1.6)
    sparkles_around(c, t, CX, 520, 260, 200, 8, '#FFFFFF', 14)
def s3(c, t): court(c, t); tenali(c, t, CX, CUY, 1.3, 'पर मुझे इसमें', 'गड़बड़ लग रही है', face=0, arms=('chin', 'down'), brow=.5); qs(c, t, T('पर मुझे इसमें'))
def s4(c, t): court(c, t); cage_bird(c, t, CX, GS + 40, 1.6); pop(c, t, T('आप भी ढूँढो'), 'ढूँढो!', CX, 420, 110, '#E8402A', 2.0)
def s5(c, t):
    court(c, t); royal_chair(c, CX + 150, GS, .55); king(c, t, CX + 150, GS - 40, .5, face=-.3)
    actor(c, CX - 170, GS, .48, RAJPUROHIT, t, face=.3); actor(c, CX - 40, GS, .46, COURTIER, t, face=.3)
def s6(c, t):
    court(c, t); k = K(t, T('एक बहेलिया आया'), 2.6)
    bah(c, t, lerp(CX - 380, CX - 120, ease(k)), GS, .52, face=.4, walk=0 < k < 1, arms=('down', 'present'))
    cage_bird(c, t, lerp(CX - 380, CX - 120, ease(k)) + 130, GS - 140, .45); king(c, t, CX + 200, GS, .5, face=-.4, eyes='wide')
def s7(c, t):
    court(c, t); cage_bird(c, t, CX, GS + 40, 1.6)
    for k, (w, col) in enumerate((('लाल', '#E8302A'), ('नीली', '#2A6AE8'), ('पीली', '#F2C820'), ('हरी', '#2AB04A'))):
        pop(c, t, T('लाल, नीली') + k * .55, w, CX + (-180 if k % 2 == 0 else 180), 400 + 80 * (k // 2), 90, col, 2.6 - k * .5)
def s8(c, t): court(c, t); bah(c, t, CX, CUY, 1.3, 'बहेलिया बोला, महाराज', 'जंगल की है', face=.1, arms=('down', 'gesture'))
def s9(c, t):
    court(c, t); bah(c, t, CX - 140, GS, .55, 'पूरी दुनिया में', 'यही एक है', face=.4, arms=('down', 'hat')); cage_bird(c, t, CX + 140, GS - 10, .6)
    pop(c, t, T('बस यही एक है'), 'सिर्फ़ एक!', CX, 420, 96, '#E8402A', 1.6)
def s10(c, t):
    court(c, t); coin_pile(c, CX, GS, 1.6); bah(c, t, CX - 200, GS, .5, 'इसकी क़ीमत', 'सोने के सिक्के', face=.4)
    pop(c, t, T('पाँच सौ सोने'), '500 सिक्के!', CX + 40, 430, 96, '#FFD600', 2.4)
def s11(c, t):
    court(c, t); king(c, t, CX + 120, GS, .55, face=-.4, eyes='closed', mouth='open'); thaili(c, CX - 120, GS - 20, 1.1, t)
def s12(c, t):
    court(c, t); k = K(t, T('तभी मैं आगे आया'), 1.8)
    tenali(c, t, lerp(CX + 380, CX + 150, ease(k)), GS, .52, face=-.4, walk=0 < k < 1, arms=('down', 'gesture'))
    bah(c, t, CX - 180, GS, .5, face=.4, eyes='wide'); cage_bird(c, t, CX - 30, GS - 30, .45)
def s13(c, t): court(c, t); tenali(c, t, CX, CUY, 1.3, 'मैंने कहा, महाराज', 'और सुंदर लगेगी', face=0, arms=('down', 'gesture'))
def s14(c, t):
    court(c, t); bah(c, t, CX, CUY, 1.3, 'बोला, नहीं नहीं', 'ठंड लग जाएगी', face=0, eyes='wide', arms=('hat', 'hat'))
    pop(c, t, T('बहेलिया घबरा गया'), 'घबराया!', CX, 420, 90, '#E8402A', 1.4)
def s15(c, t):
    court(c, t); cage_bird(c, t, CX - 120, GS - 10, .6)
    tenali(c, t, CX + 150, GS, .55, face=-.4, arms=('down', 'present'))
    lota(c, CX - 40, GS - 300, 1.2, t, pour=t > T('थोड़ा सा पानी'))
def s16(c, t):
    court(c, t); cage_bird(c, t, CX, GS + 40, 1.6)
    pop(c, t, T('लाल रंग बह गया'), 'अरे!', CX, 420, 110, '#E8402A', 1.2); pop(c, t, T('नीला रंग बह गया'), 'रंग बह गया!', CX, 420, 90, '#2A6AE8', 1.6)
def s17(c, t):
    court(c, t); cage_bird(c, t, CX, GS + 40, 1.6, eyes='wide')
    pop(c, t, T('भूरा कबूतर') - .2, 'कबूतर!', CX, 420, 120, '#FFFFFF', 2.2)
def s18(c, t):
    court(c, t); k = .5 + .5 * math.sin(t * 14)
    for i, (sp_, x) in enumerate(((COURTIER, CX - 210), (RAJPUROHIT, CX - 70), (KRISHNADEV, CX + 80), (TENALI, CX + 220))):
        actor(c, x, GS - 8 * abs(math.sin(t * 9 + i)), .46, sp_, t, face=0, eyes='closed', mouth='open', arms=(('down', 'gesture', k), ('down', 'gesture', k)), phase=i)
def s19(c, t):
    court(c, t); bah(c, t, CX, CUY, 1.3, face=0, eyes='wide', mouth='o', arms=('down', 'gesture'))
    hx, hy = CX + 152 * 1.3, CUY - 352 * 1.3; rang_ungli(c, hx, hy + 30, 2.0)
    pop(c, t, T('वही रंग लगे थे') - .2, 'वही रंग!', CX - 120, 430, 90, '#E8402A', 2.0)
def s20(c, t): court(c, t); bah(c, t, CX - 80, GS, .55, 'बोला, माफ़ कर दीजिए', 'महाराज', face=.4, eyes='closed', mouth='flat', arms=('chin', 'chin')); king(c, t, CX + 170, GS, .55, face=-.4)
def s21(c, t): court(c, t); king(c, t, CX, CUY, 1.3, 'राजा ने कहा, कबूतर', 'आज़ाद करो', face=0, arms=('down', 'gesture'))
def s22(c, t):
    court(c, t); k = K(t, T('कबूतर फुर्र से'), 2.2)
    pinjra(c, CX - 120, GS - 10, .6, t, bird=False)
    kabootar(c, lerp(CX - 120, CX + 160, k), lerp(GS - 20, 330, ease(k)), .55, t, paint=0, fly=k > 0, face=1)
    tenali(c, t, CX + 190, GS, .5, face=-.4, mouth='smile', eyes='closed'); pop(c, t, T('कबूतर फुर्र से'), 'फुर्र!', CX, 420, 100, '#2A6AE8', 1.6)
def s23(c, t): court(c, t); tenali(c, t, CX, CUY, 1.3, 'सीख, चमक दमक', 'भरोसा करो', face=0, arms=('down', 'gesture'))
def s24(c, t):
    gufa_andar(c, t, gold=1.4); akshay_kalash(c, CX + 120, GS, .5, t, talk=True)
    actor(c, CX - 150, GS, .52, VIKRAM_VESH, t, face=.4, mouth='smile')

for ph, fn, z in (('नमस्ते! मैं हूँ', s1, (1.0, 1.06)), ('ये चिड़िया देखो', s2, (1.0, 1.1)), ('पर मुझे इसमें', s3, (1.0, 1.06)), ('आप भी ढूँढो', s4, (1.1, 1.2)),
                  ('एक दिन, राजा कृष्णदेव', s5, (1.0, 1.06)), ('एक बहेलिया आया', s6, (1.0, 1.04)), ('लाल, नीली', s7, (1.0, 1.12)),
                  ('बहेलिया बोला, महाराज', s8, (1.0, 1.06)), ('पूरी दुनिया में', s9, (1.0, 1.06)), ('इसकी क़ीमत', s10, (1.0, 1.08)),
                  ('राजा बहुत ख़ुश हुए', s11, (1.0, 1.06)), ('तभी मैं आगे आया', s12, (1.0, 1.04)), ('मैंने कहा, महाराज', s13, (1.0, 1.06)),
                  ('बहेलिया घबरा गया', s14, (1.0, 1.08)), ('पर मैंने लोटा', s15, (1.0, 1.06)), ('और ये क्या', s16, (1.0, 1.12)),
                  ('और पिंजरे में बैठा', s17, (1.05, 1.15)), ('पूरा दरबार हँस पड़ा', s18, (1.0, 1.06)), ('मैंने बहेलिये के हाथ', s19, (1.0, 1.06)),
                  ('बहेलिये ने सिर झुका', s20, (1.0, 1.06)), ('राजा ने कहा, कबूतर', s21, (1.0, 1.06)), ('कबूतर फुर्र से', s22, (1.0, 1.04)),
                  ('सीख, चमक दमक', s23, (1.0, 1.06)), ('अब जादुई कलश', s24, (1.0, 1.05))):
    sh.scene(0 if fn is s1 else T(ph) - .1, fn, cx=CX, zoom=z)
sh.title('रंगी हुई चिड़िया?', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('अब जादुई कलश') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh2', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 95, 4)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh2/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'short_music.mp3'))
