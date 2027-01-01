"""Short (its own complete mini-tale, same पंचतंत्र/jungle series): हाथी और चूहे — the mice ask the elephant king to take another
path; later hunters' nets catch him and the mice gnaw him free. Hook format of the day (daily_style): पहेली — the setup, "अब बताओ,
आगे क्या होगा?", a pause, then the twist. Instagram-safe: feet on GS, everything within cx ± 280. Ends with the pull line + end card."""
import sys, os, math, random
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
from cartoon import _grad
from doc import text as dtext, SERIF
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt', voice='hf_beta', style='karaoke', speed=1.0, remake='--remake' in sys.argv); T, E = sh.cue, sh.end
CX = 960
CUY = GS + 300
def tk(t, a, b=None): return sh.talking(t, a, b)
def pop(c, t, t0, txt, x, y, size=80, col='#E8402A', dur=1.0):
    if t0 <= t <= t0 + dur:
        k = min(1, (t - t0) / .18); dtext(c, txt, x, y, size * (.6 + .4 * k), SERIF, col, 'center', 255 * min(1, (t0 + dur - t) / .3), wght=700)
def qm(c, t, x, y):
    for k in range(3): a = t * 1.8 + k * 2.1; dtext(c, '?', x + 150 * math.cos(a), y + 40 * math.sin(a), 100, SERIF, '#F2C84A', 'center', 240, wght=700)
def bulb(c, t, x, y):
    c.drawCircle(x, y, 50, fp('#FFE08A', 150 + 50 * math.sin(t * 5), blur=24)); circ(c, x, y, 28, '#FFF2A0', 3); rect(c, x - 12, y + 26, x + 12, y + 44, '#9A9AA8', 2.5, r=3)
def lake(c, t):
    jungle_path(c, t)
    oval(c, CX - 560, 600, CX + 560, 760, '#4AA8E0', 4); oval(c, CX - 420, 630, CX + 380, 700, '#7AC8F2', .1)
    for k, x in enumerate((CX - 360, CX + 300)): lotus(c, x, 690, .6) if 'lotus' in globals() else None
def jungle(c, t): jungle_path(c, t)
def mice(c, t, n=6, x0=CX - 240, x1=CX + 240, y=GS, s=.28, run=False, hop=True, seed=2, dx=0.0):
    r = random.Random(seed)
    for k in range(n):
        x = x0 + (x1 - x0) * k / max(1, n - 1) + dx + r.uniform(-20, 20)
        chooha(c, x, y - (14 * abs(math.sin(t * 7 + k)) if hop else 0), s, t, face=1 if k % 2 else -1, run=run, col=('#B8B0B0', '#A89890', '#C8C0B8')[k % 3])
def chinku(c, t, x, y, s=.4, **kw): chooha(c, x, y, s, t, cap='#F2C84A', **kw)
def ele(c, t, x, y, s=.55, **kw): hathi(c, x, y, s, t, **kw)
def net_k(t):                          # how far the net is gnawed open
    return min(1.0, max(0.0, (t - T('कुतर, कुतर')) / (T('जाल टूट गया') - T('कुतर, कुतर'))))

def s1(c, t):
    jungle(c, t); ele(c, t, CX - 50, GS, .5, eyes='wide', mouth='o'); jaal(c, CX - 10, GS, 440, 380, t)
    chinku(c, t, CX - 225, GS, .42, talk=False, eyes='wide'); qm(c, t, CX, 330)
def s2(c, t):
    jungle(c, t); ele(c, t, CX - 120, CUY, .9, eyes='wide', mouth='o'); jaal(c, CX - 60, CUY, 780, 640, t)
    chinku(c, t, CX - 180, GS + 30, .6, eyes='wide'); dtext(c, '?', CX, 520 + 10 * math.sin(t * 5), 200, SERIF, '#F2C84A', 'center', 255, wght=700)
def s3(c, t): lake(c, t); mice(c, t, 7, y=GS)
def s4(c, t):
    lake(c, t); k = K(t, T('एक दिन, हाथियों का'), 3.0)
    for j in range(3): ele(c, t, lerp(CX - 700 - j * 240, CX - 180 + j * 200, ease(k)), GS, .42 - j * .04, walk=k < 1, phase=j)
def s5(c, t):
    lake(c, t); ele(c, t, CX, GS + 80, .75, walk=True); mice(c, t, 5, y=GS + 80, run=True, s=.26)
    for j, ph in enumerate(('धम!', 'धम!', 'धम!')): pop(c, t, T('धम! धम! धम!') + j * .5, ph, CX - 200 + j * 200, 480 + j * 40, 100, '#8E5A30', .8)
