"""Short (HORROR DAY 2, its own complete mini-tale): खिड़की वाली गुड़िया — an old doll from the junk shop that must always face the window.
Original story. Hook = the scariest moment first, then "ये कैसे हुआ?" (daily_style). Twist: the doll isn't haunting, it guards the window.
Instagram-safe (everything inside cx ± 280, set y 240..845). Ends with the pull line + end card -> 'पुराने कुएँ का रहस्य'."""
import sys, os, math, random
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from cartoon import _grad, _mist
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', voice='hf_beta', style='karaoke', speed=1.0, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
CX = 650; AS = .5

def pop(c, t, t0, txt, x, y, size=80, col='#E8E0D0', dur=1.0):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def riya(c, t, x, **kw): actor(c, x, GS, AS, RIYA, t, **{'face': .4, **kw})
def room(c, t, **kw): riya_kamra(c, t, CX, **kw)
def fb(c):
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#6A4A22', 90))
def doll_cu(c, t, turn=1.0, glow=0.0, blue=0.0, mode='night', wink=0.0):
    _grad(c, '#2A2236' if mode == 'night' else '#E8D8C0', '#120E18' if mode == 'night' else '#C8B494', 0, 1080)
    rect(c, CX - 400, 860, CX + 400, 1080, '#6A4428', 5)
    if wink: gudiya_wink(c, CX, 900, 2.6, t, wink)
    else: gudiya(c, CX, 900, 2.6, t, turn, glow)
    if blue:
        for ex in (-22, 22): c.drawCircle(CX + (ex + 26 * (turn - 1)) * 2.6, 900 - 175 * 2.6 + 8 * 2.6, 60 * blue, fp('#5AB4FF', 230 * blue, blur=14))
def chud_out(eyes=1.0, laugh=False, a=1.0, smoke=0.0, s=1.0, y=1150):
    def f(c, t):
        chudail(c, CX - 160, y, s, t, laugh=laugh, arms='knock', eyes=eyes, a=a, smoke=smoke, feet=False, dirn=1)
    return f
def chud_cu(c, t, laugh=False, smoke=0.0, a=1.0):
    _grad(c, '#0A1020', '#04060C', 0, 1080); _mist(c, t, 700, 40)
    chudail(c, CX, 2200, 2.4, t, laugh=laugh, arms='down', eyes=1.0, feet=False, a=a, smoke=smoke)
    for k in range(1, 3): c.drawLine(CX - 300 + k * 200, 0, CX - 300 + k * 200, 1080, ink(16, '#4A3424'))
    c.drawLine(CX - 300, 540, CX + 300, 540, ink(16, '#4A3424'))
def claws(c, t, t0):
    """long nails scratching down the window glass (shadow)"""
    for k in range(4):
        kk = K(t, t0 + k * .15, 1.6); y = lerp(300, 540, kk)
        c.drawLine(CX - 240 + k * 40, 290, CX - 240 + k * 40, y, ink(4, '#B8C4BC', 200 * (kk > 0)))

def s1(c, t):
    room(c, t, turn=ease(K(t, .4, 1.4)), glow=.6 * ease(K(t, 1.2, .6)))
def s2(c, t): doll_cu(c, t, 1.0, glow=.5)
def s3(c, t):
    room(c, t, turn=1.0, glow=.4); actor(c, CX - 120, GS + 260, .95, RIYA, t, face=.3, eyes='wide', mouth='o')
    pop(c, t, T('ये कैसे हुआ'), '?', CX + 160, 360, 200, '#FFD600', 1.6)
def s4(c, t):
    room(c, t, mode='day', doll=False); fb(c); pop(c, t, T('तीन दिन पहले') + .1, '3 दिन पहले...', CX, 640, 80, '#FFF2C8', 2.2)
def s5(c, t):
    kabadi_dukaan(c, t, CX); actor(c, CX + 180, GS, AS, KABADI, t, face=-.4, mouth='smile'); riya(c, t, CX - 180, mouth='smile')
def s6(c, t):
    kabadi_dukaan(c, t, CX, doll=False); gudiya(c, CX, 700, 1.8, t, .6); pop(c, t, T('दस रुपये में'), '₹10', CX + 170, 560, 110, '#FFD600', 2.0)
def s7(c, t):
    kabadi_dukaan(c, t, CX); actor(c, CX, GS + 300, .95, KABADI, t, face=-.1, talk=sh.talking(t, 'बेटी, इसका मुँह', 'तरफ़ रखना'), eyes='wide')
def s8(c, t): room(c, t, mode='day', turn=0.0)
def s9(c, t):
    room(c, t, mode='day', turn=0.0); actor(c, CX - 60, GS, AS, RIYA, t, face=.4, eyes='closed', mouth='open', arms=('down', 'present'))
def s10(c, t):
    k = K(t, T('दीवार की तरफ़ घुमा') - .2, .8)
    room(c, t, mode='day', turn=0.0, wall=k > .5); riya(c, t, CX - 40, arms=('down', 'present'), mouth='smile')
def s11(c, t):
    room(c, t, mode='day', turn=0.0); actor(c, CX - 150, GS, AS, RIYA, t, face=.5, eyes='wide', mouth='o')
def s12(c, t):
    room(c, t, turn=0.0, outside=lambda cc, tt: claws(cc, tt, T('नाख़ून खुरचने') - .3))
    pop(c, t, T('कर्र. कर्र'), 'कर्र...', CX - 160, 640, 80, '#C8D0E0', 1.0); pop(c, t, T('कर्र. कर्र') + .9, 'कर्र...', CX + 60, 680, 80, '#C8D0E0', 1.0)
