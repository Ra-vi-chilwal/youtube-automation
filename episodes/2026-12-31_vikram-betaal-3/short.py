"""Short (विक्रम-बेताल day, its own complete mini-tale): मुकुट किसका? — a बैताल पच्चीसी riddle (the princess carried off by a
rakshas; the one who knows where she is, the one who builds the flying chariot, the one who faces the rakshas — who deserves it?).
Kid-friendly: the prize is a golden crown (old text: her hand in marriage), nobody is hurt — a whistle-arrow sticks in the
rakshas' horn and he runs away. Hook format = countdown / race against the sunset (daily_style). Instagram-safe (cx ± 280, GS).
Ends with the pull line + end card -> 'सिपाही पत्थर क्यों बना?'."""
import sys, os, math, random
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from cartoon import _grad, _stars
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', voice='hm_psi', style='sticker', speed=1.0, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
CX = 960; AS = .5; CU_Y = GS + 330; CU_S = 1.0

def pop(c, t, t0, txt, x, y, size=80, col='#FFD600', dur=1.0):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def timer(c, t, mins, x=CX + 200, y=420, urgent=False):
    """countdown badge: a little sun sinking + minutes left"""
    r = 62 * (1 + (.08 * math.sin(t * 12) if urgent else 0))
    circ(c, x, y, r, '#FFF6E0', 5, '#B3262A' if urgent else INK)
    c.drawLine(x, y, x, y - r * .7, ink(6)); a = -math.pi / 2 + 2 * math.pi * (1 - mins / 60)
    c.drawLine(x, y, x + r * .7 * math.cos(a), y + r * .7 * math.sin(a), ink(5, '#B3262A'))
    rect(c, x - 74, y + 70, x + 74, y + 122, '#B3262A' if urgent else '#2A1D12', 0.1, r=14)
    dtext(c, f'{mins} मिनट', x, y + 108, 40, SERIF, '#FFFFFF', 'center', 255, wght=700)
def sky_eve(c, t, k=0.0):
    """palace at sunset; k 0..1 the sun goes down"""
    _grad(c, '#F28A4A', '#FBD8A0', 0, 760); sy = lerp(330, 640, k)
    c.drawCircle(CX - 180, sy, 130, fp('#FFE08A', 160, blur=40)); circ(c, CX - 180, sy, 62, '#FFD23A', 3)
    for dx in (-300, 0, 300):
        rect(c, CX + dx - 90, 420, CX + dx + 90, 760, '#F0D8B0', 5); poly(c, [(CX + dx - 110, 420), (CX + dx, 300), (CX + dx + 110, 420)], '#E8A860', 5)
        rect(c, CX + dx - 30, 640, CX + dx + 30, 760, '#7A4A22', 4, r=20)
    rect(c, 0, 760, 1920, 1080, '#C8A070', 0)
def rakshas(c, t, x, y=GS, s=AS, arrow=False, **kw):
    actor(c, x, y, s, RAKSHAS, t, **kw); raakshas_seeng(c, x, y, s, kw.get('face', 0), t=t, arrow=arrow)
def chanda(c, t, x, y=GS, s=.42, **kw): actor(c, x, y, s, CHANDA, t, **kw)
def bow(c, t, x, y, s, pull=0.0): dhanush(c, x + 208 * s, y - 338 * s, s, pull)

def s1(c, t):
    sky_eve(c, t, .2); rakshas(c, t, CX + 60, GS - 120 - 30 * math.sin(t * 3), talk=True, face=-.3, arms=('hold', 'down'))
    chanda(c, t, CX - 60, GS - 140 - 30 * math.sin(t * 3), eyes='wide', mouth='o'); timer(c, t, 60, CX - 200)
def s2(c, t):
    sky_eve(c, t, .2); actor(c, CX, CU_Y, CU_S, RAJA3, t, face=0, eyes='wide', mouth='o', arms=('hat', 'hat'))
    pop(c, t, T('बचाएगा कौन') , '?', CX + 220, 360, 160, '#FFD600', 1.4)
def s3(c, t):
    betaal_tree(c, t, hang=False); actor(c, CX + 60, GS, .55, VIKRAM, t, face=-.2, mouth='flat'); betaal(c, CX - 120, GS - 300, .6, t, talk=True)
