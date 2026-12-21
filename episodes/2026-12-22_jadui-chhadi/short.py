"""Short (separate, complete mini-tale, same Akbar-Birbal series): हथेली पर बाल क्यों नहीं? — Birbal talks to camera first.
Instagram-safe (feet on GS, everything within cx ± 280). Ends with the pull line + end card (long video's thumbnail) -> 'जादुई छड़ी'."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', voice='hm_psi', style='pill', speed=1.18, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
AS = .5

def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=1.0):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def bulb(c, t, x, y):
    c.drawCircle(x, y, 50, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=24)); circ(c, x, y, 28, '#FFF2A0', 3); rect(c, x - 12, y + 26, x + 12, y + 44, '#9A9AA8', 2.5, r=3)
def akbar(c, t, x=1150, **kw): actor(c, x, GS, AS, AKBAR, t, **{'face': -.4, **kw})
def birbal(c, t, x=770, **kw): actor(c, x, GS, AS, BIRBAL, t, **{'face': .4, **kw})
RUB = lambda t: ('hold', 'present', .5 + .5 * math.sin(t * 16))

def s1(c, t):     # hook: Birbal to camera, showing his palm
    darbar(c, t); actor(c, 880, GS + 90, .72, BIRBAL, t, face=.15, mouth=None, eyes='half', arms=('chin', 'down'), talk=sh.talking(t, 'मेरी हथेली', 'क्यों नहीं हैं'))
    hatheli(c, 1120, GS - 60, .55)
    pop(c, t, T('क्यों नहीं हैं') - .2, '?', 1140, 470, 120, '#D94F4A', 1.6)
def s2(c, t):     # Akbar asked the same, looking at his own palm
    darbar(c, t); birbal(c, t, 760, eyes='half', mouth='smirk', arms=('chin', 'down'))
    akbar(c, t, 1140, arms=('down', 'present'), mouth=None, talk=sh.talking(t, 'यही सवाल', 'पूछा था'), eyes='wide')
def s3(c, t):     # "you give so much gold to the poor"
    darbar(c, t); akbar(c, t, 1170, arms=('down', 'present'), mouth='smile')
    actor(c, 930, GS, .45, POOR_MAN, t, face=.4, arms=('present', 'down'), mouth='smile')
    thaili(c, 1060, GS - 150, .5, t)
    birbal(c, t, 720, face=.3, arms=('gesture', 'down'), mouth=None, talk=sh.talking(t, 'मैंने कहा, जहाँपनाह', 'बाल घिस गए'))
    pop(c, t, T('सारे बाल घिस गए') - .1, 'घिस गए!', 960, 500, 80, '#9A6A10', 1.6)
def s4(c, t):     # "then why none on yours?"
    darbar(c, t); birbal(c, t, 760, eyes='wide', mouth='o', arms=('down', 'present'))
    akbar(c, t, 1170, arms=('gesture', 'down'), mouth=None, talk=sh.talking(t, 'बादशाह बोले, अच्छा', 'बाल क्यों नहीं'))
def s5(c, t):     # "from taking your rewards!"
    darbar(c, t); akbar(c, t, 1170, mouth='smile', arms=('down', 'present'))
    birbal(c, t, 760, arms=('present', 'present'), mouth=None, talk=sh.talking(t, 'मैंने कहा, आपका', 'बाल भी घिस गए'))
    gold_haar(c, 960, GS - 230, .5, t)
def s6(c, t):     # "and the courtiers?"
    darbar(c, t); akbar(c, t, 1180, arms=('down', 'gesture'), mouth=None, talk=sh.talking(t, 'बादशाह ने पूछा', 'हाथों पर'))
    actor(c, 760, GS, AS, HUKUMCHAND, t, face=.3, eyes='wide', mouth='o')
    actor(c, 960, GS, AS, COURTIER, t, face=.2, eyes='wide', mouth='o')
def s7(c, t):     # "they rub their hands in jealousy!"
    darbar(c, t)
    for x, spec in ((780, HUKUMCHAND), (1140, COURTIER)):
        actor(c, x, GS, .58, spec, t, face=.2 if x < 960 else -.2, brow=-1, brow_tilt=1, mouth='flat', arms=(RUB(t), RUB(t + .1)))
        smoke_ears(c, x, GS, .58, t)
    pop(c, t, T('हाथ मलते रहते') - .1, 'जल गए!', 960, 480, 80, '#D94F4A', 1.6)
def s8(c, t):     # everyone laughs
    darbar(c, t)
    for x, spec, s_ in ((720, BIRBAL, .5), (1200, AKBAR, .5)):
        actor(c, x, GS - 10 * abs(math.sin(t * 9)), s_, spec, t, face=.3 if x < 960 else -.3, eyes='closed', mouth='open')
    actor(c, 960, GS, .42, HUKUMCHAND, t, face=0, eyes='half', mouth='flat', arms=('hold', 'hold'))
    pop(c, t, T('सब हँस पड़े') + .1, 'हा हा हा!', 960, 480, 80, '#2E9A4A', 1.8)
def s9(c, t):     # lesson
    darbar(c, t); birbal(c, t, 960, face=0, mouth='smile', arms=('gesture', 'down')); bulb(c, t, 1140, 470)
def s10(c, t):    # pull to the long video: Birbal with the 'magic' stick
    mahal_aangan(c, t); actor(c, 900, GS, .55, BIRBAL, t, face=.3, mouth='smirk', eyes='half', arms=('down', 'present'))
    hx, hy = hand_xy(900, GS, .55, 'present', 1); chhadi(c, hx, hy + 140, hy - 260, .55, hand=(hx, hy), glow=True, t=t)
    sparkles_around(c, t, hx, hy - 120, 90, 160, 8, '#FFFFFF', 12, 2)

sh.scene(0, s1, cx=960, zoom=(1.0, 1.06))
sh.scene(T('यही सवाल') - .1, s2, cx=960)
sh.scene(T('मैंने कहा, जहाँपनाह') - .1, s3, cx=960)
sh.scene(T('बादशाह बोले, अच्छा') - .1, s4, cx=960, zoom=(1.0, 1.05))
sh.scene(T('मैंने कहा, आपका') - .1, s5, cx=960)
sh.scene(T('बादशाह ने पूछा') - .1, s6, cx=960)
sh.scene(T('मैंने कहा, जब आप') - .1, s7, cx=960, zoom=(1.0, 1.05))
sh.scene(T('सब हँस पड़े') - .1, s8, cx=960)
sh.scene(T('सीख, जलने') - .1, s9, cx=960, zoom=(1.0, 1.05))
sh.scene(T('बीरबल की जादुई') - .1, s10, cx=960)
sh.title('हथेली पर बाल क्यों नहीं?', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('बीरबल की जादुई') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 42, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'short_music.mp3'))
