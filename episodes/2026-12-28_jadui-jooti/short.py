"""Short (separate, complete mini-tale, same परी / जादुई series): सुनहरी मछली (the fisherman and the golden fish) — पहेली hook.
Instagram-safe (feet on GS, everything within cx ± 280). Ends with the pull line + end card (long video's thumbnail) -> 'गौरी और जादुई जूती'."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from cartoon import _water, _head_xy
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', voice='kk3', style='sticker', speed=1.1, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
CX = 650; BX = 470; AX = 620; FX = 880; AS = .5

def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=1.0):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def bank(c, t, dark=0.0):
    nadi(c, t, 'day', tree=True, tree_x=250)
    if dark: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#1A2448', 150 * dark))
def front_water(c, t):
    c.save(); c.clipRect(skia.Rect(775, GS + 50, 1920, 1080)); _water(c, t, GS + 40); c.restore()
def baba(c, t, x=BX, **kw): actor(c, x, GS, AS, MACHHUARA, t, **{'face': .4, **kw})
def amma(c, t, x=AX, rani=False, **kw):
    actor(c, x, GS, AS, AMMA_RANI if rani else AMMA, t, **{'face': -.3, **kw})
def fish(c, t, x=FX, y=GS + 20, s=1.0, talk=False, glow=True):
    if glow: c.drawCircle(x, y - 20, 110 * s, fp('#FFE45A', 120 + 50 * math.sin(t * 5), blur=30))
    gold_fish(c, x, y + 8 * math.sin(t * 3), s, t, talk=talk)
def tub(c, x, y, s=1.0, new=False, t=0.0):
    """wooden wash tub: old = cracked + patched, new = shiny with brass bands"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-120, -120); p.lineTo(120, -120); p.lineTo(95, 0); p.lineTo(-95, 0); p.close()
    shape(c, p, '#C8863E' if new else '#8A6A4A', 4)
    for yy in (-95, -30): c.drawLine(-115 + (yy + 120) * .2, yy, 115 - (yy + 120) * .2, yy, ink(7, '#F2C84A' if new else '#5A4A3A'))
    if not new:
        c.drawLine(-20, -120, 10, -70, ink(4)); c.drawLine(10, -70, -10, -30, ink(4)); rect(c, 40, -80, 80, -50, '#B8A27E', 3)
    else:
        c.drawLine(-80, -110, -60, -20, ink(4, '#FFFFFF', 160))
    c.restore()
    if new: sparkles_around(c, t, x, y - 60 * s, 140 * s, 70 * s, n=5, col='#FFFFFF', size=12)
def home(c, t, kind='hut'):
    if kind == 'hut': hut_yard(c, t, hay=False, peg=False)
    elif kind == 'ghar': village(c, t); haveli(c, 650, GS - 20, .7, t)
    else: mahal_bahar(c, t, 10, lamps=True)
def net(c, t, x, y, k=1.0):
    for j in range(6):
        c.drawLine(x - 120 + j * 48, y - 160 * k, x - 100 + j * 40, y, ink(3, '#8A7A5A'))
        c.drawLine(x - 130, y - j * 30 * k, x + 130, y - j * 30 * k, ink(3, '#8A7A5A'))

def s1(c, t):    # hook: the wish-granting fish
    bank(c, t); baba(c, t, BX, eyes='wide', mouth='o', arms=('present', 'present')); front_water(c, t)
    fish(c, t, 760, GS - 260, 1.4, talk=False); sparkles_around(c, t, 760, GS - 280, 200, 140, n=10, col='#FFF8C8', size=18)
def s2(c, t):    # what would you ask for?
    bank(c, t); fish(c, t, 650, GS - 200, 2.2)
    a = 255 * min(1.0, K(t, T('तुम होते, तो क्या'), .3)); dtext(c, '?', 650, 470 + 10 * math.sin(t * 6), 150, SERIF, '#FFD600', 'center', a, wght=700)
def s3(c, t):    # old fisherman + wife by the river
    home(c, t, 'hut'); baba(c, t, 540, mouth='smile'); amma(c, t, 760, mouth='flat'); tub(c, 880, GS, .5)
def s4(c, t):    # golden fish in the net
    bank(c, t); t0 = T('एक दिन बाबा के जाल'); k = ease(K(t, t0, 1.4))
    baba(c, t, BX, eyes='wide', mouth='o', arms=('hat', 'hat'))
    net(c, t, lerp(FX, 680, k), lerp(GS + 60, GS - 120, k), 1.0); fish(c, t, lerp(FX, 680, k), lerp(GS + 60, GS - 190, k), .9); front_water(c, t)
    pop(c, t, T('एक सुनहरी मछली') + .2, 'सुनहरी मछली!', 650, 390, 70, '#FFD600', 1.6)