def s4(c, t):
    pahad_saat(c, t, 'eve'); rakshas(c, t, CX + 120, talk=True, face=-.3); chanda(c, t, CX - 120, eyes='closed', mouth='flat')
def s5(c, t):
    darbar(c, t); actor(c, CX, GS, .55, RAJA3, t, face=0, talk=sh.talking(t, 'राजा बोले, जो बचाएगा', 'सोने का मुकुट'), arms=('down', 'present'))
    crown_x, crown_y = CX + 190, 560; c.drawCircle(crown_x, crown_y, 70, fp('#FFE08A', 160, blur=20))
    cw = skia.Path(); cw.moveTo(crown_x - 60, crown_y + 30); cw.lineTo(crown_x - 66, crown_y - 30); cw.lineTo(crown_x - 30, crown_y); cw.lineTo(crown_x, crown_y - 50)
    cw.lineTo(crown_x + 30, crown_y); cw.lineTo(crown_x + 66, crown_y - 30); cw.lineTo(crown_x + 60, crown_y + 30); cw.close(); shape(c, cw, '#F2C84A', 4)
    sparkles_around(c, t, crown_x, crown_y, 90, 70, 5, '#FFFFFF', 12)
def friends(c, t, hl=None, **kw):
    for k, (sp, x) in enumerate(((JYOTISHI, CX - 210), (BADHAI, CX), (TIRANDAAZ, CX + 210))):
        actor(c, x, GS - 8 * abs(math.sin(t * 8 + k)), .46, sp, t, face=0, eyes='closed', mouth='open')
def s6(c, t): darbar(c, t); friends(c, t)
def s7(c, t):
    _grad(c, '#0E1440', '#2A2A6A', 0, 1080); _stars(c, t, 80, 1000)
    for k in range(7): tara(c, CX - 240 + k * 80, 300 + 40 * math.sin(k), 16, '#FFE45A', glow=150)
    actor(c, CX, CU_Y, CU_S, JYOTISHI, t, face=.1, eyes='wide' if t > T('और बोला, राजकुमारी') else 'dot', talk=sh.talking(t, 'और बोला, राजकुमारी', 'सात पहाड़ पार है'),
          arms=('down', 'hat'))
def s8(c, t):
    pahad_saat(c, t, 'day', rakshas_cave=False); pop(c, t, T('सात पहाड़ पार है') , '7 पहाड़!', CX, 420, 100, '#B3262A', 2.0); timer(c, t, 45, urgent=True)
def s9(c, t):
    village(c, t); actor(c, CX - 120, GS, AS, BADHAI, t, face=.4, arms=('down', 'hat'))
    poly(c, [(CX + 30, GS), (CX + 260, GS), (CX + 240, GS - 120), (CX + 50, GS - 120)], '#B8783A', 4)
    if int(t * 4) % 2: pop(c, t, t, 'ठक!', CX + 150, 520, 80, '#8A3A1A', .3)
def s10(c, t):
    village(c, t); udta_rath(c, CX + 40, GS + 10, .62, t, fly=True); actor(c, CX - 210, GS, AS, BADHAI, t, face=.4, eyes='closed', mouth='open')
    timer(c, t, 30, CX + 210)
def s11(c, t):
    aasmaan(c, t, below='mountains' if False else 'jungle', mode='eve'); y = 640 + 20 * math.sin(t * 3)
    udta_rath(c, CX, y, .62, t)
    for k, (sp, x) in enumerate(((JYOTISHI, CX - 90), (BADHAI, CX), (TIRANDAAZ, CX + 90))): actor(c, x, y - 140, .3, sp, t, face=.3, eyes='wide', mouth='o')
    udta_rath(c, CX, y, .62, t)   # front wall again over the legs
    for k, (sp, x) in enumerate(((JYOTISHI, CX - 90), (BADHAI, CX), (TIRANDAAZ, CX + 90))): pass
def s11b(c, t):
    aasmaan(c, t, mode='eve'); y = 660 + 20 * math.sin(t * 3)
    for (sp, x) in ((JYOTISHI, CX - 100), (BADHAI, CX), (TIRANDAAZ, CX + 100)):
        c.save(); c.clipRect(skia.Rect(0, 0, 1920, y - 190)); actor(c, x, y - 60, .32, sp, t, face=.3, eyes='wide', mouth='o'); c.restore()
    udta_rath(c, CX, y, .62, t)