def s13(c, t):
    doll_cu(c, t, turn=ease(K(t, T('और तीसरी रात') + .5, 1.0)), glow=.8)
def s14(c, t):
    room(c, t, turn=1.0, glow=.6); actor(c, CX - 30, GS, AS, RIYA, t, face=-.6, eyes='wide', mouth='flat')
def s15(c, t):
    room(c, t, turn=1.0, glow=.5, outside=chud_out(eyes=.8), shake=.2); actor(c, CX + 20, GS, AS, RIYA, t, face=-.6, eyes='wide', mouth='o')
def s16(c, t): chud_cu(c, t)
def s17(c, t):
    room(c, t, turn=1.0, glow=.5, outside=chud_out(eyes=1.0, laugh=True), shake=1.0); actor(c, CX + 60, GS, AS, RIYA, t, face=-.6, eyes='wide', mouth='o')
def s18(c, t):
    room(c, t, turn=lerp(1, 0, ease(K(t, T('गुड़िया को खिड़की की') , 1.0))), outside=chud_out(eyes=1.0), shake=.5)
    actor(c, CX + 20, GS, AS, RIYA, t, face=.6, eyes='wide', mouth='flat', arms=('down', 'present'))
def s19(c, t): doll_cu(c, t, turn=.2, blue=ease(K(t, T('नीली नीली') - .2, .6)))
def s20(c, t):
    k = ease(K(t, T('धुआँ बनकर'), 1.6))
    room(c, t, turn=0.0, blue=1.0, outside=chud_out(eyes=1 - k, laugh=True, a=1 - k, smoke=k), shake=.8 * (1 - k))
    pop(c, t, T('चुड़ैल ज़ोर से चीखी') + .3, 'आआआ!', CX + 40, 680, 110, '#FF5A4A', 1.4)
def s21(c, t):
    kabadi_dukaan(c, t, CX, doll=False); actor(c, CX + 180, GS, AS, KABADI, t, face=-.4, mouth='smile')
    k = K(t, T('सुबह मैं कबाड़ी') , 2.0); actor(c, lerp(CX - 420, CX - 160, ease(k)), GS, AS, RIYA, t, face=.5, walk=0 < k < 1, eyes='wide', mouth='o')
def s22(c, t): kabadi_dukaan(c, t, CX, doll=False); actor(c, CX, GS + 300, .95, KABADI, t, face=0, mouth='smile', eyes='half')
def s23(c, t):
    kabadi_dukaan(c, t, CX, doll=False); actor(c, CX, GS + 300, .95, KABADI, t, face=-.1, talk=sh.talking(t, 'वो गुड़िया डराती', 'रखवाली करती है'))
def s24(c, t):
    room(c, t, mode='day', turn=0.0, blue=.4); sparkles_around(c, t, CX + 150, 420, 160, 160, 8, '#CFE8FF', 12)
def s25(c, t): doll_cu(c, t, mode='day', wink=ease(K(t, T('मुझे आँख मारी') - .1, .3)) if t < T('मुझे आँख मारी') + 1.4 else 0)
def s26(c, t): dhundhpur(c, t, 'amavas', well_x=CX, glow=.7, lit=False)

sh.scene(0, s1, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('रिया, खिड़की की') - .1, s2, cx=CX, zoom=(1.0, 1.12))
sh.scene(T('ये कैसे हुआ') - .1, s3, cx=CX)
sh.scene(T('तीन दिन पहले') - .1, s4, cx=CX)
sh.scene(T('मैंने कबाड़ी की') - .1, s5, cx=CX)
sh.scene(T('दस रुपये में') - .4, s6, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('कबाड़ी बाबा बोले') - .1, s7, cx=CX)
sh.scene(T('हमेशा खिड़की की') - .1, s8, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('मैं हँसी') - .1, s9, cx=CX)
sh.scene(T('और गुड़िया को, दीवार') - .1, s10, cx=CX)
sh.scene(T('पहली रात') - .1, s11, cx=CX)
sh.scene(T('तो गुड़िया फिर से') - .1, s8, cx=CX, zoom=(1.1, 1.25))
sh.scene(T('दूसरी रात') - .1, s12, cx=CX, zoom=(1.0, 1.12))
sh.scene(T('और तीसरी रात') - .1, s13, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('मैंने देखा') - .1, s14, cx=CX)
sh.scene(T('खिड़की के बाहर, लंबे') - .1, s15, cx=CX, zoom=(1.0, 1.08))
sh.scene(T('लाल आँखें') - .1, s16, cx=CX, zoom=(1.0, 1.15))
sh.scene(T('और वो, अंदर आने') - .1, s17, cx=CX)
sh.scene(T('मैंने काँपते हाथों') - .1, s18, cx=CX)
sh.scene(T('गुड़िया की आँखें') - .1, s19, cx=CX, zoom=(1.0, 1.15))
sh.scene(T('चुड़ैल ज़ोर से चीखी') - .1, s20, cx=CX)
sh.scene(T('सुबह मैं कबाड़ी') - .1, s21, cx=CX)
sh.scene(T('बाबा मुस्कुराए') - .1, s22, cx=CX)
sh.scene(T('वो गुड़िया डराती') - .1, s23, cx=CX, zoom=(1.0, 1.06))
sh.scene(T('पचास साल से') - .1, s24, cx=CX, zoom=(1.0, 1.1))
sh.scene(T('घर पहुँची') - .1, s25, cx=CX, zoom=(1.0, 1.15))
sh.scene(T('अब पुराने कुएँ') - .1, s26, cx=CX)
sh.title('खिड़की वाली गुड़िया!', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('अब पुराने कुएँ') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 90, 4)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'short_music.mp3'))