def s5(c, t):    # the fish speaks
    bank(c, t); baba(c, t, BX, eyes='wide', mouth='o'); fish(c, t, 740, GS - 200, 1.4, talk=sh.talking(t, 'बाबा, मुझे छोड़ दो', 'इच्छा पूरी करूँगी'))
def s6(c, t):    # he lets it go
    bank(c, t); t0 = T('दयालु बाबा ने उसे'); k = K(t, t0 + .3, 1.0)
    baba(c, t, BX, mouth='smile', eyes='closed', arms=('present', 'present'))
    if k < 1: fish(c, t, lerp(620, FX, k), lerp(GS - 200, GS + 60, k * k), 1.0)
    splash(c, FX, GS + 60, t, t0 + 1.3, .6); front_water(c, t); heart_icon(c, 560, 360, 1.4)
def s7(c, t):    # Amma shouts
    home(c, t, 'hut'); tub(c, 830, GS, .55)
    amma(c, t, AX, brow=-1, brow_tilt=1, mouth=None, arms=('hip', 'gesture'), talk=sh.talking(t, 'अरे बुद्धू, कम से', 'नया टब तो माँगते'))
    baba(c, t, 440, eyes='half', mouth='flat'); pop(c, t, T('अरे बुद्धू') , 'बुद्धू!', 620, 390, 90, '#D94F4A', 1.4)
def s8(c, t):    # new tub
    home(c, t, 'hut'); t0 = T('मछली ने नया टब दे'); new = t > t0 + .4
    tub(c, 650, GS, .7, new=new, t=t); magic_burst(c, t, t0 + .3, 650, GS - 80, 1.2, 260, col='#FFE45A')
    amma(c, t, 860, eyes='wide', mouth='o', face=-.4); baba(c, t, 440, mouth='smile')
def s9(c, t):    # big house
    t0 = T('छम, बड़ा घर'); home(c, t, 'ghar' if t > t0 - .2 else 'hut')
    magic_burst(c, t, t0 - .3, 650, GS - 200, 1.4, 400, col='#FFE45A')
    amma(c, t, 760, mouth=None, arms=('hip', 'gesture'), talk=sh.talking(t, 'अब बड़ा घर चाहिए')); baba(c, t, 520, eyes='wide', mouth='o')
    pop(c, t, t0, 'छम!', 650, 390, 100, '#FFD600', 1.2)
def s10(c, t):   # palace + crown
    t0 = T('छम, महल और ताज'); home(c, t, 'mahal' if t > t0 - .2 else 'ghar')
    magic_burst(c, t, t0 - .3, 650, GS - 200, 1.4, 400, col='#FFE45A')
    amma(c, t, 760, rani=t > t0 - .2, mouth=None, arms=('hat', 'gesture'), talk=sh.talking(t, 'अब महल चाहिए', 'रानी बनना है')); baba(c, t, 520, eyes='wide', mouth='o')
    pop(c, t, t0, 'छम!', 650, 390, 100, '#FFD600', 1.2)
def s11(c, t):   # still not happy
    home(c, t, 'mahal'); amma(c, t, 650, rani=True, face=0, brow=-1, brow_tilt=1, mouth='flat', arms=('hip', 'hip'))
    smoke_ears(c, 650, GS, AS, t, 0)
def s12(c, t):   # queen of the river too, and the fish her servant!
    bank(c, t, dark=min(.6, K(t, T('बोलीं, अब मैं नदी'), 3.0))); front_water(c, t)
    amma(c, t, 520, rani=True, face=.4, mouth=None, arms=('down', 'present'), talk=sh.talking(t, 'अब मैं नदी की भी', 'मछली मेरी नौकर'))
    fish(c, t, 800, GS - 60, 1.0, glow=False); tears(c, 800, GS + 130, .4, t, 0)
def s13(c, t):   # पहेली: what will happen?
    bank(c, t, .6); front_water(c, t); amma(c, t, 520, rani=True, face=.4, eyes='half', mouth='smirk')
    a = 255 * min(1.0, K(t, T('बताओ बच्चो, आगे'), .3)); dtext(c, '?', 760, 560 + 10 * math.sin(t * 6), 170, SERIF, '#FFD600', 'center', a, wght=700)
