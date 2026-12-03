import sys, os, math
sys.path.insert(0, os.path.expanduser('~/yt/tools'))
from shorts import *
D = os.path.dirname(os.path.abspath(__file__))
sh = Short(D, 'short_script.txt'); T, E = sh.cue, sh.end
def water(y0=900):
    def f(c, t):
        c.drawRect(skia.Rect(0, y0, 1920, 1080), fp('#1A2A48', 235))
        for k in range(10):
            xx = (k * 210 + 30 * math.sin(t + k)) % 1920; c.drawLine(xx, y0 + 20 + k * 14, xx + 120, y0 + 20 + k * 14, ink(3, '#5A7AA8', 150))
    return f
def s1(c, t):
    night_pond_set(c, t); actor(c, 1000 + 3 * math.sin(t * 47), 1150, 1.0, POOR_MAN, t, eyes='half', mouth='flat', face=.5); water()(c, t)
def s2(c, t):
    darbar(c, t); actor(c, 1510, 760, .62, AKBAR, t, face=-.4)
    actor(c, 1150, 1010, .85, COURTIER2, t, face=.3, eyes='wide', brow=-1, arms=('gesture', 'hip'), talk=sh.talking(t, 'इसने दूर जलते', 'गर्मी ली है'))
    actor(c, 850, 1010, .85, POOR_MAN, t, face=.4, eyes='wide', mouth='o')
    if t > T('इनाम रद्द'): speech(c, t, T('इनाम रद्द'), T('अगले दिन') - .1, 'इनाम रद्द!', 1050, 330)
def s3(c, t):
    darbar(c, t); actor(c, 1510, 760, .62, AKBAR, t, face=-.4, arms=('chin', 'down'), eyes='half', mouth='flat')
def s4(c, t):
    courtyard(c, t); khichdi_rig(c, t, 1150)
    actor(c, 880, 1010, .85, AKBAR, t, face=.4, eyes='wide', mouth='o', brow=1)
def s5(c, t):
    courtyard(c, t); khichdi_rig(c, t, 1150)
    actor(c, 880, 1010, .85, AKBAR, t, face=.4, eyes='closed', arms=('hip', 'gesture'), talk=sh.talking(t, 'ये खिचड़ी कभी', 'नहीं पकेगी'))
    speech(c, t, T('ये खिचड़ी कभी'), E('नहीं पकेगी') + .4, 'कभी नहीं पकेगी!', 960, 300)
def s6(c, t):
    courtyard(c, t); khichdi_rig(c, t, 1150)
    actor(c, 1000, 1010, .9, BIRBAL, t, face=-.2, arms=('gesture', 'down'), talk=sh.talking(t, 'जहाँपनाह, अगर दूर', 'भी पक जाएगी'))
    speech(c, t, T('जहाँपनाह, अगर दूर'), E('भी पक जाएगी') + .4, 'ये भी पक जाएगी!', 980, 300)
def s7(c, t):
    darbar(c, t); actor(c, 1510, 760, .62, AKBAR, t, face=-.4, arms=('down', 'gesture'))
    actor(c, 1050, 1010, .85, POOR_MAN, t, face=.4, eyes='closed', mouth='open', arms=('present', 'present'))
    for k in range(6): circ(c, 1150 + k * 20, 1000 - (k % 2) * 10, 15, '#F2C84A', 3)
def s8(c, t):
    courtyard(c, t); khichdi_rig(c, t, 960)
    actor(c, 760, 1010, .8, AKBAR, t, face=.3, mouth='smile'); actor(c, 1160, 1010, .8, BIRBAL, t, face=-.3, mouth='smile', arms=('gesture', 'down'))
sh.scene(0, s1, cx=1000, zoom=(1.0, 1.08))
sh.scene(T('पर सुबह दरबारी') - .1, s2, cx=1000)
sh.scene(T('अगले दिन बीरबल') - .1, s3, cx=1420, zoom=(1.2, 1.3), cy=520)
sh.scene(T('बादशाह ख़ुद उनके') - .1, s4, cx=1050, cy=560)
sh.scene(T('बादशाह हँसे') - .1, s5, cx=1000)
sh.scene(T('बीरबल बोले') - .1, s6, cx=1050)
sh.scene(T('बादशाह समझ गए') - .1, s7, cx=1200)
sh.scene(T('पूरी कहानी') - .1, s8, cx=960)
sh.title('बीरबल की खिचड़ी', until=2.8, sub='अकबर-बीरबल की कहानी')
if __name__ == '__main__':
    if sys.argv[1:] == ['stills']:
        for tt in (1, 6, 9, 13, 18, 22, 28, 33, 38):
            if tt < sh.end_time: sh.still(tt, f'/tmp/claude-0/sh_{tt}.png')
    else:
        sh.render(os.path.join(D, 'short.mp4'), music=os.path.join(D, 'music', 'errigal.mp3'))