def s12(c, t):
    pahad_saat(c, t, 'eve'); rakshas(c, t, CX + 110, eyes='closed', mouth='open', face=-.3, arms=('hip', 'hip')); chanda(c, t, CX + 280, eyes='wide', mouth='o')
def s13(c, t):
    pahad_saat(c, t, 'eve'); rakshas(c, t, CX, CU_Y, 1.0, face=0, eyes='closed', mouth='open'); timer(c, t, 10, CX + 200, urgent=True)
def s14(c, t):
    pahad_saat(c, t, 'eve'); k = K(t, T('वो रथ से कूदा') , .8); y = GS - 200 * math.sin(math.pi * k) if k < 1 else GS
    actor(c, CX - 150, y, AS, TIRANDAAZ, t, face=.4, arms=('down', 'present')); bow(c, t, CX - 150, y, AS, pull=ease(K(t, T('सीटी वाला तीर') - .6, .6)))
    rakshas(c, t, CX + 190, face=-.4, mouth='o', eyes='wide')
def s15(c, t):
    pahad_saat(c, t, 'eve'); k = K(t, T('सूँऊँ') , .5)
    rakshas(c, t, CX + 150, face=-.4, eyes='wide', mouth='o', arrow=k >= 1)
    if 0 < k < 1:
        ax = lerp(CX - 300, CX + 150, k); c.drawLine(ax - 160, 420, ax, 400, ink(7, '#8A5A2A')); poly(c, [(ax, 386), (ax + 40, 400), (ax, 414)], '#E8402A', 2)
        wind_lines(c, t, ax - 200, 410, 4, -1, '#FFFFFF')
    pop(c, t, T('सूँऊँ') , 'सूँऊँ!', CX - 100, 420, 90, '#FFFFFF', 1.2)
def s16(c, t):
    pahad_saat(c, t, 'eve'); k = K(t, T('राक्षस डर कर') + .3, 2.2)
    rakshas(c, t, lerp(CX + 150, CX + 700, ease(k)), face=.5, eyes='wide', mouth='o', arrow=True, walk=0 < k < 1)
    actor(c, CX - 120, GS, AS, TIRANDAAZ, t, face=.4, eyes='closed', mouth='open'); pop(c, t, T('उल्टे पैर भागा') , 'भागो!', CX + 90, 470, 90, '#FFD600', 1.4)
def s17(c, t):
    pahad_saat(c, t, 'eve', rakshas_cave=False); chanda(c, t, CX, CU_Y, .9, eyes='closed', mouth='open'); sparkles_around(c, t, CX, 560, 220, 160, 8, '#FFFFFF', 14)
def s18(c, t):
    sky_eve(c, t, ease(K(t, T('और सूरज डूबने से') , 3.5))); udta_rath(c, CX, GS + 10, .55, t, fly=False)
    chanda(c, t, CX - 230, eyes='closed', mouth='open'); timer(c, t, 0, CX + 200)
    pop(c, t, T('सब महल पहुँच गए') , 'पहुँच गए!', CX, 430, 80, '#2E8A3E', 2.0)
def s19(c, t):
    darbar(c, t)
    for k, (sp, x) in enumerate(((JYOTISHI, CX - 210), (BADHAI, CX), (TIRANDAAZ, CX + 210))):
        actor(c, x, GS, .46, sp, t, face=(.3 if k == 0 else -.3 if k == 2 else 0), talk=True, arms=('down', 'gesture'), brow=-.4)
    pop(c, t, T('मुकुट किसका') , 'मुकुट किसका?', CX, 400, 80, '#B3262A', 2.0)
def s20(c, t):
    betaal_tree(c, t, hang=False); betaal(c, CX, CU_Y - 140, 1.1, t, talk=sh.talking(t, 'बेताल ने पूछा, बताओ', 'बताओ विक्रम'))
def s21(c, t):
    forest_night(c, t); actor(c, CX, CU_Y, CU_S, VIKRAM, t, face=.1, talk=sh.talking(t, 'विक्रम बोले, तीरंदाज़', 'बढ़ई ने रथ दिया'), mouth=None)