def s14(c, t):   # the big wave
    bank(c, t, .7); t0 = T('नदी में बड़ी लहर'); amma(c, t, 520, rani=True, face=.4, eyes='wide', mouth='o', arms=('hat', 'hat'))
    lehar(c, 860, GS + 120, .7, t, k=ease(K(t, t0, 1.2))); splash(c, 650, GS - 40, t, T('और छपाक') , 1.0); front_water(c, t)
    pop(c, t, T('और छपाक'), 'छपाक!', 650, 390, 110, '#3A9AD8', 1.4)
def s15(c, t):   # all gone: old hut, old tub
    home(c, t, 'hut'); tub(c, 820, GS, .55); amma(c, t, 600, face=0, eyes='wide', mouth='o', arms=('hat', 'hat'))
def s16(c, t):   # Amma cries
    home(c, t, 'hut'); tub(c, 820, GS, .55); amma(c, t, 620, face=-.1, eyes='closed', mouth='flat', arms=('chin', 'chin')); tears(c, 620, GS, AS, t, -.1)
def s17(c, t):   # Baba holds her hand
    home(c, t, 'hut'); baba(c, t, 540, face=.4, mouth=None, arms=('down', 'present'), talk=sh.talking(t, 'कोई बात नहीं, हम'))
    amma(c, t, 740, eyes='closed', mouth='flat', arms=('present', 'down')); heart_icon(c, 640, 380, 1.3 + .1 * math.sin(t * 6))
def s18(c, t):   # she smiles: together = the biggest treasure
    home(c, t, 'hut'); baba(c, t, 540, face=.4, mouth='smile', eyes='closed'); amma(c, t, 740, mouth=None, eyes='closed', talk=sh.talking(t, 'हाँ, यही सबसे बड़ा'))
    heart_icon(c, 640, 360, 1.6 + .1 * math.sin(t * 6)); sparkles_around(c, t, 640, 520, 240, 140, n=8, col='#FFE45A', size=16)
def s19(c, t):   # सीख
    bank(c, t); baba(c, t, BX, mouth='smile'); amma(c, t, AX, mouth='smile'); front_water(c, t)
    fish(c, t, FX, GS + 30, .8)
def s20(c, t):   # pull to the long video: Gauri + the fairy mother + the magic slipper
    sonpur_ghar(c, t, 'night', glow=.5, kaddu_big=False)
    actor(c, 520, GS, .5, GAURI_RANI, t, face=.4, eyes='wide', mouth='o')
    pari(c, 760, GS, .45, t, face=-.3, **PM); jooti(c, 640, GS - 330, .9, t)

sh.scene(0, s1, cx=CX, zoom=(1.0, 1.06))
sh.scene(T('तुम होते, तो क्या') - .1, s2, cx=650, zoom=(1.0, 1.08))
sh.scene(T('नदी किनारे, एक बूढ़ा') - .1, s3, cx=CX)
sh.scene(T('एक दिन बाबा के जाल') - .1, s4, cx=CX)
sh.scene(T('मछली बोली, बाबा') - .1, s5, cx=CX, zoom=(1.0, 1.06))
sh.scene(T('दयालु बाबा ने उसे') - .1, s6, cx=CX)
sh.scene(T('घर पहुँचे, तो अम्मा') - .1, s7, cx=CX)
sh.scene(T('बाबा गए, और मछली') - .1, s8, cx=650, zoom=(1.0, 1.06))
sh.scene(T('फिर अम्मा बोलीं, अब बड़ा') - .1, s9, cx=650)
sh.scene(T('फिर बोलीं, अब महल') - .1, s10, cx=650)
sh.scene(T('पर अम्मा अब भी ख़ुश') - .1, s11, cx=650, zoom=(1.0, 1.1))
sh.scene(T('बोलीं, अब मैं नदी') - .1, s12, cx=CX)
sh.scene(T('बताओ बच्चो, आगे') - .1, s13, cx=CX, zoom=(1.0, 1.08))
sh.scene(T('नदी में बड़ी लहर') - .1, s14, cx=CX)
sh.scene(T('महल, ताज, सोना') - .1, s15, cx=650, zoom=(1.0, 1.06))
sh.scene(T('अम्मा रो पड़ीं') - .1, s16, cx=650, zoom=(1.0, 1.08))
sh.scene(T('बाबा ने प्यार से') - .1, s17, cx=640)
sh.scene(T('अम्मा मुस्कुरा दीं') - .1, s18, cx=640, zoom=(1.0, 1.06))
sh.scene(T('सीख, जो है उसमें') - .1, s19, cx=CX)
sh.scene(T('अब गौरी और जादुई') - .1, s20, cx=640)
sh.title('सुनहरी मछली!', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('अब गौरी और जादुई') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 90, 4)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'short_music.mp3'))
