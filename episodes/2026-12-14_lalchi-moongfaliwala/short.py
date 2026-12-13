"""Short (separate, complete mini-story): गरम आइसक्रीम? — Instagram-safe layout (feet on GS, everything in the central square)."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.14, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
SG = .62; SD = .85

def cone(c, x, y, s=1.0, t=0.0, hot=False, bite=False):
    """ice-cream cone, x,y = tip (bottom). hot=True: orange gajar halwa scoop with steam; else a pink ice-cream scoop"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(0, 0); p.lineTo(-50, -130); p.lineTo(50, -130); p.close(); shape(c, p, '#D8A050', 4)
    for k in range(4):
        c.drawLine(-40 + k * 22, -128, -10 + k * 12, -20, ink(2, '#A8702A', 170)); c.drawLine(40 - k * 22, -128, 10 - k * 12, -20, ink(2, '#A8702A', 170))
    col = '#E8742A' if hot else '#F4A6C0'
    q = skia.Path(); q.moveTo(-58, -128); q.cubicTo(-70, -230, 70, -230, 58, -128); q.close()
    if bite: q.addCircle(40, -190, 26, skia.PathDirection.kCW)
    shape(c, q, col, 4)
    if hot:
        for k in range(9): circ(c, -36 + (k % 5) * 18, -150 - (k // 5) * 30 - (k % 2) * 6, 5, '#C8501A', 0.1)
        circ(c, -10, -206, 7, '#4CB050', 2); circ(c, 14, -200, 6, '#F2EEE6', 2)
        for k in range(3):
            ph = (t * .8 + k * .33) % 1
            c.drawCircle(-30 + k * 30 + 8 * math.sin(ph * 6 + k), -230 - 110 * ph, 12 + 10 * ph, fp('#FFFFFF', 150 * (1 - ph), blur=5))
    else:
        circ(c, 0, -222, 10, '#D93A2A', 2)
    c.restore()
def golu(c, t, x, **kw): actor(c, x, GS, SG, GOLU, t, **kw)
def dadi(c, t, x, **kw): actor(c, x, GS, SD, DADI, t, **kw)
def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=.9):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def qmark(c, t, x, y): dtext(c, '?', x, y + 6 * math.sin(t * 6), 110, SERIF, '#3A7EC8', 'center', 255, wght=700)
def sparkles(c, t, x, y, r=110, col='#F2C84A'):
    for k in range(6):
        a = t * 1.4 + k * 1.05; sx_, sy_ = x + r * math.cos(a), y + r * .6 * math.sin(a * 1.3)
        c.drawLine(sx_ - 12, sy_, sx_ + 12, sy_, ink(3.5, col)); c.drawLine(sx_, sy_ - 12, sx_, sy_ + 12, ink(3.5, col))
def heart(c, x, y, s=1.0):
    p = skia.Path(); p.moveTo(x, y + 26 * s); p.cubicTo(x - 50 * s, y - 6 * s, x - 26 * s, y - 40 * s, x, y - 16 * s)
    p.cubicTo(x + 26 * s, y - 40 * s, x + 50 * s, y - 6 * s, x, y + 26 * s); p.close(); shape(c, p, '#E8506A', 3)
def home(c, t): ghar_kamra(c, t)
def cold(c, t): ghar_kamra(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#BFE0F4', 60))
def hand(x, s): return x - 208 * s, GS - 338 * s

def s1(c, t):     # hook: a steaming ice-cream cone?
    home(c, t); c.drawCircle(960, 600, 200, fp('#FFE08A', 110, blur=40)); cone(c, 960, 760, 1.5, t, hot=True); qmark(c, t, 1150, 560)
def s2(c, t):     # December cold, Golu insists
    cold(c, t); wind(c, t, .6, 300, 820)
    golu(c, t, 960, face=.1, arms=('gesture', 'hat'), mouth='open', talk=sh.talking(t, 'मुझे आइसक्रीम', 'खानी है'))
    cone(c, 1120, 560, .7, t); pop(c, t, T('ठंड में') - .1, 'ब्र्र्र!', 960, 400, 70, '#3A7EC8', 1.2)
def s3(c, t):     # Dadi says no; Golu sneezes
    cold(c, t); dadi(c, t, 1100, face=-.3, arms=('gesture', 'down'), talk=sh.talking(t, 'दादी बोलीं, नहीं', 'लग जाएगी'))
    sn = T('आछीं'); golu(c, t, 830, face=.4, eyes='closed' if sn <= t <= sn + .7 else 'dot', mouth='o' if t >= sn else 'flat')
    sneeze_burst(c, 830, GS, SG, t, sn); pop(c, t, sn, 'आछीं!', 830, 420, 80, '#D94F4A', 1.2)
def s4(c, t):     # Golu sulks
    home(c, t); golu(c, t, 960, face=0, eyes='half', mouth='flat', brow=1, arms=('hip', 'hip'))
    pop(c, t, T('मुँह फुला') - .1, 'हुँह!', 960, 420, 90, '#D94F4A', 1.4)
def s5(c, t):     # Dadi smiles and goes to the kitchen
    home(c, t); k = K(t, T('रसोई में'), 1.6); golu(c, t, 820, face=.4, eyes='half', mouth='flat', arms=('hip', 'hip'))
    dadi(c, t, lerp(1080, 1300, ease(k)), face=.4 if k > 0 else -.3, mouth='smile', walk=0 < k < 1)
def s6(c, t):     # Dadi comes back with a cone
    home(c, t); k = K(t, T('थोड़ी देर बाद'), 1.6); x = lerp(1230, 1100, ease(k))
    golu(c, t, 830, face=.4, eyes='wide', mouth='o'); dadi(c, t, x, face=-.3, mouth='smile', arms=('present', 'down'), walk=0 < k < 1)
    hx, hy = hand(x, SD); cone(c, hx, hy + 70, .55, t, hot=True)
def s7(c, t):     # close-up: hot gajar halwa in the cone
    home(c, t); c.drawCircle(960, 600, 230, fp('#FFE08A', 120, blur=40)); cone(c, 960, 860, 1.6, t, hot=True); sparkles(c, t, 960, 640, 210)
    pop(c, t, T('गाजर का हलवा') - .05, 'गाजर का हलवा!', 960, 400, 72, '#E8602A', 1.8)
def s8(c, t):     # "Dadi's hot ice cream!"
    home(c, t); dadi(c, t, 1100, face=-.3, arms=('present', 'down'), talk=sh.talking(t, 'ये है दादी', 'गरम आइसक्रीम'))
    hx, hy = hand(1100, SD); cone(c, hx, hy + 70, .55, t, hot=True)
    golu(c, t, 830, face=.4, eyes='wide', mouth='open')
def s9(c, t):     # Golu eats and jumps for joy
    home(c, t); dadi(c, t, 1120, face=-.3, mouth='smile')
    y = GS - 40 * abs(math.sin(t * 6)); actor(c, 850, y, SG, GOLU, t, face=.3, eyes='closed', mouth='open', arms=('present', 'hat'),
                                               talk=sh.talking(t, 'वाह दादी', 'मीठी आइसक्रीम है'))
    cone(c, 850 - 208 * SG, y - 338 * SG + 50, .45, t, hot=True, bite=True); sparkles(c, t, 880, 560, 130)
    pop(c, t, T('वाह दादी') - .05, 'वाह!', 880, 420, 100, '#2E9A4A', 1.4)
def s10(c, t):    # lesson
    home(c, t); c.drawCircle(960, 620, 230, fp('#FFE08A', 80, blur=40))
    dadi(c, t, 1090, face=-.3, mouth='smile', arms=('hat', 'down')); golu(c, t, 850, face=.4, eyes='closed', mouth='smile')
    heart(c, 945, 520, 1.0); sparkles(c, t, 960, 560, 200)

sh.scene(0, s1, cx=960, zoom=(1.0, 1.08))
sh.scene(T('दिसंबर की') - .1, s2, cx=960)
sh.scene(T('दादी बोलीं, नहीं') - .1, s3, cx=960)
sh.scene(T('गोलू मुँह फुला') - .1, s4, cx=960, zoom=(1.0, 1.1))
sh.scene(T('दादी मुस्कुराईं') - .1, s5, cx=1000)
sh.scene(T('थोड़ी देर बाद') - .1, s6, cx=980)
sh.scene(T('उसमें था') - .1, s7, cx=960)
sh.scene(T('ये है दादी') - .1, s8, cx=960)
sh.scene(T('गोलू ने खाया') - .1, s9, cx=980)
sh.scene(T('बड़ों की ना') - .1, s10, cx=970, zoom=(1.0, 1.05))
sh.title('गरम आइसक्रीम?', until=2.6)
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 40, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