def s6(c, t):
    lake(c, t)
    for k in range(4): oval(c, CX - 250 + k * 160, GS - 30, CX - 170 + k * 160, GS + 10, '#5A3A1E', 3)
    mice(c, t, 4, y=GS, s=.32, hop=False); pop(c, t, T('चूहों के छोटे छोटे') + .5, 'ओह नहीं!', CX, 470, 80, '#D94F4A', 2.0)
def s7(c, t):
    lake(c, t); k = K(t, T('चूहों का राजा चिंकू'), 2.6)
    chinku(c, t, lerp(CX - 300, CX - 150, ease(k)), GS, .45, run=k < 1); ele(c, t, CX + 160, GS, .5, face=-1)
def s8(c, t): lake(c, t); chinku(c, t, CX, CUY - 60, 1.3, talk=tk(t, 'महाराज, आप दूसरे', 'रास्ते से जाइए'))
def s9(c, t): lake(c, t); chinku(c, t, CX - 120, GS, .5, talk=tk(t, 'हम छोटे हैं', 'ज़रूर आएँगे')); ele(c, t, CX + 160, GS, .5, face=-1, eyes='wide')
def s10(c, t):
    lake(c, t); ele(c, t, CX + 220, CUY, 1.0, face=-1, eyes='closed', talk=tk(t, 'तुम? मेरे काम', 'आओगे'), trunk='up')
    pop(c, t, T('हाथी हँस पड़ा'), 'हा हा हा!', CX, 470, 90, '#2E8A3E', 1.6)
def s11(c, t):
    lake(c, t); k = K(t, T('और अपना रास्ता बदल'), 3.0)
    for j in range(2): ele(c, t, lerp(CX - 60 + j * 200, CX + 800 + j * 200, ease(k)), GS, .42, walk=k > 0, phase=j)
    chinku(c, t, CX - 220, GS, .4, eyes='happy'); mice(c, t, 3, CX - 160, CX + 0, s=.24)
def s12(c, t):
    jungle(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#2A2040', 80))
    jaal(c, CX, GS, 520, 360, t); pop(c, t, T('बड़े बड़े जाल') - .2, 'जाल!', CX, 450, 110, '#8E5A30', 1.6)
def s13(c, t):
    jungle(c, t); ele(c, t, CX - 40, GS, .52, eyes='wide', mouth='o')
    k = K(t, T('और हाथियों का राजा'), 1.2); jaal(c, CX, GS + (1 - ease(k)) * -600, 460, 400, t)
def s14(c, t): jungle(c, t); ele(c, t, CX - 40 + 3 * math.sin(t * 40), GS, .52, eyes='closed', mouth='o', trunk='up' if int(t * 3) % 2 else 'down'); jaal(c, CX, GS, 460, 400, t)
def s15(c, t):
    jungle(c, t); ele(c, t, CX - 40, GS, .52, eyes='wide'); jaal(c, CX, GS, 460, 400, t)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 130)); dtext(c, '?', CX, 760 + 12 * math.sin(t * 5), 380, SERIF, '#FFD600', 'center', 255, wght=700)
def s16(c, t):
    jungle(c, t); ele(c, t, CX - 120, CUY, .95, eyes='closed', trunk='up'); jaal(c, CX - 60, CUY, 800, 680, t)
    roar_lines(c, CX + 250, 420, t, 1); pop(c, t, T('हाथी ने ज़ोर से पुकारा') + .3, 'बचाओ!', CX - 120, 460, 100, '#D94F4A', 1.6)
def s17(c, t):
    jungle(c, t); k = K(t, T('आवाज़ सुनकर, चिंकू'), 2.4)
    chinku(c, t, lerp(CX - 400, CX + 100, k), GS, .5, run=True, eyes='wide')
def s18(c, t):
    jungle(c, t); ele(c, t, CX - 20, GS, .5, eyes='wide'); jaal(c, CX + 20, GS, 440, 380, t)
    k = K(t, T('और उसके पीछे, हज़ारों'), 2.2); mice(c, t, 9, CX - 700, CX - 100, run=True, s=.24, dx=lerp(0, 380, k))
    pop(c, t, T('हज़ारों चूहे') + .2, 'हज़ारों!', CX, 450, 90, '#3A7EC8', 1.6)
def s19(c, t):
    jungle(c, t); ele(c, t, CX - 40, GS, .52, eyes='wide'); jaal(c, CX, GS, 460, 400, t, cut=net_k(t))
    for k in range(6): chooha(c, CX - 240 + k * 95, GS - 60 - (k % 3) * 90, .22, t, face=1 if k % 2 else -1, talk=True)
    for j in range(3): pop(c, t, T('कुतर, कुतर') + j * .55, 'कुतर!', CX - 160 + j * 160, 460 + j * 40, 80, '#8E5A30', .7)
