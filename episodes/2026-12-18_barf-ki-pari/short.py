"""Short (separate, complete mini-tale, same परी series + same snow fairy): पिघलता स्नोमैन — Instagram-safe (feet on GS, everything in the central square).
Ends with the pull line + end card (long video's thumbnail) -> 'बर्फ़ की परी'."""
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', speed=1.17, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
GOLU_S, SM_S, PARI_S = .42, .42, .5
MELT0, MELT1 = T('स्नोमैन पिघलने लगा'), T('गोलू ने पुकारा')
def melt(t): return .55 * min(1.0, max(0.0, (t - MELT0) / (MELT1 - MELT0)))

def yard(c, t, sun=False):
    barf_gaon(c, t, 'day', home='hut', haveli_=False, snow=not sun)
    if sun: sooraj(c, 1130, 190, 70, t)
def pop(c, t, t0, txt, x, y, size=80, col='#D94F4A', dur=1.0):
    if t0 <= t <= t0 + dur:
        dtext(c, txt, x, y, size, SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def golu(c, t, x=790, **kw): actor(c, x, GS, GOLU_S, SNOW_GOLU, t, **{'face': .4, **kw})
def sm(c, t, x=1110, **kw): snowman(c, x, GS, SM_S, t, **{'face': -.3, **kw})

def s1(c, t):     # hook: the crying, melting snowman under the sun
    yard(c, t, sun=True); sm(c, t, 960, melt=.3, cry=True, face=0); drips(c, 960, GS, SM_S * 1.4, t)
    pop(c, t, .4, '?', 1120, 470, 120, '#3A7EC8', 2.2)
def s2(c, t):     # Golu builds a snowman
    yard(c, t); golu(c, t, 800, arms=('present', 'gesture'), mouth='open', eyes='closed')
    k = min(1, max(0, (t - T('गोलू ने बर्फ़ से')) / 2.2)); sm(c, t, 1110, melt=0, face=-.3) if k > .6 else barf_gola(c, 1110, GS - 40, 2.5 + 3 * k)
def s3(c, t):     # the sun comes out
    yard(c, t, sun=True); golu(c, t, 800, eyes='wide', mouth='o', arms=('hat', 'down')); sm(c, t, 1110, eyes='dot', cry=False)
    pop(c, t, T('तेज़ धूप निकल आई'), 'धूप!', 960, 420, 80, '#F2A020', 1.4)
def s4(c, t):     # melting and crying (closer)
    yard(c, t, sun=True); snowman(c, 960, GS, .55, t, melt=melt(t), cry=True, face=0); drips(c, 960, GS, .55 * 1.2, t)
def s5(c, t):     # the umbrella does not help
    yard(c, t, sun=True); sm(c, t, 1100, melt=melt(t), cry=True)
    golu(c, t, 830, arms=('down', 'hat'), mouth='flat', brow=1, brow_tilt=1)
    chhata(c, 830 + 104 * GOLU_S, GS - 482 * GOLU_S, .62, '#E8343A', rot=28)
def s6(c, t):     # Golu calls the fairy
    yard(c, t, sun=True); sm(c, t, 1100, melt=melt(t), cry=True)
    golu(c, t, 820, arms=('hat', 'hat'), talk=sh.talking(t, 'बर्फ़ की परी, मदद', 'मदद करो'), mouth=None)
def s7(c, t):     # the fairy appears: one wish
    yard(c, t); t0 = T('परी आई, बोली')
    golu(c, t, 730, eyes='wide', mouth='o'); sm(c, t, 910, melt=.55, cry=True, face=0)
    if t > t0 + .5: pari(c, 1110, GS, .46, t, face=-.4, talk=sh.talking(t, 'एक वरदान माँगो', 'कुछ भी'), arms=('down', 'gesture'))
    magic_burst(c, t, t0 - .1, 1110, 600, 1.2, 380)
    pop(c, t, T('एक वरदान माँगो'), '1 वरदान', 940, 420, 64, '#3A8ADA', 2.0)
def s8(c, t):     # Golu: save my friend!
    yard(c, t); sm(c, t, 1100, melt=.55, cry=True)
    golu(c, t, 860, face=.3, arms=('present', 'present'), talk=sh.talking(t, 'गोलू बोला, बस', 'बचा लो'), mouth=None)
    heart_icon(c, 980, 420, 1.3 + .1 * math.sin(t * 6))
def s9(c, t):     # छम छम छम
    yard(c, t); t0 = T('परी मुस्कुराई, छम')
    pari(c, 1120, GS, .46, t, face=-.4, arms=('down', ('gesture', 'hat', .5 + .5 * math.sin(t * 8))), talk=sh.talking(t, 'छम छम छम'), mouth=None)
    sm(c, t, 860, melt=.55 * (1 - min(1, max(0, (t - t0 - .9) / 1.0))), face=.3, magic=t > t0 + 1.2)
    magic_burst(c, t, t0 + .6, 860, 650, 1.4, 360)
    pop(c, t, T('छम छम छम'), 'छम छम छम!', 960, 420, 66, '#3A8ADA', 1.6)
def s10(c, t):    # the snowman is alive, with a magic cap
    yard(c, t); sm(c, t, 1100, magic=True, alive=True, face=-.3, talk=False)
    golu(c, t, 800, eyes='closed', mouth='open', arms=('hat', 'hat'))
    pop(c, t, T('अब वो कभी नहीं'), 'कभी नहीं पिघलेगा!', 960, 420, 52, '#2E9A4A', 2.2)
def s11(c, t):    # lesson
    yard(c, t); golu(c, t, 830, mouth='smile', arms=('down', 'present')); sm(c, t, 1090, magic=True, face=-.3)
    heart_icon(c, 960, 420, 1.6 + .15 * math.sin(t * 6)); sparkles_around(c, t, 960, 560, 260, 160, n=10, col='#FFE45A', size=16)
def s12(c, t):    # pull to the long video: Muniya + the fairy at the ice palace
    barf_gaon(c, t, 'night', home=None, haveli_=False); barf_mahal(c, 960, 700, .45, t)
    actor(c, 820, GS, .42, MUNIYA_NEW, t, face=.4); pari(c, 1110, GS, .5, t, face=-.3, arms=('down', 'hat'))

sh.scene(0, s1, cx=960, zoom=(1.0, 1.06))
sh.scene(T('गोलू ने बर्फ़ से') - .1, s2, cx=960)
sh.scene(T('पर तभी तेज़ धूप') - .1, s3, cx=960)
sh.scene(T('स्नोमैन पिघलने लगा') - .1, s4, cx=960, zoom=(1.0, 1.08))
sh.scene(T('गोलू ने उस पर छाता') - .1, s5, cx=960)
sh.scene(T('गोलू ने पुकारा') - .1, s6, cx=960)
sh.scene(T('परी आई, बोली') - .1, s7, cx=930)
sh.scene(T('गोलू बोला, बस') - .1, s8, cx=960, zoom=(1.0, 1.06))
sh.scene(T('परी मुस्कुराई, छम') - .1, s9, cx=990)
sh.scene(T('स्नोमैन को जादुई') - .1, s10, cx=960)
sh.scene(T('दोस्त के लिए माँगा') - .1, s11, cx=960, zoom=(1.0, 1.05))
sh.scene(T('बर्फ़ की परी की पूरी') - .1, s12, cx=960)
sh.title('पिघलता स्नोमैन', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('बर्फ़ की परी की पूरी') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 40, 3)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