def s22(c, t):
    pahad_saat(c, t, 'eve', rakshas_cave=False); actor(c, CX, CU_Y, CU_S, TIRANDAAZ, t, face=0, mouth='smile', arms=('down', 'present'))
    bow(c, t, CX, CU_Y, CU_S, 0.0); sparkles_around(c, t, CX, 520, 240, 160, 7, '#FFF2A0', 14)
def s23(c, t):
    forest_night(c, t); actor(c, CX + 60, GS, .55, VIKRAM, t, face=-.3, eyes='wide', mouth='o')
    k = K(t, T('तुम बोले, मैं चला') , 2.0); betaal(c, lerp(CX - 120, CX - 400, k), lerp(GS - 300, 200, k), .6, t, talk=True)
def s24(c, t):
    darbar(c, t); actor(c, CX, GS, .55, TIRANDAAZ, t, face=0, eyes='closed', mouth='open')
    hx, hy = CX, GS - 470 * .55; cw = skia.Path(); cw.moveTo(hx - 50, hy + 10); cw.lineTo(hx - 56, hy - 40); cw.lineTo(hx - 26, hy - 14); cw.lineTo(hx, hy - 56)
    cw.lineTo(hx + 26, hy - 14); cw.lineTo(hx + 56, hy - 40); cw.lineTo(hx + 50, hy + 10); cw.close(); shape(c, cw, '#F2C84A', 4)
    actor(c, CX - 220, GS, .46, JYOTISHI, t, face=.3, mouth='smile'); actor(c, CX + 220, GS, .46, BADHAI, t, face=-.3, mouth='smile')
    sparkles_around(c, t, CX, 520, 260, 160, 8, '#FFFFFF', 14)
def s25(c, t):
    deep_pahadi(c, t, 'gold', rain=False, lamp_x=CX + 120); bhagya_deep(c, CX + 120, 760, .6, t, flame=1.4, gold=.5)
    actor(c, CX - 140, GS, AS, VEERVAR, t, face=.4, mouth='smile')

sh.scene(0, s1, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('बचाएगा कौन') - .1, s2, cx=CX)
sh.scene(T('राजकुमारी चंदा को') - .1, s4, cx=CX, zoom=(1.0, 1.08))
sh.scene(T('राजा बोले, जो बचाएगा') - .1, s5, cx=CX)
sh.scene(T('तीन दोस्त आगे आए') - .1, s6, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('पहला था ज्योतिषी') - .1, s7, cx=CX)
sh.scene(T('पर वहाँ पहुँचें कैसे') - .1, s8, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('दूसरा था बढ़ई') - .1, s9, cx=CX)
sh.scene(T('उसने लकड़ी का') - .1, s10, cx=CX, zoom=(1.0, 1.08))
sh.scene(T('तीनों रथ में') - .1, s11b, cx=CX)
sh.scene(T('वहाँ राक्षस खड़ा था') - .1, s12, cx=CX)
sh.scene(T('बोला, हा हा हा') - .1, s13, cx=CX, zoom=(1.0, 1.12))
sh.scene(T('तीसरा था तीरंदाज़') - .1, s14, cx=CX)
sh.scene(T('सूँऊँ') - .1, s15, cx=CX, zoom=(1.0, 1.06))
sh.scene(T('राक्षस डर कर') - .1, s16, cx=CX)
sh.scene(T('राजकुमारी बच गई') - .1, s17, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('और सूरज डूबने से') - .1, s18, cx=CX)
sh.scene(T('पर अब झगड़ा') - .1, s19, cx=CX)
sh.scene(T('बेताल ने पूछा, बताओ') - .1, s20, cx=CX)
sh.scene(T('विक्रम बोले, तीरंदाज़') - .1, s21, cx=CX, zoom=(1.0, 1.08))
sh.scene(T('पर राक्षस के सामने') - .1, s22, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('बेताल हँसा, तुम बोले') - .1, s23, cx=CX)
sh.scene(T('सीख, हुनर सब') - .1, s24, cx=CX)
sh.scene(T('अब वीरवर की पूरी') - .1, s25, cx=CX)
sh.title('मुकुट किसका? ⏳', until=2.6) if False else sh.title('1 घंटा बचा है!', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('अब वीरवर की पूरी') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 95, 4)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'short_music.mp3'))