def s20(c, t):
    jungle(c, t); ele(c, t, CX - 120, CUY, .9, eyes='dot'); jaal(c, CX - 60, CUY, 780, 640, t, cut=net_k(t))
    for k in range(4): chooha(c, CX - 200 + k * 130, GS - 20 - (k % 2) * 110, .3, t, face=1 if k % 2 else -1, talk=True)
def s21(c, t):
    jungle(c, t); t0 = T('जाल टूट गया'); ele(c, t, CX - 40, GS, .52, eyes='happy', trunk='up')
    if t < t0 + .4: jaal(c, CX, GS, 460, 400, t, cut=1.0)
    magic_burst(c, t, t0, CX, 600, 1.6, 500); mice(c, t, 5, s=.24, y=GS + 20)
    pop(c, t, T('हाथी आज़ाद हो गया'), 'आज़ाद!', CX, 440, 110, '#2E8A3E', 1.8)
def s22(c, t):
    lake(c, t); ele(c, t, CX + 150, GS, .5, face=-1, eyes='happy', trunk='up', talk=tk(t, 'शुक्रिया दोस्त')); chinku(c, t, CX - 180, GS, .5, eyes='happy')
    for k in range(3): heart_icon(c, CX - 30 + 110 * math.cos(t * 1.2 + k * 2.1), 480 + 30 * math.sin(t * 1.5 + k * 2.1), 1.0)
def s23(c, t):
    lake(c, t); ele(c, t, CX + 90, GS, .55, face=-1, eyes='happy', talk=tk(t, 'आज समझ आया', 'छोटा नहीं होता'))
    chinku(c, t, CX + 40, GS - 360, .3, eyes='happy'); sparkles_around(c, t, CX, 500, 220, 80, 7, '#FFF2A0')
def s24(c, t): lake(c, t); chinku(c, t, CX, CUY - 60, 1.3, talk=tk(t, 'सीख, किसी को', 'सबकी मदद करो')); bulb(c, t, CX + 230, 500)
def s25(c, t):
    jungle_path(c, t); pathar_singhasan(c, CX, GS + 40, .7, t); siyar(c, CX, GS + 40 - 175, .42, t, blue=1, crown=True, mala=True, talk=True)

for ph, fn, z in (('एक नन्हा सा चूहा', s1, (1.0, 1.06)), ('बताओ, कौन किसकी', s2, (1.0, 1.08)), ('एक जंगल में, झील', s3, (1.0, 1.06)),
                  ('एक दिन, हाथियों का', s4, (1.0, 1.04)), ('धम! धम! धम!', s5, (1.0, 1.1)), ('चूहों के छोटे छोटे', s6, (1.0, 1.06)),
                  ('चूहों का राजा चिंकू', s7, (1.0, 1.04)), ('महाराज, आप दूसरे', s8, (1.0, 1.06)), ('हम छोटे हैं', s9, (1.0, 1.06)),
                  ('हाथी हँस पड़ा', s10, (1.0, 1.08)), ('फिर भी वो मान', s11, (1.0, 1.04)), ('कुछ दिन बाद, शिकारियों', s12, (1.0, 1.08)),
                  ('और हाथियों का राजा', s13, (1.0, 1.06)), ('उसने खूब ज़ोर', s14, (1.0, 1.1)), ('अब बताओ, आगे क्या', s15, (1.0, 1.05)),
                  ('हाथी ने ज़ोर से पुकारा', s16, (1.0, 1.08)), ('आवाज़ सुनकर, चिंकू', s17, (1.0, 1.04)), ('और उसके पीछे, हज़ारों', s18, (1.0, 1.04)),
                  ('कुतर, कुतर', s19, (1.0, 1.08)), ('सबने मिलकर', s20, (1.0, 1.06)), ('जाल टूट गया', s21, (1.0, 1.06)),
                  ('हाथी ने सूँड़ उठाकर', s22, (1.0, 1.06)), ('आज समझ आया', s23, (1.0, 1.06)), ('सीख, किसी को', s24, (1.0, 1.06)),
                  ('अब नीले सियार', s25, (1.0, 1.05))):
    sh.scene(0 if fn is s1 else T(ph) - .1, fn, cx=CX, zoom=z)
sh.title('चूहा बचाएगा हाथी?', until=2.6)
sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=min(4.2, sh.end_time - T('अब नीले सियार') + .1))
if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        os.makedirs('/tmp/claude-0/sh3', exist_ok=True)
        for tt in ([float(v) for v in sys.argv[2:] if not v.startswith('-')] or range(1, 95, 4)):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh3/sh_{tt:04.1f}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'short_music.mp3'))
