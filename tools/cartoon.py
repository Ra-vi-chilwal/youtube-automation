"""Cartoon cast + sets for KAHANI videos (Akbar-Birbal, Vikram-Betaal, Panchatantra...).

Built on the studio's own puppet engine (core.draw_char3: pill body, big round head, ink outline), with Indian
costumes added on top: pagdi (turban) with plume, long jama robe, crown, dhoti, a floating Betaal ghost.
All drawn in code: original characters, no AI images, no copyrighted cartoons.

    sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
    darbar(c, t)                                       # Mughal court backdrop (1920x1080)
    actor(c, 700, 1000, .9, BIRBAL, t, talk=speaking)  # x,y = feet; talk=True flaps the mouth
    actor(c, 1250, 1000, .9, AKBAR, t, face=-.4, arms=('down', 'gesture'))
Sets: darbar, courtyard, night_pond_set, palace_terrace, forest_night, cremation_ground, village.
Cast: AKBAR, BIRBAL, COURTIER, COURTIER2, SOLDIER, POOR_MAN, SERVANT, VIKRAM, BETAAL (use betaal()), SAGE, QUEEN.
"""
import math, random, os, sys
sys.path.insert(0, os.environ.get('CHS_ENGINE', os.path.expanduser('~/yt/.studio/complete-history-studio/engine')))
import skia
from core import (draw_char3, HEAD_CY, HEAD_R, BODY_TOP, BODY_BOT, fp, ink, shape, circ, rect, poly, oval, ease, K,
                  blink, walk_legs, lerp, radial, linear, C, hx, vignette)

INK = '#2A1D12'
SKIN, SKIN_D = '#C98E62', '#A8724A'
SKIN2, SKIN2_D = '#B07A50', '#8E5E3A'

def _c(col, dark=None):
    d = dark or '#' + ''.join(f'{max(0, int(col[i:i + 2], 16) - 36):02x}' for i in (1, 3, 5))
    return dict(suit=col, suit_d=d, shirt=col, tie=col)

# ---------------------------------------------------------------- cast (spec for draw_char3 + our costume keys)
AKBAR = dict(skin=SKIN, skin_d=SKIN_D, **_c('#F2E6CC'), hair='slick', hair_col='#1E1610', moustache=True,
             pagdi='#E8D7A8', pagdi_band='#C9A227', plume=True, jewel='#B3262A', jama='#F4EBD6', sash='#B3262A', pearls=True)
BIRBAL = dict(skin=SKIN, skin_d=SKIN_D, **_c('#E9A23B'), hair='slick', hair_col='#1E1610', moustache=True,
              pagdi='#E07A1F', pagdi_band='#F4D35E', jama='#F3D9A0', sash='#2F6E4E', tilak=True)
COURTIER = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#6E8B9E'), hair='slick', hair_col='#1E1610', moustache=True,
                pagdi='#2F5D74', jama='#DCE6EA', sash='#8E2B22', beard=True)
COURTIER2 = dict(skin=SKIN, skin_d=SKIN_D, **_c('#8E5A9E'), hair='slick', hair_col='#2A2018', moustache=True,
                 pagdi='#7A3E8E', jama='#EBDDF0', sash='#C9A227')
SOLDIER = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#8E2B22'), hair='slick', hair_col='#1E1610', moustache=True,
               pagdi='#8E2B22', jama='#C9B48A', sash='#3A2A1A', spear=True)
POOR_MAN = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#C8B89A'), hair='slick', hair_col='#2A2018',
                pagdi='#D8CFC0', dhoti='#E8E0CE', patches=True, thin=True)
SERVANT = dict(skin=SKIN, skin_d=SKIN_D, **_c('#7E9A5A'), hair='slick', hair_col='#1E1610', pagdi='#5E7A3A', jama='#E6EED8')
VIKRAM = dict(skin=SKIN, skin_d=SKIN_D, **_c('#8E2B22'), hair='slick', hair_col='#1E1610', moustache=True,
              crown='#D4A72C', jama='#B3262A', sash='#D4A72C', pearls=True, sword=True)
SAGE = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#D9822B'), hair='bun', hair_col='#E8E4DA', beard_white=True, dhoti='#E58A2E', tilak=True)
QUEEN = dict(skin=SKIN, skin_d=SKIN_D, **_c('#B3262A'), hair='long', hair_col='#1E1610', hat='veil', hat_col='#D94F70',
             jama='#E8708E', pearls=True, bindi=True)


def _head_xy(x, y, s, bob=0.0): return x, y + (HEAD_CY - bob) * s

def _robe(c, x, y, s, spec):
    """long jama / dhoti drawn over the pill body, below the waist (flares out, hides the stick legs a bit)"""
    col = spec.get('jama') or spec.get('dhoti')
    if not col: return
    c.save(); c.translate(x, y); c.scale(s, s)
    w = 70 if spec.get('thin') else 92
    p = skia.Path(); p.moveTo(-74, BODY_BOT - 90); p.lineTo(74, BODY_BOT - 90)
    p.quadTo(w + 30, -60, w + 18, -36 if spec.get('jama') else -70); p.lineTo(-w - 18, -36 if spec.get('jama') else -70)
    p.quadTo(-w - 30, -60, -74, BODY_BOT - 90); p.close(); shape(c, p, col, 4.2)
    for k in range(-2, 3): c.drawLine(k * 26, BODY_BOT - 70, k * 34, -44 if spec.get('jama') else -76, ink(2.2, INK, 90))
    if spec.get('sash'):
        rect(c, -80, BODY_BOT - 104, 80, BODY_BOT - 78, spec['sash'], 3.6, r=8)
        p2 = skia.Path(); p2.moveTo(20, BODY_BOT - 80); p2.lineTo(44, BODY_BOT - 80); p2.lineTo(38, -90); p2.lineTo(18, -96); p2.close()
        shape(c, p2, spec['sash'], 3.0)
    if spec.get('patches'):
        rect(c, -40, BODY_BOT - 50, -10, BODY_BOT - 22, '#B8A27E', 2.4); rect(c, 30, -120, 58, -96, '#A89270', 2.4)
    c.restore()

def _headgear(c, x, y, s, spec, face=0.0, bob=0.0):
    hxp, hyp = _head_xy(x, y, s, bob); R = HEAD_R
    c.save(); c.translate(hxp + face * 6 * s, hyp); c.scale(s, s)
    if spec.get('pagdi'):
        col = spec['pagdi']
        p = skia.Path(); p.moveTo(-R - 8, -18); p.cubicTo(-R - 20, -R - 70, R + 20, -R - 70, R + 8, -18)
        p.quadTo(0, -48, -R - 8, -18); p.close(); shape(c, p, col, 4.4)
        for k in range(3):     # wraps
            q = skia.Path(); q.moveTo(-R - 4 + k * 8, -32 - k * 22); q.quadTo(0, -70 - k * 26, R - 4 - k * 8, -40 - k * 22)
            c.drawPath(q, ink(3.0, INK, 150))
        if spec.get('pagdi_band'): c.drawLine(-R + 2, -36, R - 2, -36, ink(9, spec['pagdi_band'], 255))
        if spec.get('jewel'): circ(c, 6 + face * 30, -78, 14, spec['jewel'], 3)
        if spec.get('plume'):
            pl = skia.Path(); pl.moveTo(8 + face * 30, -86); pl.cubicTo(30, -170, 90, -180, 70, -120); pl.cubicTo(60, -150, 30, -140, 18 + face * 30, -86); pl.close()
            shape(c, pl, '#F7F2E6', 3)
    if spec.get('crown'):
        cw = skia.Path(); cw.moveTo(-72, -R + 14); cw.lineTo(-78, -R - 40); cw.lineTo(-40, -R - 10); cw.lineTo(0, -R - 62)
        cw.lineTo(40, -R - 10); cw.lineTo(78, -R - 40); cw.lineTo(72, -R + 14); cw.close(); shape(c, cw, spec['crown'], 4)
        circ(c, 0, -R - 30, 12, '#B3262A', 3)
    if spec.get('tiara'):       # small princess crown that keeps the hair (2026-12-19)
        tc = spec['tiara']; ti = skia.Path(); ti.moveTo(-48, -R + 6); ti.lineTo(-54, -R - 26); ti.lineTo(-26, -R - 6); ti.lineTo(0, -R - 40)
        ti.lineTo(26, -R - 6); ti.lineTo(54, -R - 26); ti.lineTo(48, -R + 6); ti.close(); shape(c, ti, tc, 3.6)
        circ(c, 0, -R - 16, 8, '#D94F70', 2.4)
    if spec.get('topi'):        # white Gandhi-style cap (halwai, sarpanch)
        tp = skia.Path(); tp.moveTo(-R + 4, -34); tp.lineTo(-R + 14, -R - 22); tp.quadTo(0, -R - 6, R - 14, -R - 22); tp.lineTo(R - 4, -34)
        tp.quadTo(0, -54, -R + 4, -34); tp.close(); shape(c, tp, spec['topi'], 4.2); c.drawLine(-R + 12, -44, R - 12, -44, ink(3, INK, 120))
    if spec.get('shades'):      # black sunglasses (the city seth)
        for ex in (-30, 30):
            g = skia.Path(); g.addRRect(skia.RRect.MakeRectXY(skia.Rect(face * 28 + ex - 27, -30, face * 28 + ex + 27, 14), 14, 14)); shape(c, g, '#1A1A22', 4)
            c.drawLine(face * 28 + ex - 14, -20, face * 28 + ex - 2, -24, ink(4, '#8A8AA0', 200))
        c.drawLine(face * 28 - 4, -14, face * 28 + 4, -14, ink(5))
    if spec.get('kulavi'):      # tall Vijayanagara cap (राजा कृष्णदेवराय), 2026-12-20
        kc = spec['kulavi']; kp = skia.Path(); kp.moveTo(-R + 6, -26); kp.cubicTo(-R + 4, -R - 90, -40, -R - 150, 0, -R - 150)
        kp.cubicTo(40, -R - 150, R - 4, -R - 90, R - 6, -26); kp.quadTo(0, -52, -R + 6, -26); kp.close(); shape(c, kp, kc, 4.4)
        c.drawLine(-R + 10, -44, R - 10, -44, ink(10, '#D4A72C', 255))
        for k in range(3): circ(c, -50 + k * 50, -44, 6, '#B3262A', 2)
        circ(c, face * 20, -R - 60, 14, '#B3262A', 3); circ(c, 0, -R - 152, 10, '#D4A72C', 3)
    if spec.get('choti'):       # shaved head with a tuft on top (तेनालीराम, राजपुरोहित)
        if not (spec.get('pagdi') or spec.get('crown') or spec.get('topi') or spec.get('kulavi')):
            cx_ = -26 - face * 30; ch = skia.Path(); ch.moveTo(cx_ - 8, -R + 6); ch.cubicTo(cx_ - 34, -R - 46, cx_ + 30, -R - 60, cx_ + 10, -R + 4); ch.close()
            shape(c, ch, spec.get('hair_col', '#1E1610'), 3)
    if spec.get('namam'):       # white U tilak with a red line
        u = skia.Path(); u.moveTo(face * 34 - 16, -78); u.quadTo(face * 34 - 14, -34, face * 34, -34); u.quadTo(face * 34 + 14, -34, face * 34 + 16, -78)
        c.drawPath(u, ink(6, '#F7F4EC', 255)); c.drawLine(face * 34, -76, face * 34, -42, ink(5, '#C8202A', 255))
    if spec.get('mask'):        # comic thief's eye band (with eye holes)
        mk = skia.Path(); mk.setFillType(skia.PathFillType.kEvenOdd)
        mk.addRRect(skia.RRect.MakeRectXY(skia.Rect(-R + 2, -34, R - 2, 16), 18, 18))
        for ex in (-30, 30): mk.addOval(skia.Rect(face * 28 + ex - 19, -27, face * 28 + ex + 19, 9))
        shape(c, mk, spec['mask'], 3.6)
        for sx in (-1, 1): c.drawLine(sx * (R - 4), -10, sx * (R + 26), 4 + 10 * sx, ink(7, spec['mask'], 255))
    if spec.get('tilak'): c.drawLine(face * 34, -64, face * 34, -40, ink(6, '#C8202A', 255))
    if spec.get('bindi'): circ(c, face * 34, -58, 8, '#C8202A', 0.1)
    if spec.get('beard') or spec.get('beard_white'):
        bc = '#E8E4DA' if spec.get('beard_white') else spec.get('hair_col', '#1E1610')
        b = skia.Path(); b.moveTo(-62 + face * 30, 30); b.cubicTo(-50 + face * 30, 120, 50 + face * 30, 120, 62 + face * 30, 30)
        b.quadTo(face * 30, 70, -62 + face * 30, 30); b.close(); shape(c, b, bc, 3)
    if spec.get('pearls'):
        c.restore(); c.save(); c.translate(x, y); c.scale(s, s)
        for k in range(9):
            a = math.pi * (.15 + .7 * k / 8); circ(c, 60 * math.cos(a), BODY_TOP + 26 + 46 * math.sin(a), 7, '#F7F2E6', 1.6)
    c.restore()

def _props(c, x, y, s, spec, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    if spec.get('spear'):
        c.drawLine(118, 20, 118, -720, ink(9, '#5E4A2A')); poly(c, [(104, -720), (118, -770), (132, -720)], '#B8C2C8', 3)
    if spec.get('sword'):
        p = skia.Path(); p.moveTo(-96, BODY_BOT - 70); p.quadTo(-140, -60, -110, 10); c.drawPath(p, ink(10, '#8A8A92'))
    c.restore()

def actor(c, x, y, s, spec, t=0.0, talk=False, face=0.0, eyes='dot', mouth=None, arms=('down', 'down'), walk=False,
          bob=None, brow=0.0, brow_tilt=0.0, phase=0.0, **kw):
    """one character. talk=True flaps the mouth (use while their dialogue is spoken); walk=True swings the legs."""
    if bob is None: bob = 4 * math.sin(t * 2.2 + phase)            # gentle breathing so nobody is frozen
    if mouth is None: mouth = (('open', 'mid', 'smile', 'mid')[int(t * 9) % 4]) if talk else 'smile'
    if blink(t, 3.1, phase): eyes = 'closed'
    legs = walk_legs(t * 11 + phase) if walk else None
    base = {k: v for k, v in spec.items() if k in ('skin', 'skin_d', 'suit', 'suit_d', 'shirt', 'tie', 'hair', 'hair_col',
                                                   'moustache', 'hat', 'hat_col', 'glasses')}
    if spec.get('pagdi') or spec.get('crown') or spec.get('topi'): base['hair'] = 'bald'
    draw_char3(c, x, y, s, base, face=face, eyes=eyes, mouth=mouth, arms=arms, bob=bob, brow=brow, brow_tilt=brow_tilt,
               legs=legs, **kw)
    _robe(c, x, y, s, spec)
    _headgear(c, x, y, s, spec, face, bob)
    _props(c, x, y, s, spec, t)

def betaal(c, x, y, s, t, talk=False):
    """the Betaal: a pale, friendly-spooky floating spirit (no gore), hangs upside down if s < 0"""
    fl = 14 * math.sin(t * 1.6)
    c.save(); c.translate(x, y + fl); c.scale(abs(s), s)
    body = skia.Path(); body.moveTo(-90, -40); body.cubicTo(-110, -330, 110, -330, 90, -40)
    for k in range(5): body.quadTo(70 - k * 40, 10 + 18 * math.sin(t * 4 + k), 50 - k * 40, -30)
    body.close(); c.drawPath(body, fp('#9FE0C8', 60, blur=24)); shape(c, body, '#E4F3EC', 4)
    for ex in (-34, 34):
        circ(c, ex, -210, 22, '#1E2A26', 3); circ(c, ex + 6, -216, 6, '#FFFFFF', 0.1)
    m = skia.Path()
    if talk and int(t * 9) % 2: m.addOval(skia.Rect(-22, -168, 22, -136))
    else: m.moveTo(-26, -160); m.quadTo(0, -140, 26, -160)
    c.drawPath(m, ink(4)); c.restore()

def speech(c, t, t0, t1, text, x, y, size=54, tail=(0, 1)):
    """speech bubble (Hindi). x,y = bubble centre; tail = direction to the speaker"""
    from doc import text as dtext, tw, SERIF
    a = min(1, max(0, (t - t0) / .25)) * min(1, max(0, (t1 - t) / .25))
    if a <= 0: return
    sc = .85 + .15 * ease(min(1, (t - t0) / .25))
    w = min(1500, tw(text, size, SERIF) + 80); h = size + 60
    c.save(); c.translate(x, y); c.scale(sc, sc)
    b = skia.Path(); b.addRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), 36, 36))
    tl = skia.Path(); tx, ty = tail; tl.moveTo(-24, h / 2 - 4); tl.lineTo(tx * 90, h / 2 + 70 * ty); tl.lineTo(24, h / 2 - 4); tl.close()
    b = skia.Op(b, tl, skia.PathOp.kUnion_PathOp)
    c.drawPath(b, fp('#FFFDF6', 245 * a)); c.drawPath(b, ink(5, INK, 255 * a))
    dtext(c, text, 0, size * .36, size, SERIF, INK, 'center', 255 * a, wght=700)
    c.restore()

# ---------------------------------------------------------------- sets (1920x1080, flat cartoon colours)
def _grad(c, top, bot, y0=0, y1=1080):
    p = skia.Paint(Shader=linear(0, y0, 0, y1, [hx(top), hx(bot)])); c.drawRect(skia.Rect(0, y0, 1920, y1), p)

def _arch(c, x, y, w, h, fill, edge='#7A3E1E'):
    p = skia.Path(); p.moveTo(x - w / 2, y); p.lineTo(x - w / 2, y - h * .6); p.quadTo(x - w / 2, y - h, x, y - h)
    p.quadTo(x + w / 2, y - h, x + w / 2, y - h * .6); p.lineTo(x + w / 2, y); p.close(); shape(c, p, fill, 5, edge)

def darbar(c, t=0.0):
    """Mughal court: red sandstone arches, hanging lamps, carpet, a throne platform at right"""
    _grad(c, '#C65A3A', '#9E3E26', 0, 760)
    for i, x in enumerate(range(160, 1920, 320)):
        _arch(c, x, 760, 230, 520, '#F3D9B0' if i % 2 else '#EFD2A4')
        c.drawLine(x, 240, x, 330, ink(3)); circ(c, x, 344, 18, '#F2B44A', 3)
        c.drawCircle(x, 344, 60, fp('#FFD27A', 60 + 20 * math.sin(t * 3 + i), blur=24))
    rect(c, 0, 760, 1920, 1080, '#7A2E22', 0)
    for k in range(9): c.drawLine(0, 790 + k * 34, 1920, 790 + k * 34, ink(3, '#C9A227', 120))
    rect(c, 1180, 700, 1840, 790, '#C9A227', 5, r=10)
    rect(c, 1360, 470, 1680, 712, '#B3262A', 5, r=24); rect(c, 1390, 500, 1650, 700, '#D94F4A', 3, r=18)
    for x in (1340, 1700): c.drawLine(x, 200, x, 712, ink(10, '#C9A227'))
    poly(c, [(1300, 210), (1520, 120), (1740, 210)], '#2F6E4E', 5)

def courtyard(c, t=0.0):
    """Birbal's courtyard: mud walls, a neem tree, open sky"""
    _grad(c, '#9FD3E6', '#F4E6C8', 0, 770)
    circ(c, 1650, 160, 70, '#FFE08A', 4)
    rect(c, 0, 420, 1920, 760, '#E2B77E', 5)
    for x in range(60, 1920, 220): rect(c, x, 470, x + 90, 560, '#7A5A3A', 4, r=40)
    circ(c, 260, 330, 170, '#5E8B3D', 5); circ(c, 400, 280, 140, '#6E9B4A', 5); rect(c, 300, 420, 350, 760, '#7A5A3A', 4)
    rect(c, 0, 760, 1920, 1080, '#D8B47E', 0)
    for k in range(24): r = random.Random(k); c.drawLine(r.uniform(0, 1900), r.uniform(800, 1060), r.uniform(0, 1900), r.uniform(800, 1060), ink(2, '#B8925E', 60))

def night_pond_set(c, t=0.0):
    """cold pond at night, palace with one lit window far away"""
    _grad(c, '#13203A', '#2C3E66', 0, 640)
    r = random.Random(3)
    for k in range(70): c.drawCircle(r.uniform(0, 1920), r.uniform(0, 520), r.uniform(1.5, 3.5), fp('#F2EEE0', r.uniform(120, 230)))
    circ(c, 1620, 150, 56, '#F4F0DC', 3)
    pal = [(1000, 640), (1000, 430), (1060, 430), (1060, 360), (1110, 310), (1160, 360), (1160, 430), (1400, 430), (1400, 380),
           (1440, 340), (1480, 380), (1480, 430), (1560, 430), (1560, 640)]
    poly(c, pal, '#0E1424', 4, '#3A4A6A')
    fl = .85 + .15 * math.sin(t * 9) * math.sin(t * 3.7)
    c.drawCircle(1270, 500, 80, fp('#FFC85A', 110 * fl, blur=30)); rect(c, 1252, 478, 1288, 524, '#FFD27A', 3)
    _grad(c, '#1A2A48', '#0C1426', 640, 1080)
    for k in range(12):
        yy = 670 + k * 30; w = 50 + 12 * math.sin(t * 1.5 + k)
        c.drawRect(skia.Rect(1270 - w / 2, yy, 1270 + w / 2, yy + 8), fp('#FFC85A', (130 - k * 9) * fl, blur=4))
    for k in range(30):
        x0 = r.uniform(0, 1900); yy = r.uniform(680, 1060)
        c.drawLine(x0 + 8 * math.sin(t + k), yy, x0 + 90 + 8 * math.sin(t + k), yy, ink(2.4, '#5A7AA8', 120))

def palace_terrace(c, t=0.0, mode='day'):
    _grad(c, '#8EC5E0' if mode == 'day' else '#1A2440', '#F6E3C0' if mode == 'day' else '#3A3A60', 0, 700)
    for x in (140, 1780): rect(c, x - 40, 200, x + 40, 760, '#F0D8B0', 5); poly(c, [(x - 70, 200), (x, 110), (x + 70, 200)], '#E8C890', 5)
    rect(c, 0, 640, 1920, 700, '#F0D8B0', 5)
    for x in range(40, 1920, 70): rect(c, x, 600, x + 30, 640, '#E8C890', 3)
    rect(c, 0, 700, 1920, 1080, '#E6C9A0', 0)

def forest_night(c, t=0.0):
    _grad(c, '#0E1A22', '#24384A', 0, 760)
    circ(c, 1500, 180, 70, '#F4F0DC', 3)
    for k, x in enumerate(range(-60, 2000, 180)):
        h = 420 + 120 * math.sin(k * 1.7)
        poly(c, [(x - 110, 800), (x, 800 - h), (x + 110, 800)], '#14281E' if k % 2 else '#1C3326', 4, '#0A140E')
    rect(c, 0, 780, 1920, 1080, '#1A2418', 0)

def cremation_ground(c, t=0.0):
    """Vikram-Betaal: an old peepal/siris tree at night, mist (no bodies, no gore)"""
    forest_night(c, t)
    tr = skia.Path(); tr.moveTo(860, 800); tr.cubicTo(880, 600, 840, 480, 900, 360); tr.lineTo(980, 360)
    tr.cubicTo(1000, 480, 960, 600, 1000, 800); tr.close(); shape(c, tr, '#3A2A1E', 5)
    for a in (-1, 1):
        b = skia.Path(); b.moveTo(940, 380); b.cubicTo(940 + a * 160, 300, 940 + a * 320, 330, 940 + a * 420, 260); c.drawPath(b, ink(22, '#3A2A1E'))
    for k in range(6): c.drawCircle(300 + k * 300 + 40 * math.sin(t * .3 + k), 860, 220, fp('#B8C8C0', 26, blur=40))

def village(c, t=0.0):
    _grad(c, '#A8D8EA', '#F6EBD0', 0, 770)
    for i, x in enumerate((300, 640, 1300, 1620)):
        rect(c, x - 120, 520, x + 120, 760, '#C89A64', 5); poly(c, [(x - 150, 530), (x, 400), (x + 150, 530)], '#B8863E', 5)
        rect(c, x - 30, 640, x + 30, 760, '#5A3A1E', 4)
    rect(c, 0, 760, 1920, 1080, '#C8A86A', 0)

def khichdi_rig(c, t=0.0, x=1150):
    """the joke prop: small fire on the ground, the pot hung far up on a tall bamboo"""
    c.drawLine(x + 260, 960, x + 240, 170, ink(16, '#8A6A3A')); c.drawLine(x + 240, 170, x, 160, ink(12, '#8A6A3A'))
    sw = 6 * math.sin(t * .9); c.drawLine(x, 160, x + sw, 260, ink(4))
    pot = [(x - 70 + sw, 270), (x + 70 + sw, 270), (x + 100 + sw, 330), (x + 70 + sw, 400), (x - 70 + sw, 400), (x - 100 + sw, 330)]
    poly(c, pot, '#9A5A36', 5); rect(c, x - 80 + sw, 258, x + 80 + sw, 280, '#6A3A22', 4, r=6)
    for k in range(7):
        ph = t * 6 + k * 1.3; hh = 70 + 26 * math.sin(ph)
        poly(c, [(x - 70 + k * 22, 960), (x - 60 + k * 22 + 4 * math.sin(ph), 960 - hh), (x - 50 + k * 22, 960)], '#F2A33A' if k % 2 else '#E8602A', 2)
    for k in range(5): c.drawLine(x - 90 + k * 40, 970, x - 40 + k * 30, 940, ink(10, '#5A3A20'))
    c.drawCircle(x, 930, 140, fp('#FFB44A', 50, blur=40))


# ---------------------------------------------------------------- using cartoon scenes inside a doc film
def toon(draw, push=(1.0, 1.06), focus=(960, 600)):
    """wrap draw(c, t) as a doc.scene function with a slow camera push:  doc.scene(T('...'), toon(my_scene), paper_bg=False)"""
    def fn(c, t, u):
        z = push[0] + (push[1] - push[0]) * ease(u)
        c.save(); c.translate(focus[0], focus[1]); c.scale(z, z); c.translate(-focus[0], -focus[1]); draw(c, t); c.restore()
    return fn

def says(film, phrase, nth=1):
    """(t0, t1) while a phrase is spoken: talk = t0 <= t <= t1  (use for mouth flaps and speech bubbles)"""
    return film.cue(phrase, nth), film.end(phrase, nth)


# ---------------------------------------------------------------- everyday cast for kids moral stories (गाँव, अमीर-गरीब, लालची, जादुई)
SETH = dict(skin='#E0A878', skin_d='#C08858', **_c('#F2C84A'), hair='slick', hair_col='#1E1610', moustache=True,
            pagdi='#D94F4A', pagdi_band='#F2C84A', jama='#FFF3C4', sash='#D94F4A', pearls=True, fat=True)
SETHANI = dict(skin='#E0A878', skin_d='#C08858', **_c('#D94F70'), hair='long', hair_col='#1E1610', hat='veil', hat_col='#F2A0B8',
               jama='#F27A9A', pearls=True, bindi=True)
FARMER = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#F2F0E8'), hair='slick', hair_col='#1E1610', moustache=True,
              pagdi='#F2F0E8', dhoti='#F7F4EC')
WOMAN = dict(skin=SKIN, skin_d=SKIN_D, **_c('#3A8E6E'), hair='long', hair_col='#1E1610', hat='veil', hat_col='#E8B04A',
             jama='#4AA07E', bindi=True)
OLD_MAN = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#E8E4DA'), hair='bald', hair_col='#E8E4DA', beard_white=True,
               dhoti='#F2EEE6', glasses=True)
BOY = dict(skin=SKIN, skin_d=SKIN_D, **_c('#3A7EC8'), hair='slick', hair_col='#1E1610', dhoti='#E8E0CE')
GIRL = dict(skin=SKIN, skin_d=SKIN_D, **_c('#E05A8E'), hair='long', hair_col='#1E1610', jama='#F28AB4', bindi=True)
MILKMAN = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#F2F0E8'), hair='slick', hair_col='#1E1610', moustache=True, pagdi='#3A7EC8', dhoti='#F7F4EC')
# children: use the same actor() with s about 0.6 of an adult

def house_inside(c, t=0.0, rich=False):
    _grad(c, '#F6E2B8' if rich else '#E8CFA0', '#E0C08A' if rich else '#D2B07A', 0, 760)
    if rich:
        for x in (300, 1620): _arch(c, x, 700, 260, 500, '#F9EDD2', '#C9A227')
        rect(c, 760, 220, 1160, 480, '#C9A227', 5, r=12); rect(c, 790, 250, 1130, 450, '#7A3E8E', 3, r=8)
    else:
        rect(c, 760, 260, 1060, 480, '#9CC9DE', 5); c.drawLine(910, 260, 910, 480, ink(5)); c.drawLine(760, 370, 1060, 370, ink(5))
        for k in range(4): circ(c, 300 + k * 70, 640, 30, '#B8763E', 4)   # clay pots on a shelf
        rect(c, 250, 670, 560, 690, '#7A5A3A', 4)
    rect(c, 0, 760, 1920, 1080, '#C89A64' if not rich else '#B3262A', 0)

def market(c, t=0.0):
    _grad(c, '#9FD3E6', '#F6EBD0', 0, 770)
    for i, x in enumerate((240, 720, 1200, 1680)):
        rect(c, x - 200, 420, x + 200, 760, '#E2B77E', 5)
        cols = ('#D94F4A', '#3A8E6E', '#E8B04A', '#3A7EC8')
        p = skia.Path(); p.moveTo(x - 230, 430); p.lineTo(x + 230, 430); p.lineTo(x + 200, 360); p.lineTo(x - 200, 360); p.close(); shape(c, p, cols[i], 5)
        for k in range(5): circ(c, x - 140 + k * 70, 720, 26, ('#F2A33A', '#8EC44A', '#D94F4A', '#F2D24A', '#9A5AC8')[k], 3)
    rect(c, 0, 760, 1920, 1080, '#D8B47E', 0)

def river_day(c, t=0.0):
    _grad(c, '#9FD3E6', '#E6F4F8', 0, 600)
    circ(c, 1650, 150, 70, '#FFE08A', 4)
    poly(c, [(0, 620), (500, 560), (1000, 600), (1500, 550), (1920, 600), (1920, 760), (0, 760)], '#7EB86A', 4)
    _grad(c, '#4A9AC8', '#2A6A98', 760, 1080)
    for k in range(14):
        x0 = (k * 150 + t * 40) % 2000 - 40; yy = 800 + (k % 5) * 50; c.drawLine(x0, yy, x0 + 90, yy, ink(3, '#BEE4F4', 180))

def cow(c, x, y, s=1.0, t=0.0, col='#F2F0E8'):
    c.save(); c.translate(x, y); c.scale(s, s)
    for lx in (-90, -50, 50, 90): c.drawLine(lx, -60, lx, 0, ink(12))
    oval(c, -140, -200, 140, -50, col, 5)
    for (sx, sy) in ((-60, -150), (40, -110)): oval(c, sx - 30, sy - 20, sx + 30, sy + 20, '#5A4A3A', 0)
    hb = 6 * math.sin(t * 2)
    oval(c, 110, -260 + hb, 230, -150 + hb, col, 5); oval(c, 190, -200 + hb, 250, -160 + hb, '#F2B8B0', 4)
    circ(c, 150, -225 + hb, 8, INK, 0.1)
    for hx_ in (130, 180): c.drawLine(hx_, -255 + hb, hx_ - 10, -295 + hb, ink(8, '#C9A227'))
    c.drawLine(-140, -150, -175, -90 + 10 * math.sin(t * 3), ink(6))
    c.restore()

def glow_pot(c, x, y, s=1.0, t=0.0):
    """a magic (जादुई) pot that glows and sparkles"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawCircle(0, -90, 170, fp('#FFE08A', 90 + 40 * math.sin(t * 4), blur=40))
    poly(c, [(-80, -170), (80, -170), (110, -100), (80, -20), (-80, -20), (-110, -100)], '#C9A227', 5)
    rect(c, -90, -185, 90, -165, '#8E6A1A', 4, r=6)
    for k in range(6):
        a = t * 2 + k; r_ = 120 + 30 * math.sin(t * 3 + k)
        sx, sy = r_ * math.cos(a), -110 + r_ * math.sin(a) * .6
        c.drawLine(sx - 10, sy, sx + 10, sy, ink(3, '#FFF6C8')); c.drawLine(sx, sy - 10, sx, sy + 10, ink(3, '#FFF6C8'))
    c.restore()

def magic_tree(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -40, -420, 40, 0, '#7A5A3A', 5)
    for (cx, cy, r) in ((-120, -470, 150), (110, -480, 160), (0, -600, 170)): circ(c, cx, cy, r, '#4A9A5A', 5)
    for k in range(9):
        a = k * .7; circ(c, 200 * math.cos(a) * .9, -520 + 120 * math.sin(a), 22, '#F2C84A', 3)
    c.drawCircle(0, -500, 300, fp('#FFF2A8', 40 + 20 * math.sin(t * 3), blur=60))
    c.restore()


# ---------------------------------------------------------------- जादुई मटका (2026-12-04): potter, baba, magic matka, mud, pyaau
KUMHAR = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#D98A4A'), hair='slick', hair_col='#1E1610', moustache=True,
              pagdi='#E8C27A', dhoti='#F2E6CC')
CHUTKI = dict(skin=SKIN, skin_d=SKIN_D, **_c('#F2B23A'), hair='long', hair_col='#1E1610', jama='#E8602A', bindi=True)
BABA = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#E8DCC4'), hair='bun', hair_col='#E8E4DA', beard_white=True, dhoti='#F2EADA')

def magic_matka(c, x, y, s=1.0, t=0.0, mode='gold', shake=0.0):
    """small clay matka; mode 'gold' glows + sparkles, 'red' angry glow, 'plain' no glow. y = bottom. shake 0..1 rattles it"""
    x += shake * 7 * math.sin(t * 50)
    c.save(); c.translate(x, y); c.scale(s, s)
    glow = {'gold': '#FFE08A', 'red': '#FF5A3A'}.get(mode)
    if glow: c.drawCircle(0, -100, 190, fp(glow, 110 + 50 * math.sin(t * 4), blur=44))
    p = skia.Path(); p.moveTo(-46, -190); p.cubicTo(-150, -170, -150, -10, -60, 0); p.lineTo(60, 0)
    p.cubicTo(150, -10, 150, -170, 46, -190); p.close(); shape(c, p, '#B8582E' if mode != 'gold' else '#C8683A', 5)
    rect(c, -56, -214, 56, -186, '#9A4422', 4.5, r=8)
    c.drawLine(-110, -110, 110, -110, ink(5, '#F2C84A' if mode == 'gold' else '#7A3018'))
    for k in range(5): circ(c, -80 + k * 40, -80, 7, '#F2E6CC', 2)
    if mode == 'gold':
        for k in range(7):
            a = t * 1.7 + k * .9; r_ = 150 + 30 * math.sin(t * 3 + k)
            sx, sy = r_ * math.cos(a), -110 + r_ * math.sin(a) * .7; L = 9 + 5 * math.sin(t * 6 + k)
            c.drawLine(sx - L, sy, sx + L, sy, ink(3.5, '#FFF6C8')); c.drawLine(sx, sy - L, sx, sy + L, ink(3.5, '#FFF6C8'))
    c.restore()

def chaak(c, x, y, s=1.0, t=0.0, pot=True):
    """potter's wheel on the ground with a pot being shaped (spins)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -170, -50, 170, 20, '#6A4A2A', 5)
    for k in range(6):
        a = t * 5 + k * math.pi / 3; c.drawLine(150 * math.cos(a), -15 + 30 * math.sin(a), 0, -15, ink(3, '#3A2A1A', 140))
    oval(c, -110, -60, 110, -20, '#8A6A3A', 4)
    if pot:
        p = skia.Path(); p.moveTo(-40, -150); p.cubicTo(-110, -130, -100, -50, -50, -45); p.lineTo(50, -45)
        p.cubicTo(100, -50, 110, -130, 40, -150); p.close(); shape(c, p, '#B8764A', 4)
        for k in range(3): c.drawLine(-60 + k * 10, -70 - k * 22, 60 - k * 10, -70 - k * 22, ink(2.5, '#8E5230', 160 + 60 * math.sin(t * 8 + k)))
    c.restore()

def pots_row(c, x0, y, n=5, s=1.0, gap=130):
    """a row of plain clay pots for sale"""
    for k in range(n):
        x = x0 + k * gap * s; ss = s * (.8 + .2 * ((k * 37) % 3) / 2)
        c.save(); c.translate(x, y); c.scale(ss, ss)
        p = skia.Path(); p.moveTo(-34, -130); p.cubicTo(-100, -120, -95, -8, -40, 0); p.lineTo(40, 0); p.cubicTo(95, -8, 100, -120, 34, -130); p.close()
        shape(c, p, ('#B8582E', '#C8763A', '#A84A26')[k % 3], 4); rect(c, -40, -146, 40, -126, '#8E4222', 3.5, r=6)
        c.drawLine(-70, -70, 70, -70, ink(3, '#F2E6CC', 200))
        c.restore()

def mud_on(c, x, y, s, t=0.0, amt=1.0):
    """brown wet mud blobs over an actor standing at x,y (scale s) — the greedy seth after the blast"""
    r = random.Random(7)
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(int(26 * amt)):
        bx, by = r.uniform(-110, 110), r.uniform(-640, -60); rr = r.uniform(14, 34)
        if abs(bx) < 80 and -500 < by < -330: continue          # keep the eyes and mouth clear
        circ(c, bx, by, rr, '#6A4A2E' if k % 3 else '#7E5A36', 0.1)
    for k in range(8):                                           # drips
        bx = r.choice((-1, 1)) * r.uniform(80, 110) if k < 4 else r.uniform(-90, 90); by = r.uniform(-560, -340) if k < 4 else r.uniform(-300, -150)
        L = 30 + 20 * ((t * .6 + k * .3) % 1)
        c.drawLine(bx, by, bx, by + L, ink(10, '#6A4A2E'))
    c.restore()

def mud_blast(c, x, y, t, t0, s=1.0):
    """splash of mud flying out of a pot at time t0 (x,y = pot mouth)"""
    k = (t - t0) / .9
    if k < 0: return
    k = min(k, 1.0); r = random.Random(11)
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(34):
        a = r.uniform(-math.pi * .95, -math.pi * .05); v = r.uniform(250, 720)
        px = math.cos(a) * v * k; py = math.sin(a) * v * k + 520 * k * k
        circ(c, px, py, r.uniform(14, 34) * (1 - .3 * k), '#6A4A2E' if i % 3 else '#8A6238', 0.1)
    if k < .5: c.drawCircle(0, 0, 260 * k * 2, fp('#FFF2D0', 180 * (1 - k * 2), blur=30))
    c.restore()

def coin_pile(c, x, y, s=1.0, mud=False, n=14):
    """pile of gold coins (or, mud=True, little clay laddoos)"""
    c.save(); c.translate(x, y); c.scale(s, s); r = random.Random(5)
    for k in range(n):
        row = 0 if k < 6 else (1 if k < 10 else (2 if k < 13 else 3)); w = (6, 4, 3, 1)[row]; i = k - (0, 6, 10, 13)[row]
        cx_ = (i - (w - 1) / 2) * 44 + r.uniform(-4, 4); cy_ = -18 - row * 30
        if mud: circ(c, cx_, cy_, 22, '#7E5A36', 3)
        else: oval(c, cx_ - 24, cy_ - 15, cx_ + 24, cy_ + 15, '#F2C84A', 3); c.drawLine(cx_ - 10, cy_, cx_ + 10, cy_, ink(2.5, '#B8902A'))
    c.restore()

def treasure_box(c, x, y, s=1.0, full=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -120, -150, 120, 0, '#8A5A30', 5, r=10); rect(c, -120, -150, 120, -120, '#C9A227', 4, r=6)
    if full:
        for k in range(7): oval(c, -100 + k * 30, -175 - (k % 2) * 12, -60 + k * 30, -150 - (k % 2) * 12, '#F2C84A', 3)
    circ(c, 0, -80, 16, '#C9A227', 3)
    c.restore()

def roti(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -70, -26, 70, 26, '#E8C27A', 4)
    for (bx, by) in ((-30, -6), (20, 8), (34, -10), (-6, 12)): circ(c, bx, by, 7, '#B8823A', 0.1)
    c.restore()

def pyaau(c, x, y, s=1.0, t=0.0):
    """free water stall: a wooden plank with big clay matkas and a cloth sign"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -260, -130, 260, -100, '#8A5A30', 4, r=6)
    for lx in (-230, 230): rect(c, lx - 12, -100, lx + 12, 0, '#6A4220', 3)
    c.restore()
    pots_row(c, x - 170 * s, y - 130 * s, n=3, s=1.2 * s, gap=140)
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -200, -420, 200, -330, '#F7F2E6', 4, r=10)
    c.restore()
    from doc import text as dtext, SERIF
    dtext(c, 'मुफ़्त पानी', x, y - 355 * s, int(54 * s), SERIF, '#2F5D74', 'center', 255, wght=700)

def village_lane(c, t=0.0):
    """a sloping village lane (for the rolling matka)"""
    _grad(c, '#A8D8EA', '#F6EBD0', 0, 770)
    for i, x in enumerate((260, 760, 1300, 1720)):
        hh = 500 + i * 30
        rect(c, x - 130, hh, x + 130, 800, '#C89A64' if i % 2 else '#D4A874', 5); poly(c, [(x - 160, hh + 10), (x, hh - 110), (x + 160, hh + 10)], '#B8863E', 5)
        rect(c, x - 28, 690, x + 28, 800, '#5A3A1E', 4)
    poly(c, [(0, 800), (1920, 860), (1920, 1080), (0, 1080)], '#C8A86A', 0)
    c.drawLine(0, 800, 1920, 860, ink(4, '#9A7A44'))

def rolling_matka(c, t, t0, t1, x0=200, x1=1700):
    """matka rolling along the lane (village_lane slope) between t0 and t1"""
    k = max(0, min(1, (t - t0) / max(.1, t1 - t0))); x = lerp(x0, x1, k); y = 800 + 60 * x / 1920 + 20
    c.save(); c.translate(x, y - 70); c.rotate(k * 900); c.translate(0, 95); magic_matka(c, 0, 0, .7, t, 'gold'); c.restore()


# ---------------------------------------------------------------- गाँव में पिज़्ज़ा (2026-12-05): halwai, dadi, pizza, dough balloon, mela
HALWAI = dict(skin='#D89A6A', skin_d='#B87A4A', **_c('#F2B23A'), hair='slick', hair_col='#1E1610', moustache=True,
              topi='#FBFAF4', dhoti='#F2EEE2', sash='#E8602A')
DADI = dict(skin=SKIN, skin_d=SKIN_D, **_c('#F2EEE6'), hair='bun', hair_col='#ECE8E0', glasses=True, hat='veil', hat_col='#F7F2E6',
            jama='#F2EEE6', sash='#3A8E6E', bindi=True)
MASTERJI = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#D8C8A8'), hair='slick', hair_col='#2A2018', moustache=True, glasses=True, dhoti='#F2EEE6')
SARPANCH = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#F2F0E8'), hair='bald', hair_col='#E8E4DA', moustache=True, topi='#FBFAF4',
                jama='#F7F4EC', sash='#C9A227', beard_white=True)
GOLU = dict(BOY, suit='#E8602A', suit_d='#B8401A', shirt='#E8602A', tie='#E8602A')
PINKI = dict(GIRL)

def pizza(c, x, y, s=1.0, t=0.0, steam=True, desi=True):
    """round pizza (top view, tilted). x,y = centre"""
    c.save(); c.translate(x, y); c.scale(s, s * .62)
    circ(c, 0, 0, 120, '#D9A55A', 5); circ(c, 0, 0, 100, '#D8452E', 2.5)
    r = random.Random(4)
    for k in range(16):
        a = r.uniform(0, 6.28); d = r.uniform(10, 85); px, py = d * math.cos(a), d * math.sin(a)
        col = ('#F7F0D8', '#5AA84A', '#F2C84A', '#9A4AA0')[k % 4]
        if col == '#F7F0D8': rect(c, px - 14, py - 10, px + 14, py + 10, col, 2, r=4)
        else: circ(c, px, py, 10, col, 2)
    c.restore()
    if steam:
        for k in range(3):
            ph = (t * .7 + k * .33) % 1; sx = x - 40 * s + k * 40 * s
            p = skia.Path(); p.moveTo(sx, y - 30 * s); p.cubicTo(sx - 20 * s, y - (60 + 80 * ph) * s, sx + 20 * s, y - (90 + 80 * ph) * s, sx, y - (130 + 90 * ph) * s)
            c.drawPath(p, ink(5 * s, '#FFFFFF', 160 * (1 - ph)))

def tiny_pizza(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); circ(c, 0, 0, 22, '#D9A55A', 3); circ(c, 0, 0, 15, '#D8452E', 1.5); circ(c, 4, -3, 4, '#F7F0D8', 1); c.restore()

def chulha(c, x, y, s=1.0, t=0.0, tawa=True, lid=False):
    """clay chulha with fire and a tawa on top. y = ground"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-150, 0); p.lineTo(-130, -150); p.lineTo(130, -150); p.lineTo(150, 0); p.close(); shape(c, p, '#B8763E', 5)
    _arch(c, 0, 0, 120, 110, '#3A2010', INK)
    for k in range(5):
        ph = t * 7 + k * 1.4; hh = 50 + 20 * math.sin(ph)
        poly(c, [(-45 + k * 22, 0), (-35 + k * 22 + 4 * math.sin(ph), -hh), (-25 + k * 22, 0)], '#F2A33A' if k % 2 else '#E8602A', 2)
    c.drawCircle(0, -40, 90, fp('#FFB44A', 60, blur=30))
    if tawa:
        oval(c, -170, -185, 170, -140, '#3A3A40', 5)
    if lid:
        p2 = skia.Path(); p2.moveTo(-150, -165); p2.cubicTo(-140, -290, 140, -290, 150, -165); p2.close(); shape(c, p2, '#9AA2AA', 5); circ(c, 0, -262, 16, '#5A626A', 3)
    c.restore()

def dough(c, x, y, h=1.0, t=0.0, wob=0.0):
    """rising dough in a big parat. y = ground, h = how swollen (0.3 small .. 6 huge balloon)"""
    rect(c, x - 210, y - 60, x + 210, y, '#B8B8C0', 5, r=14)
    w = 170 * min(h, 1.8) + 40 * max(0, h - 1.8); hh = 70 * h
    ww = w * (1 + .03 * math.sin(t * 6) * wob)
    p = skia.Path(); p.moveTo(x - 190, y - 50); p.cubicTo(x - ww * 1.2, y - 50 - hh * 1.3, x + ww * 1.2, y - 50 - hh * 1.3, x + 190, y - 50); p.close()
    shape(c, p, '#F6E8C8', 5)
    for k in range(4): circ(c, x - 60 + k * 40, y - 60 - hh * (.3 + .1 * k), 6 + 2 * k, '#E8D4A8', 0.1)

def dough_balloon(c, x, y, s=1.0, t=0.0):
    """the escaped dough: a big round puffy ball, x,y = centre"""
    wb = 1 + .03 * math.sin(t * 5)
    c.save(); c.translate(x, y); c.scale(s * wb, s / wb)
    circ(c, 0, 0, 260, '#F6E8C8', 6)
    for (bx, by, r_) in ((-90, -80, 30), (60, -120, 22), (110, 40, 34), (-60, 90, 26), (0, 0, 18)): circ(c, bx, by, r_, '#E8D4A8', 0.1)
    c.drawLine(-170, -60, -120, -150, ink(6, '#FFFFFF', 180))
    c.restore()

def sign_board(c, x, y, text, sub=None, s=1.0, col='#F2C84A', w=None):
    """painted shop board with Hindi text, x,y = centre"""
    from doc import text as dtext, tw, SERIF
    fs = int(58 * s); w = w or (tw(text, fs, SERIF) + 80 * s); h = (fs + 50 * s) + (fs * .8 if sub else 0)
    rect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, col, 5, r=12)
    dtext(c, text, x, y - (fs * .35 if sub else -fs * .36), fs, SERIF, '#7A1E12', 'center', 255, wght=700)
    if sub: dtext(c, sub, x, y + fs * .75, int(fs * .8), SERIF, '#2A1D12', 'center', 255, wght=700)

def jalebi_tray(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); oval(c, -110, -26, 110, 26, '#C9C9D0', 4)
    for k in range(5):
        cx_ = -70 + k * 35; p = skia.Path(); p.addCircle(cx_, -18, 16); c.drawPath(p, ink(7, '#F29A1E'))
    c.restore()

def gullak(c, x, y, s=1.0, broken=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    if not broken:
        oval(c, -70, -120, 70, 0, '#C8683A', 5); rect(c, -24, -128, 24, -116, INK, 0.1)
    else:
        poly(c, [(-80, 0), (-60, -70), (-20, -40), (-10, 0)], '#C8683A', 4); poly(c, [(10, 0), (30, -60), (80, -30), (70, 0)], '#C8683A', 4)
        for k in range(3): oval(c, -40 + k * 30, -22, -10 + k * 30, -4, '#D8D8DE', 2.5)
    c.restore()

def trophy(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawCircle(0, -120, 120, fp('#FFFFFF', 60 + 30 * math.sin(t * 4), blur=30))
    rect(c, -60, -30, 60, 0, '#6A4A2A', 4); rect(c, -14, -90, 14, -30, '#D8DCE2', 4)
    p = skia.Path(); p.moveTo(-70, -200); p.lineTo(70, -200); p.cubicTo(70, -110, -70, -110, -70, -200); p.close(); shape(c, p, '#E6EAF0', 5)
    for sx in (-1, 1): c.drawArc(skia.Rect(sx * 70 - 30, -190, sx * 70 + 30, -130), -90 if sx > 0 else 90, 180, False, ink(8, '#C8CED6'))
    c.restore()

def school(c, t=0.0):
    _grad(c, '#EAD9B8', '#D8C49E', 0, 760)
    rect(c, 560, 200, 1360, 600, '#2E4A3A', 8, v='#6A4A2A'); rect(c, 0, 760, 1920, 1080, '#B8925E', 0)
    for x in (200, 1700): rect(c, x - 70, 260, x + 70, 480, '#9CC9DE', 5); c.drawLine(x, 260, x, 480, ink(5)); c.drawLine(x - 70, 370, x + 70, 370, ink(5))
    from doc import text as dtext, SERIF
    dtext(c, 'क ख ग  1 2 3', 960, 300, 60, SERIF, '#F2F0E8', 'center', 230, wght=700)

def book(c, x, y, s=1.0, t=0.0):
    """open picture book with a pizza drawn in it, x,y = centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -260, -150, 0, 150, '#FFFDF6', 5, r=8); rect(c, 0, -150, 260, 150, '#FFFDF6', 5, r=8)
    for k in range(5): c.drawLine(40, -90 + k * 40, 220, -90 + k * 40, ink(4, '#9A8A6A'))
    c.restore()
    pizza(c, x - 130 * s, y, .9 * s, t, steam=False)

def chauraha(c, t=0.0):
    """village crossing with the halwai shop at right"""
    village(c, t)
    rect(c, 1180, 430, 1880, 760, '#E8C890', 5); p = skia.Path(); p.moveTo(1150, 440); p.lineTo(1910, 440); p.lineTo(1870, 370); p.lineTo(1190, 370); p.close(); shape(c, p, '#D94F4A', 5)
    for k in range(7): rect(c, 1190 + k * 100, 370, 1240 + k * 100, 440, '#F7F2E6', 0.1)

def halwai_counter(c, t=0.0, x0=1180, x1=1880, y=800):
    rect(c, x0, y, x1, y + 200, '#8A5A30', 5, r=8); rect(c, x0 - 20, y - 24, x1 + 20, y + 6, '#C9A227', 4, r=6)
    jalebi_tray(c, x0 + 150, y - 30, .9); jalebi_tray(c, x1 - 150, y - 30, .9)
    for k in range(3): poly(c, [(x0 + 300 + k * 60, y - 24), (x0 + 330 + k * 60, y - 80), (x0 + 360 + k * 60, y - 24)], '#E8B04A', 3)

def mela(c, t=0.0):
    """village fair: a giant wheel, stalls, bunting"""
    _grad(c, '#8ECFE6', '#F6EBD0', 0, 770)
    cx, cy = 360, 400
    c.drawLine(cx - 150, 760, cx, cy, ink(12, '#6A4A2A')); c.drawLine(cx + 150, 760, cx, cy, ink(12, '#6A4A2A'))
    c.drawCircle(cx, cy, 250, ink(8, '#D94F4A'))
    for k in range(8):
        a = t * .5 + k * math.pi / 4; px, py = cx + 250 * math.cos(a), cy + 250 * math.sin(a)
        c.drawLine(cx, cy, px, py, ink(4, '#D94F4A')); rect(c, px - 34, py, px + 34, py + 44, ('#F2C84A', '#3A7EC8', '#3A8E6E', '#E05A8E')[k % 4], 4, r=8)
    for i, x in enumerate((900, 1300, 1700)):
        rect(c, x - 170, 520, x + 170, 760, '#F2E6CC', 5)
        p = skia.Path(); p.moveTo(x - 200, 530); p.lineTo(x, 430); p.lineTo(x + 200, 530); p.close(); shape(c, p, ('#E8602A', '#3A8E6E', '#9A5AC8')[i], 5)
    for k in range(26):
        x = k * 78; poly(c, [(x, 120 + 20 * math.sin(k)), (x + 39, 170 + 20 * math.sin(k)), (x + 78, 120 + 20 * math.sin(k + 1))], ('#F2C84A', '#D94F4A', '#3A7EC8', '#5AA84A')[k % 4], 2.5)
    rect(c, 0, 760, 1920, 1080, '#D8B47E', 0)

def talab(c, t=0.0):
    """village pond with a tree"""
    _grad(c, '#A8D8EA', '#F6EBD0', 0, 700)
    circ(c, 1650, 330, 170, '#5E8B3D', 5); circ(c, 1500, 280, 130, '#6E9B4A', 5); rect(c, 1560, 420, 1610, 720, '#7A5A3A', 4)
    rect(c, 0, 680, 1920, 1080, '#7EB86A', 0)
    oval(c, 200, 700, 1450, 880, '#4A9AC8', 6, '#2A6A98')
    for k in range(10):
        x0 = 330 + (k * 113 + t * 30) % 900; yy = 740 + (k % 4) * 30; c.drawLine(x0, yy, x0 + 70, yy, ink(3, '#BEE4F4', 180))

def splash(c, x, y, t, t0, s=1.0):
    k = (t - t0) / .8
    if k < 0 or k > 1.4: return
    k = min(k, 1.0); r = random.Random(9)
    for i in range(24):
        a = r.uniform(-math.pi * .9, -math.pi * .1); v = r.uniform(200, 520) * s
        circ(c, x + math.cos(a) * v * k, y + math.sin(a) * v * k + 420 * k * k * s, r.uniform(10, 24) * s * (1 - .4 * k), '#BEE4F4', 2)

def flour_on(c, x, y, s, t=0.0, amt=1.0):
    """white dough/flour blobs on an actor (after the pond)"""
    r = random.Random(17)
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(int(20 * amt)):
        bx, by = r.uniform(-100, 100), r.uniform(-660, -80); rr = r.uniform(14, 30)
        if abs(bx) < 80 and -500 < by < -330: continue
        circ(c, bx, by, rr, '#F6E8C8', 2.5)
    c.restore()

def fish(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(10 * math.sin(t * 8))
    oval(c, -30, -14, 20, 14, '#F2A33A', 3); poly(c, [(18, 0), (40, -16), (40, 16)], '#F2A33A', 3); circ(c, -16, -3, 3, INK, 0.1); c.restore()

def pizza_line(c, y, t=0.0, x0=-60, x1=1980, n=14, s=.7):
    rect(c, x0, y - 40, x1, y + 50, '#E6C27A', 4)
    for k in range(n): pizza(c, x0 + 80 + k * (x1 - x0 - 160) / (n - 1), y, s, t, steam=(k % 3 == 0))


# ---------------------------------------------------------------- गरीब का अलाव और कंजूस सेठ (2026-12-06): winter nights, razai, alav, haveli on the hill
RAMU = dict(POOR_MAN, moustache=True)
SITA = dict(WOMAN, **_c('#8A5E9E'), jama='#A47AB4', hat_col='#C8A070', patches=True)
CHHOTU = dict(BOY, **_c('#6E8A4A'), patches=True)
MUNNI = dict(GIRL, **_c('#E07A3A'), jama='#F0A060')
DADAJI = dict(OLD_MAN)
KARODIMAL = dict(SETH)
QUILT_COLS = ('#D94F4A', '#F2C84A', '#5AA84A', '#3A7EC8', '#E05A8E', '#E8602A', '#9A5AC8', '#2AA8A0', '#F28AB4', '#8EC44A')

def _stars(c, t, n=46, y1=430):
    r = random.Random(3)
    for k in range(n):
        x, y, rr = r.uniform(0, 1920), r.uniform(20, y1), r.uniform(2, 4.5)
        c.drawCircle(x, y, rr, fp('#FFFBE0', 150 + 100 * math.sin(t * 2 + k)))

def _mist(c, t, y=740, a=38):
    for k in range(8): c.drawCircle((k * 300 + t * 22) % 2400 - 240, y + 30 * math.sin(k * 1.7), 210, fp('#DDE6F0', a, blur=50))

def _moon(c, x=1650, y=150): c.drawCircle(x, y, 120, fp('#F4F0DC', 50, blur=40)); circ(c, x, y, 55, '#F4F0DC', 3)

def razai(c, x, y, w=360, h=220, col='#D94F4A', patched=False, s=1.0):
    """a puffy quilt, x,y = top centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, 0, w / 2, h), 40, 40)); shape(c, p, col, 5)
    for k in range(1, 4): c.drawLine(-w / 2 + k * w / 4, 14, -w / 2 + k * w / 4, h - 14, ink(2.5, INK, 80))
    c.drawLine(-w / 2 + 14, h / 2, w / 2 - 14, h / 2, ink(2.5, INK, 80))
    if patched:
        for (px, py, pc) in ((-w * .3, h * .28, '#C8B89A'), (w * .18, h * .64, '#8EA4B8'), (w * .34, h * .2, '#B8A27E'), (-w * .08, h * .75, '#D8C49E')):
            rect(c, px - 28, py - 22, px + 28, py + 22, pc, 3)
            for j in range(3): c.drawLine(px - 26 + j * 22, py - 26, px - 20 + j * 22, py - 18, ink(2.2))
    c.restore()

def under_razai(c, xs, y, s=1.0, col='#B8863E', shift=0.0, patched=True):
    """one quilt over a row of actors (draw the actors first); y = ground; shift slides it left/right (tug of war)"""
    x0, x1 = min(xs) - 125 * s + shift, max(xs) + 125 * s + shift
    razai(c, (x0 + x1) / 2, y - 330 * s, w=x1 - x0, h=330 * s + 10, col=col, patched=patched)

def razai_stack(c, x, y, s=1.0, n=6, k0=0):
    """folded quilts piled up, x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(n):
        p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(-120 + 6 * (k % 2), -60 * (k + 1), 120 + 6 * (k % 2), -60 * k), 24, 24))
        shape(c, p, QUILT_COLS[(k + k0) % 10], 4)
    c.restore()

def alav(c, x, y, s=1.0, t=0.0, lit=True):
    """bonfire of logs in a ring of stones; y = ground"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if lit: c.drawCircle(0, -90, 300, fp('#FFB44A', 70 + 12 * math.sin(t * 9), blur=70))
    for a in (-22, 22, -6, 8):
        c.save(); c.translate(0, -14); c.rotate(a); rect(c, -125, -16, 125, 14, '#7A4A22', 4, r=12); c.restore()
    for k in range(7): circ(c, -150 + k * 50, -4, 20, '#8A8A90', 3)
    if lit:
        for k in range(7):
            ph = t * 6 + k * 1.3; hh = 130 + 45 * math.sin(ph) - abs(k - 3) * 24; bx = -90 + k * 30
            poly(c, [(bx - 32, -20), (bx + 10 * math.sin(ph * 1.3), -20 - hh), (bx + 32, -20)], ('#E8602A', '#F2A33A', '#F2D24A')[k % 3], 2.5)
        for k in range(6):
            ph = (t * .8 + k / 6) % 1; sx = -60 + k * 25 + 20 * math.sin(t * 3 + k)
            c.drawCircle(sx, -170 - 260 * ph, 6 * (1 - ph) + 1, fp('#FFD27A', 255 * (1 - ph)))
    c.restore()

def wood_pile(c, x, y, s=1.0, rows=4):
    c.save(); c.translate(x, y); c.scale(s, s)
    for r_ in range(rows):
        n = rows - r_ + 2
        for k in range(n):
            cx, cy = (k - (n - 1) / 2) * 70, -35 - r_ * 60; circ(c, cx, cy, 34, '#B8864A', 4); circ(c, cx, cy, 15, '#D8A86A', 2)
    c.restore()

def kulhad(c, x, y, s=1.0, t=0.0, steam=True):
    """clay tea cup, x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-34, -70); p.lineTo(34, -70); p.lineTo(24, 0); p.lineTo(-24, 0); p.close(); shape(c, p, '#C0643A', 4)
    oval(c, -34, -80, 34, -62, '#7A3A1A', 3)
    if steam:
        for k in range(2):
            ph = (t * .7 + k * .5) % 1; sx = -12 + k * 24
            q = skia.Path(); q.moveTo(sx, -84); q.cubicTo(sx - 16, -110 - 50 * ph, sx + 16, -130 - 50 * ph, sx, -160 - 60 * ph)
            c.drawPath(q, ink(5, '#FFFFFF', 170 * (1 - ph)))
    c.restore()

def tears(c, x, y, s, t, face=0.0):
    """two little tear drops running from the eyes of an actor standing at x,y"""
    for dx in (-36, 36):
        ph = (t * .9 + (dx > 0) * .5) % 1
        circ(c, x + (dx + face * 40) * s, y + (-405 + 90 * ph) * s, 9 * s, '#8ED0F4', 2)

def haystack(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-200, 0); p.cubicTo(-190, -230, 190, -230, 200, 0); p.close(); shape(c, p, '#E8C25A', 5)
    r = random.Random(5)
    for k in range(26):
        a, b = r.uniform(-170, 170), r.uniform(-160, -10); c.drawLine(a, b, a + r.uniform(-30, 30), b + r.uniform(10, 30), ink(2.5, '#B8902A'))
    c.restore()

def cat(c, x, y, s=1.0, t=0.0, walk=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, lx in enumerate((-40, -20, 20, 40)): c.drawLine(lx, -30, lx + (10 * math.sin(t * 14 + k * 2) if walk else 0), 0, ink(7))
    oval(c, -60, -70, 60, -20, '#8A8A90', 4)
    q = skia.Path(); q.moveTo(-58, -50); q.cubicTo(-110, -60, -100, -130, -80, -140 + 8 * math.sin(t * 3)); c.drawPath(q, ink(10, '#8A8A90')); c.drawPath(q, ink(2))
    circ(c, 66, -86, 34, '#8A8A90', 4); poly(c, [(44, -110), (50, -140), (66, -116)], '#8A8A90', 3); poly(c, [(72, -116), (88, -140), (94, -108)], '#8A8A90', 3)
    circ(c, 58, -90, 4, INK, 0.1); circ(c, 80, -90, 4, INK, 0.1); c.drawLine(98, -80, 120, -84, ink(2)); c.drawLine(98, -76, 120, -72, ink(2))
    c.restore()

def royal_chair(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -120, -560, 120, -200, '#B3262A', 5, r=40); rect(c, -150, -230, 150, -170, '#C9A227', 5, r=10)
    for lx in (-130, 130): rect(c, lx - 12, -170, lx + 12, 0, '#C9A227', 4)
    circ(c, 0, -560, 30, '#C9A227', 4); c.restore()

def haveli(c, x, y, s=1.0, t=0.0, lit=False):
    """the seth's big haveli, x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -400, -440, 400, 0, '#F2D8A0', 5); rect(c, -430, -470, 430, -430, '#D98A4A', 5)
    for dx in (-300, 0, 300):
        q = skia.Path(); q.moveTo(dx - 80, -470); q.cubicTo(dx - 80, -580, dx + 80, -580, dx + 80, -470); q.close(); shape(c, q, '#F7E4B8', 5)
        c.drawLine(dx, -560, dx, -610, ink(5)); circ(c, dx, -614, 8, '#C9A227', 3)
    for row, yy in enumerate((-380, -200)):
        for dx in (-300, -150, 150, 300):
            w = skia.Path(); w.moveTo(dx - 40, yy + 110); w.lineTo(dx - 40, yy + 30); w.quadTo(dx, yy - 20, dx + 40, yy + 30); w.lineTo(dx + 40, yy + 110); w.close()
            shape(c, w, '#FFD86A' if lit else '#5A7A9A', 4)
            if lit: c.drawCircle(dx, yy + 60, 70, fp('#FFD86A', 60, blur=30))
    d = skia.Path(); d.moveTo(-70, 0); d.lineTo(-70, -170); d.quadTo(0, -250, 70, -170); d.lineTo(70, 0); d.close(); shape(c, d, '#7A3E1E', 5)
    c.restore()

def hill(c, t=0.0, night=True):
    """slope from the haveli (top right) down to the village (bottom left); slope_y(x) gives the ground"""
    if night: _grad(c, '#0E1838', '#3A4A78', 0, 900); _stars(c, t); _moon(c, 260, 150)
    else: _grad(c, '#A8D8EA', '#F6EBD0', 0, 900)
    haveli(c, 1660, slope_y(1660) + 20, .55, t, lit=night)
    poly(c, [(0, slope_y(0)), (1920, slope_y(1920)), (1920, 1080), (0, 1080)], '#4E7A5A' if night else '#7EB86A', 5)
    r = random.Random(8)
    for k in range(70):
        x = r.uniform(0, 1920); yy = slope_y(x) + r.uniform(20, 300); c.drawCircle(x, yy, r.uniform(2, 4), fp('#EAF4FF', 200))   # frost
    if night: _mist(c, t, 900, 30)

def slope_y(x): return 960 - 470 * x / 1920

def razai_ball(c, x, y, r, t=0.0, rot=0.0, n=10):
    """a ball of rolled-up quilts, x,y = centre; rot in degrees"""
    c.save(); c.translate(x, y); c.rotate(rot)
    for k in range(n):
        rr = r * (1 - k * .085); circ(c, 0, 0, rr, QUILT_COLS[k % 10], 4)
    q = skia.Path(); q.moveTo(0, 0)
    for k in range(60): a = k * .32; d = r * k / 60; q.lineTo(d * math.cos(a), d * math.sin(a))
    c.drawPath(q, ink(2.5, INK, 110))
    rect(c, r * .45, -18, r * .8, 18, '#C8B89A', 3)   # a patch, so the roll is visible
    c.restore()

def wrapped(c, x, y, s, spec, t, n=10, **kw):
    """an actor wrapped in n quilts: a big ball with only the head poking out; y = ground"""
    actor(c, x, y, s, spec, t, **kw)
    if n <= 0: return
    r = (125 + 11 * n) * s; razai_ball(c, x, y - r, r, t, rot=6 * math.sin(t * 2), n=n)
    c.save(); c.clipRect(skia.Rect(x - 260 * s, y - 760 * s, x + 260 * s, y - 330 * s)); actor(c, x, y, s, spec, t, **kw); c.restore()

def aangan_night(c, t=0.0):
    """Ramu's courtyard on a winter night: mud wall, little hut, stars, mist"""
    _grad(c, '#0E1838', '#2E3E6A', 0, 780); _stars(c, t); _moon(c)
    rect(c, 0, 470, 1920, 780, '#9A7650', 5)
    rect(c, 1320, 330, 1820, 780, '#B8915E', 5); poly(c, [(1280, 350), (1570, 190), (1860, 350)], '#8A6A3A', 5)
    rect(c, 1520, 560, 1620, 780, '#4A2E16', 4)
    for k in range(10): c.drawLine(1300 + k * 56, 345, 1330 + k * 56, 210 + abs(k - 5) * 20, ink(2, '#6A4A22', 120))
    rect(c, 0, 760, 1920, 1080, '#7A6244', 0)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 50)); _mist(c, t)

def hut_night(c, t=0.0):
    house_inside(c, t, rich=False); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 120))
    c.drawCircle(1600, 700, 170, fp('#FFC85A', 70, blur=40)); rect(c, 1585, 670, 1615, 730, '#F2E6CC', 3); circ(c, 1600, 658, 10, '#FFC85A', 2)

def haveli_inside(c, t=0.0):
    """rich room at night with a big window looking down at the village and a glowing alav"""
    house_inside(c, t, rich=True)
    rect(c, 1260, 200, 1780, 620, '#0E1838', 6, r=20)
    c.save(); c.clipRect(skia.Rect(1263, 203, 1777, 617))
    for k in range(14): c.drawCircle(1280 + k * 37, 260 + (k * 53) % 90, 3, fp('#FFFBE0', 200))
    for x in (1340, 1480, 1700): rect(c, x - 40, 520, x + 40, 620, '#3A3050', 3); poly(c, [(x - 50, 525), (x, 480), (x + 50, 525)], '#2A2440', 3)
    c.drawCircle(1580, 590, 70, fp('#FFB44A', 140 + 40 * math.sin(t * 8), blur=24)); circ(c, 1580, 595, 14, '#F2A33A', 2)
    c.restore(); c.drawLine(1520, 200, 1520, 620, ink(6, '#C9A227')); c.drawLine(1260, 410, 1780, 410, ink(6, '#C9A227'))
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 60))

def haveli_front(c, t=0.0, night=True):
    if night: _grad(c, '#0E1838', '#3A4A78', 0, 780); _stars(c, t); _moon(c, 300, 140)
    else: _grad(c, '#A8D8EA', '#F6EBD0', 0, 780)
    haveli(c, 960, 780, 1.05, t, lit=night)
    rect(c, 0, 760, 1920, 1080, '#8A7A5A' if night else '#C8A86A', 0)
    if night: _mist(c, t, 780, 28)

def godown(c, t=0.0):
    """the seth's store with doors wide open, quilts piled inside (morning)"""
    _grad(c, '#F7D8A8', '#F6EBD0', 0, 770); c.drawCircle(300, 200, 90, fp('#FFE08A', 255)); circ(c, 300, 200, 90, '#FFE08A', 4)
    rect(c, 1000, 260, 1900, 770, '#E2B77E', 5); rect(c, 980, 230, 1920, 280, '#B3262A', 5)
    rect(c, 1120, 380, 1780, 770, '#5A3A1E', 5)
    for k, x in enumerate((1220, 1450, 1680)): razai_stack(c, x, 770, .85, 6, k0=k * 3)
    rect(c, 1060, 380, 1120, 770, '#8A5A30', 4); rect(c, 1780, 380, 1840, 770, '#8A5A30', 4)
    rect(c, 0, 760, 1920, 1080, '#C8A86A', 0)

def chaupal_night(c, t=0.0):
    """village square at night: big peepal tree, stone platform"""
    _grad(c, '#0E1838', '#2E3E6A', 0, 780); _stars(c, t); _moon(c, 1700, 140)
    for i, x in enumerate((200, 1720)):
        rect(c, x - 120, 540, x + 120, 780, '#7A6244', 5); poly(c, [(x - 150, 550), (x, 430), (x + 150, 550)], '#5A4A2E', 5)
        rect(c, x - 26, 680, x + 26, 780, '#FFC85A', 3)
    circ(c, 960, 300, 260, '#2E5A3A', 5); circ(c, 760, 360, 170, '#3A6A44', 5); circ(c, 1160, 360, 170, '#3A6A44', 5)
    rect(c, 930, 420, 990, 780, '#5A3A1E', 4); rect(c, 700, 700, 1220, 780, '#9A9AA0', 5, r=10)
    rect(c, 0, 770, 1920, 1080, '#6E5A40', 0); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 40))


# ---------------------------------------------------------------- पैसों का पेड़? (Short, 2026-12-06): growing mango tree, buried coin, lota
def mound(c, x, y, s=1.0, coin=False, t=0.0):
    """a little heap of soil (something sown), coin glinting if coin=True"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-90, 0); p.cubicTo(-70, -60, 70, -60, 90, 0); p.close(); shape(c, p, '#8A5A30', 4)
    if coin:
        circ(c, 10, -38, 16, '#F2C84A', 3); c.drawCircle(16, -44, 10 + 4 * math.sin(t * 6), fp('#FFFBE0', 160, blur=6))
    c.restore()

def mango(c, x, y, s=1.0):
    oval(c, x - 22 * s, y - 16 * s, x + 22 * s, y + 16 * s, '#F2B23A', 3); c.drawLine(x, y - 16 * s, x + 4 * s, y - 26 * s, ink(3, '#5A3A1E'))

def mango_tree(c, x, y, g=1.0, t=0.0, fruit=False):
    """g: 0 nothing, 0.05-0.2 sprout, 1 full tree; y = ground"""
    if g <= 0.01: return
    if g < .22:
        h = 40 + 260 * g
        c.drawLine(x, y, x, y - h, ink(7, '#4A8A3A'))
        for d in (-1, 1):
            p = skia.Path(); p.moveTo(x, y - h); p.quadTo(x + d * 50, y - h - 40, x + d * 80, y - h + 10); p.quadTo(x + d * 40, y - h + 10, x, y - h); shape(c, p, '#6EBB4A', 3)
        return
    k = (g - .22) / .78; s = .35 + .65 * k
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-45, 0); p.lineTo(-30, -330); p.lineTo(30, -330); p.lineTo(45, 0); p.close(); shape(c, p, '#7A5A3A', 5)
    for (cx, cy, r) in ((-160, -400, 150), (160, -400, 150), (0, -520, 190), (-90, -330, 110), (100, -330, 110)): circ(c, cx, cy, r, '#3E8A44', 5)
    if fruit:
        for (mx, my) in ((-170, -380), (-60, -300), (60, -430), (170, -360), (-120, -500), (110, -540), (10, -340), (-20, -600)): mango(c, mx, my, 1.5)
    c.restore()

def lota(c, x, y, s=1.0, t=0.0, pour=False):
    """brass lota held at x,y (centre); pour tips it and drips water"""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-35 if pour else 0)
    circ(c, 0, 0, 44, '#D9A520', 4); rect(c, -22, -64, 22, -36, '#D9A520', 4); oval(c, -30, -72, 30, -58, '#E8C050', 3)
    c.restore()
    if pour:
        for k in range(5):
            ph = (t * 2 + k / 5) % 1; circ(c, x - 50 * s, y - 20 * s + 160 * s * ph, 7 * s, '#8ED0F4', 1.5)

def mango_basket(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for (mx, my) in ((-60, -70), (0, -80), (60, -70), (-30, -100), (30, -100)): mango(c, mx, my, 1.6)
    p = skia.Path(); p.moveTo(-110, -70); p.lineTo(110, -70); p.lineTo(80, 0); p.lineTo(-80, 0); p.close(); shape(c, p, '#B8863E', 4)
    for k in range(4): c.drawLine(-95 + k * 60, -64, -70 + k * 48, -4, ink(2.5, '#7A5A2A'))
    c.restore()

def coins_out(c, x, y, s=1.0, n=7):
    for k in range(n): oval(c, x + (-60 + k * 20) * s, y - (8 + (k % 3) * 14) * s, x + (-28 + k * 20) * s, y + (8 - (k % 3) * 14) * s, '#F2C84A', 2.5)


# ---------------------------------------------------------------- जादुई पतंग और लालची सेठ (2026-12-07): kites, golden thread, maidan, flying seth
BHOLU = dict(BOY, **_c('#2AA8A0'), patches=True)
GUDIYA = dict(GIRL, **_c('#9A5AC8'), jama='#C08AE0')
DHANIRAM = dict(SETH, **_c('#E8602A'), pagdi='#3A7EC8', pagdi_band='#F2C84A', sash='#3A7EC8')
DADI_NOSPECS = dict(DADI, glasses=False)
KITE_BABA = dict(BABA)
AMMA = dict(DADI, **_c('#B8B0A0'), jama='#C8C0B0', sash='#8A8070', hat_col='#D8D0C0', glasses=False)
KAMLA = dict(WOMAN)
KITE_COLS = ('#D94F4A', '#F2C84A', '#5AA84A', '#3A7EC8', '#E05A8E', '#E8602A', '#9A5AC8', '#2AA8A0')

def kite(c, x, y, s=1.0, t=0.0, col='#D94F4A', paper=False, glow=False, rot=0.0, tail=True):
    """a patang (diamond kite); x,y = centre; paper=True: home-made newspaper kite; glow=True: magic sparkle"""
    c.save(); c.translate(x, y); c.rotate(rot + 6 * math.sin(t * 2.3 + x * .01)); c.scale(s, s)
    if glow: c.drawCircle(0, 0, 190, fp('#FFE08A', 90 + 40 * math.sin(t * 4), blur=40))
    if tail:
        q = skia.Path(); q.moveTo(0, 120)
        for k in range(1, 7): q.lineTo(14 * math.sin(t * 5 + k), 120 + k * 28)
        c.drawPath(q, ink(3))
        for k in (2, 4, 6): poly(c, [(-16 + 14 * math.sin(t * 5 + k), 120 + k * 28 - 8), (16 + 14 * math.sin(t * 5 + k), 120 + k * 28 + 8),
                                     (16 + 14 * math.sin(t * 5 + k), 120 + k * 28 - 8), (-16 + 14 * math.sin(t * 5 + k), 120 + k * 28 + 8)], '#F2C84A' if glow else col, 2)
    body = [(0, -120), (90, 0), (0, 120), (-90, 0)]
    poly(c, body, '#EDE8DA' if paper else col, 5)
    if paper:
        for k in range(9):
            yy = -80 + k * 20; half = 90 * (1 - abs(yy) / 120) - 12
            if half > 8: c.drawLine(-half, yy, half, yy, ink(3, '#8A8A90', 150))
        rect(c, -26, -50, 26, -14, '#B8B8C0', 2)
    else:
        poly(c, [(0, -120), (90, 0), (0, 0)], '#FFF3C4', 3); poly(c, [(0, 120), (-90, 0), (0, 0)], '#FFF3C4', 3); circ(c, 0, 0, 22, '#FFFFFF', 3)
    c.drawLine(0, -120, 0, 120, ink(4, '#7A5A3A')); p = skia.Path(); p.moveTo(-90, 0); p.quadTo(0, -60, 90, 0); c.drawPath(p, ink(4, '#7A5A3A'))
    if glow:
        for k in range(5):
            a = t * 2 + k * 1.25; r_ = 140 + 20 * math.sin(t * 3 + k); sx, sy = r_ * math.cos(a), r_ * math.sin(a)
            c.drawLine(sx - 10, sy, sx + 10, sy, ink(3, '#FFF6C8')); c.drawLine(sx, sy - 10, sx, sy + 10, ink(3, '#FFF6C8'))
    c.restore()

def kite_string(c, x0, y0, x1, y1, gold=False, sag=60):
    p = skia.Path(); p.moveTo(x0, y0); p.quadTo((x0 + x1) / 2, max(y0, y1) + sag, x1, y1)
    if gold: c.drawPath(p, fp('#FFE08A', 0)); c.drawPath(p, ink(9, '#FFE08A', 90)); c.drawPath(p, ink(4, '#E8B020'))
    else: c.drawPath(p, ink(2.5, '#F7F4EC'))

def charkhi(c, x, y, s=1.0, t=0.0, gold=True):
    """kite-string spool (चरखी); x,y = centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if gold: c.drawCircle(0, 0, 90, fp('#FFE08A', 80 + 30 * math.sin(t * 4), blur=30))
    c.drawLine(0, 40, 0, 110, ink(10, '#7A5A3A'))
    rect(c, -50, -40, 50, 40, '#E8B020' if gold else '#F2F0E8', 4, r=8)
    for k in range(5): c.drawLine(-46, -30 + k * 15, 46, -30 + k * 15, ink(2, '#B8860B' if gold else '#C8C0B0'))
    for sx in (-1, 1): rect(c, sx * 50 - 10, -60, sx * 50 + 10, 60, '#8A5A30', 4, r=5)
    c.restore()

def sky_kites(c, t, n=9, y0=80, y1=380, seed=4, s=.45):
    r = random.Random(seed)
    for k in range(n):
        x = r.uniform(80, 1840) + 20 * math.sin(t * .8 + k); y = r.uniform(y0, y1) + 12 * math.sin(t * 1.3 + k)
        kite(c, x, y, s * r.uniform(.7, 1.1), t, KITE_COLS[k % 8])

def cloud(c, x, y, s=1.0, col='#FFFFFF', a=255):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path()
    for (cx, cy, r) in ((-110, 10, 70), (-40, -30, 90), (50, -20, 80), (120, 15, 60), (0, 25, 70)): p.addCircle(cx, cy, r)
    p = skia.Op(p, skia.Path(), skia.PathOp.kUnion_PathOp)
    c.drawPath(p, fp(col, a)); c.drawPath(p, ink(4, INK, a * .6)); c.restore()

def peepal(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -45, -460, 45, 0, '#6A4A2A', 5)
    for (cx, cy, r) in ((-170, -480, 170), (170, -490, 170), (0, -640, 200), (-60, -420, 130), (90, -420, 130)): circ(c, cx, cy, r, '#4E8E44', 5)
    for k in range(10): r_ = random.Random(k); circ(c, r_.uniform(-260, 260), r_.uniform(-720, -380), 18, '#6EB25A', 2.5)
    c.restore()

def maidan(c, t=0.0, kites=True):
    """open field (खुला मैदान): sky with kites, peepal tree at left, far fields"""
    _grad(c, '#8FD0F0', '#F4F0DC', 0, 760); circ(c, 1700, 140, 70, '#FFE08A', 4)
    cloud(c, 600, 160, .7); cloud(c, 1250, 110, .55)
    if kites: sky_kites(c, t, 6, 90, 330, seed=11)
    poly(c, [(0, 640), (600, 600), (1300, 630), (1920, 590), (1920, 770), (0, 770)], '#8EC46A', 4)
    peepal(c, 300, 770, 1.0)
    rect(c, 0, 760, 1920, 1080, '#A8C86A', 0)
    for k in range(40): r_ = random.Random(k + 50); x_ = r_.uniform(0, 1920); y_ = r_.uniform(790, 1060); c.drawLine(x_, y_, x_ + 6, y_ - 22, ink(3, '#6E9A3A'))

def kite_shop(c, t=0.0):
    """the seth's kite shop: stall with rows of kites hanging"""
    _grad(c, '#9FD3E6', '#F6EBD0', 0, 770)
    rect(c, 820, 300, 1900, 770, '#E2B77E', 5)
    p = skia.Path(); p.moveTo(780, 310); p.lineTo(1940, 310); p.lineTo(1900, 230); p.lineTo(820, 230); p.close(); shape(c, p, '#D94F4A', 5)
    for k in range(8): rect(c, 830 + k * 135, 230, 830 + k * 135 + 66, 310, '#FFF3C4', 0)
    rect(c, 900, 370, 1840, 640, '#7A4A22', 5)
    for row in range(2):
        for k in range(6): kite(c, 990 + k * 150, 440 + row * 130, .42, 0.0, KITE_COLS[(k + row * 3) % 8], tail=False)
    rect(c, 860, 620, 1880, 700, '#B8763E', 5); rect(c, 860, 700, 1880, 770, '#8A5A30', 5)
    for k in range(5): charkhi(c, 960 + k * 200, 590, .5, t, gold=False)
    rect(c, 0, 760, 1920, 1080, '#D8B47E', 0)

def hut_yard(c, t=0.0, night=False, hay=True, peg=True):
    """Bholu's aangan: little thatched hut with a peg (खूँटी) on the wall, a haystack, neem tree"""
    if night: _grad(c, '#0E1838', '#2E3E6A', 0, 780); _stars(c, t); _moon(c, 300, 140)
    else: _grad(c, '#9FD3E6', '#F4E6C8', 0, 770); circ(c, 300, 160, 70, '#FFE08A', 4)
    circ(c, 1700, 330, 170, '#5E8B3D', 5); circ(c, 1820, 290, 130, '#6E9B4A', 5); rect(c, 1730, 420, 1790, 770, '#7A5A3A', 4)
    rect(c, 700, 420, 1300, 770, '#C89A64', 5); poly(c, [(650, 440), (1000, 250), (1350, 440)], '#B8863E', 5)
    for k in range(12): c.drawLine(680 + k * 56, 432, 720 + k * 46, 290 + abs(k - 6) * 14, ink(2, '#8A6A2A', 120))
    rect(c, 940, 580, 1060, 770, '#5A3A1E', 4)
    if peg: rect(c, 1140, 520, 1180, 535, '#5A3A1E', 3)
    rect(c, 0, 760, 1920, 1080, '#C8A86A', 0)
    if night: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 70))

def kuan(c, x, y, s=1.0):
    """village well with a pulley frame; x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -170, -150, 170, 0, '#B8B0A0', 5, r=10)
    for k in range(4): c.drawLine(-170, -120 + k * 32, 170, -120 + k * 32, ink(2.5, INK, 90))
    oval(c, -170, -175, 170, -125, '#3A3050', 5)
    for sx in (-1, 1): rect(c, sx * 150 - 12, -420, sx * 150 + 12, -150, '#7A5A3A', 4)
    rect(c, -170, -440, 170, -410, '#7A5A3A', 4); circ(c, 0, -400, 26, '#8A8A90', 4)
    c.restore()

def balti(c, x, y, s=1.0, water=True, moon=False, t=0.0):
    """a bucket; x,y = bottom centre; moon=True shows the moon's reflection in the water"""
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-70, -130), (70, -130), (55, 0), (-55, 0)], '#8A9AA8', 5)
    p = skia.Path(); p.moveTo(-70, -130); p.quadTo(0, -230, 70, -130); c.drawPath(p, ink(5))
    oval(c, -70, -146, 70, -114, '#3A6A98' if water else '#5A6A78', 4)
    if moon:
        c.drawCircle(0, -130, 40, fp('#FFF6C8', 120 + 40 * math.sin(t * 3), blur=14)); oval(c, -26, -140, 26, -120, '#FFF6C8', 2)
    c.restore()

def chashma(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1): circ(c, sx * 32, 0, 26, '#CFE8F4', 5)
    c.drawLine(-8, -4, 8, -4, ink(5)); c.drawLine(-58, -4, -80, -14, ink(5)); c.drawLine(58, -4, 80, -14, ink(5)); c.restore()

def topi(c, x, y, s=1.0, col='#F2F0E8'):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-70, 20); p.lineTo(-60, -30); p.quadTo(0, -60, 60, -30); p.lineTo(70, 20); p.close(); shape(c, p, col, 4)
    c.restore()

def laddoo_plate(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); oval(c, -120, -24, 120, 24, '#D8D8DE', 4)
    for (lx, ly) in ((-60, -30), (0, -34), (60, -30), (-30, -64), (30, -64), (0, -94)): circ(c, lx, ly, 30, '#E0A040', 3); c.drawCircle(lx - 8, ly - 8, 4, fp('#FFF6C8', 200))
    c.restore()

def akhbar(c, x, y, s=1.0, rot=0.0):
    """an old newspaper sheet"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rect(c, -110, -75, 110, 75, '#EDE8DA', 4)
    rect(c, -90, -58, 0, -20, '#B8B8C0', 2)
    for k in range(6): c.drawLine(10, -55 + k * 12, 92, -55 + k * 12, ink(3, '#8A8A90', 150))
    for k in range(5): c.drawLine(-90, -5 + k * 14, 92, -5 + k * 14, ink(3, '#8A8A90', 150))
    c.restore()

def hay_on(c, x, y, s, t=0.0):
    """straw stuck on an actor's head/moustache (x,y = feet), plus one straw on the nose"""
    r = random.Random(9)
    for k in range(14):
        a, b = x + r.uniform(-110, 110) * s, y + r.uniform(-560, -470) * s
        c.drawLine(a, b, a + r.uniform(-34, 34) * s, b + r.uniform(-20, 20) * s, ink(5 * s, '#E8C25A'))
    c.drawLine(x - 10 * s, y - 418 * s, x + 50 * s, y - 440 * s, ink(6 * s, '#E8C25A'))

def flyer(c, x, y, s, spec, t, kx=None, ky=None, gold=True, **kw):
    """an actor hanging in the air from a kite string: both hands up, legs kicking; x,y = feet"""
    kw.setdefault('arms', ('hat', 'hat')); kw.setdefault('eyes', 'wide'); kw.setdefault('mouth', 'o')
    sway = 18 * math.sin(t * 2.4)
    actor(c, x + sway, y, s, spec, t, walk=True, phase=0, **kw)
    hx_, hy_ = x + sway, y - 490 * s
    if kx is not None: kite_string(c, hx_, hy_, kx, ky, gold=gold, sag=-20)
    return hx_, hy_

def sky_over(c, t=0.0, below='fields', scroll=0.0):
    """high in the sky, looking down: fields or a pond far below scroll past (scroll in px)"""
    _grad(c, '#7EC6EE', '#D8EEF8', 0, 1080)
    for k in range(5): cloud(c, (k * 520 - scroll * .5) % 2400 - 240, 140 + (k % 3) * 120, .6 + (k % 2) * .2, a=230)
    g = 760
    poly(c, [(0, g), (1920, g - 30), (1920, 1080), (0, 1080)], '#8EC46A', 4)
    for k in range(10):
        x0 = (k * 300 - scroll) % 3000 - 300
        if below == 'fields': rect(c, x0, g + 40 + (k % 2) * 90, x0 + 240, g + 120 + (k % 2) * 90, ('#C8D85A', '#7EB84A', '#E8C25A')[k % 3], 3)
    if below == 'pond':
        px = 960 - scroll * .2; oval(c, px - 420, g + 60, px + 420, g + 260, '#4A9AC8', 4)


# ---------------------------------------------------------------- लालची चायवाला (2026-12-08): chai tapri, kettles, masala, mela contest + golden fish (Short)
KALLU = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#C8502A'), hair='slick', hair_col='#1E1610', moustache=True,
             dhoti='#F2EEE2', sash='#F2C84A')
RAMDIN = dict(OLD_MAN, **_c('#A89C88'), dhoti='#D8D0C0', patches=True, thin=True)
SHARDA = dict(DADI, sash='#D94F4A')
CHINTU = dict(BOY, **_c('#E8A020'))
MINI = dict(GIRL, **_c('#3A8E6E'), jama='#5AB08E')
CHAI_COL = '#C8915A'

def ketli(c, x, y, s=1.0, t=0.0, silver=False, steam=True):
    """tea kettle, x,y = bottom centre (about 190*s tall). silver=True: the shiny prize kettle"""
    body, dark = ('#E6EAF0', '#B8C0CA') if silver else ('#8A8E96', '#5E626A')
    c.save(); c.translate(x, y); c.scale(s, s)
    if silver: c.drawCircle(0, -100, 170, fp('#FFFFFF', 70 + 40 * math.sin(t * 4), blur=36))
    sp = skia.Path(); sp.moveTo(70, -70); sp.cubicTo(130, -80, 150, -130, 170, -170); sp.lineTo(150, -176); sp.cubicTo(130, -140, 110, -110, 62, -110); sp.close(); shape(c, sp, body, 4)
    p = skia.Path(); p.moveTo(-100, 0); p.cubicTo(-120, -130, -60, -160, 0, -160); p.cubicTo(60, -160, 120, -130, 100, 0); p.close(); shape(c, p, body, 5)
    oval(c, -50, -176, 50, -150, dark, 4); circ(c, 0, -184, 12, dark, 3)
    hp = skia.Path(); hp.moveTo(-80, -130); hp.cubicTo(-80, -240, 80, -240, 80, -130); c.drawPath(hp, ink(9, INK)); c.drawPath(hp, ink(5, dark))
    if silver:
        for k in range(3): c.drawLine(-60 + k * 14, -120 + k * 8, -40 + k * 14, -40, ink(5, '#FFFFFF', 200))
    c.restore()
    if steam:
        for k in range(2):
            ph = (t * .7 + k * .5) % 1; sx = x + 165 * s
            q = skia.Path(); q.moveTo(sx, y - 180 * s); q.cubicTo(sx - 20 * s, y - (210 + 50 * ph) * s, sx + 20 * s, y - (240 + 50 * ph) * s, sx, y - (270 + 70 * ph) * s)
            c.drawPath(q, ink(6 * s, '#FFFFFF', 170 * (1 - ph)))

def bhagona(c, x, y, s=1.0, t=0.0, col=CHAI_COL, boil=True, red=False):
    """big open pan of chai, x,y = bottom centre (about 150*s tall); red=True: the too-spicy chai"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -140, -150, 140, 0, '#9AA2AA', 5, r=14); c.drawLine(-140, -120, 140, -120, ink(3, '#5A626A'))
    oval(c, -140, -170, 140, -130, '#D94A2A' if red else col, 5)
    for hx_ in (-1, 1): rect(c, hx_ * 140 - (30 if hx_ > 0 else 0) + (0 if hx_ > 0 else -0), -110, hx_ * 140 + (30 if hx_ > 0 else 0), -94, '#5A626A', 3, r=6) if False else rect(c, min(hx_ * 140, hx_ * 172), -112, max(hx_ * 140, hx_ * 172), -96, '#5A626A', 3, r=6)
    if boil:
        for k in range(4):
            ph = (t * 1.3 + k * .27) % 1; bx = -90 + k * 60
            circ(c, bx, -150 - 8 * ph, 8 + 6 * ph, '#E8B888' if not red else '#F27A4A', 2)
    c.restore()
    for k in range(3):
        ph = (t * .6 + k * .33) % 1; sx = x - 60 * s + k * 60 * s
        q = skia.Path(); q.moveTo(sx, y - 175 * s); q.cubicTo(sx - 24 * s, y - (220 + 60 * ph) * s, sx + 24 * s, y - (250 + 60 * ph) * s, sx, y - (300 + 80 * ph) * s)
        c.drawPath(q, ink(7 * s, '#FFFFFF' if not red else '#FFC8B0', 170 * (1 - ph)))

def stove(c, x, y, s=1.0, t=0.0):
    """small clay chulha without a tawa, top at y - 150*s (put a ketli/bhagona on it at y - 150*s)"""
    chulha(c, x, y, s, t, tawa=False)

def bench(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -200, -110, 200, -84, '#9A6A3A', 4, r=4)
    for lx in (-170, 150): rect(c, lx, -84, lx + 20, 0, '#7A4A22', 3)
    c.restore()

def tapri(c, t=0.0, rate=None, empty=False):
    """Kallu's chai tapri on the village chauraha (stall at right, bench at left). Kallu stands at ~x 1500 behind
    the counter: draw him, then tapri_front(c, t) so the counter hides his legs."""
    village(c, t)
    rect(c, 1080, 360, 1880, 770, '#D8B07A', 5)
    p = skia.Path(); p.moveTo(1040, 370); p.lineTo(1920, 370); p.lineTo(1880, 290); p.lineTo(1080, 290); p.close(); shape(c, p, '#3A8E6E', 5)
    for k in range(8): rect(c, 1090 + k * 100, 290, 1140 + k * 100, 370, '#F7F2E6', 0.1)
    rect(c, 1120, 420, 1360, 600, '#7A4A22', 4)
    for k in range(3):
        for j in range(2): kulhad(c, 1160 + k * 80, 500 + j * 90, .7, steam=False)
    from doc import text as dtext, SERIF
    rect(c, 1420, 310, 1820, 360, '#F2C84A', 3, r=6); dtext(c, 'कल्लू की चाय', 1620, 349, 42, SERIF, '#7A1E12', 'center', 255, wght=700)
    if rate: sign_board(c, 1640, 470, rate, s=.75)
    bench(c, 560, 1000, 1.0)

def tapri_front(c, t=0.0):
    rect(c, 1180, 760, 1880, 960, '#8A5A30', 5, r=8); rect(c, 1160, 740, 1900, 776, '#C9A227', 4, r=6)
    stove(c, 1260, 740, .55, t); ketli(c, 1260, 740 - 82, .55, t)
    for k in range(3): kulhad(c, 1680 + k * 70, 740, .7, t, steam=(k % 2 == 0))

def makkhi(c, x, y, t, k=0):
    """a buzzing fly (empty shop joke)"""
    fx, fy = x + 60 * math.sin(t * 3.1 + k), y + 30 * math.sin(t * 4.7 + k * 2)
    for d in (-1, 1): oval(c, fx + d * 4 - 10, fy - 22 + 4 * math.sin(t * 40), fx + d * 4 + 10, fy - 4, '#E8F4FA', 2)
    circ(c, fx, fy, 8, '#2A2A30', 2)

def smoke_ears(c, x, y, s, t, face=0.0):
    """comic steam puffs from both ears of an actor standing at x,y"""
    hx_, hy_ = x + face * 30 * s, y - 419 * s
    for d in (-1, 1):
        for k in range(3):
            ph = (t * 1.4 + k * .33) % 1
            c.drawCircle(hx_ + d * (110 + 90 * ph) * s, hy_ - (10 + 80 * ph) * s, (16 + 26 * ph) * s, fp('#F4F4F4', 230 * (1 - ph)))
            c.drawCircle(hx_ + d * (110 + 90 * ph) * s, hy_ - (10 + 80 * ph) * s, (16 + 26 * ph) * s, ink(3 * s, '#9A9A9A', 200 * (1 - ph)))

def red_face(c, x, y, s, a=1.0, face=0.0):
    c.drawCircle(x + face * 30 * s, y - 419 * s, 100 * s, fp('#FF3A2A', 90 * a))

def sneeze_burst(c, x, y, s, t, t0):
    """'aak-chheen!' burst lines around the head, for ~0.8 s after t0"""
    k = (t - t0) / .8
    if not 0 <= k <= 1: return
    hx_, hy_ = x, y - 419 * s
    for i in range(12):
        a = i * math.pi / 6; r0, r1 = (130 + 60 * k) * s, (190 + 120 * k) * s
        c.drawLine(hx_ + r0 * math.cos(a), hy_ + r0 * math.sin(a), hx_ + r1 * math.cos(a), hy_ + r1 * math.sin(a), ink(7 * s, '#F2C84A', 255 * (1 - k)))

def adrak(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for (ax, ay, w) in ((-20, 0, 40), (16, -10, 30), (34, 10, 26)): oval(c, ax - w, ay - 16, ax + w, ay + 16, '#D8B06A', 3)
    c.restore()

def mirchi(c, x, y, s=1.0, col='#D93A2A', rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = skia.Path(); p.moveTo(-40, -8); p.cubicTo(0, -16, 30, -6, 50, 14); p.cubicTo(20, 8, -10, 10, -40, 8); p.close(); shape(c, p, col, 3)
    rect(c, -52, -6, -38, 6, '#3A8E3A', 2, r=3); c.restore()

def elaichi(c, x, y, s=1.0): c.save(); c.translate(x, y); c.scale(s, s); oval(c, -14, -8, 14, 8, '#8EB45A', 2.5); c.restore()

def tulsi(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-20, 0); p.cubicTo(-10, -18, 10, -18, 20, 0); p.cubicTo(10, 14, -10, 14, -20, 0); p.close(); shape(c, p, '#4AA04A', 2.5); c.restore()

def sack(c, x, y, s=1.0, label='अदरक'):
    from doc import text as dtext, SERIF
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-90, 0); p.cubicTo(-110, -120, -70, -190, -40, -200); p.lineTo(40, -200); p.cubicTo(70, -190, 110, -120, 90, 0); p.close(); shape(c, p, '#C8A870', 5)
    c.drawLine(-44, -190, 44, -190, ink(6, '#8A6A3A')); dtext(c, label, 0, -70, 40, SERIF, '#5A3A1A', 'center', 255, wght=700)
    c.restore()

def masala_rain(c, x, y, t, t0, kind='adrak', n=7, dur=1.4):
    """masala falling into a pot at (x, y) between t0 and t0+dur"""
    if t < t0: return
    r = random.Random(hash(kind) % 97)
    for i in range(n):
        k = (t - t0 - i * dur / n / 2) / (dur / 2)
        if not 0 <= k <= 1: continue
        px, py = x + r.uniform(-60, 60), lerp(y - 360, y, k * k)
        if kind == 'adrak': adrak(c, px, py, .7)
        elif kind == 'elaichi': elaichi(c, px, py, 1.1)
        elif kind == 'tulsi': tulsi(c, px, py, 1.0)
        elif kind == 'kali': circ(c, px, py, 7, '#2A2018', 1.5)
        elif kind == 'lal': mirchi(c, px, py, .8, rot=r.uniform(-60, 60))
        elif kind == 'paani':
            c.drawCircle(px, py, 12, fp('#8ED0F4')); c.drawCircle(px, py, 12, ink(2, '#4A90C8'))

def dhol(c, x, y, s=1.0, t=0.0, beat=True):
    """dhol drum hanging at waist height, x,y = drum centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -90, -60, 90, 60, '#D94F4A', 5, r=30)
    for k in range(5): c.drawLine(-80 + k * 40, -56, -60 + k * 40, 56, ink(3, '#F2C84A'))
    oval(c, -110, -62, -70, 62, '#F2E6CC', 4); oval(c, 70, -62, 110, 62, '#F2E6CC', 4)
    if beat and int(t * 4) % 2:
        for k in range(3): c.drawLine(130, -40 + k * 40, 170, -50 + k * 50, ink(5, '#F2C84A'))
    c.restore()

def chai_table(c, x, y, s=1.0, label=None, col='#F2C84A'):
    """contest table with a cloth; y = ground, top at y - 260*s"""
    from doc import text as dtext, SERIF
    c.save(); c.translate(x, y); c.scale(s, s)
    for lx in (-200, 180): rect(c, lx, -260, lx + 20, 0, '#7A4A22', 3)
    rect(c, -240, -280, 240, -150, col, 5, r=6)
    for k in range(8): poly(c, [(-240 + k * 60, -150), (-210 + k * 60, -120), (-180 + k * 60, -150)], col, 3)
    if label: dtext(c, label, 0, -195, 44, SERIF, '#5A1A0A', 'center', 255, wght=700)
    c.restore()

def mud_wall(c, x0, x1, y, h=330):
    rect(c, x0, y - h, x1, y, '#C08A5A', 5)
    for k in range(int((x1 - x0) / 90)):
        for j in range(int(h / 60)):
            rect(c, x0 + 10 + k * 90 + (j % 2) * 40, y - h + 12 + j * 60, x0 + 70 + k * 90 + (j % 2) * 40, y - h + 50 + j * 60, '#B07A4A', 0.1)
    rect(c, x0 - 10, y - h - 16, x1 + 10, y - h + 6, '#9A6A3A', 4, r=6)

def dadi_aangan(c, t=0.0, night=False):
    """Sharda Dadi's courtyard: the hut, a clay chulha with the big kettle at right"""
    hut_yard(c, t, night=night, hay=False, peg=False)
    stove(c, 1450, 1000, .9, t); ketli(c, 1450, 1000 - 135, .9, t)

def gold_fish(c, x, y, s=1.0, t=0.0, talk=False, rot=0.0):
    """a big friendly golden fish with a face (Short), x,y = centre"""
    c.save(); c.translate(x, y); c.rotate(rot + 6 * math.sin(t * 5)); c.scale(s, s)
    c.drawCircle(0, 0, 130, fp('#FFE08A', 70, blur=30))
    tl = skia.Path(); tl.moveTo(60, 0); tl.lineTo(140, -60 + 10 * math.sin(t * 9)); tl.lineTo(120, 0); tl.lineTo(140, 60 + 10 * math.sin(t * 9)); tl.close(); shape(c, tl, '#F2A020', 4)
    oval(c, -100, -60, 80, 60, '#F2B830', 5)
    poly(c, [(-20, -56), (10, -96), (40, -54)], '#F2A020', 3)
    for k in range(3): c.drawArc(skia.Rect(-10 + k * 26, -30, 30 + k * 26, 30), -60, 120, False, ink(3, '#D88A10'))
    circ(c, -55, -14, 14, '#FFFFFF', 3); circ(c, -52, -14, 6, INK, 0.1)
    m = skia.Path()
    if talk and int(t * 9) % 2: m.addOval(skia.Rect(-96, 8, -76, 26))
    else: m.moveTo(-98, 12); m.quadTo(-86, 24, -74, 14)
    c.drawPath(m, ink(4))
    c.restore()

def lotus(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -60, -10, 60, 14, '#4A9A4A', 3)
    for k, a in enumerate((-50, -25, 0, 25, 50)):
        c.save(); c.rotate(a)
        p = skia.Path(); p.moveTo(0, 0); p.cubicTo(-22, -30, -14, -70, 0, -84); p.cubicTo(14, -70, 22, -30, 0, 0); p.close(); shape(c, p, '#F7A8C8' if k % 2 else '#FBC8DC', 2.5)
        c.restore()
    c.restore()


# ---------------------------------------------------------------- गाँव में बर्गर (2026-12-09): city seth, burger shop, Amma's thela, desi burger, stone buns, fog, party + Golu's laddoos (Short)
CHAMAN = dict(skin='#E0A878', skin_d='#C08858', suit='#2A4A8A', suit_d='#1A3266', shirt='#FFFFFF', tie='#D94F4A', hair='slick',
              hair_col='#1E1610', moustache=True, shades=True)
CHAMAN_NOSHADES = dict(CHAMAN, shades=False)
CHAMAN_SHIRT = dict(CHAMAN, suit='#FFFFFF', suit_d='#DCDCE4', shades=False)
CHAMAN_KURTA = dict(CHAMAN, **_c('#F2E6CC'), shades=False, jama='#F7EED8', sash='#E8B04A')
CHAMPA = dict(AMMA, sash='#E8602A', hat_col='#F2C89A')
TINKU = dict(BOY, **_c('#D94F4A'))
RANI = dict(GIRL, **_c('#F2B23A'), jama='#F7CC6A')
NANI = dict(DADI, sash='#9A5AC8')

def burger(c, x, y, s=1.0, desi=False, stone=False, rot=0.0, upto=9):
    """a burger, x,y = bottom centre (about 120*s tall). desi=True: makki roti + aloo tikki + green chutney;
    stone=True: a small, dark, hard 'bun' only (the failed one that bounces)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if stone:
        p = skia.Path(); p.moveTo(-60, 0); p.cubicTo(-64, -70, 64, -70, 60, 0); p.close(); shape(c, p, '#5A3418', 5)
        for (bx, by) in ((-24, -30), (10, -40), (30, -18)): c.drawLine(bx, by, bx + 10, by + 6, ink(3, '#2A1408'))
        c.restore(); return
    if desi:
        oval(c, -95, -26, 95, 4, '#F0C05A', 4)                                  # bottom makki roti
        if upto >= 2:
            oval(c, -88, -52, 88, -18, '#B8743A', 4)                             # aloo tikki
            for k in range(6): circ(c, -60 + k * 24, -46 + 6 * (k % 2), 6, '#8A4A1A', 0.1)
        if upto >= 4:
            p = skia.Path(); p.moveTo(-92, -54)
            for k in range(9): p.quadTo(-82 + k * 21, -40, -72 + k * 21, -56)
            p.lineTo(92, -60); p.lineTo(-92, -60); p.close(); shape(c, p, '#4AAE4A', 3)  # hari chutney
        if upto >= 3:
            circ(c, -36, -64, 14, '#D94F4A', 3); circ(c, 30, -64, 14, '#D94F4A', 3)   # tamatar
            oval(c, -10, -72, 22, -60, '#E8D0F0', 2.5)                            # pyaaz
        if upto >= 5:
            oval(c, -95, -98, 95, -66, '#F0C05A', 4)                              # top makki roti
            for (bx, by) in ((-50, -84), (0, -90), (46, -82), (-20, -76)): circ(c, bx, by, 6, '#C8902A', 0.1)
    else:
        p = skia.Path(); p.moveTo(-90, 0); p.lineTo(90, 0); p.quadTo(96, -28, 80, -30); p.lineTo(-80, -30); p.quadTo(-96, -28, -90, 0); p.close(); shape(c, p, '#E0A050', 4)
        rect(c, -96, -50, 96, -30, '#6A3A1E', 4, r=8)                             # patty
        p = skia.Path(); p.moveTo(-100, -52)
        for k in range(10): p.quadTo(-90 + k * 20, -36, -80 + k * 20, -54)
        p.lineTo(100, -56); p.close(); shape(c, p, '#7AC24A', 3)                  # lettuce
        poly(c, [(-90, -58), (90, -58), (70, -50), (-70, -50)], '#F2C84A', 3)    # cheese
        p = skia.Path(); p.moveTo(-90, -58); p.cubicTo(-90, -150, 90, -150, 90, -58); p.close(); shape(c, p, '#E0A050', 4)
        for (bx, by) in ((-40, -100), (0, -116), (40, -98), (-14, -88), (24, -84)): oval(c, bx - 6, by - 3, bx + 6, by + 3, '#FFF6DE', 0.1)
    c.restore()

def bun_tray(c, x, y, s=1.0, n=5):
    c.save(); c.translate(x, y); c.scale(s, s); rect(c, -190, -16, 190, 0, '#9AA2AA', 4, r=4); c.restore()
    for k in range(n): burger(c, x + (-150 + k * 300 / max(1, n - 1)) * s, y - 14 * s, .55 * s, stone=True)

def car(c, x, y, s=1.0, t=0.0, moving=False):
    """the seth's shiny car, x,y = bottom centre (wheels on y)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-300, -50); p.lineTo(-300, -150); p.quadTo(-290, -170, -250, -175); p.lineTo(-150, -180)
    p.lineTo(-90, -280); p.lineTo(130, -280); p.lineTo(200, -180); p.lineTo(280, -170); p.quadTo(310, -160, 310, -120); p.lineTo(310, -50); p.close()
    shape(c, p, '#D94F4A', 6)
    poly(c, [(-70, -260), (10, -260), (10, -185), (-125, -185)], '#BEE4F4', 4); poly(c, [(30, -260), (120, -260), (175, -185), (30, -185)], '#BEE4F4', 4)
    c.drawLine(-160, -100, 260, -100, ink(3, '#A02A2A')); rect(c, 270, -150, 306, -126, '#FFF4B8', 3, r=6)
    for wx in (-180, 190):
        circ(c, wx, -40, 52, '#2A2A30', 5); circ(c, wx, -40, 22, '#C8CED6', 3)
        a = t * 14 if moving else 0; c.drawLine(wx + 20 * math.cos(a), -40 + 20 * math.sin(a), wx - 20 * math.cos(a), -40 - 20 * math.sin(a), ink(4))
    for k in range(3): c.drawLine(-120 + k * 120, -250 - 10 * k % 2, -100 + k * 120, -230, ink(4, '#FFFFFF', 200))   # shine
    c.restore()
    if moving:
        for k in range(5):
            ph = (t * 1.3 + k * .2) % 1; c.drawCircle(x + (330 + 160 * ph) * s, y - (30 + 50 * ph) * s, (30 + 40 * ph) * s, fp('#D8C8A8', 150 * (1 - ph), blur=8))

def phone(c, x, y, s=1.0, ring=False, t=0.0):
    """mobile phone held at x,y (centre)"""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(8 * math.sin(t * 40) if ring else 0)
    rect(c, -26, -48, 26, 48, '#1E1E26', 4, r=10); rect(c, -20, -38, 20, 34, '#7AC8F0', 0.1)
    c.restore()
    if ring and int(t * 6) % 2:
        for k in range(3):
            q = skia.Path(); q.addArc(skia.Rect(x - (50 + k * 22) * s, y - (50 + k * 22) * s, x + (50 + k * 22) * s, y + (50 + k * 22) * s), -60, 40); c.drawPath(q, ink(5, '#F2C84A'))

def thela(c, x, y, s=1.0, t=0.0, sign=None, tikki=True):
    """Champa Amma's food cart (drawn IN FRONT of Amma standing behind it at the same x; counter top at y - 240*s). y = ground"""
    from doc import text as dtext, SERIF
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -280, -230, 280, -90, '#3A8E6E', 5, r=10)
    rect(c, -300, -250, 300, -226, '#8A5A30', 4, r=6)
    for wx in (-180, 180): circ(c, wx, -56, 56, '#6A4220', 5); circ(c, wx, -56, 14, '#C8A86A', 3); c.drawLine(wx, -112, wx, 0, ink(3)); c.drawLine(wx - 56, -56, wx + 56, -56, ink(3))
    c.restore()
    oval(c, x + 100 * s, y - 272 * s, x + 270 * s, y - 244 * s, '#3A3A40', 4)      # tawa on a low burner
    for k in range(4): roti(c, x - 190 * s, y - (262 + k * 12) * s, .6 * s)
    if tikki:
        for k in range(3): oval(c, x + (120 + k * 44) * s, y - 286 * s, x + (156 + k * 44) * s, y - 266 * s, '#B8743A', 3)
    if sign:
        fs = int(48 * s); dtext(c, sign, x, y - 140 * s, fs, SERIF, '#FFF3C4', 'center', 255, wght=700)

def burger_shop(c, t=0.0, board=True, rate='एक बर्गर ₹100', name='चमन बर्गर पैलेस'):
    """the seth's shiny shop at the right of the chaupal (the seth stands at ~x 1500 behind; then shop_front(c, t))"""
    from doc import text as dtext, SERIF
    rect(c, 1080, 360, 1880, 770, '#F2F0F4', 5)
    for k in range(9): rect(c, 1080 + k * 90, 360, 1125 + k * 90, 400, '#D94F4A', 0.1)
    rect(c, 1120, 430, 1360, 620, '#BEE4F4', 4); c.drawLine(1240, 430, 1240, 620, ink(4)); c.drawLine(1150, 460, 1200, 430, ink(4, '#FFFFFF', 200))
    if board:
        rect(c, 1240, 250, 1860, 345, '#F2C84A', 5, r=14); dtext(c, name, 1550, 318, 58, SERIF, '#B3262A', 'center', 255, wght=700)
        for k in range(10): circ(c, 1262 + k * 66, 262, 7, '#FFFFFF' if int(t * 3 + k) % 2 else '#FFB0B0', 2)
    if rate: sign_board(c, 1640, 480, rate, s=.7, col='#FFFFFF')
    burger(c, 1240, 600, .7)

def shop_front(c, t=0.0, tray=False):
    rect(c, 1180, 760, 1880, 960, '#B8C0CA', 5, r=8); rect(c, 1160, 740, 1900, 776, '#D94F4A', 4, r=6)
    if tray: bun_tray(c, 1530, 740, 1.0)
    else:
        for k in range(3): burger(c, 1380 + k * 160, 740, .55)

def chaupal_day(c, t=0.0, rate='एक बर्गर ₹100', name='चमन बर्गर पैलेस', board=True):
    """village chaupal by day: peepal at left-centre, the burger shop at right"""
    village(c, t)
    peepal(c, 760, 770, .75)
    burger_shop(c, t, board=board, rate=rate, name=name)

def bhatti(c, x, y, s=1.0, t=0.0, fire=True):
    """brick baking oven (भट्ठी), x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-220, 0); p.lineTo(-220, -200); p.cubicTo(-220, -360, 220, -360, 220, -200); p.lineTo(220, 0); p.close(); shape(c, p, '#B8603A', 6)
    for j in range(5):
        for k in range(5): rect(c, -200 + k * 84 + (j % 2) * 40, -40 - j * 50, -140 + k * 84 + (j % 2) * 40, -14 - j * 50, '#A04E2E', 0.1)
    _arch(c, 0, -30, 180, 150, '#2A1408', INK)
    if fire:
        for k in range(4):
            ph = t * 7 + k * 1.3; hh = 40 + 16 * math.sin(ph)
            poly(c, [(-60 + k * 34, -30), (-48 + k * 34, -30 - hh), (-36 + k * 34, -30)], '#F2A33A' if k % 2 else '#E8602A', 2)
        c.drawCircle(0, -80, 80, fp('#FFB44A', 50, blur=26))
    rect(c, -40, -400, 40, -320, '#8A4A2A', 5)
    for k in range(2):
        ph = (t * .5 + k * .5) % 1; c.drawCircle(10 * math.sin(ph * 6), -420 - 140 * ph, 26 + 30 * ph, fp('#C8C8C8', 120 * (1 - ph), blur=10))
    c.restore()

def seth_kitchen(c, t=0.0):
    """inside the burger shop: tiled wall, shelf, the bhatti at right, a table at left"""
    _grad(c, '#F4F0EA', '#E4DED4', 0, 770)
    for j in range(9):
        for k in range(22): c.drawRect(skia.Rect(k * 90, 60 + j * 78, k * 90 + 88, 60 + j * 78 + 76), ink(1.5, '#C8C2B8', 160))
    rect(c, 200, 330, 700, 350, '#8A5A30', 4)
    for k in range(4): rect(c, 230 + k * 120, 250, 310 + k * 120, 330, ('#F2C84A', '#D94F4A', '#FFFFFF', '#5AA84A')[k], 3, r=6)
    rect(c, 0, 770, 1920, 1080, '#C8B8A0', 0)
    bhatti(c, 1500, 900, 1.0, t)

def aata_parat(c, x, y, s=1.0, lump=True):
    rect(c, x - 200 * s, y - 50 * s, x + 200 * s, y, '#B8B8C0', 5, r=14)
    if lump:
        p = skia.Path(); p.moveTo(x - 130 * s, y - 46 * s); p.cubicTo(x - 120 * s, y - 130 * s, x + 120 * s, y - 130 * s, x + 130 * s, y - 46 * s); p.close(); shape(c, p, '#EADBB8', 4)

def work_table(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for lx in (-260, 240): rect(c, lx, -280, lx + 20, 0, '#7A4A22', 3)
    rect(c, -300, -300, 300, -270, '#9A6A3A', 5, r=4)
    c.restore()

def kohra(c, t=0.0, a=200):
    """thick winter fog over the whole frame"""
    for k in range(14):
        c.drawCircle((k * 190 + t * 30) % 2400 - 240, 300 + 420 * ((k * 37) % 10) / 10, 300, fp('#E8EEF4', a * .55, blur=60))
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#EEF2F6', a * .55))

def truck_fog(c, t=0.0):
    """a bread van stuck in fog on a far road"""
    _grad(c, '#C8D2DC', '#E6EAEE', 0, 770); rect(c, 0, 700, 1920, 1080, '#9AA2A0', 0)
    c.drawLine(0, 860, 1920, 860, ink(8, '#F2F0E8'))
    c.save(); c.translate(960, 860)
    rect(c, -340, -300, 140, -40, '#F2C84A', 6, r=10); rect(c, 140, -230, 330, -40, '#3A7EC8', 6, r=14); rect(c, 180, -210, 300, -130, '#BEE4F4', 4)
    from doc import text as dtext, SERIF
    dtext(c, 'बन', -100, -140, 110, SERIF, '#B3262A', 'center', 255, wght=700)
    for wx in (-220, 220): circ(c, wx, -30, 52, '#2A2A30', 5); circ(c, wx, -30, 20, '#C8CED6', 3)
    c.restore()
    kohra(c, t, 170)

def pandal(c, t=0.0):
    """birthday party tent (दावत): striped canopy, marigold garlands, balloons, long table"""
    _grad(c, '#F6D8A0', '#F4E6C8', 0, 770)
    for k in range(12): rect(c, k * 160, 0, k * 160 + 80, 260, '#E8602A', 0.1)
    for k in range(12): rect(c, k * 160 + 80, 0, k * 160 + 160, 260, '#F2C84A', 0.1)
    for k in range(13):
        p = skia.Path(); p.moveTo(k * 160 - 80, 260); p.quadTo(k * 160, 330, k * 160 + 80, 260); c.drawPath(p, ink(5, INK)); shape(c, p, '#F2C84A', 0.1)
    for g in range(3):
        for k in range(30):
            x = k * 66; y = 300 + g * 40 + 40 * math.sin(k * .5)
            if g == 0: circ(c, x, y, 13, '#F29A1E' if k % 2 else '#F2C84A', 2)
    for k, (bx, col) in enumerate(((180, '#D94F4A'), (300, '#3A7EC8'), (1620, '#5AA84A'), (1760, '#E05A8E'))):
        by = 420 + 10 * math.sin(t * 2 + k); c.drawLine(bx, by + 60, bx + 10, by + 220, ink(2)); oval(c, bx - 46, by - 60, bx + 46, by + 60, col, 4)
    for x in (60, 1860): rect(c, x - 14, 260, x + 14, 770, '#8A5A30', 4)
    rect(c, 0, 760, 1920, 1080, '#D8B47E', 0)
    from doc import text as dtext, SERIF
    rect(c, 660, 400, 1260, 500, '#FFFDF6', 5, r=16); dtext(c, 'जन्मदिन मुबारक!', 960, 470, 62, SERIF, '#B3262A', 'center', 255, wght=700)

def party_table(c, x0=260, x1=1660, y=1000, n=7, desi=True):
    rect(c, x0, y - 230, x1, y - 200, '#F7F2E6', 4)
    for k in range(int((x1 - x0) / 60)): poly(c, [(x0 + k * 60, y - 200), (x0 + 30 + k * 60, y - 170), (x0 + 60 + k * 60, y - 200)], '#F7F2E6', 2.5)
    for k in range(n): burger(c, x0 + 100 + k * (x1 - x0 - 200) / max(1, n - 1), y - 230, .5, desi=desi)

def bounce_y(t, t0, y0, h=360, period=.6, n=4):
    """y of something bouncing: starts falling at t0 from y0-h, bounces n times with decaying height"""
    k = t - t0
    if k < 0: return y0 - h
    for i in range(n):
        p = period * (.8 ** i); hh = h * (.6 ** i)
        if k < p: u = k / p; return y0 - hh * (1 - (2 * u - 1) ** 2) if i else y0 - h * (1 - u * u) if u < 1 else y0
        k -= p
    return y0

def golu_tree(c, t=0.0):
    """Short: nani's courtyard with a neem tree; the tree trunk hides Golu (x ~1180..1260)"""
    _grad(c, '#A8D8EA', '#F6EBD0', 0, 640)
    rect(c, 420, 420, 900, 640, '#C89A64', 5); poly(c, [(380, 440), (660, 300), (940, 440)], '#B8863E', 5); rect(c, 620, 520, 700, 640, '#5A3A1E', 4)
    rect(c, 0, 620, 1920, 1080, '#C8A86A', 0)
    circ(c, 1220, 330, 170, '#5E8B3D', 5); circ(c, 1100, 400, 120, '#6E9B4A', 5); circ(c, 1340, 400, 120, '#6E9B4A', 5)

def bat(c, x, y, s=1.0, rot=-30):
    """a cricket bat held at hand position x,y"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(c, -8, -60, 8, 0, '#6A4220', 3); rect(c, -20, -230, 20, -60, '#E8C27A', 4, r=8); c.restore()

def zzz(c, x, y, t):
    from doc import text as dtext, SERIF
    for k in range(3):
        ph = (t * .5 + k / 3) % 1; dtext(c, 'z', x + 40 * ph + k * 6, y - 90 * ph, int(30 + 20 * ph), SERIF, '#5A5A70', 'center', 255 * (1 - ph), wght=700)


# ---------------------------------------------------------------- जादुई कढ़ाई (2026-12-10): Bittu + Maa's pakoda thela, Sethani Dhanwanti's sweet shop,
# the magic kadhai, hopping pakodas, dona, tokra, rich kitchen with window  +  Short "दूध किसने पिया?" (Monu, milk glass, milk moustache)
BITTU = dict(BOY, **_c('#2E9A6A'), patches=True)
BITTU_MAA = dict(WOMAN, **_c('#C87A3A'), jama='#D89A5A', hat_col='#E8C07A')
DHANWANTI = dict(SETHANI, **_c('#9A3AA8'), jama='#C46AD0', hat_col='#F2C84A', fat=True)
JADU_BABA = dict(BABA, **_c('#D8D0C0'), dhoti='#ECE4D4', patches=True)
JADU_BABA_SHAWL = dict(JADU_BABA, **_c('#C87A3A'))
MONU = dict(BOY, **_c('#3A7EC8'), dhoti=None, pants='#2A4A7A')
MONU_MAA = dict(WOMAN, **_c('#D94F70'), jama='#E8708E', hat_col='#F2A0B8')

def pakoda(c, x, y, s=1.0, rot=0.0, face=False, t=0.0):
    """one crispy pakoda (knobbly golden blob); face=True gives it tiny cheeky eyes (the runaway pakodas). x,y = centre"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = skia.Path(); r = random.Random(int(abs(x * 7 + y * 3)) % 97)
    n = 9
    for k in range(n + 1):
        a = k / n * math.pi * 2; rr = 30 + (8 if k % 2 else 0) + r.uniform(-3, 3)
        (p.moveTo if k == 0 else p.lineTo)(rr * math.cos(a), rr * .72 * math.sin(a))
    p.close(); shape(c, p, '#D89A3A', 3.5)
    for (bx, by) in ((-12, -6), (10, -10), (4, 8)): circ(c, bx, by, 4, '#B8742A', 0.1)
    c.drawCircle(-8, -10, 6, fp('#FFE8A8', 160))
    if face:
        for ex in (-9, 9): circ(c, ex, -2, 6, '#FFFFFF', 2); circ(c, ex + 1.5, -1, 2.6, INK, 0.1)
        m = skia.Path(); m.moveTo(-7, 10); m.quadTo(0, 16, 7, 10); c.drawPath(m, ink(2.5))
    c.restore()

def kadhai(c, x, y, s=1.0, t=0.0, n=6, glow=False, oil=True, hop=0.0):
    """the black iron kadhai with two ring handles; x,y = bottom centre (about 120*s tall incl. pakodas).
    n pakodas sizzling on top; glow=True: magic golden sparkle; hop>0 makes the pakodas jiggle (about to jump)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow:
        c.drawCircle(0, -60, 190 + 10 * math.sin(t * 4), fp('#FFE08A', 90, blur=40))
    for sx in (-1, 1): circ(c, sx * 158, -78, 20, '#2A2A30', 5); circ(c, sx * 158, -78, 8, '#E8E0D0', 0.1)
    p = skia.Path(); p.moveTo(-150, -86); p.cubicTo(-140, 6, 140, 6, 150, -86); p.close(); shape(c, p, '#2E2E34', 5)
    c.drawLine(-110, -50, -60, -20, ink(5, '#5A5A66', 200))
    oval(c, -150, -100, 150, -72, '#C8902A' if oil else '#3A3A40', 4)
    r = random.Random(3)
    for k in range(min(n, 9)):
        px = -100 + (k % 5) * 50 + (25 if k >= 5 else 0); py = -96 - (18 if k >= 5 else 0)
        jig = hop * 10 * abs(math.sin(t * 9 + k * 1.7))
        pakoda(c, px, py - jig, .85, rot=r.uniform(-20, 20), face=hop > 0)
    for k in range(3):   # sizzle bubbles
        ph = (t * 1.3 + k * .33) % 1; c.drawCircle(-80 + k * 80, -96 - 50 * ph, 6 + 4 * ph, fp('#FFF6D8', 170 * (1 - ph)))
    if glow:
        for k in range(6):
            a = t * 1.5 + k * 1.05; sx_, sy_ = 170 * math.cos(a), -110 + 70 * math.sin(a * 1.3)
            c.drawLine(sx_ - 10, sy_, sx_ + 10, sy_, ink(3, '#FFF2A0')); c.drawLine(sx_, sy_ - 10, sx_, sy_ + 10, ink(3, '#FFF2A0'))
    c.restore()

def dona(c, x, y, s=1.0, n=3):
    """leaf bowl (दोना) with n pakodas; x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-70, -40); p.lineTo(70, -40); p.lineTo(46, 0); p.lineTo(-46, 0); p.close(); shape(c, p, '#6EA84A', 4)
    for k in range(3): c.drawLine(-50 + k * 50, -38, -34 + k * 34, -2, ink(2, '#3E7A2A', 150))
    for k in range(min(n, 4)): pakoda(c, -36 + k * 24, -48 - (12 if k % 2 else 0), .6, rot=k * 30)
    c.restore()

def tokra(c, x, y, s=1.0, n=0, t=0.0, hop=0.0):
    """big woven basket (टोकरा); n = how many pakodas heaped in it; x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    r = random.Random(4)
    for k in range(min(n, 14)):
        jig = hop * 12 * abs(math.sin(t * 9 + k * 1.3))
        pakoda(c, -100 + (k % 5) * 50, -130 - (k // 5) * 26 - jig, .8, rot=r.uniform(-30, 30), face=hop > 0)
    p = skia.Path(); p.moveTo(-150, -140); p.lineTo(150, -140); p.lineTo(110, 0); p.lineTo(-110, 0); p.close(); shape(c, p, '#C8963E', 5)
    for k in range(5): c.drawLine(-140 + k * 8, -110 + k * 26, 140 - k * 8, -110 + k * 26, ink(3, '#8A6420', 160))
    for k in range(7): c.drawLine(-120 + k * 40, -140, -90 + k * 30, 0, ink(2.5, '#8A6420', 120))
    rect(c, -160, -150, 160, -130, '#B8862E', 4, r=8)
    c.restore()

def hopping_pakoda(c, x0, x1, ground, t, t0, dur=2.0, h=160, n_hops=3, s=1.0, k=0):
    """a pakoda with a face hopping from x0 to x1 along the ground in n_hops arcs, starting at t0"""
    u = (t - t0) / dur
    if u < 0: return
    u = min(1, u); x = lerp(x0, x1, u); ph = (u * n_hops) % 1 if u < 1 else 0
    pakoda(c, x, ground - 30 * s - h * s * math.sin(math.pi * ph), s, rot=(t * 300 + k * 50) % 360 if u < 1 else 0, face=True)

def pakoda_thela(c, x, y, s=1.0, t=0.0, sign='पकौड़े ₹5', magic=False, n=6, hop=0.0, donas=True):
    """Bittu + Maa's small wooden cart; draw it IN FRONT of Maa standing at x. kadhai on a little steel stove at the right
    side (flame hidden), donas at left. counter top at y - 240*s"""
    from doc import text as dtext, SERIF
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -280, -230, 280, -90, '#B8763E', 5, r=10)
    for k in range(4): c.drawLine(-270, -200 + k * 30, 270, -200 + k * 30, ink(2, '#8A5A2A', 110))
    rect(c, -300, -250, 300, -226, '#7A4A22', 4, r=6)
    for wx in (-180, 180): circ(c, wx, -56, 56, '#5A3A1E', 5); circ(c, wx, -56, 14, '#C8A86A', 3); c.drawLine(wx, -112, wx, 0, ink(3)); c.drawLine(wx - 56, -56, wx + 56, -56, ink(3))
    rect(c, 90, -300, 270, -250, '#9AA2AA', 4, r=6)       # little steel stove, flame hidden inside
    c.drawCircle(180, -290, 50, fp('#FFB44A', 60, blur=20))
    c.restore()
    kadhai(c, x + 190 * s, y - 300 * s, .62 * s, t, n=n, glow=magic, hop=hop)
    if donas:
        for k in range(3): dona(c, x + (-220 + k * 70) * s, y - 250 * s, .55 * s, n=2 if k != 1 else 3)
    if sign:
        dtext(c, sign, x, y - 140 * s, int(46 * s), SERIF, '#FFF3C4', 'center', 255, wght=700)

def mithai_bhandar(c, t=0.0, name='धनवंती मिठाई भंडार', rate='पकौड़े ₹50 प्लेट', board=None, empty=False):
    """Sethani Dhanwanti's shiny sweet shop at the right of the chaupal (she stands ~x 1500 behind the counter, then
    mithai_counter(c, t))"""
    from doc import text as dtext, SERIF
    rect(c, 1080, 380, 1880, 770, '#FBE8F0', 5)
    for k in range(9): rect(c, 1080 + k * 90, 380, 1125 + k * 90, 420, '#9A3AA8', 0.1)
    rect(c, 1240, 270, 1860, 360, '#F2C84A', 5, r=14); dtext(c, name, 1550, 334, 54, SERIF, '#7A2A88', 'center', 255, wght=700)
    for k in range(10): circ(c, 1262 + k * 66, 280, 7, '#FFFFFF' if int(t * 3 + k) % 2 else '#F2A0D8', 2)
    rect(c, 1110, 450, 1330, 640, '#BEE4F4', 4); c.drawLine(1220, 450, 1220, 640, ink(4))
    if rate: sign_board(c, 1640, 500, rate, s=.62, col='#FFFFFF')
    if board: sign_board(c, 1640, 500, board, s=.6, col='#9FD88A')

def mithai_counter(c, t=0.0, empty=False):
    rect(c, 1180, 760, 1880, 960, '#E8D0E8', 5, r=8); rect(c, 1160, 740, 1900, 776, '#9A3AA8', 4, r=6)
    jalebi_tray(c, 1330, 740, .8)
    for k in range(3): poly(c, [(1470 + k * 60, 740), (1500 + k * 60, 690), (1530 + k * 60, 740)], '#F2C84A', 3)
    if not empty: kadhai(c, 1740, 744, .5, t, n=5)

def chandanpur(c, t=0.0, rate='पकौड़े ₹50 प्लेट', board=None, name='धनवंती मिठाई भंडार'):
    """Chandanpur chaupal by day: houses, a peepal at left-centre, Sethani's sweet shop at right"""
    village(c, t)
    peepal(c, 760, 770, .75)
    mithai_bhandar(c, t, name=name, rate=rate, board=board)

def chandanpur_eve(c, t=0.0):
    """same chaupal on a cold December evening (dusky sky + a little mist)"""
    chandanpur(c, t)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#2A2A5A', 80))
    _mist(c, t, 760, 34)

def sethani_rasoi(c, t=0.0, open_window=True):
    """Sethani's big kitchen: tiled wall, shelf of brass pots, a window at the right (pakodas escape through it)"""
    _grad(c, '#F8E8D0', '#EED8B8', 0, 770)
    for j in range(8):
        for k in range(22): c.drawRect(skia.Rect(k * 90, 80 + j * 78, k * 90 + 88, 80 + j * 78 + 76), ink(1.5, '#D8C0A0', 140))
    rect(c, 160, 300, 720, 320, '#8A5A30', 4)
    for k in range(4): circ(c, 230 + k * 130, 262, 40, '#D8A030', 4)
    rect(c, 1380, 220, 1780, 600, '#9FD3E6' if open_window else '#5A3A1E', 6, r=12)
    if open_window:
        rect(c, 1380, 220, 1440, 600, '#8A5A30', 4); rect(c, 1720, 220, 1780, 600, '#8A5A30', 4)
        circ(c, 1620, 520, 70, '#5E8B3D', 4)
    rect(c, 0, 770, 1920, 1080, '#C8A88A', 0)

def sethani_stove(c, x=860, y=1010, s=1.0, t=0.0, n=6, hop=0.0, glow=True):
    """kitchen table with a steel stove (flame hidden) + the magic kadhai on it; x,y = table feet"""
    work_table(c, x, y, s)
    rect(c, x - 110 * s, y - 330 * s, x + 110 * s, y - 280 * s, '#9AA2AA', 4, r=6)
    c.drawCircle(x, y - 320 * s, 60 * s, fp('#FFB44A', 60, blur=20))
    kadhai(c, x, y - 330 * s, .8 * s, t, n=n, glow=glow, hop=hop)

def bhusa_heap(c, x, y, s=1.0, puff=0.0):
    """haystack in the lane; puff 0..1 sends straw flying (someone fell in)"""
    haystack(c, x, y, s)
    if puff > 0:
        r = random.Random(11)
        for k in range(22):
            a = r.uniform(math.pi * 1.1, math.pi * 1.9); d = 120 + 260 * puff * r.uniform(.5, 1)
            bx, by = x + d * math.cos(a) * s, y - 140 * s + d * math.sin(a) * s
            c.drawLine(bx, by, bx + 26 * s, by - 8 * s, ink(5 * s, '#E8C25A', 255 * (1 - puff * .6)))

def legs_out(c, x, y, s=1.0, t=0.0, col='#C46AD0'):
    """Sethani stuck head-first in the haystack: only two kicking legs + skirt show; x,y = haystack bottom centre"""
    c.save(); c.translate(x, y - 190 * s); c.scale(s, s)
    p = skia.Path(); p.moveTo(-70, 10); p.quadTo(0, -60, 70, 10); p.close(); shape(c, p, col, 4)
    for d in (-1, 1):
        a = d * (.4 + .25 * math.sin(t * 10 + d)); c.drawLine(d * 20, -20, d * 20 + 120 * math.sin(a), -20 - 120 * math.cos(a), ink(7))
    c.restore()

# --- Short: दूध किसने पिया?
def ghar_kamra(c, t=0.0):
    """Monu's simple home room: pale wall, window, calendar, a small table at centre-left"""
    _grad(c, '#F4E2C0', '#E8CFA0', 0, 760)
    rect(c, 1180, 300, 1480, 520, '#9CC9DE', 5); c.drawLine(1330, 300, 1330, 520, ink(5)); c.drawLine(1180, 410, 1480, 410, ink(5))
    rect(c, 560, 300, 720, 460, '#FFFFFF', 4); rect(c, 560, 300, 720, 340, '#D94F4A', 3)
    for j in range(3):
        for k in range(4): circ(c, 590 + k * 36, 370 + j * 30, 5, '#8A8A90', 0.1)
    rect(c, 0, 760, 1920, 1080, '#C89A64', 0)

def milk_glass(c, x, y, s=1.0, full=1.0):
    """a glass of milk; x,y = bottom centre; full 0..1"""
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-46, -140), (46, -140), (32, 0), (-32, 0)], '#CFE6F2', 0.1)
    if full > 0:
        h = 128 * full; w = 32 + 12 * full; poly(c, [(-w, -h), (w, -h), (32, 0), (-32, 0)], '#FFFFFF', 0.1)
        oval(c, -w, -h - 8, w, -h + 8, '#F7F7EE', 2)
    p = skia.Path(); p.moveTo(-46, -140); p.lineTo(-32, 0); p.lineTo(32, 0); p.lineTo(46, -140); c.drawPath(p, ink(4))
    oval(c, -46, -148, 46, -132, '#E8F4FA', 3)
    c.drawPath(_glass_shine(), ink(4, '#FFFFFF', 200))
    c.restore()

def _glass_shine():
    p = skia.Path(); p.moveTo(-30, -126); p.lineTo(-22, -20); return p

def small_table(c, x, y, s=1.0):
    """low wooden table; top at y - 200*s"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -170, -210, 170, -186, '#8A5A30', 4, r=6)
    for lx in (-140, 140): rect(c, lx - 12, -186, lx + 12, 0, '#7A4A22', 4)
    c.restore()

def milk_moustache(c, x, y, s, face=0.0, a=1.0):
    """white milk moustache on the actor standing at x,y (feet)"""
    hx_, hy_ = x + face * 34 * s, y + (HEAD_CY + 44) * s; s = s * 1.35
    p = skia.Path(); p.moveTo(hx_ - 46 * s, hy_ + 4 * s); p.cubicTo(hx_ - 30 * s, hy_ - 16 * s, hx_ - 8 * s, hy_ - 12 * s, hx_, hy_ - 4 * s)
    p.cubicTo(hx_ + 8 * s, hy_ - 12 * s, hx_ + 30 * s, hy_ - 16 * s, hx_ + 46 * s, hy_ + 4 * s); p.cubicTo(hx_ + 20 * s, hy_ + 10 * s, hx_ - 20 * s, hy_ + 10 * s, hx_ - 46 * s, hy_ + 4 * s); p.close()
    c.drawPath(p, fp('#FFFFFF', 255 * a)); c.drawPath(p, ink(2.5 * s, '#C8C8C0', 200 * a))
    for k in range(3): c.drawCircle(hx_ + (-30 + 30 * k) * s, hy_ + 12 * s, 5 * s, fp('#FFFFFF', 230 * a))

def milk_bowl(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-60, -40); p.lineTo(60, -40); p.quadTo(50, 0, 0, 0); p.quadTo(-50, 0, -60, -40); p.close(); shape(c, p, '#E05A5A', 4)
    oval(c, -58, -48, 58, -32, '#FBFBF4', 3); c.restore()


# ---------------------------------------------------------------- लालची गुब्बारेवाला (2026-12-11): balloons, balloon pole, tall peepal, ladder, wind, dadi's specs (Short)
LALCHAND = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#3A7EC8'), hair='slick', hair_col='#1E1610', moustache=True,
                pagdi='#D93A2A', pagdi_band='#F2C84A', dhoti='#F2EEE6', sash='#F2C84A')
MIKU = dict(BOY, **_c('#C8503A'), patches=True)
GUDDI = dict(GIRL, **_c('#9A5AC8'), jama='#C08AE0')
BALLOON_COLS = ('#E8343A', '#F2C84A', '#4CB050', '#3A7EC8', '#E05A8E', '#F28A2A', '#9A5AC8', '#2AA8A0')

def balloon(c, x, y, r=40, col='#E8343A', t=0.0, face=False, to=None, wob=6.0, squash=0.0, a=255):
    """one balloon, centre x,y, radius r; to=(hx,hy): its string down to a hand. face=True: a drawn smiley."""
    bx = x + wob * math.sin(t * 2.0 + x * .013); by = y + wob * .5 * math.cos(t * 1.7 + x * .02)
    rx, ry = r * (1 + .25 * squash), r * 1.18 * (1 - .3 * squash)
    if to:
        p = skia.Path(); p.moveTo(bx, by + ry + 8); p.quadTo((bx + to[0]) / 2 + 14 * math.sin(t * 2 + x), (by + to[1]) / 2, to[0], to[1])
        c.drawPath(p, ink(max(1.6, r / 22), '#5A4A3A', a))
    p = skia.Path(); p.addOval(skia.Rect(bx - rx, by - ry, bx + rx, by + ry))
    c.drawPath(p, fp(col, a)); c.drawPath(p, ink(max(2.5, r / 12), INK, a))
    poly(c, [(bx - r * .16, by + ry + r * .2), (bx, by + ry - 2), (bx + r * .16, by + ry + r * .2)], col, max(2, r / 16))
    c.drawOval(skia.Rect(bx - rx * .55, by - ry * .62, bx - rx * .2, by - ry * .2), fp('#FFFFFF', .8 * a))
    if face:
        for ex in (-.32, .32): circ(c, bx + ex * rx, by - ry * .12, r * .1, INK, 0.1)
        m = skia.Path(); m.moveTo(bx - rx * .4, by + ry * .22); m.quadTo(bx, by + ry * .62, bx + rx * .4, by + ry * .22); c.drawPath(m, ink(max(2.5, r / 12)))

def balloon_bunch(c, hx, hy, t=0.0, n=12, r=38, up=170, spread=1.0, seed=3, cols=None, wob=8.0):
    """a cluster of n balloons above a hand at hx,hy (strings meet at the hand)"""
    rr = random.Random(seed); cols = cols or BALLOON_COLS; pts = []
    for k in range(n):
        ring = int(math.sqrt(k)); ang = rr.uniform(-1, 1)
        x = hx + spread * (ring * 1.5 * r * ang + rr.uniform(-r, r) * .6)
        y = hy - up - ring * r * 1.3 - rr.uniform(0, r * .8)
        pts.append((y, x, cols[k % len(cols)], r * rr.uniform(.85, 1.1)))
    for (y, x, col, r_) in sorted(pts, reverse=False): balloon(c, x, y, r_, col, t, to=(hx, hy), wob=wob)

def balloon_pole(c, x, y, s=1.0, t=0.0, n=14, small=False):
    """the balloon-seller's bamboo pole (bottom at x,y) with balloons tied around its top"""
    top = y - 760 * s
    c.drawLine(x, y, x, top, ink(14 * s, '#B8863E')); c.drawLine(x, y, x, top, ink(4 * s, '#7A5A2A'))
    rr = random.Random(5)
    for k in range(n):
        a = -math.pi / 2 + (k - n / 2) * .36
        d = (90 + 48 * (k % 3)) * s
        bx, by = x + d * math.cos(a) * 1.15, top + d * math.sin(a) * .9
        balloon(c, bx, by, (26 if small else 44) * s * rr.uniform(.85, 1.1), BALLOON_COLS[k % 8], t, to=(x, top + 30 * s), wob=5)

def tall_peepal(c, x, y, s=1.0, branch=True):
    """a very tall peepal: trunk to -820, canopy above; a long branch to the right ending at (x+300s, y-780s)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-60, 0), (-38, -840), (38, -840), (60, 0)], '#6A4A2A', 5)
    if branch:
        p = skia.Path(); p.moveTo(20, -700); p.quadTo(180, -760, 330, -790); p.lineTo(330, -770); p.quadTo(180, -735, 20, -660); p.close(); shape(c, p, '#6A4A2A', 4)
    for (cx, cy, r) in ((-220, -900, 200), (220, -910, 200), (0, -1080, 240), (-90, -820, 150), (120, -830, 150), (360, -860, 120)):
        circ(c, cx, cy, r, '#4E8E44', 5)
    for k in range(14): r_ = random.Random(k + 7); circ(c, r_.uniform(-330, 400), r_.uniform(-1200, -760), 18, '#6EB25A', 2.5)
    c.restore()

def ladder(c, x, y, h, s=1.0, lean=0.0):
    c.save(); c.translate(x, y); c.rotate(lean); c.scale(s, s)
    c.drawLine(-40, 0, -40, -h, ink(10, '#8A5A30')); c.drawLine(40, 0, 40, -h, ink(10, '#8A5A30'))
    for k in range(int(h / 60)): c.drawLine(-40, -30 - k * 60, 40, -30 - k * 60, ink(7, '#8A5A30'))
    c.restore()

def wind(c, t, a=1.0, y0=120, y1=900, n=10, seed=2):
    """cold gusts: white streaks racing left to right"""
    rr = random.Random(seed)
    for k in range(n):
        y = rr.uniform(y0, y1); sp = rr.uniform(900, 1500); x = (t * sp + rr.uniform(0, 2400)) % 2600 - 400
        p = skia.Path(); p.moveTo(x, y); p.quadTo(x + 120, y - 18, x + 260, y); p.quadTo(x + 300, y + 10, x + 280, y + 30)
        c.drawPath(p, ink(5, '#FFFFFF', 200 * a))

def mela_eve(c, t=0.0):
    mela(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#3A2A5A', 70))

def hut_room_night(c, t=0.0):
    """Lalchand's room at night: lamp-lit wall, window with stars"""
    _grad(c, '#5A3E2E', '#7A5A3E', 0, 760)
    rect(c, 1240, 260, 1520, 480, '#1A2448', 5)
    for k in range(6): r_ = random.Random(k); circ(c, 1260 + r_.uniform(0, 240), 280 + r_.uniform(0, 180), 3, '#FFF6C8', 0.1)
    c.drawLine(1380, 260, 1380, 480, ink(5)); c.drawLine(1240, 370, 1520, 370, ink(5))
    c.drawCircle(420, 420, 220, fp('#FFD27A', 70, blur=60))
    rect(c, 0, 760, 1920, 1080, '#8A6440', 0)

def soft_landing(c, x, y, s=1.0, t=0.0, puff=0.0):
    razai_stack(c, x, y, s, n=6)
    if puff > 0:
        for k in range(8):
            a = k * math.pi / 4; d = 140 * s * puff
            circ(c, x + d * math.cos(a), y - 360 * s + d * .5 * math.sin(a), 22 * s * (1 - puff * .6), '#FFFFFF', 2)

def specs_on_head(c, x, y, s, face=0.0):
    """Dadi's glasses pushed up onto her hair (x,y = feet)"""
    chashma(c, x + face * 20 * s, y - (HEAD_CY * -1 + 92) * s, .95 * s)

def khaat(c, x, y, s=1.0):
    """a village charpai (cot)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for lx in (-200, 200): c.drawLine(lx, 0, lx, -110, ink(14, '#7A4A22'))
    rect(c, -230, -130, 230, -100, '#9A6A3A', 4, r=6)
    for k in range(9): c.drawLine(-210 + k * 52, -128, -190 + k * 52, -102, ink(3, '#E8D8A8'))
    c.restore()

def tulsi_chaura(c, x, y, s=1.0):
    """tulsi plant on its little square clay pedestal (x,y = bottom centre)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -80, -150, 80, 0, '#D8A070', 4); rect(c, -95, -170, 95, -145, '#C08050', 4, r=4)
    for k in range(3): rect(c, -50 + k * 38, -110, -30 + k * 38, -50, '#B87A4A', 0.1)
    c.drawLine(0, -170, 0, -300, ink(5, '#5A7A2A'))
    for k in range(9):
        a = -math.pi / 2 + (k - 4) * .35; r = 40 + 50 * (k % 3)
        c.save(); c.translate(r * math.cos(a) * .7, -190 + r * math.sin(a) * .9 - 30); c.rotate(math.degrees(a) + 90)
        tulsi(c, 0, 0, 1.3); c.restore()
    c.restore()


# ---------------------------------------------------------------- गरीब की बैलगाड़ी, अमीर की कार (2026-12-12): Seth Dhanpat's car, Kisan's bullock cart (Heera-Moti),
# muddy kachchi road, rain, school singing stage, harmonium  +  Short "गुल्लक में सिक्का कौन डालता था?" (Golu, Dadaji, night room)
DHANPAT = dict(SETH, **_c('#F2C84A'), pagdi='#3A7EC8', pagdi_band='#F2C84A', jama='#FFF6D8', sash='#3A7EC8', fat=True)
PARI = dict(GIRL, **_c('#C84AA8'), jama='#E88AD0')
KISAN = dict(FARMER, **_c('#E8E2D0'), pagdi='#E8A020', dhoti='#F4F0E4')
CHANDA = dict(GIRL, **_c('#E8783A'), jama='#F2A45A', patches=True)
BULL_COLS = ('#F2EEE4', '#C8A27A')

def bull(c, x, y, s=1.0, t=0.0, col='#F2EEE4', walk=False, bell=True, garland=False, nod=0.0, pull=0.0):
    """a bull (बैल) facing right, x,y = feet centre; walk swings the legs; nod 0..1 bobs the head (ताल); pull leans forward"""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-4 * pull)
    for i, lx in enumerate((-95, -55, 55, 95)):
        sw = 18 * math.sin(t * 9 + i * math.pi / 2) if walk else 0
        c.drawLine(lx, -70, lx + sw, 0, ink(13, '#5A4A3A' if i % 2 else INK))
    oval(c, -150, -215, 145, -60, col, 5)
    hump = skia.Path(); hump.moveTo(40, -200); hump.quadTo(70, -270, 115, -200); hump.close(); shape(c, hump, col, 4.5)
    c.drawLine(-150, -160, -185, -80 + 10 * math.sin(t * 3), ink(6)); circ(c, -187, -76 + 10 * math.sin(t * 3), 9, INK, .1)
    hb = 8 * math.sin(t * 2) + nod * 22 * abs(math.sin(t * 5))
    p = skia.Path(); p.moveTo(110, -190); p.lineTo(170, -250 + hb); p.lineTo(215, -150 + hb); p.lineTo(130, -110); p.close(); shape(c, p, col, 4.5)
    oval(c, 150, -275 + hb, 255, -170 + hb, col, 5); oval(c, 215, -215 + hb, 268, -172 + hb, '#E8B0A0', 4)
    circ(c, 185, -240 + hb, 8, INK, .1)
    for hx_, d in ((170, -1), (205, 1)):
        q = skia.Path(); q.moveTo(hx_, -268 + hb); q.quadTo(hx_ + d * 10, -320 + hb, hx_ + d * 32, -322 + hb); c.drawPath(q, ink(9, '#8A6A3A'))
    oval(c, 150, -258 + hb, 178, -238 + hb, col, 3)                 # ear
    if garland:
        for k in range(9):
            a = math.pi * (.1 + .8 * k / 8); circ(c, 160 + 34 * math.cos(a), -150 + hb * .5 + 30 * math.sin(a), 11, '#F29A1E' if k % 2 else '#F2C84A', 2)
    if bell:
        sw = 6 * math.sin(t * 8) if walk else 0
        c.drawLine(155, -140 + hb * .5, 160 + sw, -112 + hb * .5, ink(3)); poly(c, [(146 + sw, -86 + hb * .5), (160 + sw, -116 + hb * .5), (174 + sw, -86 + hb * .5)], '#E8C030', 3)
    c.restore()

def _wheel(c, x, y, r, t, spin=0.0):
    circ(c, x, y, r, '#9A6A3A', 7); circ(c, x, y, r - 16, '#C8A070', 0.1); c.drawCircle(x, y, r - 16, ink(4))
    for k in range(8):
        a = spin + k * math.pi / 4; c.drawLine(x, y, x + (r - 14) * math.cos(a), y + (r - 14) * math.sin(a), ink(6, '#7A4A22'))
    circ(c, x, y, 18, '#7A4A22', 4)

def bailgadi(c, x, y, s=1.0, t=0.0, moving=False, layer='all', hay=True, garland=False, bulls=True, nod=0.0, pull=0.0):
    """bullock cart with two bulls in front (to the right). x,y = cart wheel bottom centre.
    layer='back' (bulls, back rail, hay) → draw riders (feet at y - 215*s) → layer='front' (side panel + wheel). 'all' = both."""
    def back():
        if bulls:
            bull(c, x + 540 * s, y - 30 * s, 1.2 * s, t + .9, BULL_COLS[1], walk=moving, garland=garland, nod=nod, pull=pull)
        c.save(); c.translate(x, y); c.scale(s, s)
        c.drawLine(150, -215, 640, -300, ink(14, '#7A4A22'))               # shaft to the yoke
        c.restore()
        if bulls:
            bull(c, x + 420 * s, y + 14 * s, 1.3 * s, t + .4, BULL_COLS[0], walk=moving, garland=garland, nod=nod, pull=pull)
            c.save(); c.translate(x, y); c.scale(s, s); rect(c, 560, -300, 760, -278, '#7A4A22', 3, r=6); c.restore()     # yoke
        c.save(); c.translate(x, y); c.scale(s, s)
        rect(c, -300, -230, 190, -205, '#9A6A3A', 4, r=4)                  # floor
        for k in range(6): c.drawLine(-290 + k * 94, -205, -290 + k * 94, -360, ink(7, '#7A4A22'))
        c.drawLine(-300, -360, 190, -360, ink(8, '#7A4A22'))
        if hay:
            p = skia.Path(); p.moveTo(-290, -228); p.cubicTo(-260, -300, 160, -300, 185, -228); p.close(); shape(c, p, '#E8C25A', 3)
        c.restore()
    def front():
        c.save(); c.translate(x, y); c.scale(s, s)
        rect(c, -310, -330, 200, -200, '#B8864A', 5, r=8)
        for k in range(1, 5): c.drawLine(-310 + k * 102, -326, -310 + k * 102, -204, ink(3, INK, 120))
        c.restore()
        _wheel(c, x - 40 * s, y - 120 * s, 120 * s, t, spin=(t * 3 if moving else 0))
    if layer in ('back', 'all'): back()
    if layer in ('front', 'all'): front()

def cart_riders(c, x, y, s, t, riders, moving=False, **kw):
    """bullock cart with riders: riders = [(spec, dx, scale_rel, actor_kw), ...]; dx from cart centre"""
    bailgadi(c, x, y, s, t, moving, layer='back', **kw)
    for spec, dx, sr, akw in riders:
        bob = 6 * abs(math.sin(t * 7 + dx)) if moving else 0
        actor(c, x + dx * s, y - 205 * s - bob, s * sr, spec, t, **akw)
    bailgadi(c, x, y, s, t, moving, layer='front', **kw)

def kachi_sadak(c, t=0.0, puddle=True, cloudy=True, px=960):
    """after-rain muddy village road through green fields; big mud puddle centred at px"""
    _grad(c, '#B8C8D4' if cloudy else '#A8D8EA', '#E8EEE6', 0, 700)
    if cloudy:
        for k in range(5): cloud(c, (k * 470 + t * 12) % 2300 - 200, 120 + (k % 2) * 90, .8, col='#D8DEE6', a=240)
    poly(c, [(0, 640), (1920, 600), (1920, 1080), (0, 1080)], '#7EB84A', 0)
    for k in range(9): rect(c, k * 230 - 40, 660 + (k % 2) * 20, k * 230 + 150, 700 + (k % 2) * 20, ('#9CCC5A', '#6EA83E')[k % 2], 2)
    for x_ in (220, 1700): peepal(c, x_, 700, .7)
    poly(c, [(0, 760), (1920, 740), (1920, 1080), (0, 1080)], '#9A7650', 0)
    for k in range(14): oval(c, (k * 160 + 40) % 1920, 800 + (k * 37) % 220, (k * 160 + 140) % 1920 + 0, 820 + (k * 37) % 220, '#7A5A3A', 0.1) if (k * 160 + 140) % 1920 > (k * 160 + 40) % 1920 else None
    if puddle: kichad(c, px, 930, 1.0, t)

def kichad(c, x, y, s=1.0, t=0.0):
    """big brown mud puddle, x,y = centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -460, -90, 460, 90, '#5A3E26', 5); oval(c, -400, -60, 380, 60, '#6A4A2E', 0.1)
    for k in range(4):
        ph = (t * .7 + k * .25) % 1; c.drawOval(skia.Rect(-300 + k * 180 - 40 * ph, -20 - 12 * ph, -300 + k * 180 + 40 * ph, -20 + 12 * ph), ink(2.5, '#8A6A4A', 200 * (1 - ph)))
    c.restore()

def kichad_front(c, x, y, s=1.0, w=440):
    """the front lip of the mud: draw AFTER a sunk car/actor to hide wheels/feet; y = surface"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-w, 0); p.cubicTo(-w * .6, -30, -w * .2, 20, 0, -12); p.cubicTo(w * .3, -40, w * .7, 10, w, 0)
    p.lineTo(w, 140); p.lineTo(-w, 140); p.close(); shape(c, p, '#5A3E26', 4)
    for k in range(5): circ(c, -w * .8 + k * w * .4, 30 + (k % 2) * 30, 18, '#6A4A2E', 0.1)
    c.restore()

def sunk_car(c, x, y, t=0.0, s=1.0, sink=1.0, spin=False, mud_spray=0.0):
    """the red car stuck in the mud (sink 0..1), wheels spinning; x,y = mud surface"""
    car(c, x + (4 * math.sin(t * 40) if spin else 0), y + 70 * sink * s, s, t, moving=spin)
    kichad_front(c, x, y, s, 460)
    if mud_spray > 0:
        r = random.Random(int(t * 12))
        for k in range(14):
            ph = (t * 2 + k / 14) % 1
            circ(c, x - 200 * s - 300 * ph * s - r.uniform(0, 40), y - 20 * s - 260 * math.sin(math.pi * ph) * s, (14 + 10 * (1 - ph)) * s, '#6A4A2E', 0.1)

def rain(c, t=0.0, a=150, n=90):
    r = random.Random(4)
    for k in range(n):
        x0, sp = r.uniform(-100, 2000), r.uniform(900, 1300); y0 = (r.uniform(0, 1200) + t * sp) % 1200 - 100
        c.drawLine(x0, y0, x0 - 14, y0 + 46, ink(3, '#C8D8EA', a))

def haveli_day(c, t=0.0): haveli_front(c, t, night=False)

def harmonium(c, x, y, s=1.0, t=0.0):
    """small harmonium on the floor/table, x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -130, -90, 130, 0, '#8A3A22', 5, r=6); rect(c, -120, -120, 120, -90, '#F2EEE4', 4)
    for k in range(12): c.drawLine(-110 + k * 20, -120, -110 + k * 20, -90, ink(2))
    for k in range(5): rect(c, -95 + k * 40, -118, -83 + k * 40, -102, INK, 0.1)
    c.restore()

def _note(c, x, y, sz, col, a=255, double=False):
    c.drawOval(skia.Rect(x - sz * .5, y - sz * .32, x + sz * .5, y + sz * .32), fp(col, a))
    c.drawLine(x + sz * .45, y, x + sz * .45, y - sz * 1.6, ink(sz * .14, col, a))
    if double:
        c.drawOval(skia.Rect(x + sz * .9, y - sz * .62, x + sz * 1.9, y + .02 * sz), fp(col, a))
        c.drawLine(x + sz * 1.85, y - sz * .3, x + sz * 1.85, y - sz * 1.9, ink(sz * .14, col, a))
        c.drawLine(x + sz * .45, y - sz * 1.6, x + sz * 1.85, y - sz * 1.9, ink(sz * .3, col, a))
    else:
        c.drawLine(x + sz * .45, y - sz * 1.6, x + sz * 1.0, y - sz * 1.1, ink(sz * .14, col, a))

def singing_notes(c, t, x, y, n=3, col='#3A7EC8'):
    for k in range(n):
        ph = (t * .5 + k / n) % 1
        _note(c, x + 60 * math.sin(ph * 6 + k) + k * 40, y - 160 * ph, 34, col, 255 * (1 - ph), double=bool(k % 2))

def stage(c, t=0.0, banner='गायन प्रतियोगिता', sub='शहर का बड़ा स्कूल'):
    """school hall stage: red curtains, banner, audience heads at the bottom (draw with audience_front)"""
    from doc import text as dtext, SERIF
    _grad(c, '#4A2A3A', '#6A3A4A', 0, 760)
    rect(c, 0, 0, 1920, 120, '#9A1E2A', 0)
    for k in range(13): c.drawLine(k * 160, 0, k * 160 + 30, 120, ink(3, '#6A0E1A', 180))
    for side in (-1, 1):
        x0 = 0 if side < 0 else 1920
        p = skia.Path(); p.moveTo(x0, 0); p.lineTo(x0 - side * 330, 0); p.quadTo(x0 - side * 180, 400, x0 - side * 260, 780); p.lineTo(x0, 780); p.close(); shape(c, p, '#B3262A', 5)
        for k in range(4): c.drawLine(x0 - side * (60 + k * 60), 20, x0 - side * (40 + k * 50), 760, ink(3, '#7A0E1A', 160))
    c.drawCircle(960, 600, 520, fp('#FFE6A0', 60, blur=60))
    rect(c, 560, 150, 1360, 290, '#FFF6D8', 5, r=16)
    dtext(c, banner, 960, 225, 66, SERIF, '#B3262A', 'center', 255, wght=700); dtext(c, sub, 960, 272, 36, SERIF, '#2A1D12', 'center', 255, wght=700)
    rect(c, 0, 760, 1920, 1080, '#8A5A30', 0); c.drawLine(0, 760, 1920, 760, ink(6))

def audience_front(c, t=0.0, clap=0.0):
    cols = ('#2A1D12', '#3A2A1A', '#1E1610')
    for k in range(13):
        x = 70 + k * 150 + (40 if k % 2 else 0); y = 1060 + (k % 3) * 10 + (10 * abs(math.sin(t * 10 + k)) if clap else 0)
        circ(c, x, y, 70, cols[k % 3], 3)

def rassi(c, x0, y0, x1, y1, tight=1.0):
    """a thick rope between two points, sagging unless tight"""
    p = skia.Path(); p.moveTo(x0, y0); p.quadTo((x0 + x1) / 2, (y0 + y1) / 2 + 90 * (1 - tight), x1, y1); c.drawPath(p, ink(9, '#C8A060'))
    c.drawPath(p, ink(3, '#8A6A30'))

def ghadi(c, x, y, s=1.0, h=9.0):
    """a round wall clock showing hour h"""
    c.save(); c.translate(x, y); c.scale(s, s)
    circ(c, 0, 0, 90, '#FFFDF6', 6)
    for k in range(12): a = k * math.pi / 6; c.drawLine(74 * math.sin(a), -74 * math.cos(a), 84 * math.sin(a), -84 * math.cos(a), ink(4))
    a = (h % 12) * math.pi / 6; c.drawLine(0, 0, 44 * math.sin(a), -44 * math.cos(a), ink(8))
    m = (h % 1) * 2 * math.pi; c.drawLine(0, 0, 66 * math.sin(m), -66 * math.cos(m), ink(5)); circ(c, 0, 0, 8, INK, .1)
    c.restore()

def coin(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.drawCircle(0, 0, 60, fp('#FFF2A0', 80, blur=16))
    circ(c, 0, 0, 34, '#F2C84A', 4); circ(c, 0, 0, 22, '#F8DA70', 2)
    from doc import text as dtext, SERIF
    dtext(c, '₹', 0, 14, 36, SERIF, '#9A6A10', 'center', 255, wght=700); c.restore()

# ================================================================ 2026-12-13: जादुई ऊन का गोला (magic wool ball)
SARLA = dict(DADI, **_c('#E8E2D6'), jama='#ECE6DA', sash='#C8503A', patches=True)
RINKU = dict(BOY, **_c('#8A7A6A'), patches=True)                 # old torn sweater
RINKU_SW = dict(BOY, **_c('#3A7EC8'))                            # new blue sweater from the magic ball
KANCHAN = dict(SETHANI, **_c('#2A8A5A'), jama='#4CB07A', hat_col='#F2C84A', fat=True)
WOOL_COLS = ('#D94F4A', '#F2C84A', '#4CB050', '#E05A8E', '#3A7EC8', '#F28A2A', '#9A5AC8', '#2AA8A0')
GOLD_WOOL = '#F2B82A'

def knit_on(c, x, y, s, col=None, girl=False):
    """knitted zig-zag rows over an actor's body (a sweater look). x,y = feet like actor()"""
    c.save(); c.translate(x, y); c.scale(s, s)
    body = skia.Path(); body.addRRect(skia.RRect.MakeRectXY(skia.Rect(-84, BODY_TOP, 84, BODY_BOT + (60 if girl else 0)), 66, 72))
    c.clipPath(body, doAntiAlias=True)
    for j in range(7):
        yy = BODY_TOP + 30 + j * 34; p = skia.Path(); p.moveTo(-90, yy)
        for k in range(10): p.lineTo(-90 + k * 20 + 10, yy + (8 if k % 2 == 0 else -8))
        c.drawPath(p, ink(3, col or '#FFFFFF', 150))
    c.drawRect(skia.Rect(-90, BODY_BOT - 26, 90, BODY_BOT - 6), fp('#FFFFFF', 60))
    c.restore()

def oon_gola(c, x, y, r=40, col='#D94F4A', t=0.0, glow=False, tail=True, rot=0.0):
    """a ball of wool, x,y = centre"""
    if glow:
        c.drawCircle(x, y, r * 2.4, fp('#FFE08A', 90 + 30 * math.sin(t * 4), blur=r * .8))
    circ(c, x, y, r, col, 4)
    c.save(); c.translate(x, y); c.rotate(rot + (t * 40 if glow else 0)); c.clipRect(skia.Rect(-r, -r, r, r))
    d = '#' + ''.join(f'{max(0, int(col[i:i + 2], 16) - 50):02x}' for i in (1, 3, 5))
    for k in range(5):
        c.drawArc(skia.Rect(-r * 1.6 + k * r * .35, -r * 1.1, r * .2 + k * r * .35, r * 1.1), -70, 140, False, ink(2.5, d, 200))
    for k in range(3):
        c.drawArc(skia.Rect(-r * .9, -r * 1.5 + k * r * .5, r * .9, r * .1 + k * r * .5), 200, 140, False, ink(2.5, d, 170))
    c.restore()
    if tail:
        p = skia.Path(); p.moveTo(x + r * .7, y + r * .7); p.cubicTo(x + r * 1.4, y + r * 1.2, x + r * 1.6, y + r * .4, x + r * 2.2, y + r * 1.0)
        c.drawPath(p, ink(3, col))
    if glow:
        for k in range(4):
            a = t * 2 + k * 1.57; sx_, sy_ = x + r * 1.6 * math.cos(a), y + r * 1.2 * math.sin(a)
            c.drawLine(sx_ - 8, sy_, sx_ + 8, sy_, ink(3, '#FFF6C8')); c.drawLine(sx_, sy_ - 8, sx_, sy_ + 8, ink(3, '#FFF6C8'))

def salaiyan(c, x, y, s=1.0, t=0.0, col='#D94F4A', fast=0.0, piece=1.0):
    """two knitting needles with a small knitted piece hanging from them; x,y = where the needles cross (between the hands)"""
    w = 8 * math.sin(t * (6 + 20 * fast))
    c.save(); c.translate(x, y); c.scale(s, s)
    if piece > 0:
        h = 30 + 70 * piece
        rect(c, -50, 0, 50, h, col, 3, r=6)
        for j in range(int(h // 16)):
            p = skia.Path(); p.moveTo(-46, 8 + j * 16)
            for k in range(9): p.lineTo(-46 + k * 11 + 5, 8 + j * 16 + (5 if k % 2 == 0 else -5))
            c.drawPath(p, ink(2, '#FFFFFF', 120))
    for sg in (-1, 1):
        c.save(); c.rotate(sg * (28 + w)); c.drawLine(-sg * 90, 6, sg * 90, -6, ink(6, '#C8A060')); circ(c, -sg * 90, 6, 7, '#8A5A2A', 2); c.restore()
    c.restore()

def knitting(c, x, y, s, t, col='#D94F4A', fast=0.0, piece=1.0):
    """needles in front of an actor drawn with arms=('hold','hold'); x,y = actor feet"""
    salaiyan(c, x, y - 220 * s, s * .9, t, col, fast, piece)

def chidiya(c, x, y, s=1.0, t=0.0, gold=False, cap=False, shiver=False, fly=False, face=1, talk=False, glow=False, white=False, wrap=None):
    """a little round sparrow; x,y = feet. face=1 looks right, -1 left. cap = red knitted cap + muffler"""
    if shiver: x += 2.5 * math.sin(t * 50)
    if fly: y -= 10 * math.sin(t * 8)
    if glow or gold: c.drawCircle(x, y - 45 * s, 90 * s, fp('#FFE08A', 120 if glow else 60, blur=30 * s))
    c.save(); c.translate(x, y); c.scale(s * face, s)
    body = '#F2C84A' if gold else '#A8784A'; belly = '#FFF0B0' if gold else '#E8D4B0'; wing = '#E0A020' if gold else '#7A5432'
    if white: body, belly, wing = '#F2F7FC', '#FFFFFF', '#BCD2E6'      # बर्फ़ की परी in disguise (2026-12-18)
    c.drawLine(-10, -8, -14, 0, ink(4, '#D98A2A')); c.drawLine(10, -8, 12, 0, ink(4, '#D98A2A'))
    tl = skia.Path(); tl.moveTo(-40, -40); tl.lineTo(-78, -58); tl.lineTo(-72, -32); tl.close(); shape(c, tl, wing, 3)
    oval(c, -46, -85, 46, -5, body, 4)
    circ(c, 6, -38, 24, belly, 0.1)
    wa = 20 * math.sin(t * 30) if fly else 0
    c.save(); c.translate(-8, -50); c.rotate(-wa); wg = skia.Path(); wg.moveTo(0, 0); wg.cubicTo(-30, -6, -40, 20, -6, 22); wg.close(); shape(c, wg, wing, 3); c.restore()
    circ(c, 22, -70, 24, body, 3)
    circ(c, 28, -76, 6, '#1E1610', 0.1); circ(c, 30, -78, 2, '#FFFFFF', 0.1)
    bk = skia.Path(); bk.moveTo(42, -74); bk.lineTo(58 + (4 if talk and int(t * 9) % 2 else 0), -68); bk.lineTo(42, -62); bk.close(); shape(c, bk, '#E8A02A', 2)
    if cap:
        p = skia.Path(); p.moveTo(2, -82); p.cubicTo(6, -112, 40, -112, 44, -84); p.close(); shape(c, p, '#D94F4A', 3)
        circ(c, 22, -106, 7, '#FFFFFF', 2)
        rect(c, 2, -56, 44, -46, '#D94F4A', 2, r=4); rect(c, 4, -50, 16, -26, '#D94F4A', 2, r=3)
    if wrap:     # wrapped in a little shawl (only the head pokes out)
        sw = skia.Path(); sw.moveTo(-52, -20); sw.cubicTo(-60, -80, 10, -66, 50, -54); sw.lineTo(48, -6); sw.quadTo(0, 6, -52, -20); sw.close(); shape(c, sw, wrap, 3.5)
        for k in range(4): c.drawLine(-40 + k * 24, -4 + k * 2, -44 + k * 24, 10 + k * 2, ink(2.5, wrap))
    c.restore()
    if gold:
        for k in range(4):
            a = t * 2.4 + k * 1.57; sx_, sy_ = x + 70 * s * math.cos(a), y - 50 * s + 50 * s * math.sin(a)
            c.drawLine(sx_ - 7, sy_, sx_ + 7, sy_, ink(3, '#FFF6C8')); c.drawLine(sx_, sy_ - 7, sx_, sy_ + 7, ink(3, '#FFF6C8'))

def sweater(c, x, y, s=1.0, col='#D94F4A', rot=0.0):
    """a sweater laid flat / hanging; x,y = neck (top centre)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = skia.Path(); p.moveTo(-30, 0); p.lineTo(-70, 10); p.lineTo(-120, 90); p.lineTo(-95, 110); p.lineTo(-60, 70); p.lineTo(-60, 170)
    p.lineTo(60, 170); p.lineTo(60, 70); p.lineTo(95, 110); p.lineTo(120, 90); p.lineTo(70, 10); p.lineTo(30, 0); p.quadTo(0, 24, -30, 0); p.close()
    shape(c, p, col, 4)
    for j in range(4):
        yy = 50 + j * 28; q = skia.Path(); q.moveTo(-58, yy)
        for k in range(12): q.lineTo(-58 + k * 10 + 5, yy + (6 if k % 2 == 0 else -6))
        c.drawPath(q, ink(2.5, '#FFFFFF', 140))
    rect(c, -60, 150, 60, 170, '#FFFFFF', 3); c.restore()

def sweater_pile(c, x, y, s=1.0, n=8):
    """a heap of folded sweaters; x,y = bottom centre"""
    for k in range(n):
        row = k // 3; col = k % 3
        if row * 3 + col >= n: break
        xx = x + (col - 1) * 120 * s + row * 30 * s; yy = y - row * 46 * s
        rect(c, xx - 60 * s, yy - 50 * s, xx + 60 * s, yy, WOOL_COLS[k % 8], 4, r=10 * s)
        c.drawLine(xx - 50 * s, yy - 30 * s, xx + 50 * s, yy - 30 * s, ink(2.5, '#FFFFFF', 140))

def golden_thread(c, x0, y0, x1, y1, t=0.0, wav=18):
    p = skia.Path(); p.moveTo(x0, y0)
    for k in range(1, 41):
        u = k / 40; p.lineTo(lerp(x0, x1, u), lerp(y0, y1, u) + wav * math.sin(u * 18 + t * 2))
    c.drawPath(p, ink(10, '#FFE08A', 90)); c.drawPath(p, ink(5, GOLD_WOOL))

def wool_swirl(c, x, y, t, a=1.0, r=260, n=6):
    """a whirlwind of golden thread around x,y"""
    for k in range(n):
        ph = t * 3 + k * 1.05; rr = r * (0.5 + 0.5 * ((k * 37) % 10) / 10)
        c.drawArc(skia.Rect(x - rr, y - rr * .55, x + rr, y + rr * .55), math.degrees(ph) % 360, 200, False, ink(6, GOLD_WOOL, int(230 * a)))

def tangled(c, x, y, s, spec, t, amt=1.0, **kw):
    """an actor being wrapped in golden wool from the feet up; amt 1 = a golden bundle with only eyes and nose showing"""
    actor(c, x, y, s, spec, t, **kw)
    if amt <= 0: return
    top = lerp(0, HEAD_CY - HEAD_R - 10, amt)
    c.save(); c.translate(x, y); c.scale(s, s)
    w = 120 + 30 * amt
    bundle = skia.Path(); bundle.addRRect(skia.RRect.MakeRectXY(skia.Rect(-w, top, w, 6), 90, 90))
    if amt > .85:
        gap = skia.Path(); gap.addRRect(skia.RRect.MakeRectXY(skia.Rect(-72, HEAD_CY - 46, 72, HEAD_CY + 28), 30, 30))
        bundle = skia.Op(bundle, gap, skia.PathOp.kDifference_PathOp)
    c.drawPath(bundle, fp('#F2C84A')); c.drawPath(bundle, ink(5))
    c.save(); c.clipPath(bundle, doAntiAlias=True)
    for k in range(int(30 * amt) + 4):
        yy = top + (6 - top) * k / (int(30 * amt) + 4); tl = 10 * math.sin(k * 1.7 + t * 2)
        c.drawLine(-w, yy + tl, w, yy - tl + 14, ink(3, '#C88A1A', 200))
    c.restore()
    c.restore()

def oon_bhandar(c, t=0.0, empty=False, free=False):
    """village + Kanchan's woollen shop (कंचन ऊनी भंडार) with sweaters hanging; free=True adds the new 'मुफ़्त' board"""
    village(c, t)
    rect(c, 1060, 380, 1880, 800, '#F6E6D0', 6, r=10)
    for k in range(9): rect(c, 1060 + k * 91, 360, 1060 + (k + 1) * 91, 410, '#2A8A5A' if k % 2 else '#F2F0E8', 3)
    rect(c, 1100, 470, 1840, 790, '#E8D2B4', 4)
    c.drawLine(1110, 500, 1830, 500, ink(5, '#8A5A2A'))
    if not empty:
        for k in range(5): sweater(c, 1180 + k * 150, 505, .55, WOOL_COLS[(k * 3) % 8])
    rect(c, 1100, 700, 1840, 800, '#B8864E', 5)
    sign_board(c, 1460, 300, 'कंचन ऊनी भंडार', s=.85, col='#F2C84A')
    if free: sign_board(c, 1460, 740, 'गरीब बच्चों के लिए स्वेटर मुफ़्त!', s=.62, col='#8EE08A')
    else: sign_board(c, 1460, 740, 'एक स्वेटर ₹500', s=.62, col='#FFFFFF')

def jhopdi(c, t=0.0, night=False):
    """Sarla Dadi's small hut inside: mud wall, a little window, a shelf"""
    if night:
        hut_room_night(c, t); c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', 50))
    else:
        _grad(c, '#C8A070', '#D8B484', 0, 760)
        rect(c, 1240, 260, 1520, 480, '#BFE3F2', 5); c.drawLine(1380, 260, 1380, 480, ink(5)); c.drawLine(1240, 370, 1520, 370, ink(5))
        rect(c, 0, 760, 1920, 1080, '#9A7650', 0)
    rect(c, 300, 360, 640, 380, '#8A5A2A', 3)
    for k, cc in enumerate(('#C8683A', '#D8B060', '#8A9A6A')): rect(c, 330 + k * 100, 300, 400 + k * 100, 360, cc, 3, r=8)


# ---------------------------------------------------------------- लालची मूँगफलीवाला (2026-12-14): peanuts, pebbles, paper cones, peanut cart, sack scale, water tub, false tooth
MANGALU = dict(skin='#D89A6A', skin_d='#B87A4A', **_c('#8A4FB0'), hair='slick', hair_col='#1E1610', moustache=True,
               pagdi='#2E9A4A', pagdi_band='#F2C84A', dhoti='#F2EEE6', sash='#E8A020')
HARIYA = dict(KISAN, pagdi='#D94F4A')
PEANUT = '#C89858'; PEBBLE = '#8A8478'

def moongfali(c, x, y, s=1.0, rot=0.0, roasted=True):
    """one peanut in its shell (two lobes), x,y = centre"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    col = PEANUT if roasted else '#E2C08A'
    p = skia.Path(); p.addOval(skia.Rect(-26, -14, 2, 14)); p.addOval(skia.Rect(-4, -13, 26, 13)); shape(c, p, col, 2.5)
    for k in range(3): c.drawLine(-18 + k * 14, -6, -14 + k * 14, 6, ink(1.5, '#8A6230', 160))
    c.restore()

def kankad(c, x, y, s=1.0, k=0):
    """one small brown-grey pebble (कंकड़)"""
    r = random.Random(k * 7 + 1)
    c.save(); c.translate(x, y); c.scale(s, s)
    pts = [(math.cos(a) * r.uniform(13, 18), math.sin(a) * r.uniform(10, 14)) for a in [i * math.pi / 4 for i in range(8)]]
    poly(c, pts, (PEBBLE, '#9A8A70', '#7A746A')[k % 3], 2.5); c.drawCircle(-4, -4, 3, fp('#FFFFFF', 110))
    c.restore()

def peanut_heap(c, x, y, s=1.0, n=26, pebbles=0, seed=2):
    """a heap of peanuts (and some pebbles mixed in); x,y = bottom centre, ~110*s wide"""
    r = random.Random(seed); items = []
    for i in range(n + pebbles):
        row = int((math.sqrt(1 + 8 * i) - 1) / 2) if False else None
        a = r.uniform(-1, 1); h = r.uniform(0, 1)
        px = a * 110 * (1 - .55 * h); py = -10 - h * 80
        items.append((py, px, i < pebbles))
    r.shuffle(items); items.sort(reverse=True)
    for k, (py, px, peb) in enumerate(items):
        if peb: kankad(c, x + px * s, y + py * s, .9 * s, k)
        else: moongfali(c, x + px * s, y + py * s, .9 * s, rot=(k * 47) % 180 - 90)

def pudiya(c, x, y, s=1.0, pebbles=False, torn=False):
    """newspaper cone of peanuts (पुड़िया), x,y = tip of the cone (bottom), mouth up"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(0, 0); p.lineTo(-48, -120); p.lineTo(48, -120); p.close(); shape(c, p, '#EDE6D2', 3)
    for k in range(4): c.drawLine(-30 + k * 6, -100 + k * 18, 30 - k * 6, -100 + k * 18, ink(2, '#9A9486', 150))
    c.restore()
    for k in range(5):
        kx, ky = x + (-30 + k * 15) * s, y - (124 + (k % 2) * 10) * s
        if pebbles and k in (1, 3): kankad(c, kx, ky, .8 * s, k)
        else: moongfali(c, kx, ky, .8 * s, rot=k * 40 - 60)
    if torn:
        for k in range(4): kankad(c, x + (20 + k * 30) * s, y + (10 + 8 * (k % 2)) * s, .9 * s, k)

def sand_kadhai(c, x, y, s=1.0, t=0.0, n=8):
    """black kadhai of hot sand with peanuts roasting in it (no flame shown); x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1): circ(c, sx * 158, -78, 20, '#2A2A30', 5)
    p = skia.Path(); p.moveTo(-150, -86); p.cubicTo(-140, 6, 140, 6, 150, -86); p.close(); shape(c, p, '#2E2E34', 5)
    oval(c, -150, -100, 150, -72, '#D8B880', 4)
    for k in range(n): moongfali(c, -100 + (k % 5) * 50 + (25 if k >= 5 else 0), -88 - (14 if k >= 5 else 0) - 4 * abs(math.sin(t * 5 + k)), .8, rot=k * 35)
    for k in range(3):
        ph = (t * .8 + k * .33) % 1
        c.drawCircle(-60 + k * 60 + 10 * math.sin(ph * 6), -110 - 120 * ph, 14 + 10 * ph, fp('#FFFFFF', 120 * (1 - ph), blur=6))
    c.restore()

def moongfali_thela(c, x, y, s=1.0, t=0.0, sign='गरम मूँगफली', board=None):
    """Mangalu's peanut cart, drawn IN FRONT of the vendor standing behind it at the same x; counter top at y - 250*s"""
    from doc import text as dtext, SERIF
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -290, -230, 290, -90, '#C8503A', 5, r=10)
    rect(c, -310, -252, 310, -226, '#8A5A30', 4, r=6)
    for wx in (-190, 190): circ(c, wx, -56, 56, '#6A4220', 5); circ(c, wx, -56, 14, '#C8A86A', 3); c.drawLine(wx, -112, wx, 0, ink(3)); c.drawLine(wx - 56, -56, wx + 56, -56, ink(3))
    c.restore()
    sand_kadhai(c, x + 150 * s, y - 250 * s, .62 * s, t)
    peanut_heap(c, x - 150 * s, y - 252 * s, .9 * s, 22)
    if sign: dtext(c, sign, x, y - 140 * s, int(46 * s), SERIF, '#FFF3C4', 'center', 255, wght=700)
    if board:
        rect(c, x - 230 * s, y - 520 * s, x + 230 * s, y - 440 * s, '#F2C84A', 4, r=10)
        c.drawLine(x - 200 * s, y - 440 * s, x - 200 * s, y - 252 * s, ink(6 * s, '#6A4220')); c.drawLine(x + 200 * s, y - 440 * s, x + 200 * s, y - 252 * s, ink(6 * s, '#6A4220'))
        dtext(c, board, x, y - 466 * s, int(44 * s), SERIF, '#B3262A', 'center', 255, wght=700)

def bori(c, x, y, s=1.0, label='मूँगफली', bulge=0.0, open_top=False, pebbles=False):
    """jute sack; bulge 0..1 makes it fatter (heavy); open_top shows peanuts (and pebbles) at the mouth"""
    from doc import text as dtext, SERIF
    w = 90 + 40 * bulge
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-w, 0); p.cubicTo(-w - 20, -120, -70, -190, -40, -200); p.lineTo(40, -200); p.cubicTo(70, -190, w + 20, -120, w, 0); p.close(); shape(c, p, '#C8A870', 5)
    for k in range(5): c.drawLine(-w + 30 + k * (2 * w - 60) / 4, -20, -w + 40 + k * (2 * w - 60) / 4, -170, ink(1.5, '#9A7A48', 120))
    if label: dtext(c, label, 0, -70, 36, SERIF, '#5A3A1A', 'center', 255, wght=700)
    c.restore()
    if open_top:
        for k in range(5):
            kx, ky = x + (-36 + k * 18) * s, y - (204 + (k % 2) * 8) * s
            if pebbles and k % 2: kankad(c, kx, ky, .9 * s, k)
            else: moongfali(c, kx, ky, .9 * s, rot=k * 50)
    else: c.drawLine(x - 44 * s, y - 190 * s, x + 44 * s, y - 190 * s, ink(6 * s, '#8A6A3A'))

def kaanta(c, x, y, s=1.0, t=0.0, reading='', tilt=0.0):
    """platform weighing scale with a round dial on a post; x,y = bottom centre of the platform; sack goes on top at y - 70*s.
    tilt 0..1 swings the needle; reading = text under the dial"""
    from doc import text as dtext, SERIF
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -170, -70, 170, -30, '#4A6A8A', 5, r=8); rect(c, -150, -30, 150, 0, '#3A4A5A', 4)
    rect(c, 150, -420, 180, -70, '#4A6A8A', 4)
    circ(c, 165, -470, 80, '#FBF8EE', 6)
    for k in range(9):
        a = -math.pi * .9 + k * math.pi * .8 / 8 + math.pi * .05
        c.drawLine(165 + 64 * math.cos(a), -470 + 64 * math.sin(a), 165 + 74 * math.cos(a), -470 + 74 * math.sin(a), ink(3))
    a = -math.pi * .85 + tilt * math.pi * .7 + .03 * math.sin(t * 20) * (0 < tilt < 1)
    c.drawLine(165, -470, 165 + 60 * math.cos(a), -470 + 60 * math.sin(a), ink(6, '#D94F4A')); circ(c, 165, -470, 9, INK, 0.1)
    c.restore()
    if reading:
        rect(c, x + 250 * s, y - 520 * s, x + 470 * s, y - 430 * s, '#FFFDF6', 4, r=12)
        dtext(c, reading, x + 360 * s, y - 455 * s, int(52 * s), SERIF, '#B3262A', 'center', 255, wght=700)

def tub(c, x, y, s=1.0, t=0.0, floats=0, sinks=0, splash_k=0.0, layer='all'):
    """big round tin tub of water seen a little from above; floats = peanuts bobbing on top, sinks = pebbles visible at the bottom.
    x,y = bottom centre (~520*s wide, 230*s tall). layer 'back' draws only the rim/back; 'front' the front wall."""
    r = random.Random(6)
    if layer in ('all', 'back'):
        oval(c, x - 260 * s, y - 250 * s, x + 260 * s, y - 170 * s, '#8A9AA8', 5)
        oval(c, x - 240 * s, y - 242 * s, x + 240 * s, y - 178 * s, '#6EB8E0', 3)
        for i in range(sinks):     # pebbles seen through the water
            kankad(c, x + r.uniform(-190, 190) * s, y + r.uniform(-225, -195) * s, .8 * s, i)
        c.drawRect(skia.Rect(x - 230 * s, y - 240 * s, x + 230 * s, y - 180 * s), fp('#6EB8E0', 110))
        for i in range(floats):
            px = x + r.uniform(-200, 200) * s; py = y + r.uniform(-232, -192) * s + 4 * math.sin(t * 3 + i)
            moongfali(c, px, py, .8 * s, rot=r.uniform(-90, 90))
    if layer in ('all', 'front'):
        p = skia.Path(); p.moveTo(x - 260 * s, y - 210 * s); p.lineTo(x - 230 * s, y); p.lineTo(x + 230 * s, y); p.lineTo(x + 260 * s, y - 210 * s)
        p.arcTo(skia.Rect(x - 260 * s, y - 250 * s, x + 260 * s, y - 170 * s), 0, 180, False); p.close(); shape(c, p, '#A8B4C0', 5)
        for k in (1, 2): c.drawLine(x - (245 - k * 6) * s, y - (210 - k * 60) * s, x + (245 - k * 6) * s, y - (210 - k * 60) * s, ink(3, '#7A8A98'))
    if splash_k > 0:
        for i in range(8):
            a = math.pi * (.15 + .7 * i / 7); d = 160 * splash_k * s
            circ(c, x + math.cos(a) * d * 1.6, y - 230 * s - math.sin(a) * d * (1 - splash_k * .5) * 1.4, 12 * s * (1 - splash_k * .6), '#AEE0F8', 2)

def pour_sack(c, x, y, s, t, t0, dur=1.6, pebbles=True):
    """sack tipped over a tub at (x,y = tub bottom centre): peanuts and pebbles fall in between t0 and t0+dur"""
    if t < t0 - .4: return
    k = min(1.0, max(0.0, (t - t0 + .4) / .4))
    c.save(); c.translate(x + 60 * s, y - 420 * s); c.rotate(-120 * k); bori(c, 0, 100, .8 * s, label=None); c.restore()
    r = random.Random(8)
    for i in range(14):
        u = (t - t0 - i * dur / 20) / .6
        if not 0 <= u <= 1: continue
        px, py = x + r.uniform(-70, 70) * s, lerp(y - 420 * s, y - 215 * s, u * u)
        if pebbles and i % 3: kankad(c, px, py, .9 * s, i)
        else: moongfali(c, px, py, .9 * s, rot=i * 40)

def pebbles_spill(c, x, y, s=1.0, n=12, spread=320, seed=4):
    r = random.Random(seed)
    for i in range(n): kankad(c, x + r.uniform(-spread, spread) * s, y - r.uniform(0, 30) * s, s, i)

def nakli_daant(c, x, y, s=1.0, rot=0.0):
    """flying false teeth (comedy): pink gum with white teeth"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = skia.Path(); p.moveTo(-40, -6); p.quadTo(0, -34, 40, -6); p.quadTo(0, 6, -40, -6); p.close(); shape(c, p, '#F08AA0', 3)
    for k in range(6): rect(c, -32 + k * 11, -8, -24 + k * 11, 6, '#FFFFFF', 2, r=2)
    c.restore()

def pebble_basket(c, x, y, s=1.0):
    """a टोकरी heaped with pebbles"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-120, -110); p.lineTo(120, -110); p.lineTo(90, 0); p.lineTo(-90, 0); p.close(); shape(c, p, '#B8863E', 5)
    for k in range(5): c.drawLine(-110 + k * 55, -104, -84 + k * 42, -4, ink(2, '#7A5A2A', 160))
    c.restore()
    for i in range(16): kankad(c, x + (-100 + (i % 8) * 28 + (14 if i >= 8 else 0)) * s, y - (118 + (16 if i >= 8 else 0)) * s, s, i)

def chaupal_peepal(c, t=0.0):
    """village chaupal: houses, a big peepal at left, a raised platform"""
    village(c, t); peepal(c, 330, 770, .85)
    rect(c, 120, 740, 560, 790, '#C8B08A', 4, r=6)


# ---------------------------------------------------------------- गाँव में मोमो (2026-12-15): momos, steamer, giant pot + flying lid, momo cart, Tondumal's sweet shop
PAPPU = dict(BOY, **_c('#2AA8A0'), patches=True)
MOMO_AMMA = dict(WOMAN, **_c('#C8683A'), jama='#D8844A', hat_col='#E8C890', patches=True)
MAUSI = dict(WOMAN, **_c('#7A4AB0'), jama='#9A6AC8', hat_col='#F2C84A')
TONDUMAL = dict(SETH, **_c('#E8602A'), pagdi='#F2C84A', pagdi_band='#D94F4A', jama='#FFE8C8', sash='#E8602A', fat=True)
LALLU = dict(SERVANT, **_c('#3A7EC8'), pagdi='#F2F0E8', jama='#DCE8F4', thin=True)
MOMO_COL, MOMO_HARD = '#FBF4E2', '#C8803A'

def momo(c, x, y, s=1.0, rot=0.0, hard=False, steam=False, t=0.0):
    """one dumpling, x,y = bottom centre (about 70*s wide, 56*s tall). hard=True: the fried rock-hard jumbo momo"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    col = MOMO_HARD if hard else MOMO_COL
    p = skia.Path(); p.moveTo(-36, 0); p.cubicTo(-46, -30, -20, -54, 0, -58); p.cubicTo(20, -54, 46, -30, 36, 0); p.close(); shape(c, p, col, 3.5)
    for k in range(4):
        q = skia.Path(); q.moveTo(-4 + k * 3, -56); q.quadTo(-22 + k * 12, -34, -26 + k * 17, -8); c.drawPath(q, ink(2, '#8A6A3A' if hard else '#C8B48A', 200))
    if hard:
        c.drawLine(-20, -18, -6, -26, ink(2.5, '#7A4A1A')); c.drawLine(10, -14, 22, -24, ink(2.5, '#7A4A1A'))
    if steam:
        for k in range(2):
            ph = (t * .7 + k * .5) % 1
            c.drawCircle(-10 + k * 20 + 6 * math.sin(ph * 6), -70 - 70 * ph, 8 + 8 * ph, fp('#FFFFFF', 150 * (1 - ph), blur=4))
    c.restore()

def samosa(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-40, 0), (0, -64), (40, 0)], '#D8963A', 3.5); c.drawLine(0, -60, -6, -4, ink(2, '#A86A1A', 150)); c.restore()

def momo_plate(c, x, y, s=1.0, n=6, chutney=True, hard=False, t=0.0, steam=True):
    """steel plate with momos and a small bowl of red chutney; x,y = plate centre bottom"""
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -130, -36, 130, 8, '#C8CED6', 4); oval(c, -104, -28, 104, 0, '#DCE0E6', 2)
    c.restore()
    pos = [(-70, -10), (-20, -6), (30, -10), (-45, -34), (5, -30), (55, -32), (-20, -52)]
    for k in range(min(n, 7)):
        momo(c, x + pos[k][0] * s, y + pos[k][1] * s, .62 * s, 0, hard=hard, steam=steam and k == 4, t=t)
    if chutney:
        oval(c, x + 70 * s, y - 34 * s, x + 128 * s, y - 2 * s, '#F2F0E8', 3); oval(c, x + 76 * s, y - 32 * s, x + 122 * s, y - 20 * s, '#D93A2A', 1.5)

def steamer(c, x, y, s=1.0, t=0.0, tiers=3, open_top=False, n=5, glow=False):
    """round bamboo steamer stack on a small steel pot; x,y = bottom centre (about (90 + 70*tiers)*s tall)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow: c.drawCircle(0, -160, 200, fp('#FFE08A', 90, blur=40))
    rect(c, -110, -80, 110, 0, '#9AA2AA', 4, r=12)
    top = -80
    for k in range(tiers):
        y0 = -80 - (k + 1) * 64
        rect(c, -120, y0, 120, y0 + 64, '#D8B070', 4, r=10)
        for j in range(5): c.drawLine(-110, y0 + 12 + j * 10, 110, y0 + 12 + j * 10, ink(1.5, '#A8804A', 120))
        top = y0
    if open_top:
        oval(c, -116, top - 14, 116, top + 14, '#F2E2B8', 3)
        for k in range(n):
            momo(c, -76 + k * 38, top + 8 - (k % 2) * 10, .55, 0)
    else:
        p = skia.Path(); p.moveTo(-124, top + 4); p.cubicTo(-110, top - 90, 110, top - 90, 124, top + 4); p.close(); shape(c, p, '#C89A58', 4)
        circ(c, 0, top - 66, 14, '#A8783A', 3)
    c.restore()
    for k in range(3):
        ph = (t * .6 + k * .33) % 1; sx = x + (-60 + k * 60) * s; sy = y + (top - (60 if not open_top else 10)) * s
        q = skia.Path(); q.moveTo(sx, sy); q.cubicTo(sx - 24 * s, sy - (50 + 60 * ph) * s, sx + 24 * s, sy - (80 + 60 * ph) * s, sx, sy - (130 + 80 * ph) * s)
        c.drawPath(q, ink(8 * s, '#FFFFFF', 180 * (1 - ph)))

def dhakkan(c, x, y, s=1.0, rot=0.0):
    """the big pot's steel lid, x,y = centre"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = skia.Path(); p.moveTo(-190, 20); p.cubicTo(-170, -60, 170, -60, 190, 20); p.close(); shape(c, p, '#B8C0CA', 5)
    rect(c, -30, -58, 30, -36, '#5A626A', 3, r=8); c.restore()

def bada_bhagona(c, x, y, s=1.0, t=0.0, shake=0.0, lid=True, puff=0.0, full=True):
    """Tondumal's giant steel pot (about 330*s tall). shake 0..1 = trembling; puff 0..1 = steam jets from the sides; lid=False: lid gone"""
    jx = shake * 7 * math.sin(t * 53); jr = shake * .02 * math.sin(t * 41)
    c.save(); c.translate(x + jx, y); c.rotate(jr); c.scale(s, s)
    rect(c, -230, -300, 230, 0, '#B8C0CA', 6, r=24)
    c.drawLine(-230, -250, 230, -250, ink(4, '#7A828A')); c.drawRect(skia.Rect(-200, -230, -150, -30), fp('#FFFFFF', 80))
    for sx in (-1, 1): rect(c, min(sx * 230, sx * 280), -230, max(sx * 230, sx * 280), -206, '#5A626A', 4, r=8)
    if lid:
        dhakkan(c, 0, -300, 1.25)
    elif full:
        for k in range(6): momo(c, -150 + k * 60, -290 - (k % 2) * 16, .8)
    c.restore()
    if puff > 0:
        for sx in (-1, 1):
            for k in range(3):
                ph = (t * 1.6 + k * .33) % 1
                c.drawCircle(x + jx + sx * (270 + 120 * ph) * s, y - (330 + 30 * k) * s, (20 + 30 * ph) * s, fp('#FFFFFF', 200 * puff * (1 - ph), blur=6))

def momo_rain(c, t, t0, x, y0=700, y1=1000, n=14, dur=1.8, spread=750, seed=3):
    """momos flying up out of the pot (from x,y0) and landing all around on the ground y1"""
    r = random.Random(seed)
    for i in range(n):
        dx = r.uniform(-spread, spread); h = r.uniform(500, 800); d0 = r.uniform(0, .5); land = y1 + r.uniform(-30, 40)
        u = (t - t0 - d0) / dur
        if u < 0: continue
        u = min(u, 1.0)
        momo(c, x + dx * u, lerp(y0, land, u) - h * 4 * u * (1 - u), 1.0, rot=0 if u >= 1 else u * 5 * (1 if dx > 0 else -1))

def momo_on_head(c, x, y, s, face=0.0, t=0.0):
    """a fat momo sitting on an actor's head like a cap (x,y = feet)"""
    momo(c, x + face * 20 * s, y - (-HEAD_CY + 62) * s, 1.5 * s, 0, steam=True, t=t)

def note100(c, x, y, s=1.0, rot=0.0):
    from doc import text as dtext, SERIF
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(c, -90, -44, 90, 44, '#B8A0D8', 4, r=6); circ(c, 40, 0, 24, '#D8C8F0', 2)
    dtext(c, '₹100', -26, 14, 36, SERIF, '#4A2A7A', 'center', 255, wght=700); c.restore()

def momo_thela(c, x, y, s=1.0, t=0.0, sign='गरम मोमो ₹10', n=5, plates=True, glow=False):
    """Pappu + Amma's small cart (draw IN FRONT of Amma standing at x). bamboo steamer on a little steel stove at right, plates at left"""
    from doc import text as dtext, SERIF
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -280, -230, 280, -90, '#2E8A9A', 5, r=10)
    for k in range(4): c.drawLine(-270, -200 + k * 30, 270, -200 + k * 30, ink(2, '#1E6A7A', 110))
    rect(c, -300, -250, 300, -226, '#7A4A22', 4, r=6)
    for wx in (-180, 180): circ(c, wx, -56, 56, '#5A3A1E', 5); circ(c, wx, -56, 14, '#C8A86A', 3); c.drawLine(wx, -112, wx, 0, ink(3)); c.drawLine(wx - 56, -56, wx + 56, -56, ink(3))
    c.restore()
    steamer(c, x + 170 * s, y - 250 * s, .62 * s, t, tiers=2, glow=glow)
    if plates:
        momo_plate(c, x - 170 * s, y - 252 * s, .62 * s, n=n, t=t)
    if sign:
        dtext(c, sign, x, y - 140 * s, int(46 * s), SERIF, '#FFF3C4', 'center', 255, wght=700)

def tondumal_shop(c, t=0.0, name='तोंदूमल स्वीट्स', rate='समोसे ₹50 प्लेट', board=None):
    """Seth Tondumal's big sweet shop at the right of the chaupal (he stands ~x 1500 behind, then tondumal_counter)"""
    from doc import text as dtext, SERIF
    rect(c, 1080, 380, 1880, 770, '#FFF0D8', 5)
    for k in range(9): rect(c, 1080 + k * 90, 380, 1125 + k * 90, 420, '#E8602A', 0.1)
    rect(c, 1240, 270, 1860, 360, '#F2C84A', 5, r=14); dtext(c, name, 1550, 334, 58, SERIF, '#B3401A', 'center', 255, wght=700)
    for k in range(10): circ(c, 1262 + k * 66, 280, 7, '#FFFFFF' if int(t * 3 + k) % 2 else '#FFB070', 2)
    rect(c, 1110, 450, 1330, 640, '#BEE4F4', 4); c.drawLine(1220, 450, 1220, 640, ink(4))
    if board: sign_board(c, 1640, 500, board, s=.62, col='#FFE08A')
    elif rate: sign_board(c, 1640, 500, rate, s=.62, col='#FFFFFF')

def tondumal_counter(c, t=0.0, jumbo=False, empty=False):
    rect(c, 1180, 760, 1880, 960, '#F2D8B0', 5, r=8); rect(c, 1160, 740, 1900, 776, '#E8602A', 4, r=6)
    if empty: return
    if jumbo:
        for k in range(4): momo(c, 1320 + k * 140, 744, 1.3, hard=True)
    else:
        jalebi_tray(c, 1330, 740, .8)
        for k in range(5): samosa(c, 1500 + k * 70, 742, .9)

def sundarpur(c, t=0.0, rate='समोसे ₹50 प्लेट', board=None, eve=False):
    """Sundarpur chaupal: houses, peepal at left-centre, Tondumal Sweets at right"""
    village(c, t)
    peepal(c, 760, 770, .75)
    tondumal_shop(c, t, rate=rate, board=board)
    if eve:
        c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#2A2A5A', 70)); _mist(c, t, 760, 34)


# ================================================================ 2026-12-16: PANCHATANTRA / JUNGLE — talking animals + river sets
# monkey(), magar() (crocodile), jamun_tree(), nadi() river set, mid_river(), magar_ghar(), bargad() (banyan), topi_tokri()
FUR, FUR_D, FACE_L = '#9A6334', '#7A4A24', '#F4D2A4'
CROC, CROC_D, CROC_B = '#5FAE4E', '#3E8A3A', '#DDEB9E'
JAMUN = '#4A2A6A'
WL = 770                      # river water line in nadi()/mid_river()

def jamun(c, x, y, s=1.0):
    oval(c, x - 11 * s, y - 15 * s, x + 11 * s, y + 15 * s, JAMUN, 2.5); circ(c, x - 4 * s, y - 6 * s, 3 * s, '#9A7AC0', 0.1)

def jamun_bundle(c, x, y, s=1.0):
    """jamuns tied in a big leaf (पत्ते की पोटली); x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-70, -10); p.quadTo(0, 20, 70, -10); p.quadTo(60, -90, 0, -110); p.quadTo(-60, -90, -70, -10); p.close(); shape(c, p, '#5AA84A', 4)
    for k in range(6): jamun(c, -36 + (k % 3) * 36, -80 - (k // 3) * 22, 1.1)
    c.drawLine(0, -10, 0, -100, ink(2.5, '#3E7A30')); c.restore()

_MK_HAND = {  # (hand x, hand y) for the RIGHT arm in monkey space (face=+1 means looking right)
    'down': (62, -80), 'up': (80, -300), 'wave': (95, -300), 'eat': (28, -205), 'fist': (70, -300), 'scratch': (30, -310),
    'throw': (120, -240), 'present': (110, -170), 'chest': (10, -150), 'hold': (40, -120), 'hip': (55, -125), 'branch': (60, -360)}

def monkey(c, x, y, s=1.0, t=0.0, face=1.0, talk=False, eyes='dot', mouth=None, arms=('down', 'down'), pose='stand',
           walk=False, hold=None, cap=None, brow=0.0, tail_sway=1.0, phase=0.0, shiver=False):
    """cartoon monkey (चंचल). x,y = feet (pose 'hang': x,y = the branch it hangs from by its tail, head down).
    face: +1 looks right, -1 left (0..±1 turns the face). arms=(back arm, front arm) from _MK_HAND.
    hold(c, hx, hy) draws something in the front hand. cap = colour of a little cap on its head (टोपी)."""
    d = 1 if face >= 0 else -1; f = abs(face)
    if shiver: x += 3 * math.sin(t * 47)
    bob = 3 * math.sin(t * 2.4 + phase)
    if mouth is None: mouth = ('open', 'mid', 'smile', 'mid')[int(t * 9) % 4] if talk else 'smile'
    if blink(t, 2.9, phase): eyes = 'closed'
    c.save(); c.translate(x, y)
    if pose == 'hang': c.rotate(180); d = -d
    c.scale(s * d, s)
    if pose == 'hang': c.translate(0, -30)
    sit = pose == 'sit'
    by = -bob + (40 if sit else 0)
    # tail (behind)
    tp = skia.Path(); tp.moveTo(-34, -70 + by)
    if pose == 'hang':
        tp.cubicTo(-90, -20, -60, 40, -10, 30); tp.cubicTo(30, 20, 30, -10, 0, -14)
    else:
        sw = 14 * math.sin(t * 2.2 + phase) * tail_sway
        tp.cubicTo(-120, -40, -150, -160 + sw, -110, -200 + sw); tp.cubicTo(-80, -230 + sw, -60, -190 + sw, -84, -176 + sw)
    c.drawPath(tp, ink(17, FUR_D)); c.drawPath(tp, ink(11, FUR))
    # legs
    if sit:
        for k in (-1, 1):
            lp = skia.Path(); lp.moveTo(k * 22, -60 + by); lp.quadTo(k * 22 + 40, -70 + by, k * 22 + 46, -14); c.drawPath(lp, ink(15, FUR_D)); c.drawPath(lp, ink(9, FUR))
            oval(c, k * 22 + 26, -22, k * 22 + 70, 0, FACE_L, 3)
    else:
        for k, ph in ((-1, 0), (1, math.pi)):
            sw = 18 * math.sin(t * 11 + ph + phase) if walk else 0
            lp = skia.Path(); lp.moveTo(k * 24, -60 + by); lp.quadTo(k * 30 + sw * .5, -30, k * 22 + sw, -8); c.drawPath(lp, ink(15, FUR_D)); c.drawPath(lp, ink(9, FUR))
            oval(c, k * 22 + sw - 14, -18, k * 22 + sw + 26, 2, FACE_L, 3)
    # body
    oval(c, -52, -178 + by, 52, -46 + by, FUR, 5); oval(c, -30, -150 + by, 34, -58 + by, FACE_L, 0.1)
    # arms
    def arm(name, back):
        hx_, hy_ = _MK_HAND.get(name, _MK_HAND['down'])
        if name == 'fist': hx_ += 10 * math.sin(t * 14)
        if name == 'wave': hx_ += 16 * math.sin(t * 9)
        if name == 'scratch': hx_ += 8 * math.sin(t * 16)
        sx = 30 if not back else -30
        if back: hx_ = -hx_ * .8 if name in ('down', 'hip', 'up', 'wave', 'fist') else hx_ - 30
        ap = skia.Path(); ap.moveTo(sx, -150 + by); ap.quadTo((sx + hx_) / 2 + (18 if not back else -18), (-150 + hy_) / 2 + 30 + by / 2, hx_, hy_ + by * .5)
        c.drawPath(ap, ink(15, FUR_D)); c.drawPath(ap, ink(9, FUR)); circ(c, hx_, hy_ + by * .5, 13, FACE_L, 3)
        return hx_, hy_ + by * .5
    arm(arms[0], True)
    # head
    hy0 = -232 + by
    for k in (-1, 1): circ(c, k * 66 + f * 10, hy0 + 4, 24, FUR, 4); circ(c, k * 66 + f * 10, hy0 + 4, 12, FACE_L, 0.1)
    circ(c, 0, hy0, 66, FUR, 5)
    fx = f * 16
    for k in (-1, 1): circ(c, fx + k * 20, hy0 - 6, 30, FACE_L, 0.1)
    oval(c, fx - 40, hy0 + 2, fx + 40, hy0 + 50, FACE_L, 0.1)
    p = skia.Path(); p.addCircle(fx - 20, hy0 - 6, 30); p.addCircle(fx + 20, hy0 - 6, 30); p.addOval(skia.Rect(fx - 40, hy0 + 2, fx + 40, hy0 + 50))
    # eyes
    for k in (-1, 1):
        ex, ey = fx + k * 18, hy0 - 8
        if eyes == 'closed': c.drawLine(ex - 9, ey, ex + 9, ey, ink(4))
        elif eyes == 'half': c.drawLine(ex - 10, ey - 2, ex + 10, ey - 2, ink(4)); circ(c, ex, ey + 4, 5, INK, 0.1)
        elif eyes == 'wide': circ(c, ex, ey, 14, '#FFFFFF', 3); circ(c, ex + 3, ey, 6, INK, 0.1)
        elif eyes == 'happy':
            q = skia.Path(); q.moveTo(ex - 10, ey + 3); q.quadTo(ex, ey - 10, ex + 10, ey + 3); c.drawPath(q, ink(4))
        else: circ(c, ex, ey, 11, '#FFFFFF', 2.5); circ(c, ex + 3, ey + 1, 6.5, INK, 0.1); circ(c, ex + 5, ey - 2, 2.2, '#FFFFFF', 0.1)
        if brow: c.drawLine(ex - 12, ey - 22 - 6 * brow, ex + 12, ey - 22 - 6 * brow * (-k * .3 + 1), ink(4))
    circ(c, fx - 5, hy0 + 18, 2.8, INK, 0.1); circ(c, fx + 5, hy0 + 18, 2.8, INK, 0.1)
    my = hy0 + 34
    if mouth in ('open', 'o', 'mid'):
        h = {'open': 14, 'o': 12, 'mid': 7}[mouth]; w = 7 if mouth == 'o' else 15
        oval(c, fx - w, my - h / 2, fx + w, my + h, '#7A2A2A', 3)
    elif mouth == 'flat': c.drawLine(fx - 12, my + 2, fx + 12, my + 2, ink(4))
    elif mouth == 'sad':
        q = skia.Path(); q.moveTo(fx - 14, my + 8); q.quadTo(fx, my - 4, fx + 14, my + 8); c.drawPath(q, ink(4))
    elif mouth == 'grin':
        q = skia.Path(); q.moveTo(fx - 22, my - 2); q.quadTo(fx, my + 22, fx + 22, my - 2); q.close(); shape(c, q, '#FFFFFF', 3)
    else:
        q = skia.Path(); q.moveTo(fx - 16, my); q.quadTo(fx, my + 14, fx + 16, my); c.drawPath(q, ink(4))
    # hair tuft / cap
    if cap:
        cp = skia.Path(); cp.moveTo(-56, hy0 - 34); cp.quadTo(0, hy0 - 120, 56, hy0 - 34); cp.close(); shape(c, cp, cap, 4)
        rect(c, -60, hy0 - 42, 60, hy0 - 28, cap, 3, r=6)
    else:
        for k in (-1, 0, 1): c.drawLine(k * 8, hy0 - 64, k * 14, hy0 - 84, ink(5, FUR_D))
    hx_, hy_ = arm(arms[1], False)
    if hold: hold(c, hx_, hy_)
    c.restore()

def magar(c, x, y, s=1.0, t=0.0, face=1.0, talk=False, eyes='dot', jaw=None, wife=False, water=None, mood='smile',
          swim=False, rider=None, sink=0.0, phase=0.0, tears_=False):
    """cartoon crocodile (मगरू). x,y = middle of its belly line (put y on the water line WL when swimming).
    face +1 = snout to the right. jaw 0..1 opens the mouth (talk=True flaps it). wife=True: lashes + a pink flower (मगरी).
    water=y: everything below y is under the water (clipped) with ripples. rider(c, bx, by) draws someone on its back
    at the back point (bx, by) in world coordinates. sink 0..1 lowers it into the water."""
    d = 1 if face >= 0 else -1
    bob = 5 * math.sin(t * 2 + phase) + sink * 120 * s
    if jaw is None: jaw = (.15 + .55 * abs(math.sin(t * 11))) if talk else (.0 if mood != 'laugh' else .5 + .2 * math.sin(t * 14))
    if blink(t, 3.3, phase): eyes = 'closed'
    if water is not None:
        c.save(); c.clipRect(skia.Rect(-4000, -4000, 6000, water + 6))
    c.save(); c.translate(x, y + bob); c.scale(s * d, s)
    body, dark, belly = (CROC, CROC_D, CROC_B) if not wife else ('#7CBF5E', '#5A9A44', '#EEF4B4')
    sw = 20 * math.sin(t * (5 if swim else 1.5) + phase)
    # tail
    tl = skia.Path(); tl.moveTo(-200, -60); tl.cubicTo(-330, -50 + sw, -430, -20 + sw * 1.5, -520, -40 + sw * 2); tl.cubicTo(-420, 10 + sw, -300, 20, -200, 20); tl.close(); shape(c, tl, body, 5)
    for k in range(5): poly(c, [(-230 - k * 55, -54 + sw * k * .3), (-250 - k * 55, -82 + sw * k * .3), (-268 - k * 55, -50 + sw * k * .3)], dark, 3)
    # legs
    for lx, ph in ((-120, 0), (90, 2)):
        kk = 14 * math.sin(t * 8 + ph) if swim else 0
        rect(c, lx - 22 + kk, 0, lx + 22 + kk, 60, body, 4, r=14); oval(c, lx - 34 + kk, 46, lx + 30 + kk, 72, dark, 3)
    # body
    oval(c, -230, -110, 200, 40, body, 5)
    bp = skia.Path(); bp.addOval(skia.Rect(-200, -20, 180, 40)); c.save(); c.clipPath(skia.Path().addOval(skia.Rect(-230, -110, 200, 40))); c.drawPath(bp, fp(belly)); c.restore()
    c.drawOval(skia.Rect(-230, -110, 200, 40), ink(5))
    for k in range(5): poly(c, [(-180 + k * 70, -100), (-160 + k * 70, -134), (-140 + k * 70, -100)], dark, 3)
    # head: upper jaw rotates open
    hx0, hy0 = 170, -60
    # lower jaw
    lj = skia.Path(); lj.moveTo(hx0, hy0 + 20); lj.lineTo(hx0 + 300, hy0 + 30); lj.quadTo(hx0 + 330, hy0 + 50, hx0 + 290, hy0 + 64); lj.lineTo(hx0, hy0 + 70); lj.close(); shape(c, lj, body, 5)
    for k in range(6): poly(c, [(hx0 + 60 + k * 40, hy0 + 26), (hx0 + 70 + k * 40, hy0 + 8), (hx0 + 80 + k * 40, hy0 + 26)], '#FFFFFF', 2)
    if jaw > 0.05:
        oval(c, hx0 + 20, hy0 - 10 - 40 * jaw, hx0 + 280, hy0 + 30, '#C8505A', 3)
    c.save(); c.translate(hx0, hy0 + 20); c.rotate(-24 * jaw)
    uj = skia.Path(); uj.moveTo(-20, 0); uj.lineTo(-20, -90); uj.quadTo(60, -120, 120, -70); uj.lineTo(300, -40); uj.quadTo(350, -30, 330, 0); uj.close(); shape(c, uj, body, 5)
    for k in range(6): poly(c, [(60 + k * 40, 0), (70 + k * 40, 18), (80 + k * 40, 0)], '#FFFFFF', 2)
    circ(c, 300, -36, 8, dark, 2.5); circ(c, 320, -32, 6, dark, 2.5)
    # big eye on a bump
    ex, ey = 50, -100
    circ(c, ex, ey, 44, body, 5)
    if eyes == 'closed': c.drawLine(ex - 20, ey, ex + 22, ey, ink(5))
    elif eyes == 'half':
        circ(c, ex, ey, 30, '#FFFFFF', 3); c.drawRect(skia.Rect(ex - 34, ey - 34, ex + 34, ey - 2), fp(body)); c.drawLine(ex - 30, ey - 2, ex + 30, ey - 2, ink(4)); circ(c, ex + 8, ey + 10, 9, INK, 0.1)
    elif eyes == 'wide': circ(c, ex, ey, 34, '#FFFFFF', 3); circ(c, ex + 10, ey, 11, INK, 0.1); circ(c, ex + 13, ey - 4, 4, '#FFFFFF', 0.1)
    elif eyes == 'sly':
        circ(c, ex, ey, 30, '#FFFFFF', 3); c.drawRect(skia.Rect(ex - 34, ey - 34, ex + 34, ey - 6), fp(body)); c.drawLine(ex - 30, ey - 6, ex + 30, ey - 14, ink(4)); circ(c, ex + 14, ey + 6, 9, INK, 0.1)
    else: circ(c, ex, ey, 30, '#FFFFFF', 3); circ(c, ex + 10, ey, 10, INK, 0.1); circ(c, ex + 13, ey - 4, 3.5, '#FFFFFF', 0.1)
    if mood == 'sad': c.drawLine(ex - 26, ey - 46, ex + 26, ey - 34, ink(5))
    if mood == 'angry': c.drawLine(ex - 26, ey - 34, ex + 26, ey - 48, ink(5))
    if wife:
        for k in range(3): c.drawLine(ex + 12 + k * 10, ey - 30, ex + 18 + k * 12, ey - 48, ink(3.5))
        for k in range(6):
            a = k * math.pi / 3; circ(c, ex - 40 + 18 * math.cos(a), ey - 30 + 18 * math.sin(a), 13, '#F28AB4', 2.5)
        circ(c, ex - 40, ey - 30, 9, '#F2D24A', 2.5)
    if tears_ and eyes != 'closed':
        for k in range(2):
            yy = ey + 30 + ((t * 120 + k * 50) % 90); oval(c, ex + 18, yy, ex + 30, yy + 18, '#9AD4F4', 2)
    # smile line on the closed jaw
    if jaw <= 0.05 and mood in ('smile', 'laugh'):
        q = skia.Path(); q.moveTo(80, 2); q.quadTo(160, 16, 230, -2); c.drawPath(q, ink(3.5))
    c.restore()
    c.restore()
    if water is not None:
        c.restore()
        for k in range(3):
            r = (t * 60 + k * 70) % 210
            c.drawOval(skia.Rect(x - (260 + r) * s, water - 8 - r * .04, x + (260 + r) * s, water + 14 + r * .05), ink(3, '#E6F6FC', max(0, 200 - r)))
    if rider: rider(c, x - 10 * s * d, y + bob - 100 * s)

def jamun_tree(c, x, y, s=1.0, t=0.0, lean=1.0, fruit=True):
    """big jamun tree on the bank, leaning toward the river (to the right). Branch seats (for monkey()):
    JT_SEATS (relative, multiply by s): low branch end, top branch."""
    c.save(); c.translate(x, y); c.scale(s, s)
    tr = skia.Path(); tr.moveTo(-70, 0); tr.cubicTo(-60, -260, 40 * lean, -440, 120 * lean, -620); tr.lineTo(200 * lean, -600)
    tr.cubicTo(110 * lean, -420, 60, -240, 70, 0); tr.close(); shape(c, tr, '#6A4628', 6)
    br = skia.Path(); br.moveTo(80, -420); br.quadTo(260, -470, 440, -440); br.lineTo(440, -414); br.quadTo(260, -440, 70, -370); br.close(); shape(c, br, '#6A4628', 5)
    b2 = skia.Path(); b2.moveTo(150, -600); b2.quadTo(260, -700, 380, -760); b2.lineTo(392, -740); b2.quadTo(270, -670, 180, -570); b2.close(); shape(c, b2, '#6A4628', 4)
    for (cx, cy, r) in ((-60, -700, 170), (160, -800, 200), (380, -760, 170), (530, -560, 150), (280, -560, 150), (-120, -520, 120), (40, -540, 140)):
        circ(c, cx, cy, r, '#2E7A3E', 6)
    for (cx, cy, r) in ((-20, -760, 110), (200, -860, 120), (420, -800, 100), (540, -600, 90), (300, -620, 90)):
        circ(c, cx, cy, r, '#3E9A4A', 0.1)
    if fruit:
        rr = random.Random(5)
        for k in range(34):
            jamun(c, rr.uniform(-160, 640), rr.uniform(-900, -480) + 4 * math.sin(t * 2 + k), 1.0)
    c.restore()
JT_LOW = (430, -440)      # end of the low branch (over the water)
JT_TOP = (370, -755)      # upper branch

def _reeds(c, x, y, n=7, s=1.0, t=0.0, seed=1):
    rr = random.Random(seed)
    for k in range(n):
        xx = x + rr.uniform(-60, 60) * s; h = rr.uniform(120, 220) * s; sw = 8 * math.sin(t * 1.5 + k)
        p = skia.Path(); p.moveTo(xx, y); p.quadTo(xx + sw, y - h * .6, xx + sw * 2 + rr.uniform(-20, 20), y - h); c.drawPath(p, ink(5, '#4E8E3A'))
        if k % 2 == 0: oval(c, xx + sw * 2 - 7, y - h - 10, xx + sw * 2 + 7, y - h + 40, '#8A5A30', 2.5)

def _water(c, t, y0=WL, col0='#4AA0D0', col1='#2A6E9E', a=255):
    _grad(c, col0, col1, y0, 1080)
    for k in range(18):
        x0 = (k * 137 + t * 35 * (1 + k % 3)) % 2100 - 90; yy = y0 + 30 + (k * 53) % (1080 - y0 - 40)
        c.drawLine(x0, yy, x0 + 70 + (k % 4) * 20, yy, ink(3, '#CDEFFC', 170))

def lotus_pad(c, x, y, s=1.0, flower=False, t=0.0):
    oval(c, x - 60 * s, y - 16 * s, x + 60 * s, y + 16 * s, '#5AA84A', 3)
    if flower: lotus(c, x, y - 6 * s, s * .8, t)

def fish_jump(c, t, t0, x, y=WL, s=1.0, period=2.6, col='#F2A03A'):
    """a little fish hopping out of the water every period seconds"""
    k = ((t - t0) % period) / 1.0
    if k > 1: return
    fx = x + 160 * k * s; fy = y - 160 * s * math.sin(k * math.pi)
    c.save(); c.translate(fx, fy); c.rotate(-60 + 120 * k); c.scale(s, s)
    oval(c, -34, -14, 30, 14, col, 3); poly(c, [(-30, 0), (-56, -16), (-56, 16)], col, 3); circ(c, 16, -3, 3.5, INK, 0.1)
    c.restore()

def nadi(c, t=0.0, mode='day', tree=True, tree_x=330):
    """river set: left bank with the jamun tree leaning over the river; far bank across. Water line WL."""
    sky = {'day': ('#8FD0EC', '#E4F6FA'), 'eve': ('#F2A35A', '#FCE0A8'), 'night': ('#1E2A5A', '#3A4A7A'), 'dawn': ('#F4C8A0', '#FFF0D8')}[mode]
    _grad(c, sky[0], sky[1], 0, 640)
    if mode == 'night':
        _stars(c, t); _moon(c, 1600, 140)
    else: circ(c, 1620 if mode == 'day' else 1500, 150 if mode == 'day' else 420, 70, '#FFE08A' if mode == 'day' else '#FFB04A', 4)
    if mode in ('day', 'dawn'):
        cloud(c, 600 + (t * 8) % 300, 140, 1.0); cloud(c, 1150 + (t * 6) % 200, 230, .8)
    far = '#6EA85A' if mode != 'night' else '#2E4A4A'
    p = skia.Path(); p.moveTo(0, 640)
    for k in range(13): p.quadTo(k * 160 + 80, 560 - (k % 3) * 40, k * 160 + 160, 630)
    p.lineTo(1920, 700); p.lineTo(0, 700); p.close(); shape(c, p, far, 4)
    rect(c, 0, 680, 1920, WL, '#8EC46A' if mode != 'night' else '#3A5A44', 4)
    _water(c, t) if mode != 'night' else _water(c, t, WL, '#2A4A7A', '#14284A')
    if mode == 'eve': c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FF8A3A', 40))
    # near bank (left) with the tree
    bank = skia.Path(); bank.moveTo(0, 700); bank.lineTo(560, 720); bank.quadTo(700, 760, 760, 1080); bank.lineTo(0, 1080); bank.close()
    shape(c, bank, '#7EBA5A' if mode != 'night' else '#2E5A3A', 5)
    for k in range(10): c.drawLine(40 + k * 60, 760 + (k % 3) * 60, 50 + k * 60, 730 + (k % 3) * 60, ink(4, '#4E8E3A'))
    _reeds(c, 700, 860, 6, 1.0, t, 3)
    if tree: jamun_tree(c, tree_x, 800, .85, t)
    if mode == 'night': c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', 70))
NADI_LOW = (330 + .85 * JT_LOW[0], 800 + .85 * JT_LOW[1])     # world coords of the low branch end (monkey sits here)
NADI_TOP = (330 + .85 * JT_TOP[0], 800 + .85 * JT_TOP[1])

def mid_river(c, t=0.0, mode='day', fish=True):
    """the middle of the river: water all around, both banks far away and small"""
    sky = ('#8FD0EC', '#E4F6FA') if mode == 'day' else ('#5A7AAE', '#B8C8E0')
    _grad(c, sky[0], sky[1], 0, 560)
    circ(c, 1620, 150, 70, '#FFE08A', 4); cloud(c, 500 + (t * 8) % 300, 160, .9)
    p = skia.Path(); p.moveTo(0, 560)
    for k in range(13): p.quadTo(k * 160 + 80, 530 - (k % 2) * 20, k * 160 + 160, 556)
    p.lineTo(1920, 580); p.lineTo(0, 580); p.close(); shape(c, p, '#6EA85A', 3)
    jamun_tree(c, 160, 585, .22, t)
    _water(c, t, 575)
    if mode != 'day': c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#203060', 50))
    if fish:
        fish_jump(c, t, 0, 1500, 800, .9); fish_jump(c, t, 1.3, 300, 900, .8, col='#E8603A')
    for (lx, ly) in ((260, 980), (1700, 940)): lotus_pad(c, lx, ly, 1.0, True, t)

def magar_ghar(c, t=0.0, mode='day'):
    """the crocodiles' home on the far bank: a muddy bank with reeds, a cave in the bank, lotus pads"""
    sky = {'day': ('#8FD0EC', '#E4F6FA'), 'eve': ('#F2A35A', '#FCE0A8'), 'night': ('#1E2A5A', '#3A4A7A')}[mode]
    _grad(c, sky[0], sky[1], 0, 640)
    if mode == 'night': _stars(c, t); _moon(c, 300, 140)
    hill_ = skia.Path(); hill_.moveTo(900, 700); hill_.quadTo(1300, 380, 1920, 420); hill_.lineTo(1920, 760); hill_.lineTo(900, 760); hill_.close()
    shape(c, hill_, '#A8865A' if mode != 'night' else '#4A3E3A', 5)
    cave = skia.Path(); cave.moveTo(1300, 760); cave.quadTo(1300, 560, 1480, 560); cave.quadTo(1660, 560, 1660, 760); cave.close(); shape(c, cave, '#3A2A1E', 5)
    rect(c, 0, 680, 900, WL, '#8EC46A' if mode != 'night' else '#3A5A44', 4)
    _water(c, t) if mode != 'night' else _water(c, t, WL, '#2A4A7A', '#14284A')
    mud = skia.Path(); mud.moveTo(880, WL); mud.lineTo(1920, WL - 10); mud.lineTo(1920, 900); mud.quadTo(1300, 880, 880, WL); mud.close(); shape(c, mud, '#B89A6A', 4)
    _reeds(c, 1180, 790, 7, 1.0, t, 5); _reeds(c, 1820, 800, 6, 1.0, t, 6)
    for (lx, ly) in ((300, 880), (620, 980), (180, 1010)): lotus_pad(c, lx, ly, 1.0, lx == 300, t)
    if mode == 'eve': c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FF8A3A', 40))
    if mode == 'night': c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', 70))

def leaf_plate(c, x, y, s=1.0, n=7):
    """a feast on a big leaf (दावत), x,y = centre"""
    oval(c, x - 130 * s, y - 30 * s, x + 130 * s, y + 30 * s, '#5AA84A', 4)
    for k in range(n): jamun(c, x - 90 * s + k * 30 * s, y - 6 * s + (k % 2) * 10 * s, s)

def heart_icon(c, x, y, s=1.0, col='#E8506A'):
    p = skia.Path(); p.moveTo(x, y + 26 * s); p.cubicTo(x - 50 * s, y - 6 * s, x - 26 * s, y - 40 * s, x, y - 16 * s)
    p.cubicTo(x + 26 * s, y - 40 * s, x + 50 * s, y - 6 * s, x, y + 26 * s); p.close(); shape(c, p, col, 3)

def broken_heart(c, x, y, s=1.0, gap=0.0):
    for k in (-1, 1):
        c.save(); c.translate(x + k * gap * 30 * s, y); c.rotate(k * gap * 12)
        c.clipRect(skia.Rect(-200 if k < 0 else 0, -200, 0 if k < 0 else 200, 200)); heart_icon(c, 0, 0, s, '#9A8A9A'); c.restore()

# ---------------------------------------------------------------- topiwala (cap seller) + banyan tree for the Short
TOPI_COLS = ('#D94F4A', '#F2C84A', '#3A7EC8', '#4CB050', '#E05A8E', '#F28A2A', '#9A5AC8', '#2AA8A0')
TOPIWALA = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#3A8E9E'), hair='slick', hair_col='#1E1610', moustache=True, topi='#F2F0E8', dhoti='#F2EEE6', jama='#5AAEBE')

def cap_icon(c, x, y, s=1.0, col='#D94F4A', rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = skia.Path(); p.moveTo(-40, 0); p.quadTo(0, -70, 40, 0); p.close(); shape(c, p, col, 3.5); rect(c, -44, -6, 44, 6, col, 3, r=4)
    c.restore()

def topi_tokri(c, x, y, s=1.0, n=8, t=0.0):
    """basket of colourful caps; x,y = bottom centre (put it on the head: y = top of head)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(min(n, 9)): cap_icon(c, -70 + (k % 5) * 35, -70 - (k // 5) * 26, .7, TOPI_COLS[k % 8], rot=(k % 3 - 1) * 10)
    p = skia.Path(); p.moveTo(-110, -70); p.lineTo(110, -70); p.lineTo(80, 0); p.lineTo(-80, 0); p.close(); shape(c, p, '#C8963E', 4)
    for k in range(3): c.drawLine(-100 + k * 8, -50 + k * 20, 100 - k * 8, -50 + k * 20, ink(2.5, '#8A6420', 150))
    rect(c, -118, -78, 118, -64, '#B8862E', 3, r=6)
    c.restore()

def bargad(c, x, y, s=1.0, t=0.0):
    """big shady banyan (बरगद) with two long side branches where monkeys sit; hanging roots.
    BARGAD_SEATS: branch points (relative, × s)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(9):
        rx = -420 + k * 105; c.drawLine(rx, -560, rx + 6 * math.sin(t + k), -250 - (k % 3) * 60, ink(4, '#7A5A3A'))
    poly(c, [(-80, 0), (-55, -560), (55, -560), (80, 0)], '#6A4628', 6)
    for d in (-1, 1):
        p = skia.Path(); p.moveTo(0, -470); p.quadTo(d * 250, -560, d * 470, -540); p.lineTo(d * 470, -515); p.quadTo(d * 250, -530, 0, -430); p.close(); shape(c, p, '#6A4628', 5)
    for (cx, cy, r) in ((-380, -700, 170), (380, -700, 170), (0, -820, 230), (-170, -680, 160), (180, -680, 160)):
        circ(c, cx, cy, r, '#2E7A3E', 6)
    for (cx, cy, r) in ((-330, -760, 90), (330, -760, 90), (0, -900, 120)): circ(c, cx, cy, r, '#3E9A4A', 0.1)
    c.restore()
BARGAD_SEATS = ((-430, -540), (-250, -556), (250, -556), (430, -540))

def jungle_path(c, t=0.0, mode='day'):
    """a jungle road between villages: sky, green hills, a dirt path, bushes"""
    _grad(c, '#8FD0EC', '#E4F6FA', 0, 620); circ(c, 1620, 150, 70, '#FFE08A', 4); cloud(c, 500 + (t * 8) % 300, 150, .9)
    p = skia.Path(); p.moveTo(0, 640)
    for k in range(13): p.quadTo(k * 160 + 80, 540 - (k % 3) * 50, k * 160 + 160, 630)
    p.lineTo(1920, 700); p.lineTo(0, 700); p.close(); shape(c, p, '#6EA85A', 4)
    rect(c, 0, 690, 1920, 1080, '#8EC46A', 4)
    pa = skia.Path(); pa.moveTo(0, 870); pa.quadTo(960, 760, 1920, 860); pa.lineTo(1920, 960); pa.quadTo(960, 860, 0, 980); pa.close(); shape(c, pa, '#D8B47E', 4)
    for bx in (120, 1800):
        for k in range(3): circ(c, bx - 60 + k * 60, 720 - (k % 2) * 30, 60, '#4E8E44', 4)


# ---------------------------------------------------------------- अकबर-बीरबल: कौवों की गिनती (2026-12-17) + लकीर छोटी करो
HUKUMCHAND = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#3A8E5A'), hair='slick', hair_col='#1E1610', moustache=True,
                  pagdi='#2E7A4A', pagdi_band='#F2C84A', jama='#DDEFE0', sash='#D94F4A', fat=True)   # the jealous courtier
BHOLA = dict(SERVANT, **_c('#3A7EC8'), pagdi='#F2F0E8', jama='#DCE8F4')                              # Birbal's servant

def kauwa(c, x, y, s=1.0, t=0.0, face=1, talk=False, fly=False, eyes='dot', phase=0.0, hop=False):
    """cartoon house crow (कौवा): black body, grey collar, big white eyes. x,y = feet (fly=True: x,y = body centre-ish).
    face=1 looks right, -1 left. talk=True opens the beak (काँव!). eyes: dot / wide / closed / happy"""
    if hop: y -= 14 * s * abs(math.sin(t * 7 + phase))
    if fly: y -= 8 * s * math.sin(t * 9 + phase)
    c.save(); c.translate(x, y); c.scale(s * (1 if face >= 0 else -1), s)
    BODY, GREY, BEAK = '#2A2A33', '#6E6E7A', '#3A3A44'
    if not fly:
        c.drawLine(-10, -10, -16, 2, ink(5, '#3A3A44')); c.drawLine(12, -10, 14, 2, ink(5, '#3A3A44'))
    tl = skia.Path(); tl.moveTo(-40, -46); tl.lineTo(-92, -40); tl.lineTo(-88, -22); tl.lineTo(-38, -30); tl.close(); shape(c, tl, BODY, 3.5)
    oval(c, -50, -92, 46, -8, BODY, 4.5)
    if fly:
        wa = 40 * math.sin(t * 14 + phase)
        for sgn in (-1, 1):
            c.save(); c.translate(-6, -58); c.rotate(-60 - wa if sgn < 0 else -100 + wa)
            wg = skia.Path(); wg.moveTo(0, 0); wg.cubicTo(20, -40, 70, -70, 110, -60); wg.lineTo(70, -20); wg.cubicTo(50, -6, 30, 10, 0, 12); wg.close()
            shape(c, wg, '#1E1E26', 3.5); c.restore()
    else:
        wg = skia.Path(); wg.moveTo(-34, -70); wg.cubicTo(-10, -84, 30, -60, 14, -30); wg.cubicTo(-10, -24, -34, -40, -34, -70); wg.close(); shape(c, wg, '#1E1E26', 3)
    oval(c, -6, -112, 50, -64, GREY, 3.5)                      # grey neck collar
    circ(c, 24, -106, 34, BODY, 4.5)                           # head
    ex, ey = 30, -114
    if eyes == 'closed': c.drawLine(ex - 12, ey, ex + 12, ey, ink(4, '#FFFFFF'))
    elif eyes == 'happy':
        p = skia.Path(); p.moveTo(ex - 12, ey + 4); p.quadTo(ex, ey - 12, ex + 12, ey + 4); c.drawPath(p, ink(4, '#FFFFFF'))
    else:
        r = 15 if eyes == 'wide' else 12
        circ(c, ex, ey, r, '#FFFFFF', 2.5); circ(c, ex + 4, ey + 1, 6 if eyes == 'wide' else 6.5, '#120E0A', .1); circ(c, ex + 6, ey - 2, 2, '#FFFFFF', .1)
    op = 12 if (talk and int(t * 9) % 2 == 0) else 2
    up = skia.Path(); up.moveTo(48, -110); up.lineTo(92, -100 - op * .3); up.lineTo(50, -94); up.close(); shape(c, up, BEAK, 3)
    lo = skia.Path(); lo.moveTo(50, -94); lo.lineTo(86, -92 + op); lo.lineTo(48, -84); lo.close(); shape(c, lo, BEAK, 3)
    if talk and int(t * 9) % 2 == 0: c.drawLine(56, -96, 76, -95 + op * .4, ink(2.5, '#D94F4A'))
    c.restore()

def crow_flock(c, t, n=9, y0=90, y1=420, seed=5, s=.45, speed=60.0, x0=-120, x1=2040):
    """crows flapping across the sky (left -> right wraps around)"""
    r = random.Random(seed)
    for k in range(n):
        bx = r.uniform(0, 1); by = r.uniform(y0, y1); sp = speed * r.uniform(.7, 1.3); d = 1 if r.random() > .3 else -1
        w = x1 - x0; xx = x0 + ((bx * w + d * sp * t) % w)
        kauwa(c, xx, by + 10 * math.sin(t * 1.3 + k), s * r.uniform(.8, 1.15), t, face=d, fly=True, phase=k * 1.7)

def bahi(c, x, y, s=1.0, rot=0.0, marks=12, open_=True, col='#B3262A'):
    """red cloth ledger (बही) with tally marks; x,y = centre"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if open_:
        rect(c, -150, -100, 150, 100, col, 5, r=10)
        rect(c, -138, -90, -4, 90, '#FFF8E6', 3, r=4); rect(c, 4, -90, 138, 90, '#FFF8E6', 3, r=4)
        for k in range(marks):
            px = -122 + (k % 10) * 12 + (k // 10 % 2) * 136; py = -70 + (k // 20) * 46
            c.drawLine(px, py, px, py + 30, ink(3, '#2A1D12'))
        for k in range(4): c.drawLine(16, -60 + k * 34, 124, -60 + k * 34, ink(2.5, '#B8A888'))
    else:
        rect(c, -100, -130, 100, 130, col, 5, r=10); rect(c, -70, -40, 70, 40, '#F2C84A', 3, r=6)
    c.restore()

def gold_haar(c, x, y, s=1.0, t=0.0):
    """gold necklace reward on a tray"""
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -130, -20, 130, 30, '#C9A227', 4)
    for k in range(13):
        a = math.pi * (.08 + .84 * k / 12); circ(c, 80 * math.cos(a), -40 + 60 * math.sin(a) - 30, 11, '#F2C84A', 2.5)
    circ(c, 0, 26 - 30 + 4, 18, '#D94F4A', 3)
    c.restore()
    for k in range(3):
        a = t * 2 + k * 2.1; sx_, sy_ = x + 120 * s * math.cos(a), y - 60 * s + 40 * s * math.sin(a)
        c.drawLine(sx_ - 8, sy_, sx_ + 8, sy_, ink(3, '#FFF6C8')); c.drawLine(sx_, sy_ - 8, sx_, sy_ + 8, ink(3, '#FFF6C8'))

def chhat(c, t=0.0, mode='day', crows=True, neem=True):
    """a flat Agra rooftop (छत): sky, far domes and rooftops, a neem tree at right, parapet; floor from y=720"""
    if mode == 'eve': _grad(c, '#F2A65A', '#FBE3B8', 0, 720)
    else: _grad(c, '#8FD0EC', '#EAF6F8', 0, 720)
    circ(c, 300, 150, 62, '#FFE08A' if mode == 'day' else '#FFB86A', 4)
    if mode == 'day': cloud(c, 700 + (t * 6) % 400, 130, .8); cloud(c, 1500, 210, .6)
    for i, x in enumerate((180, 520, 860, 1240, 1620)):        # far town
        h = 150 + 50 * (i % 2)
        rect(c, x - 140, 720 - h, x + 140, 640, '#E8C9A0' if i % 2 else '#DDB98A', 4)
        if i in (1, 3):
            p = skia.Path(); p.moveTo(x - 80, 720 - h); p.quadTo(x - 80, 720 - h - 120, x, 720 - h - 140); p.quadTo(x + 80, 720 - h - 120, x + 80, 720 - h); p.close()
            shape(c, p, '#F4E6CE', 4); c.drawLine(x, 720 - h - 140, x, 720 - h - 175, ink(4))
        for k in range(3): rect(c, x - 100 + k * 80, 720 - h + 30, x - 70 + k * 80, 720 - h + 70, '#8A5A3A', 3, r=12)
    if crows: crow_flock(c, t, n=8, y0=60, y1=360, seed=11, s=.32)
    rect(c, 0, 640, 1920, 720, '#E2B77E', 5)                   # parapet
    for x in range(30, 1920, 110): rect(c, x, 655, x + 70, 705, '#C8955A', 3, r=6)
    if neem:
        rect(c, 1700, 300, 1750, 660, '#7A5A3A', 4)
        for (cx, cy, r) in ((1640, 300, 130), (1800, 280, 140), (1720, 200, 140)): circ(c, cx, cy, r, '#5E8B3D', 5)
    rect(c, 0, 715, 1920, 1080, '#D9B98A', 0)
    c.drawLine(0, 718, 1920, 718, ink(4))
    for k in range(6): c.drawLine(0, 790 + k * 55, 1920, 790 + k * 55, ink(2, '#B8925E', 90))

def takhti(c, x, y, s=1.0, l1=1.0, l2=0.0, t=0.0):
    """wooden board on a stand (for 'लकीर छोटी करो'): l1 = the emperor's line (0..1 drawn), l2 = Birbal's longer line below.
    x,y = feet of the stand"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for d in (-1, 1): c.drawLine(d * 150, 0, d * 110, -260, ink(12, '#6A4220'))
    rect(c, -260, -520, 260, -230, '#7A5232', 6, r=14); rect(c, -238, -498, 238, -252, '#2E4A3A', 3, r=8)
    if l1 > 0: c.drawLine(-110, -420, -110 + 220 * l1, -420, ink(10, '#F7F4EC'))
    if l2 > 0: c.drawLine(-200, -320, -200 + 400 * l2, -320, ink(10, '#F2C84A'))
    c.restore()


# ---------------------------------------------------------------- बर्फ़ की परी (2026-12-18, first परी/जादुई day): fairy, snow village, ice palace, परीलोक, snowman
MUNIYA = dict(GIRL, **_c('#D94F4A'), jama='#E8D8B8', patches=True)          # poor girl in her old red shawl
MUNIYA_NOSHAWL = dict(GIRL, **_c('#B8A27E'), jama='#E8D8B8', patches=True)  # after she gave the shawl to the bird
MUNIYA_NEW = dict(GIRL, **_c('#3A9AD8'), jama='#9AD4F0')                     # after the magic
RATNA = dict(SETHANI, **_c('#B3262A'), jama='#D94F6A', hat_col='#F2C84A', fat=True)   # proud rich sethani
RATNA_KIND = dict(RATNA, **_c('#E8902A'), jama='#F2B860')
PARI_BARF = dict(GIRL, **_c('#8ACCF0'), jama='#DDF2FC', sash='#5AB4E8', hair_col='#3A2418', bindi=False)
PARI_PINK = dict(GIRL, **_c('#F28AC8'), jama='#FCD8EE', sash='#E05AA8', bindi=False)
PARI_GOLD = dict(GIRL, **_c('#F2C84A'), jama='#FFF2C0', sash='#E8A020', bindi=False)
SNOW_GOLU = dict(BOY, **_c('#2AA8A0'), dhoti=None, pants='#2A4A7A')

def twinkle(c, x, y, r, col='#FFFFFF', a=255):
    """4-point sparkle star"""
    p = skia.Path(); p.moveTo(x, y - r); p.quadTo(x, y, x + r, y); p.quadTo(x, y, x, y + r); p.quadTo(x, y, x - r, y); p.quadTo(x, y, x, y - r); p.close()
    c.drawPath(p, fp(col, a))

def sparkles_around(c, t, x, y, rx=160, ry=120, n=7, col='#FFFFFF', size=14, seed=1):
    r = random.Random(seed)
    for k in range(n):
        ph = r.uniform(0, 6.28); sp = r.uniform(1.5, 3.2)
        a = (math.sin(t * sp + ph) + 1) / 2
        twinkle(c, x + rx * math.cos(ph + t * .5), y + ry * math.sin(ph * 1.7 + t * .4), size * (.4 + .8 * a), col, 120 + 135 * a)

def snowflake(c, x, y, r, col='#FFFFFF', w=4.0, rot=0.0, glow=0, a=255):
    if glow: c.drawCircle(x, y, r * 1.8, fp('#BFEFFF', glow, blur=r * .7))
    c.save(); c.translate(x, y); c.rotate(rot)
    for k in range(6):
        c.save(); c.rotate(k * 60)
        c.drawLine(0, 0, 0, -r, ink(w, col, a))
        for f in (.45, .72): c.drawLine(0, -r * f, -r * .22, -r * (f + .18), ink(w * .8, col, a)); c.drawLine(0, -r * f, r * .22, -r * (f + .18), ink(w * .8, col, a))
        c.restore()
    c.drawCircle(0, 0, w * 1.4, fp(col, a)); c.restore()

def snowfall(c, t, n=90, a=230, seed=11, speed=70, y0=-40, y1=1120, big=1.0):
    r = random.Random(seed)
    for k in range(n):
        x0, ph, sz = r.uniform(-40, 1960), r.uniform(0, 1), r.uniform(3, 8) * big
        y = y0 + ((ph * (y1 - y0) + t * speed * (sz / 5)) % (y1 - y0))
        c.drawCircle(x0 + 24 * math.sin(t * .8 + k), y, sz, fp('#FFFFFF', a))

def pari(c, x, y, s, t, spec=None, talk=False, face=0.0, eyes='dot', mouth=None, arms=('down', 'gesture'), hover=True,
         glow=True, wand=True, wing_col='#D6F2FF', crown_col='#EAF6FF', a=1.0, tiara='snow', glow_col='#CFF4FF', **kw):
    """a fairy (परी): floating girl with see-through wings, snowflake tiara, wand with a sparkling star.
    x,y = where her feet would be on the ground; she floats ~50 px above it."""
    spec = spec or PARI_BARF
    fl = (50 + 16 * math.sin(t * 1.9)) * s if hover else 0
    yy = y - fl
    if glow: c.drawCircle(x, yy - 330 * s, 360 * s, fp(glow_col, 110, blur=70 * s))
    # wings (behind), gentle flap
    fa = 1 + .08 * math.sin(t * 7)
    for side in (-1, 1):
        c.save(); c.translate(x + side * 30 * s, yy + (BODY_TOP + 70) * s); c.scale(side * s * fa, s)
        w1 = skia.Path(); w1.moveTo(0, 0); w1.cubicTo(120, -260, 330, -230, 260, -60); w1.cubicTo(220, 20, 90, 20, 0, 0); w1.close()
        w2 = skia.Path(); w2.moveTo(0, 20); w2.cubicTo(200, 40, 230, 200, 130, 220); w2.cubicTo(60, 220, 20, 120, 0, 20); w2.close()
        for wp in (w1, w2):
            c.drawPath(wp, fp(wing_col, 170 * a)); c.drawPath(wp, ink(4, '#7AB8D8', 220 * a))
        c.drawLine(20, -10, 200, -150, ink(2.5, '#FFFFFF', 200)); c.drawLine(20, 30, 150, 160, ink(2.5, '#FFFFFF', 200))
        c.restore()
    actor(c, x, yy, s, spec, t, talk=talk, face=face, eyes=eyes, mouth=mouth, arms=arms, bob=0, **kw)
    # snowflake tiara
    hx_, hy_ = _head_xy(x, yy, s); hx_ += face * 6 * s
    tp = skia.Path(); tp.moveTo(hx_ - 70 * s, hy_ - 78 * s)
    for k, (dx, dy) in enumerate(((-50, -120), (-28, -92), (0, -140), (28, -92), (50, -120), (70, -78))): tp.lineTo(hx_ + dx * s, hy_ + dy * s)
    tp.quadTo(hx_, hy_ - 100 * s, hx_ - 70 * s, hy_ - 78 * s); tp.close(); shape(c, tp, crown_col, 3.5)
    if tiara == 'star': tara(c, hx_, hy_ - 150 * s, 30 * s, '#FFE45A', glow=150, rot=math.sin(t * 2) * 8)   # तारा परी (2026-12-23)
    else: snowflake(c, hx_, hy_ - 150 * s, 20 * s, '#9ADCFF', 3.5 * s + 1, rot=t * 20)
    # wand in the right hand
    if wand:
        a_ = arms[1]
        if isinstance(a_, str):
            from core import ARM
            hxw, hyw = ARM[a_][1]; hxw = -hxw
        else:
            hxw, hyw = 152, -352
        wx, wy = x + hxw * s, yy + hyw * s
        tx_, ty_ = wx + 70 * s, wy - 150 * s
        c.drawLine(wx, wy, tx_, ty_, ink(9 * s + 2, '#F2F0FA')); c.drawLine(wx, wy, tx_, ty_, ink(3 * s + 1, '#8AA8C8'))
        c.drawCircle(tx_, ty_, 60 * s, fp('#FFF6B0', 150 + 80 * math.sin(t * 6), blur=22 * s))
        st = skia.Path()
        for j in range(10):
            rr = (44 if j % 2 == 0 else 18) * s; aa = j * math.pi / 5 - math.pi / 2 + t * .8
            (st.moveTo if j == 0 else st.lineTo)(tx_ + rr * math.cos(aa), ty_ + rr * math.sin(aa))
        st.close(); shape(c, st, '#FFE45A', 3)
        sparkles_around(c, t, tx_, ty_, 90 * s, 80 * s, n=5, col='#FFF8C8', size=14 * s + 4, seed=3)
    sparkles_around(c, t, x, yy - 300 * s, 260 * s, 280 * s, n=9, col='#FFFFFF', size=12 * s + 4, seed=7)

def magic_burst(c, t, t0, x, y, dur=1.6, r=600, col='#FFFFFF'):
    """transformation flash: expanding glow + ring of sparkles + flying snowflakes"""
    k = (t - t0) / dur
    if not 0 <= k <= 1: return
    a = math.sin(math.pi * k)
    c.drawCircle(x, y, r * (.3 + .9 * k), fp('#E8FAFF', 230 * a, blur=80))
    for j in range(14):
        ang = j * 2 * math.pi / 14 + k * 2
        twinkle(c, x + r * k * math.cos(ang), y + r * .7 * k * math.sin(ang), 34 * (1 - k * .5), col, 255 * a)
        snowflake(c, x + r * .6 * k * math.cos(ang + .2), y + r * .5 * k * math.sin(ang + .2), 16, '#BFEFFF', 3, rot=k * 200, a=255 * a)

def pine(c, x, y, s=1.0, snow=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -18, -60, 18, 0, '#6A4A2A', 4)
    for k, (w, yy) in enumerate(((150, -60), (120, -170), (88, -270))):
        poly(c, [(-w, yy), (0, yy - 160), (w, yy)], '#2E7A5A', 4)
        if snow: poly(c, [(-w * .55, yy - 70), (0, yy - 160), (w * .55, yy - 70), (w * .2, yy - 60), (0, yy - 80), (-w * .25, yy - 58)], '#FFFFFF', 3)
    c.restore()

def snow_hut(c, x, y, s=1.0, t=0.0, lit=True):
    """Muniya's small broken hut, snow on the roof; x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -220, -260, 220, 0, '#B8915E', 5)
    for k in range(5): c.drawLine(-200 + k * 90, -250, -190 + k * 90, -10, ink(2, '#8A6A3A', 120))
    poly(c, [(-270, -240), (0, -420), (270, -240)], '#8A6A3A', 5)
    p = skia.Path(); p.moveTo(-280, -236); p.lineTo(0, -430); p.lineTo(280, -236); p.quadTo(200, -214, 150, -236); p.quadTo(60, -206, 0, -236); p.quadTo(-80, -210, -150, -234); p.quadTo(-220, -212, -280, -236); p.close()
    shape(c, p, '#FFFFFF', 4)
    rect(c, -50, -170, 50, 0, '#4A2E16', 4)
    rect(c, 90, -190, 170, -110, '#FFD27A' if lit else '#2A3450', 4)
    if lit: c.drawCircle(130, -150, 70, fp('#FFD27A', 70, blur=30))
    rect(c, -190, -140, -120, -100, '#C8B89A', 3)     # a patch
    oval(c, -260, -20, 260, 20, '#FFFFFF', 0)
    c.restore()

def barf_mahal(c, x, y, s=1.0, t=0.0, a=1.0):
    """the ice palace (outside sparkling ice, warm yellow windows); x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawCircle(0, -300, 520, fp('#CFF4FF', 120 * a, blur=80))
    def tower(cx, w, h):
        rect(c, cx - w, -h, cx + w, 0, '#D6F0FC', 5)
        poly(c, [(cx - w - 20, -h), (cx, -h - w * 2.2), (cx + w + 20, -h)], '#9AD4F0', 5)
        c.drawLine(cx - w * .5, -h + 20, cx - w * .5, -20, ink(4, '#FFFFFF', 200))
        snowflake(c, cx, -h - w * 2.2 - 26, 22, '#FFFFFF', 4, rot=t * 30)
    for cx, w, h in ((-330, 70, 420), (330, 70, 420), (-170, 90, 560), (170, 90, 560)): tower(cx, w, h)
    tower(0, 120, 700)
    rect(c, -400, -300, 400, 0, '#E4F6FE', 5)
    for wx in (-300, -160, 160, 300):
        w_ = skia.Path(); w_.moveTo(wx - 34, -120); w_.lineTo(wx - 34, -200); w_.quadTo(wx, -250, wx + 34, -200); w_.lineTo(wx + 34, -120); w_.close()
        c.drawCircle(wx, -170, 60, fp('#FFD27A', 90, blur=26)); shape(c, w_, '#FFD27A', 4)
    for wx, wy in ((-170, -440), (170, -440), (0, -560)): circ(c, wx, wy, 34, '#FFD27A', 4)
    d = skia.Path(); d.moveTo(-70, 0); d.lineTo(-70, -150); d.quadTo(0, -230, 70, -150); d.lineTo(70, 0); d.close(); shape(c, d, '#7AB8E0', 5)
    c.restore()
    sparkles_around(c, t, x, y - 380 * s, 430 * s, 330 * s, n=14, col='#FFFFFF', size=18 * s + 4, seed=5)

def barf_gaon(c, t=0.0, mode='day', home='hut', haveli_=True, frozen_haveli=False, snow=True, palace_k=1.0):
    """snowy mountain village (हिमगाँव): mountains, pines, the sethani's haveli up on the right, Muniya's home bottom left.
    home: 'hut' | 'palace' | None ;  mode: 'day' | 'eve' | 'night'"""
    if mode == 'night': _grad(c, '#0E1838', '#3A4A7A', 0, 800); _stars(c, t); _moon(c, 1650, 140)
    elif mode == 'eve': _grad(c, '#5A6AA8', '#F2B8A8', 0, 800)
    else: _grad(c, '#8CCAF0', '#E8F6FC', 0, 800)
    for (mx, mh, mw) in ((250, 470, 520), (800, 560, 620), (1450, 500, 560), (1900, 420, 480)):
        poly(c, [(mx - mw, 760), (mx, 760 - mh), (mx + mw, 760)], '#A8B8D8' if mode != 'night' else '#4A5A88', 4)
        poly(c, [(mx - mw * .33, 760 - mh * .67), (mx, 760 - mh), (mx + mw * .33, 760 - mh * .67), (mx + mw * .1, 760 - mh * .6), (mx - mw * .12, 760 - mh * .62)], '#FFFFFF', 3)
    if haveli_:
        haveli(c, 1520, 640, .42, t, lit=mode != 'day')
        rect(c, 1520 - 180, 640 - 205, 1520 + 180, 640 - 190, '#FFFFFF', 0)
        if frozen_haveli: icicles(c, 1520 - 175, 1520 + 175, 640 - 195, n=14, s=.5, t=t); c.drawCircle(1520, 540, 220, fp('#CFF4FF', 110, blur=40))
    p = skia.Path(); p.moveTo(0, 700); p.quadTo(600, 640, 1100, 700); p.quadTo(1500, 750, 1920, 640); p.lineTo(1920, 1080); p.lineTo(0, 1080); p.close()
    c.drawPath(p, fp('#EEF5FC' if mode != 'night' else '#C8D4EC')); c.drawPath(p, ink(4, INK, 120))
    for px, ps in ((80, .8), (1180, .7), (1320, .9), (1830, .85)): pine(c, px, 760, ps)
    if home == 'hut': snow_hut(c, 520, 800, .95, t, lit=mode != 'day')
    elif home == 'palace': barf_mahal(c, 520, 820, .62 * palace_k + .01, t)
    if mode == 'night': c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 50))
    if snow: snowfall(c, t, n=70 if mode != 'day' else 40, a=220)

def icicles(c, x0, x1, y, n=10, s=1.0, t=0.0):
    r = random.Random(int(x0) + n)
    for k in range(n):
        x = x0 + (x1 - x0) * (k + .5) / n; L = r.uniform(40, 110) * s
        poly(c, [(x - 14 * s, y), (x, y + L), (x + 14 * s, y)], '#D6F4FF', 2.5)
        c.drawLine(x - 4 * s, y + 6, x - 2 * s, y + L * .6, ink(2, '#FFFFFF', 220))

def frozen_overlay(c, t=0.0, a=1.0):
    """everything in the shot looks frozen: icy tint, frost corners, icicles along the top"""
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#BFE8FF', 80 * a))
    for (fx, fy) in ((0, 0), (1920, 0), (0, 1080), (1920, 1080)): c.drawCircle(fx, fy, 380, fp('#FFFFFF', 150 * a, blur=90))
    icicles(c, 0, 1920, 0, n=26, s=1.3, t=t)

def jhopdi_andar(c, t=0.0, glow=0.0):
    """inside Muniya's hut at night: lamp, a window with falling snow, a straw mat"""
    hut_room_night(c, t)
    c.save(); c.clipRect(skia.Rect(1243, 263, 1517, 477)); snowfall(c, t, n=30, a=230, seed=4, y0=240, y1=500); c.restore()
    rect(c, 1225, 470, 1535, 492, '#FFFFFF', 3, r=8)
    rect(c, 240, 960, 940, 1000, '#C8A86A', 3, r=6)
    rect(c, 1700, 760, 1760, 780, '#8A5A2A', 2.5); c.drawCircle(1730, 740, 40, fp('#FFC85A', 140, blur=16)); oval(c, 1716, 722, 1744, 758, '#FFC85A', 2)   # little diya on a shelf, far from everyone
    if glow > 0: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#E8FAFF', 120 * glow))

def kheer_katora(c, x, y, s=1.0, t=0.0, steam=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-70, -50); p.quadTo(-66, 10, 0, 12); p.quadTo(66, 10, 70, -50); p.close(); shape(c, p, '#C8C8D4', 4)
    oval(c, -70, -62, 70, -38, '#FFF4DC', 4)
    for k in range(4): circ(c, -40 + k * 26, -52 + (k % 2) * 6, 5, '#D8B060', 0.1)
    if steam:
        for k in range(3):
            ph = (t * .7 + k * .33) % 1; xx = -30 + k * 30 + 8 * math.sin(t * 3 + k)
            q = skia.Path(); q.moveTo(xx, -70 - ph * 80); q.quadTo(xx + 16, -90 - ph * 80, xx, -110 - ph * 80); c.drawPath(q, ink(4, '#FFFFFF', 200 * (1 - ph)))
    c.restore()

def jhula(c, x, y, s=1.0, t=0.0, swing=0.0):
    """a pretty swing (hung from the top of the frame); x,y = seat centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = 30 * math.sin(t * 1.6) * swing
    for dx in (-110, 110): c.drawLine(dx * .8, -700, dx + sw, 0, ink(5, '#C9A227'))
    rect(c, -140 + sw, -10, 140 + sw, 24, '#F2C84A', 4, r=10)
    for k in range(5): circ(c, -100 + k * 50 + sw, -2, 9, ('#D94F4A', '#5AB4E8', '#F28AC8', '#4CB050', '#9A5AC8')[k], 2)
    c.restore()

def mahal_andar(c, t=0.0):
    """inside the ice palace: icy walls but warm golden light, big window with snow, quilts"""
    _grad(c, '#CFEAF8', '#F6E6C8', 0, 760)
    for x in (120, 1800): rect(c, x - 50, 0, x + 50, 760, '#E4F6FE', 4); snowflake(c, x, 120, 28, '#9AD4F0', 4)
    w = skia.Path(); w.moveTo(760, 560); w.lineTo(760, 260); w.quadTo(960, 80, 1160, 260); w.lineTo(1160, 560); w.close(); shape(c, w, '#1A2A58', 6)
    c.save(); c.clipPath(w, doAntiAlias=True); _stars(c, t, n=12, y1=560); snowfall(c, t, n=24, seed=9, y0=100, y1=600); c.restore()
    c.drawLine(960, 120, 960, 560, ink(6, '#9AD4F0')); c.drawLine(760, 380, 1160, 380, ink(6, '#9AD4F0'))
    c.drawCircle(960, 500, 760, fp('#FFD27A', 70, blur=120))
    rect(c, 0, 760, 1920, 1080, '#E8D2A8', 0)
    for k in range(9): c.drawLine(k * 240, 760, k * 240 - 120, 1080, ink(2.5, '#C8A878', 160))
    sparkles_around(c, t, 960, 300, 860, 230, n=12, col='#FFFFFF', size=14, seed=12)

def udti_palki(c, x, y, s=1.0, t=0.0, layer='all'):
    """flying snowflake-sled (palki). layer 'back' (seat + glow) / 'front' (the big front rim) / 'all'.
    x,y = where riders' feet stand."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if layer in ('back', 'all'):
        c.drawCircle(0, 0, 420, fp('#CFF4FF', 120, blur=70))
        rect(c, -330, -200, -280, 0, '#9AD4F0', 4, r=16); rect(c, 280, -200, 330, 0, '#9AD4F0', 4, r=16)
        rect(c, -330, -230, 330, -190, '#F28AC8', 4, r=20)
    if layer in ('front', 'all'):
        p = skia.Path(); p.moveTo(-380, -20); p.quadTo(0, -60, 380, -20); p.quadTo(420, 70, 330, 110); p.quadTo(0, 150, -330, 110); p.quadTo(-420, 70, -380, -20); p.close()
        shape(c, p, '#E4F6FE', 5)
        for k in range(5): snowflake(c, -240 + k * 120, 50, 26, '#7AB8E0', 4, rot=t * 40 + k * 10)
        for k in range(8):   # sparkle trail behind
            ph = (t * 1.3 + k / 8) % 1; twinkle(c, -420 - ph * 500, 60 + 40 * math.sin(k * 2), 22 * (1 - ph), '#FFF8C8', 255 * (1 - ph))
    c.restore()

def rainbow(c, x, y, r, a=230, w=34):
    for k, col in enumerate(('#E8343A', '#F28A2A', '#F2C84A', '#4CB050', '#3A7EC8', '#5A4AB0', '#9A5AC8')):
        p = skia.Path(); p.addArc(skia.Rect(x - r + k * w, y - r + k * w, x + r - k * w, y + r - k * w), 180, 180); c.drawPath(p, ink(w + 1, col, a))

def cloud_palace(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for (cx, w, h, col) in ((-260, 70, 380, '#FCE4F4'), (260, 70, 380, '#FCE4F4'), (-120, 90, 520, '#FFF4FC'), (120, 90, 520, '#FFF4FC'), (0, 110, 660, '#FFFFFF')):
        rect(c, cx - w, -h, cx + w, 0, col, 5, r=30)
        p = skia.Path(); p.moveTo(cx - w - 10, -h + 20); p.cubicTo(cx - w, -h - w * 1.6, cx + w, -h - w * 1.6, cx + w + 10, -h + 20); p.close(); shape(c, p, '#F2A0D0', 5)
        twinkle(c, cx, -h - w * 1.3, 18, '#FFE45A')
        circ(c, cx, -h * .55, 26, '#FFD27A', 4)
    d = skia.Path(); d.moveTo(-60, 0); d.lineTo(-60, -130); d.quadTo(0, -200, 60, -130); d.lineTo(60, 0); d.close(); shape(c, d, '#E05AA8', 5)
    c.restore()

def pari_lok(c, t=0.0, fairies=True):
    """fairyland above the clouds: pink-violet sky, rainbow, cloud palace, little dancing fairies"""
    _grad(c, '#B8A0F0', '#FCE0F0', 0, 900)
    r = random.Random(5)
    for k in range(30): twinkle(c, r.uniform(0, 1920), r.uniform(20, 500), r.uniform(6, 14), '#FFFFFF', 140 + 100 * math.sin(t * 2 + k))
    rainbow(c, 960, 860, 820, a=200)
    cloud_palace(c, 960, 700, .9, t)
    for (cx, cy, cs) in ((200, 760, 2.2), (620, 800, 1.8), (1300, 800, 1.9), (1760, 760, 2.3)): cloud(c, cx, cy, cs, '#FFFFFF', 245)
    rect(c, 0, 800, 1920, 1080, '#FFFFFF', 0)
    for k in range(10): cloud(c, k * 220 - 40, 830 + 40 * (k % 2), 1.3, '#FFFFFF', 255)
    if fairies:
        for k, (fx, fy, sp_) in enumerate(((300, 520, PARI_PINK), (1640, 500, PARI_GOLD), (520, 380, PARI_GOLD), (1420, 360, PARI_PINK))):
            pari(c, fx + 30 * math.sin(t * 1.3 + k), fy + 20 * math.cos(t * 1.7 + k), .3, t + k, spec=sp_, face=.3 * (1 if fx < 960 else -1),
                 arms=(('hat', 'gesture', .5 + .5 * math.sin(t * 4 + k)), 'gesture'), mouth='smile', wing_col='#FFE6F6')

def tara_mithai(c, x, y, s=1.0):
    """a plate of star-shaped sweets"""
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -110, -20, 110, 20, '#E8E8F0', 4)
    for k, (dx, dy) in enumerate(((-60, -20), (0, -30), (60, -20), (-30, -50), (30, -50))):
        st = skia.Path()
        for j in range(10):
            rr = 26 if j % 2 == 0 else 11; aa = j * math.pi / 5 - math.pi / 2
            (st.moveTo if j == 0 else st.lineTo)(dx + rr * math.cos(aa), dy + rr * math.sin(aa))
        st.close(); shape(c, st, ('#FFE45A', '#F28AC8', '#9AD4F0', '#FFB45A', '#B8F0A0')[k], 2.5)
    c.restore()

def him_locket(c, x, y, s=1.0, t=0.0, glow=0.5):
    """Muniya's glowing snowflake gift"""
    if glow: c.drawCircle(x, y, 70 * s * (1 + glow), fp('#BFEFFF', 120 + 120 * glow, blur=30 * s))
    snowflake(c, x, y, 34 * s, '#FFFFFF', 5 * s, rot=t * 25); snowflake(c, x, y, 34 * s, '#7AC8F0', 2.2 * s, rot=t * 25)

def pinjra(c, x, y, s=1.0, t=0.0, bird=True, glow=False):
    """a golden bird-cage hanging/standing, x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -110, -16, 110, 16, '#C9A227', 4)
    p = skia.Path(); p.moveTo(-100, 0); p.lineTo(-100, -200); p.cubicTo(-100, -330, 100, -330, 100, -200); p.lineTo(100, 0)
    c.restore()
    if bird: chidiya(c, x, y - 10 * s, .9 * s, t, white=True, shiver=True, glow=glow)
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(7):
        xx = -100 + k * 33.3; top = -200 - 95 * math.sin(math.pi * k / 6)
        c.drawLine(xx, 0, xx, top, ink(5, '#C9A227')); c.drawLine(xx, 0, xx, top, ink(1.5, '#FFF2A0'))
    c.drawPath(p, ink(6, '#A8841A')); circ(c, 0, -300, 14, '#F2C84A', 3); c.drawLine(0, -314, 0, -360, ink(5, '#A8841A'))
    c.restore()

def nose_icicle(c, x, y, s, face=0.0, L=70):
    """a funny icicle hanging from the nose of an actor standing at x,y"""
    hx_, hy_ = _head_xy(x, y, s); nx = hx_ + face * 40 * s
    poly(c, [(nx - 10 * s, hy_ + 6 * s), (nx, hy_ + (6 + L) * s), (nx + 10 * s, hy_ + 6 * s)], '#D6F4FF', 2.5)

def barf_haar(c, x, y, s):
    """the gold necklace turned into an ice necklace (around the neck of an actor at x,y)"""
    for k in range(9):
        a = math.pi * (.15 + .7 * k / 8); bx, by = x + 64 * math.cos(a) * s, y + (BODY_TOP + 40 + 50 * math.sin(a)) * s
        circ(c, bx, by, 8 * s, '#BFEFFF', 2); poly(c, [(bx - 5 * s, by + 6 * s), (bx, by + 18 * s), (bx + 5 * s, by + 6 * s)], '#D6F4FF', 1.5)

def barf_gola(c, x, y, s=1.0): circ(c, x, y, 26 * s, '#FFFFFF', 3); c.drawCircle(x - 8 * s, y - 8 * s, 6 * s, fp('#DDEEFF'))

def haveli_andar(c, t=0.0, frozen=0.0):
    """the sethani's rich room; frozen=1 -> everything iced over"""
    house_inside(c, t, rich=True)
    if frozen > 0: frozen_overlay(c, t, frozen)

def snowman(c, x, y, s=1.0, t=0.0, melt=0.0, talk=False, cry=False, alive=False, face=0.0, cap='#D94F4A', magic=False, eyes='dot'):
    """a snowman, x,y = ground. melt 0..1 squashes him into a puddle; alive waves arms; magic = glowing cap"""
    m = max(0.0, min(1.0, melt))
    c.save(); c.translate(x, y); c.scale(s, s)
    if m > 0: oval(c, -150 - 120 * m, -20, 150 + 120 * m, 20, '#BFE4F8', 3)
    c.scale(1 + .35 * m, 1 - .45 * m)
    hop = abs(math.sin(t * 5)) * 14 if alive else 0
    c.translate(0, -hop)
    circ(c, 0, -110, 120, '#FFFFFF', 5); circ(c, 0, -300, 92, '#FFFFFF', 5)
    for k in range(3): circ(c, 0, -250 - k * 40, 10, '#2A1D12', 0.1)
    # arms (sticks)
    wv = 30 * math.sin(t * 8) if alive else 0
    c.drawLine(-80, -310, -200, -380 - wv, ink(7, '#6A4A2A')); c.drawLine(-170, -365 - wv, -200, -330 - wv, ink(5, '#6A4A2A'))
    c.drawLine(80, -310, 200, -380 + wv, ink(7, '#6A4A2A')); c.drawLine(170, -365 + wv, 205, -410 + wv, ink(5, '#6A4A2A'))
    circ(c, face * 20, -460, 78, '#FFFFFF', 5)
    for ex in (-26, 26):
        if eyes == 'closed': c.drawLine(face * 24 + ex - 12, -480, face * 24 + ex + 12, -480, ink(6))
        else: circ(c, face * 24 + ex, -482, 11, '#1E1610', 0.1)
    poly(c, [(face * 30, -462), (face * 30 + 70 + face * 20, -450), (face * 30, -440)], '#F28A2A', 3)   # carrot nose
    mo = skia.Path()
    if talk and int(t * 9) % 2: mo.addOval(skia.Rect(face * 24 - 18, -428, face * 24 + 18, -404)); shape(c, mo, '#5A2A2A', 3)
    elif cry: mo.moveTo(face * 24 - 24, -410); mo.quadTo(face * 24, -432, face * 24 + 24, -410); c.drawPath(mo, ink(5))
    else: mo.moveTo(face * 24 - 26, -426); mo.quadTo(face * 24, -404, face * 24 + 26, -426); c.drawPath(mo, ink(5))
    if cap:
        if magic: c.drawCircle(face * 20, -540, 90, fp('#FFE45A', 150 + 60 * math.sin(t * 6), blur=30))
        cp = skia.Path(); cp.moveTo(face * 20 - 70, -515); cp.cubicTo(face * 20 - 60, -610, face * 20 + 60, -610, face * 20 + 70, -515); cp.close()
        shape(c, cp, '#F2C84A' if magic else cap, 4); circ(c, face * 20, -600, 18, '#FFFFFF', 3)
        rect(c, face * 20 - 76, -530, face * 20 + 76, -505, '#5AB4E8' if magic else '#FFFFFF', 3.5, r=10)
    if cry:
        for ex in (-26, 26):
            ph = (t * .9 + (ex > 0) * .5) % 1; circ(c, face * 24 + ex, -470 + 70 * ph, 9, '#8ED0F4', 2)
    c.restore()
    if magic: sparkles_around(c, t, x, y - 520 * s, 160 * s, 80 * s, n=6, col='#FFF8C8', size=14 * s + 4, seed=8)

def drips(c, x, y, s, t, n=6):
    for k in range(n):
        ph = (t * 1.2 + k / n) % 1; dx = (-90 + 180 * k / max(1, n - 1)) * s
        circ(c, x + dx, y - 200 * s + 180 * s * ph, 7 * s, '#9AD4F4', 2)

def chhata(c, x, y, s=1.0, col='#E8343A', rot=0.0):
    """an umbrella held at x,y (the handle end)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawLine(0, 0, 0, -330, ink(7, '#4A3A2A'))
    p = skia.Path(); p.moveTo(-230, -320); p.cubicTo(-210, -500, 210, -500, 230, -320)
    for k in range(4): p.quadTo(170 - k * 115, -350, 115 - k * 115, -320)
    p.close(); shape(c, p, col, 5)
    for k in (-1, 1): c.drawLine(0, -450, k * 115, -322, ink(3, INK, 150))
    q = skia.Path(); q.moveTo(0, 0); q.quadTo(0, 30, -26, 26); c.drawPath(q, ink(7, '#4A3A2A'))
    c.restore()

def sooraj(c, x, y, r=110, t=0.0, face=True):
    c.drawCircle(x, y, r * 1.9, fp('#FFE08A', 120, blur=50))
    for k in range(12):
        a = k * math.pi / 6 + t * .3; c.drawLine(x + r * 1.15 * math.cos(a), y + r * 1.15 * math.sin(a), x + r * 1.55 * math.cos(a), y + r * 1.55 * math.sin(a), ink(9, '#F2A020'))
    circ(c, x, y, r, '#FFD23A', 5)
    if face:
        for ex in (-34, 34): circ(c, x + ex, y - 16, 9, '#2A1D12', 0.1)
        m = skia.Path(); m.moveTo(x - 36, y + 26); m.quadTo(x, y + 56, x + 36, y + 26); c.drawPath(m, ink(5))


# ---------------------------------------------------------------- विक्रम-बेताल (2026-12-19): yogi's ruby fruits, Betaal tree, lotus pond, Padmavati, sunar, wedding + 3 delicate queens (Short)
YOGI = dict(SAGE, **_c('#C8502A'), dhoti='#D8602E')                              # योगी शांतिशील
VAJRA = dict(skin=SKIN, skin_d=SKIN_D, **_c('#3A7EC8'), hair='slick', hair_col='#1E1610', crown='#F2C84A',
             jama='#6AA8E8', sash='#F2C84A', pearls=True)                        # राजकुमार वज्रमुकुट
BUDDHI = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#2E9A6A'), hair='slick', hair_col='#1E1610', pagdi='#F2C84A', pagdi_band='#D94F4A',
              jama='#BDE6CC', sash='#D94F4A', tilak=True)                        # मंत्री-पुत्र बुद्धिशरीर
BUDDHI_BABA = dict(SAGE, **_c('#E8902A'), dhoti='#F2A040')                       # बुद्धिशरीर in a baba disguise
PADMA = dict(GIRL, **_c('#D94F70'), jama='#F7A0C4', sash='#F2C84A', tiara='#F2C84A', pearls=True)   # राजकुमारी पद्मावती
SAKHI = dict(GIRL, **_c('#F2B23A'), jama='#F7D47A')
SAKHI2 = dict(GIRL, **_c('#3A9AD8'), jama='#9AD4F0')
DANTAVAT = dict(VIKRAM, **_c('#6A3A8E'), jama='#9A6AC0', beard=True, sword=False)   # राजा दंतवट
DANTA_RANI = dict(QUEEN, **_c('#2E8A7A'), jama='#5AB8A4', hat_col='#F2C84A')
MALIN = dict(DADI, **_c('#E8902A'), jama='#F2B060', sash='#3A8E6E', hat_col='#F7E2B8', glasses=False)   # मालिन अम्मा
SUNAR = dict(SETH, **_c('#E8C04A'), pagdi='#3A7EC8', pagdi_band='#F2C84A', jama='#FFF0B8', sash='#3A7EC8')
KHAZANCHI = dict(COURTIER2, **_c('#3A8E9E'), pagdi='#2A6E7E', jama='#D4ECF0', sash='#F2C84A')
RANI1 = dict(QUEEN, **_c('#D94F70'), jama='#F28AB4', hat_col='#F2C84A')
RANI2 = dict(QUEEN, **_c('#3A7EC8'), jama='#8AC0F0', hat_col='#E8F2FF')
RANI3 = dict(QUEEN, **_c('#2E9A6A'), jama='#8AD4A8', hat_col='#F2E08A')
RAJA3 = dict(VIKRAM, **_c('#C8602A'), jama='#E8904A', sword=False)

def manik(c, x, y, s=1.0, t=0.0, glow=True):
    """a shining red ruby (माणिक)"""
    if glow: c.drawCircle(x, y, 70 * s, fp('#FF5A6A', 90 + 40 * math.sin(t * 5), blur=30 * s))
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-34, -10), (-18, -30), (18, -30), (34, -10), (0, 34)], '#D9203A', 3.4)
    poly(c, [(-18, -30), (18, -30), (8, -10), (-8, -10)], '#FF6A7A', 2)
    c.drawLine(-34, -10, 34, -10, ink(2.4)); c.drawLine(-8, -10, 0, 34, ink(2, INK, 120)); c.drawLine(8, -10, 0, 34, ink(2, INK, 120))
    c.restore(); twinkle(c, x + 18 * s, y - 24 * s, 12 * s, '#FFFFFF', 160 + 90 * math.sin(t * 6))

def jadui_phal(c, x, y, s=1.0, t=0.0, bitten=False, ruby=False):
    """the yogi's golden fruit; bitten=True shows a bite with the ruby inside"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.addCircle(0, 0, 46)
    if bitten:
        bite = skia.Path(); bite.addCircle(40, -26, 30); p = skia.Op(p, bite, skia.PathOp.kDifference_PathOp)
    shape(c, p, '#F2A33A', 4); c.drawCircle(-14, -16, 12, fp('#FFE2A0', 200))
    c.drawLine(0, -44, 6, -64, ink(5, '#6A4A2A')); oval(c, 6, -76, 40, -56, '#5AA84A', 3)
    if bitten: circ(c, 30, -18, 16, '#FFF0C8', 0)
    c.restore()
    if ruby or bitten: manik(c, x + 28 * s, y - 16 * s, .5 * s, t)

def manik_pile(c, x, y, s=1.0, t=0.0, n=12, seed=3):
    r = random.Random(seed)
    for k in range(n):
        row = k // 5; manik(c, x + (k % 5 - 2) * 50 * s + row * 25 * s, y - row * 36 * s, .7 * s, t + k, glow=k == 0)

def bhandar(c, t=0.0, rubies=False):
    """the royal store room: stone wall, shelves of baskets with the fruits (glowing rubies when rubies=True)"""
    _grad(c, '#8A6A4A', '#6A4E36', 0, 780)
    for yy in range(60, 780, 90):
        for xx in range(0 if (yy // 90) % 2 else 60, 1920, 120): c.drawRect(skia.Rect(xx, yy, xx + 118, yy + 88), ink(2.4, '#5A4030'))
    for sy in (360, 620):
        rect(c, 120, sy, 1800, sy + 26, '#9A6A3A', 4)
        for k in range(7):
            bx = 230 + k * 240; poly(c, [(bx - 80, sy), (bx + 80, sy), (bx + 64, sy - 70), (bx - 64, sy - 70)], '#C8A060', 3.4)
            for j in range(3):
                fx = bx - 40 + j * 40; jadui_phal(c, fx, sy - 84, .45, t)
                if rubies: manik(c, fx + 12, sy - 92, .32, t + k + j)
    rect(c, 0, 780, 1920, 1080, '#5A4434', 0)
    if rubies: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FF3A5A', 26 + 10 * math.sin(t * 4)))

def ullu(c, x, y, s=1.0, t=0.0, hoot=False):
    """a round friendly owl (उल्लू) sitting on a branch"""
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -50, -120, 50, 0, '#8A6A4A', 4); oval(c, -34, -70, 34, -4, '#D8C0A0', 2.5)
    for ex in (-22, 22):
        circ(c, ex, -86, 20, '#FFF6D8', 3)
        if blink(t, 2.6, ex): c.drawLine(ex - 12, -86, ex + 12, -86, ink(4))
        else: circ(c, ex, -86, 9, '#1E1610', 0.1)
    poly(c, [(-6, -72), (6, -72), (0, -58)], '#F2B23A', 2)
    if hoot: circ(c, 0, -50, 8, '#5A3A1E', 2)
    for ex in (-46, 46): poly(c, [(ex, -116), (ex * .55, -112), (ex * .9, -140)], '#8A6A4A', 3)
    c.restore()

BETAAL_BRANCH = (1260, 300)          # where the Betaal hangs in betaal_tree()
def betaal_tree(c, t=0.0, hang=True, owl=True, x_off=0):
    """the old tree in the jungle at night with the Betaal hanging upside down (friendly-spooky, no bodies)"""
    cremation_ground(c, t)
    if owl: ullu(c, 760, 312, .55, t, hoot=int(t * 2) % 3 == 0)
    if hang:
        bx, by = BETAAL_BRANCH; sw = 8 * math.sin(t * 1.3)
        c.drawLine(bx, by - 18, bx + sw, by + 10, ink(4, '#C8D8D0'))
        betaal(c, bx + sw, by + 10, -.55, t)

def betaal_ride(c, x, y, s, t, talk=False, face=1):
    """Betaal riding on Vikram's shoulder: call BEFORE actor() so Vikram is in front. face=+1: Vikram walks right"""
    betaal(c, x - face * 165 * s, y - 262 * s, .7 * s, t, talk=talk)

def kamal_talab(c, t=0.0):
    """a sunny lotus pond in a garden: characters stand on the near bank (feet ~1010)"""
    _grad(c, '#8FD0EC', '#E4F6FA', 0, 600); circ(c, 1640, 140, 64, '#FFE08A', 4); cloud(c, 520 + (t * 8) % 300, 150, 1.0)
    for k, tx in enumerate((120, 420, 1500, 1820)):
        rect(c, tx - 18, 380, tx + 18, 600, '#7A5A3A', 3.4); circ(c, tx, 340, 110 + 20 * (k % 2), '#5E9B3D', 4); circ(c, tx + 50, 300, 70, '#6EAB4A', 3)
    rect(c, 0, 560, 1920, 640, '#8EC46A', 3)
    p = skia.Path(); p.addOval(skia.Rect(140, 600, 1780, 880)); c.drawPath(p, fp('#4AA0D0')); c.drawPath(p, ink(5))
    for k in range(9):
        yy = 660 + k * 22; c.drawLine(400 + 40 * math.sin(t + k), yy, 560 + 40 * math.sin(t + k), yy, ink(2.4, '#BFE8F8', 160))
    for (lx, ly, f) in ((420, 700, True), (700, 780, False), (980, 690, True), (1260, 790, True), (1520, 720, False), (860, 830, True)):
        lotus_pad(c, lx, ly, .9, f, t)
    rect(c, 0, 880, 1920, 1080, '#7EBA5A', 0); c.drawLine(0, 880, 1920, 880, ink(5))
    for k in range(14): c.drawLine(60 + k * 140, 950 + (k % 3) * 40, 70 + k * 140, 920 + (k % 3) * 40, ink(4, '#4E8E3A'))

def chandan_cheek(c, x, y, s, face=0.0, n=10):
    """yellow sandal-paste finger dots on an actor's cheeks (the princess's message)"""
    hx_, hy_ = x + face * 10 * s, y - 419 * s
    for k in range(n):
        side = -1 if k < n // 2 else 1; j = k % (n // 2)
        circ(c, hx_ + side * (52 + 10 * (j % 2)) * s, hy_ + (2 + j * 11) * s, 6 * s, '#F2C84A', 1.4)

def varmala(c, x, y, s):
    """marigold wedding garland around the neck of an actor at x,y"""
    for k in range(13):
        a = math.pi * (.1 + .8 * k / 12)
        circ(c, x + 66 * s * math.cos(a), y + (-345 + 22) * s + 120 * s * math.sin(a), 13 * s, '#F28A1A' if k % 2 else '#F2C21A', 1.6)

def toran(c, y=120, col='#F28A1A'):
    """a string of marigolds + mango leaves across the top (wedding)"""
    for k in range(40):
        xx = k * 50; yy = y + 30 * math.sin(k / 39 * math.pi * 4) ** 2
        circ(c, xx, yy, 16, col if k % 2 else '#F2C21A', 2)
        if k % 3 == 0: poly(c, [(xx - 8, yy + 10), (xx + 8, yy + 10), (xx, yy + 54)], '#4E9A3A', 2)

def vivah_mandap(c, t=0.0):
    """wedding courtyard: a decorated mandap with marigold toran and lamps"""
    _grad(c, '#F6D9A8', '#F2C890', 0, 780)
    for x in (360, 1560): rect(c, x - 26, 220, x + 26, 780, '#D94F4A', 4); circ(c, x, 220, 40, '#F2C84A', 4)
    poly(c, [(300, 230), (960, 80), (1620, 230)], '#D94F4A', 5); toran(c, 250)
    for x in (200, 1720):
        c.drawCircle(x, 700, 50, fp('#FFD27A', 120 + 40 * math.sin(t * 7 + x), blur=20)); oval(c, x - 30, 700, x + 30, 730, '#C88A3A', 3)
        poly(c, [(x - 8, 700), (x, 670 + 4 * math.sin(t * 9)), (x + 8, 700)], '#F2A33A', 2)
    rect(c, 0, 780, 1920, 1080, '#C8503A', 0)
    for k in range(8): c.drawLine(0, 800 + k * 36, 1920, 800 + k * 36, ink(3, '#F2C84A', 110))

def sunar_dukan(c, t=0.0):
    """the goldsmith's shop in the bazaar: counter + sign"""
    market(c, t)
    rect(c, 1060, 300, 1900, 860, '#E8C88A', 5); poly(c, [(1030, 310), (1930, 310), (1880, 230), (1080, 230)], '#B3262A', 5)
    sign_board(c, 1480, 380, 'सुनार', s=1.0, col='#F2C84A')
    rect(c, 1080, 720, 1880, 860, '#9A6A3A', 5)
    for k in range(4): gold_haar(c, 1220 + k * 190, 560, .45, t + k)

def kutiya(c, t=0.0, night=False):
    """a baba's leaf hut under a tree outside the city"""
    (forest_night if night else village)(c, t) if night else courtyard(c, t)
    rect(c, 1240, 520, 1700, 800, '#C8A060', 5); poly(c, [(1200, 540), (1470, 360), (1740, 540)], '#8A9A4A', 5)
    for k in range(8): c.drawLine(1230 + k * 64, 540 - 20 * (k % 2), 1260 + k * 60, 470, ink(3, '#5A6A2A'))
    rect(c, 1420, 640, 1520, 800, '#5A3A1E', 4)

def dukh_mahal(c, t=0.0):
    """Dantavat's palace room at evening: dim, a lamp, empty window"""
    _grad(c, '#7A5A8A', '#4A3A5A', 0, 780)
    for x in (300, 1620): _arch(c, x, 760, 260, 520, '#B8A0C0', '#5A3A6A')
    rect(c, 820, 240, 1100, 520, '#2A3050', 5); circ(c, 1040, 300, 26, '#F4F0DC', 2)
    c.drawCircle(960, 700, 60, fp('#FFC85A', 90 + 30 * math.sin(t * 8), blur=24))
    rect(c, 0, 760, 1920, 1080, '#5A3A4A', 0)

def chhale(c, x, y, s, n=7, seed=2, spread=40):
    """tiny red blisters (Short: the delicate queens)"""
    r = random.Random(seed)
    for k in range(n): circ(c, x + r.uniform(-spread, spread) * s, y + r.uniform(-spread, spread) * .6 * s, r.uniform(6, 10) * s, '#F28A8A', 1.6)

def musal_okhli(c, x, y, s=1.0, t=0.0, pound=True):
    """a far-away mortar (ओखली) and pestle (मूसल) pounding rice"""
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-60, 0), (60, 0), (46, -90), (-46, -90)], '#8A6A4A', 4)
    up = 70 * abs(math.sin(t * 5)) if pound else 0
    rect(c, -12, -260 - up, 12, -70 - up, '#C8A060', 3.4, r=8)
    c.restore()

def chandni(c, x, y, w=260, a=1.0):
    """a soft beam of moonlight falling down onto x,y"""
    p = skia.Path(); p.moveTo(x - 40, 0); p.lineTo(x + 40, 0); p.lineTo(x + w / 2, y); p.lineTo(x - w / 2, y); p.close()
    c.drawPath(p, fp('#F4F6FF', 70 * a, blur=20))

def pankhudi(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = skia.Path(); p.moveTo(0, 0); p.cubicTo(-22, -30, -14, -70, 0, -84); p.cubicTo(14, -70, 22, -30, 0, 0); p.close(); shape(c, p, '#F7A8C8', 2.5)
    c.restore()


# ---------------------------------------------------------------- तेनालीराम (2026-12-20): Tenali, Krishnadevaraya, Rajpurohit, two thieves,
# Tenali's garden + well (dry -> green), chest of stones, bushes, window view; Short: guest, rasgulla bowl, sugarcane basket
TENALI = dict(skin=SKIN, skin_d=SKIN_D, **_c('#F2E2C0'), hair='bald', hair_col='#1E1610', moustache=True, choti=True, namam=True,
              dhoti='#F7F2E6', sash='#E8902A')                                   # तेनालीराम: shaved head + tuft, namam, dhoti, orange angavastram
KRISHNADEV = dict(skin=SKIN, skin_d=SKIN_D, **_c('#B3262A'), hair='slick', hair_col='#1E1610', moustache=True, kulavi='#F4EBD6',
                  jama='#F4D9A0', sash='#B3262A', pearls=True, sword=True)       # राजा कृष्णदेवराय (tall Vijayanagara cap)
RAJPUROHIT = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#E8902A'), hair='bald', hair_col='#2A2018', choti=True, tilak=True,
                  dhoti='#F2B860', sash='#D94F4A', beard=False)                  # राजपुरोहित (jealous, comic)
TENALI_PATNI = dict(WOMAN, **_c('#C8402A'), jama='#E8704A', hat_col='#F2C84A')  # तेनाली की पत्नी
CHOR_MOTA = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#3A3A4A'), hair='slick', hair_col='#1E1610', moustache=True, mask='#1A1A22',
                 dhoti='#5A5A6A', sash='#8E2B22')                                # मोटा चोर
CHOR_PATLA = dict(skin=SKIN, skin_d=SKIN_D, **_c('#4A3A5A'), hair='slick', hair_col='#1E1610', mask='#1A1A22',
                  dhoti='#6A5A7A', thin=True)                                    # पतला चोर
MALI_MOTA = dict(CHOR_MOTA, **_c('#5E8B3D'), mask=None, pagdi='#3E8A44', dhoti='#E8E0CE', sash='#F2C84A')    # thieves turned gardeners
MALI_PATLA = dict(CHOR_PATLA, **_c('#6E9B4A'), mask=None, pagdi='#6E9B4A', dhoti='#E8E0CE')
MEHMAAN = dict(skin=SKIN, skin_d=SKIN_D, **_c('#2A7E8E'), hair='slick', hair_col='#3A2A1A', beard=True, moustache=True,
               pagdi='#F2F0E8', pagdi_band='#2A7E8E', jewel='#2A9AD8', jama='#BDE2E8', sash='#F2C84A')   # विदेशी मेहमान (Short)

def _mix(a, b, k):
    k = max(0.0, min(1.0, k))
    return '#' + ''.join(f'{int(int(a[i:i + 2], 16) * (1 - k) + int(b[i:i + 2], 16) * k):02x}' for i in (1, 3, 5))

def kela(c, x, y, s=1.0, dry=0.0, t=0.0):
    """banana plant; dry 0..1 makes the leaves droop and go brown"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -16, -300, 16, 0, _mix('#6EA84A', '#A8925A', dry), 4, r=10)
    col = _mix('#4EA83E', '#B8A060', dry); sw = 4 * math.sin(t * 1.5)
    for k, a in enumerate((-60, -25, 15, 55)):
        ang = math.radians(a + dry * (40 if a > 0 else -40) + sw); L = 240 - 30 * (k % 2)
        ex, ey = math.sin(ang) * L, -300 - math.cos(ang) * L
        p = skia.Path(); p.moveTo(0, -300); p.quadTo(ex * .5 - 40 * math.cos(ang), (ey - 300) / 2 - 30, ex, ey)
        p.quadTo(ex * .5 + 40 * math.cos(ang), (ey - 300) / 2 + 30, 0, -300); shape(c, p, col, 3.4)
    c.restore()

def phool_kyari(c, x0, x1, y, dry=0.0, t=0.0, wet=False):
    """flower bed: mud strip + flowers (droop + fade when dry)"""
    oval(c, x0 - 20, y - 26, x1 + 20, y + 30, '#7A4E2A' if wet else _mix('#9A6A3A', '#C8A070', dry), 3)
    cols = ('#E8343A', '#F2C84A', '#E86AA8', '#F28A1A', '#FFFFFF')
    for k, x in enumerate(range(int(x0), int(x1), 46)):
        h = 70 - 30 * dry; lean = dry * 30 * (1 if k % 2 else -1)
        c.drawLine(x, y, x + lean, y - h, ink(4, _mix('#3E8A44', '#9A8A4A', dry), 255))
        col = _mix(cols[k % 5], '#9A7A4A', dry * .8); circ(c, x + lean, y - h, 15 - 4 * dry, col, 2.6); circ(c, x + lean, y - h, 5, '#F7E08A', 1)

def jhadi(c, x, y, s=1.0, t=0.0, shake=0.0, night=False):
    """a big bush (thieves hide behind it); shake 0..1 rustles it"""
    c.save(); c.translate(x + shake * 6 * math.sin(t * 30), y); c.scale(s, s)
    col1, col2 = ('#2E5A34', '#3A6A3E') if night else ('#3E8A44', '#4E9A4E')
    for (cx, cy, r) in ((-150, -90, 110), (150, -90, 110), (-70, -170, 120), (80, -170, 120), (0, -80, 140)): circ(c, cx, cy, r, col1 if (cx + cy) % 3 else col2, 4.4)
    c.restore()

def bagicha(c, t=0.0, dry=0.0, night=False, wet=False, house=True, well_x=820, lit=False, dawn=False):
    """Tenali's garden behind his house: mango tree, banana plants, flower beds, the old well (kuan at well_x).
    dry 0..1 (1 = parched summer), wet = freshly watered (dark soil, puddles), night / dawn skies, lit window"""
    if night: _grad(c, '#0E1838', '#2E3E6A', 0, 780); _stars(c, t, n=50); _moon(c, 1500, 130)
    elif dawn: _grad(c, '#F2A86A', '#F7DDB0', 0, 780); circ(c, 300, 700, 90, '#FFD27A', 0); c.drawCircle(300, 700, 200, fp('#FFE0A0', 110, blur=60))
    else:
        _grad(c, _mix('#8FCBE6', '#F2D48A', dry), _mix('#F4E6C8', '#F7E4B0', dry), 0, 770)
        circ(c, 1620, 150, 70 + 20 * dry, '#FFE08A' if dry < .5 else '#FFD040', 4)
        if dry > .5: c.drawCircle(1620, 150, 200, fp('#FFC040', 90 * dry, blur=60))
    for k in range(5): c.drawCircle(160 + k * 420, 720, 160, fp('#6E9B4A' if not night else '#22344A', 140, blur=4))
    if house:
        rect(c, 1420, 380, 1920, 780, '#E2B77E', 5); poly(c, [(1380, 400), (1660, 240), (1960, 400)], '#B8603A', 5)
        rect(c, 1500, 600, 1590, 780, '#6A4424', 4)
        rect(c, 1680, 480, 1820, 600, '#FFD27A' if (lit or not night) and lit else ('#1A2448' if night else '#9CC9DE'), 5)
        if lit: c.drawCircle(1750, 540, 120, fp('#FFC85A', 90, blur=40))
        c.drawLine(1750, 480, 1750, 600, ink(4)); c.drawLine(1680, 540, 1820, 540, ink(4))
    rect(c, 0, 760, 1920, 1080, '#7A5A34' if wet else _mix('#B89A5E', '#D8BC80', dry), 0)
    if dry > .5 and not wet:
        r = random.Random(7)
        for k in range(16):
            x0, y0 = r.uniform(0, 1900), r.uniform(800, 1060)
            p = skia.Path(); p.moveTo(x0, y0); p.lineTo(x0 + 30, y0 + 12); p.lineTo(x0 + 50, y0 - 6); p.lineTo(x0 + 80, y0 + 8); c.drawPath(p, ink(2.4, '#8A6A3A', 150))
    if wet:
        for (px, py, w) in ((300, 1000, 160), (1100, 960, 200), (600, 1050, 120), (1400, 1030, 150)): oval(c, px - w, py - 18, px + w, py + 18, '#5A9AC8', 2)
    leaf = _mix('#3E8A44', '#9A9A4A', dry)
    c.save(); c.translate(250, 790); c.scale(.95, .95)
    p = skia.Path(); p.moveTo(-45, 0); p.lineTo(-30, -330); p.lineTo(30, -330); p.lineTo(45, 0); p.close(); shape(c, p, '#7A5A3A', 5)
    for (cx, cy, r) in ((-160, -400, 150), (160, -400, 150), (0, -520, 190), (-90, -330, 110), (100, -330, 110)): circ(c, cx, cy, r - 25 * dry, leaf, 5)
    if dry < .3:
        for (mx, my) in ((-170, -380), (-60, -300), (60, -430), (170, -360), (-120, -500), (110, -540)): mango(c, mx, my, 1.5)
    c.restore()
    kela(c, 520, 800, .9, dry, t); kela(c, 640, 790, .75, dry, t + 1)
    phool_kyari(c, 1000, 1380, 830, dry, t, wet)
    kuan(c, well_x, 900, .95)
    if night: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 80))

def kuan_balti(c, x, y, s, k, water=True):
    """rope + bucket for a well drawn with kuan(c, x, y, s): k 0 = bucket down inside, 1 = bucket up at the pulley"""
    by = lerp(y - 150 * s, y - 300 * s, k)
    c.drawLine(x, y - 400 * s, x, by - 100 * s, ink(3, '#5A3A1E'))
    if k > .05: balti(c, x, by, .55 * s, water=water)

def sandook(c, x, y, s=1.0, open_=False, fill=None, t=0.0):
    """big wooden chest; fill = 'gold' / 'stones' shown when open"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -140, -170, 140, 0, '#8A5A30', 5, r=10)
    for xx in (-100, 100): rect(c, xx - 12, -170, xx + 12, 0, '#C9A227', 3)
    if open_:
        poly(c, [(-140, -170), (140, -170), (150, -300), (-130, -300)], '#6A4424', 5)
        if fill == 'gold':
            for k in range(8): oval(c, -120 + k * 30, -195 - (k % 2) * 14, -80 + k * 30, -168 - (k % 2) * 14, '#F2C84A', 3)
            sparkles_around(c, t, 0, -200, 140, 40, 5, '#FFF6C8', 12)
        elif fill == 'stones':
            for k, (px, py, r) in enumerate(((-90, -185, 34), (-30, -195, 40), (40, -186, 36), (95, -190, 30), (0, -170, 30), (-60, -168, 26), (70, -168, 26))):
                circ(c, px, py, r, '#9A9A9E' if k % 2 else '#B8B4AC', 3)
    else:
        rect(c, -150, -200, 150, -150, '#A86A38', 5, r=12); circ(c, 0, -150, 16, '#C9A227', 3)
    c.restore()

def pathar(c, x, y, s=1.0, k=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-40, 0); p.cubicTo(-50, -50, 40, -60, 44, 0); p.close(); shape(c, p, ('#9A9A9E', '#B8B4AC', '#8A8478')[k % 3], 3.4)
    c.restore()

def thaili(c, x, y, s=1.0, t=0.0, glow=True):
    """a bag of gold coins (reward)"""
    if glow: c.drawCircle(x, y - 60 * s, 90 * s, fp('#FFE08A', 100, blur=30))
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-30, -120); p.cubicTo(-90, -90, -80, 0, 0, 0); p.cubicTo(80, 0, 90, -90, 30, -120); p.close(); shape(c, p, '#C8402A', 4)
    rect(c, -34, -134, 34, -116, '#F2C84A', 3, r=6); dtext_ok = True
    circ(c, 0, -50, 22, '#F2C84A', 3)
    c.restore()

def window_view(c, t, inner):
    """dark room wall with a window: inner(c, t) draws the night garden seen through it"""
    c.save(); c.clipRect(skia.Rect(360, 140, 1560, 820)); inner(c, t); c.restore()
    w = skia.Path(); w.setFillType(skia.PathFillType.kEvenOdd); w.addRect(skia.Rect(0, 0, 1920, 1080)); w.addRect(skia.Rect(360, 140, 1560, 820))
    shape(c, w, '#4A3424', 0.1); c.drawPath(w, fp('#2A1A10', 60))
    rect(c, 340, 120, 1580, 150, '#7A5A3A', 4); rect(c, 340, 810, 1580, 850, '#7A5A3A', 4); c.drawLine(960, 140, 960, 820, ink(8, '#7A5A3A'))
    c.drawCircle(200, 900, 70, fp('#FFC85A', 80, blur=30))

def rasgulla_katori(c, x, y, s=1.0, n=5, t=0.0):
    """silver bowl of white rasgullas in syrup"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(n): circ(c, -60 + k * 30, -70 - (k % 2) * 18, 30, '#FFFDF4', 3)
    p = skia.Path(); p.moveTo(-110, -70); p.quadTo(0, 30, 110, -70); p.close(); shape(c, p, '#C8CCD4', 4.4); oval(c, -110, -82, 110, -58, '#F7E8B8', 3)
    c.restore()

def ganna(c, x, y, s=1.0, rot=0.0):
    """one sugarcane stalk (गन्ना), x,y = bottom"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(c, -12, -420, 12, 0, '#7A9A3A', 3.6, r=6)
    for k in range(1, 7): c.drawLine(-12, -k * 60, 12, -k * 60, ink(4, '#4A6A2A', 255))
    for d in (-1, 1):
        p = skia.Path(); p.moveTo(0, -420); p.quadTo(d * 50, -500, d * 110, -470); p.quadTo(d * 40, -470, 0, -420); shape(c, p, '#6EBB4A', 3)
    c.restore()

def ganna_tokri(c, x, y, s=1.0, open_=True, t=0.0):
    """basket; open_ shows the sugarcane sticking out (with a sparkle)"""
    if open_:
        for k, r in enumerate((-14, -4, 6, 16)): ganna(c, x - 45 * s + k * 30 * s, y - 60 * s, .6 * s, rot=r)
        sparkles_around(c, t, x, y - 260 * s, 120 * s, 100 * s, 6, '#FFF6C8', 12 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-130, -130), (130, -130), (100, 0), (-100, 0)], '#B8863E', 4.4)
    for k in range(4): c.drawLine(-120 + k * 6, -100 + k * 26, 120 - k * 6, -100 + k * 26, ink(2.4, INK, 120))
    if not open_: oval(c, -140, -160, 140, -110, '#C89A4E', 4); circ(c, 0, -160, 14, '#8A5A30', 3)
    c.restore()


# ---------------------------------------------------------------- पंचतंत्र: बातूनी कछुआ और दो हंस (2026-12-21) + Short: खरगोश और कछुआ
SHELL, SHELL_D, SHELL_P, TSKIN, TSKIN_D = '#6FA84A', '#4E8A34', '#8CC060', '#B8D27A', '#8EAE56'
SWAN, SWAN_D, BEAK = '#FFFFFF', '#D6DEE6', '#F29A2A'
RAB, RAB_D, RAB_IN = '#F4F0EA', '#CFC6BA', '#F4B4C4'
HANS_BEAK_FLY = (175, 85)        # beak tip of a flying swan with carry=True, relative to (x, y), × s

def _toon_eye(c, ex, ey, r, eyes, lid_col=None, look=3):
    if eyes == 'closed': c.drawLine(ex - r * .8, ey, ex + r * .8, ey, ink(4))
    elif eyes == 'happy':
        q = skia.Path(); q.moveTo(ex - r * .8, ey + 3); q.quadTo(ex, ey - r, ex + r * .8, ey + 3); c.drawPath(q, ink(4))
    elif eyes == 'half':
        circ(c, ex, ey, r, '#FFFFFF', 2.5); circ(c, ex + look, ey + r * .3, r * .45, INK, 0.1)
        c.drawRect(skia.Rect(ex - r - 2, ey - r - 2, ex + r + 2, ey - 1), fp(lid_col or '#B8D27A')); c.drawLine(ex - r, ey - 1, ex + r, ey - 1, ink(3.5))
    elif eyes == 'wide': circ(c, ex, ey, r * 1.2, '#FFFFFF', 2.5); circ(c, ex + look, ey, r * .42, INK, 0.1)
    else: circ(c, ex, ey, r, '#FFFFFF', 2.5); circ(c, ex + look, ey + 1, r * .55, INK, 0.1); circ(c, ex + look + 2, ey - 3, r * .2, '#FFFFFF', 0.1)

def kachhua(c, x, y, s=1.0, t=0.0, face=1.0, talk=False, eyes='dot', mouth=None, pose='stand', hide=False, walk=False,
            kick=False, straw=False, blush=False, tears_=False, rot=0.0, phase=0.0, brow=0.0, swim=False, bite=False, crown=None):
    """cartoon tortoise (कम्बू). x,y = feet (bottom middle). face +1 head to the right.
    pose 'stand' | 'hang' (x,y = the stick point it bites, body hangs below, legs kick) | 'flip' (on its back, legs waving).
    talk flaps the mouth; mouth: smile/open/o/grin/sad/flat/bite. hide=True: head pulled into the shell (eyes peeking).
    rot: extra spin in degrees (falling). straw=True: a little hay hat (after the haystack)."""
    d = 1 if face >= 0 else -1
    if mouth is None: mouth = ('open', 'mid', 'smile', 'mid')[int(t * 9) % 4] if talk else ('bite' if bite else 'smile')
    if blink(t, 3.4, phase) and eyes in ('dot', 'wide'): eyes = 'closed'
    bob = 3 * math.sin(t * 2.2 + phase)
    c.save(); c.translate(x, y)
    if pose == 'hang':
        c.scale(s * d, s); c.rotate(-78 + 6 * math.sin(t * 2.5 + phase)); c.translate(-212, 96); kick = True
    else:
        c.scale(s * d, s)
        if rot: c.translate(0, -100); c.rotate(rot); c.translate(0, 100)
        if pose == 'flip': c.translate(0, -150); c.rotate(180); c.translate(0, 40)
    if walk: c.translate(0, -6 * abs(math.sin(t * 8 + phase)))
    # legs
    for k, (lx, ph) in enumerate(((-95, 0), (-35, 2), (55, 1), (110, 3))):
        sw = (16 * math.sin(t * (14 if kick else 9) + ph + phase)) if (walk or kick) else 0
        lp = skia.Path(); lp.addRRect(skia.RRect.MakeRectXY(skia.Rect(lx - 22 + sw * .4, -60, lx + 22 + sw, -2 + (abs(sw) * .6 if kick else 0)), 18, 18))
        shape(c, lp, TSKIN if k % 2 else TSKIN_D, 4)
        for n in range(3): circ(c, lx - 10 + n * 10 + sw, -6 + (abs(sw) * .6 if kick else 0), 3.5, '#F4F0DE', 1.5)
    # tail
    poly(c, [(-150, -54), (-196, -40 + 6 * math.sin(t * 5)), (-150, -34)], TSKIN, 3.5)
    # head + neck (behind the shell rim)
    if not hide:
        hy = -108 + bob; hx = 172
        nk = skia.Path(); nk.moveTo(100, -60); nk.quadTo(140, hy + 10, hx - 20, hy + 26); nk.lineTo(hx - 30, hy - 18); nk.quadTo(130, -100, 96, -100); nk.close()
        shape(c, nk, TSKIN, 4.5)
        circ(c, hx, hy, 52, TSKIN, 5)
        circ(c, hx - 18, hy - 30, 6, TSKIN_D, .1); circ(c, hx + 10, hy - 38, 5, TSKIN_D, .1)
        _toon_eye(c, hx + 6, hy - 14, 17, eyes, TSKIN, 4)
        if brow: c.drawLine(hx - 14, hy - 40 - 6 * brow, hx + 24, hy - 40 + 4 * brow, ink(4))
        if blush: circ(c, hx + 22, hy + 16, 12, '#F28A8A', .1)
        mx, my = hx + 30, hy + 20
        if mouth in ('open', 'mid', 'o'):
            h = {'open': 18, 'mid': 9, 'o': 14}[mouth]; w = 9 if mouth == 'o' else 16
            oval(c, mx - w, my - h / 2, mx + w, my + h, '#7A2A2A', 3)
        elif mouth == 'grin':
            q = skia.Path(); q.moveTo(mx - 24, my - 4); q.quadTo(mx, my + 20, mx + 20, my - 8); q.close(); shape(c, q, '#FFFFFF', 3)
        elif mouth == 'sad':
            q = skia.Path(); q.moveTo(mx - 16, my + 8); q.quadTo(mx, my - 4, mx + 14, my + 6); c.drawPath(q, ink(4))
        elif mouth == 'bite':
            c.drawLine(mx - 18, my, mx + 20, my - 4, ink(5)); c.drawLine(mx - 18, my - 6, mx - 18, my + 6, ink(3))
        elif mouth == 'flat': c.drawLine(mx - 14, my + 2, mx + 14, my + 2, ink(4))
        else:
            q = skia.Path(); q.moveTo(mx - 18, my); q.quadTo(mx, my + 14, mx + 16, my - 2); c.drawPath(q, ink(4))
        if tears_ and eyes != 'closed':
            for k in range(2):
                yy = hy + ((t * 110 + k * 40) % 70); oval(c, hx + 16, yy, hx + 28, yy + 16, '#9AD4F4', 2)
        if straw:
            for k in range(9):
                a = -2.6 + k * .26; c.drawLine(hx + 40 * math.cos(a), hy - 40 + 30 * math.sin(a) - 10, hx + 70 * math.cos(a), hy - 46 + 50 * math.sin(a) - 10, ink(5, '#E8C25A'))
        if crown:
            cw = skia.Path(); cw.moveTo(hx - 34, hy - 40); cw.lineTo(hx - 38, hy - 78); cw.lineTo(hx - 16, hy - 58); cw.lineTo(hx, hy - 86); cw.lineTo(hx + 16, hy - 58)
            cw.lineTo(hx + 38, hy - 78); cw.lineTo(hx + 34, hy - 40); cw.close(); shape(c, cw, crown, 3.5)
    # shell
    sp = skia.Path(); sp.moveTo(-160, -40); sp.cubicTo(-160, -230, 160, -230, 160, -40); sp.close()
    shape(c, sp, SHELL, 5.5)
    c.save(); c.clipPath(sp, doAntiAlias=True)
    for (px, py, r) in ((0, -150, 44), (-86, -110, 40), (86, -110, 40), (-40, -70, 34), (44, -70, 34), (-130, -60, 28), (130, -60, 28)):
        pp = skia.Path()
        for k in range(6):
            a = math.pi / 6 + k * math.pi / 3; (pp.moveTo if k == 0 else pp.lineTo)(px + r * math.cos(a), py + r * math.sin(a))
        pp.close(); shape(c, pp, SHELL_P, 3.5, ) if False else (c.drawPath(pp, fp(SHELL_P)), c.drawPath(pp, ink(3.5, SHELL_D)))
    c.restore()
    c.drawPath(sp, ink(5.5))
    rect(c, -172, -52, 172, -26, '#D8C070', 4.5, r=12)
    if hide:
        for ex in (120, 146): circ(c, ex, -64, 10, '#FFFFFF', 2.5); circ(c, ex + 3, -63, 5, INK, .1)
    c.restore()

def hans(c, x, y, s=1.0, t=0.0, face=1.0, talk=False, eyes='dot', pose='stand', carry=False, phase=0.0, mood='smile',
         walk=False, water=None, brow=0.0):
    """cartoon white swan (संकट / विकट). pose 'stand' (x,y = feet), 'swim' (x,y = water line), 'fly' (x,y = body centre).
    carry=True (fly): neck bends down and the beak holds a stick at (x + HANS_BEAK_FLY[0]*s*d, y + HANS_BEAK_FLY[1]*s).
    talk opens the beak. mood smile/worried/angry."""
    d = 1 if face >= 0 else -1
    if blink(t, 3.0, phase) and eyes == 'dot': eyes = 'closed'
    c.save(); c.translate(x, y); c.scale(s * d, s)
    fly = pose == 'fly'
    if not fly:
        c.translate(0, (-135 if pose == 'stand' else -30) + 4 * math.sin(t * 2 + phase))
        if walk: c.translate(0, -6 * abs(math.sin(t * 8 + phase)))
    else: c.translate(0, 10 * math.sin(t * 4 + phase))
    if pose == 'swim' and water is not None: pass
    # legs (stand)
    if pose == 'stand':
        for k, ph in ((-1, 0), (1, math.pi)):
            sw = 14 * math.sin(t * 9 + ph + phase) if walk else 0
            c.drawLine(k * 22, 40, k * 22 + sw, 128, ink(7, BEAK)); poly(c, [(k * 22 + sw - 24, 135), (k * 22 + sw + 26, 135), (k * 22 + sw, 118)], BEAK, 3)
    if fly:
        wa = 36 * math.sin(t * 7 + phase)
        c.save(); c.translate(-10, -20); c.rotate(-70 - wa)
        wg = skia.Path(); wg.moveTo(0, 0); wg.cubicTo(30, -60, 120, -90, 210, -60); wg.cubicTo(160, -40, 120, -10, 0, 30); wg.close(); shape(c, wg, SWAN_D, 4)
        c.restore()
    # body
    bp = skia.Path(); bp.moveTo(-130, -20); bp.cubicTo(-120, -70, 60, -80, 100, -20); bp.cubicTo(110, 40, -40, 60, -100, 30)
    bp.lineTo(-170, 10 if not fly else -10); bp.lineTo(-120, 0); bp.close(); shape(c, bp, SWAN, 5)
    # neck + head
    if fly and carry: nk = [(70, -20), (150, -30), (165, 10)]; hx, hy = 160, 22; bk = 'down'
    elif fly: nk = [(70, -20), (140, -50), (180, -60)]; hx, hy = 190, -62; bk = 'fwd'
    else: nk = [(60, -40), (20, -120), (70, -190)]; hx, hy = 80, -200; bk = 'fwd'
    np_ = skia.Path(); np_.moveTo(nk[0][0] - 10, nk[0][1]); np_.cubicTo(nk[1][0] - 10, nk[1][1], nk[2][0] - 10, nk[2][1], hx - 10, hy)
    c.drawPath(np_, ink(40, INK)); c.drawPath(np_, ink(31, SWAN))
    circ(c, hx, hy, 34, SWAN, 4.5)
    op = (12 if int(t * 9) % 2 == 0 else 4) if talk else 0
    if bk == 'fwd':
        circ(c, hx + 22, hy - 4, 9, INK, .1)
        up = skia.Path(); up.moveTo(hx + 24, hy - 12); up.lineTo(hx + 82, hy + 2 - op * .3); up.lineTo(hx + 26, hy + 6); up.close(); shape(c, up, BEAK, 3)
        lo = skia.Path(); lo.moveTo(hx + 26, hy + 6); lo.lineTo(hx + 74, hy + 8 + op); lo.lineTo(hx + 24, hy + 16); lo.close(); shape(c, lo, BEAK, 3)
        ex, ey = hx + 2, hy - 10
    else:
        bkp = skia.Path(); bkp.moveTo(hx + 4, hy + 24); bkp.lineTo(HANS_BEAK_FLY[0] + 6, HANS_BEAK_FLY[1]); bkp.lineTo(hx + 30, hy + 14); bkp.close(); shape(c, bkp, BEAK, 3)
        circ(c, hx + 22, hy + 10, 8, INK, .1); ex, ey = hx + 4, hy - 6
    _toon_eye(c, ex, ey, 12, eyes, SWAN, 3)
    if mood == 'worried' or brow: c.drawLine(ex - 14, ey - 18, ex + 12, ey - 24, ink(3.5))
    if mood == 'angry': c.drawLine(ex - 14, ey - 26, ex + 12, ey - 16, ink(3.5))
    if not fly:
        wg = skia.Path(); wg.moveTo(-90, -30); wg.cubicTo(-40, -60, 50, -40, 50, -4); wg.cubicTo(0, 20, -80, 20, -120, 6); wg.close(); shape(c, wg, SWAN_D, 3.5)
    else:
        c.save(); c.translate(-10, -20); c.rotate(-110 + wa)
        wg = skia.Path(); wg.moveTo(0, 0); wg.cubicTo(30, -60, 120, -90, 210, -60); wg.cubicTo(160, -40, 120, -10, 0, 30); wg.close(); shape(c, wg, SWAN, 4)
        for k in range(3): c.drawLine(80 + k * 40, -40 - k * 5, 120 + k * 40, -30 - k * 6, ink(2.5, SWAN_D))
        c.restore()
    c.restore()
    if pose == 'swim':
        for k in range(2):
            r = (t * 50 + k * 60) % 150
            c.drawOval(skia.Rect(x - (150 + r) * s, y - 8, x + (150 + r) * s, y + 14), ink(3, '#E6F6FC', max(0, 200 - r)))

def danda(c, x0, x1, y, s=1.0):
    """the stick (लकड़ी) the swans hold"""
    c.drawLine(x0, y, x1, y, ink(17 * s, INK)); c.drawLine(x0, y, x1, y, ink(11 * s, '#9A6A3A'))
    for k in range(3): circ(c, x0 + (x1 - x0) * (.2 + .3 * k), y - 2 * s, 3 * s, '#6A4628', .1)

def udaan(c, x, y, s=1.0, t=0.0, gap=520, tortoise=True, open_=False, turtle_kw=None, swan_kw=None, sway=True):
    """the famous picture: two flying swans holding a stick, Kambu hanging from the middle by his mouth.
    x,y = the stick's middle point. open_=True: Kambu's mouth is open (he's talking -> he falls; draw him separately)"""
    if sway: y += 12 * math.sin(t * 2.2)
    bx, by = HANS_BEAK_FLY
    for k, xx in enumerate((x - gap / 2, x + gap / 2)):
        hans(c, xx - bx * s, y - by * s, s, t, face=1, pose='fly', carry=True, phase=k * 1.4, **(swan_kw or {}))
    danda(c, x - gap / 2 - 30 * s, x + gap / 2 + 30 * s, y, s)
    if tortoise:
        kw = dict(turtle_kw or {}); kw.setdefault('eyes', 'dot')
        kachhua(c, x, y + 4 * s, s * .9, t, pose='hang', mouth='open' if open_ else 'bite', **kw)

def _jungle_trees(c, t, dry=False):
    lc, lc2 = ('#B8923E', '#C8A24E') if dry else ('#2E7A3E', '#3E9A4A')
    for (x, y, r) in ((90, 360, 210), (300, 300, 170), (1640, 320, 190), (1850, 380, 200)):
        rect(c, x - 26, y, x + 26, 760, '#6A4628', 4); circ(c, x, y, r, lc, 6); circ(c, x - r * .3, y - r * .3, r * .55, lc2, .1)

def sarovar(c, t=0.0, mode='green'):
    """the jungle pond (सरोवर). mode 'green' (full, lotus), 'drying' (low water, brown grass), 'dry' (cracked mud, small puddle).
    Bank in front: actors stand at y ≈ 1000 (left x < 600 or right x > 1300); in the water (swim) at y ≈ 840"""
    hot = mode != 'green'
    if hot: _grad(c, '#F2C27A', '#FBE8C0', 0, 760)
    else: _grad(c, '#8FD0EC', '#E8F6F4', 0, 760)
    if hot: sooraj(c, 1500, 170, 90, t)
    else: cloud(c, 600 + (t * 8) % 300, 160, .8); cloud(c, 1300, 120, .6)
    for k in range(5): poly(c, [(k * 480 - 100, 720), (k * 480 + 140, 470 + (k % 2) * 60), (k * 480 + 380, 720)], '#9AB87A' if not hot else '#C8B47A', 4)
    _jungle_trees(c, t, dry=mode == 'dry')
    rect(c, 0, 700, 1920, 1080, '#7EB86A' if not hot else ('#C8B06A' if mode == 'drying' else '#C8A468'), 0)
    if mode == 'green':
        oval(c, 260, 730, 1660, 960, '#4AA0D0', 6, '#2A6E9E')
        for k in range(10):
            x0 = 420 + (k * 113 + t * 30) % 1000; yy = 770 + (k % 4) * 40; c.drawLine(x0, yy, x0 + 70, yy, ink(3, '#CDEFFC', 180))
        for (lx, ly, f) in ((480, 800, True), (1420, 820, False), (1250, 900, True), (650, 910, False)): lotus_pad(c, lx, ly, 1.0, f, t)
        fish_jump(c, t, 0, 900, 820, .8, 3.4)
    elif mode == 'drying':
        oval(c, 260, 730, 1660, 960, '#8A6A44', 5)
        oval(c, 560, 780, 1360, 920, '#6A9AB0', 4, '#4A7A90')
    else:
        oval(c, 260, 730, 1660, 960, '#9A7448', 5)
        r = random.Random(3)
        for k in range(26):
            x0, y0 = r.uniform(340, 1580), r.uniform(760, 930)
            p = skia.Path(); p.moveTo(x0, y0); p.lineTo(x0 + r.uniform(-40, 40), y0 + r.uniform(-14, 14)); p.lineTo(x0 + r.uniform(-60, 60), y0 + r.uniform(-20, 20))
            c.drawPath(p, ink(3, '#5A3E22', 200))
        oval(c, 820, 820, 1100, 880, '#5A4A3A', 3)
    for (bx, by) in ((140, 1000), (1800, 980), (700, 1050), (1250, 1060)):
        for k in range(5):
            c.drawLine(bx + k * 12 - 24, by, bx + k * 16 - 40, by - 40 - (k % 2) * 16, ink(5, '#4E8E3A' if not hot else '#A88A3A'))

def jheel(c, t=0.0, mode='day'):
    """the big blue lake beyond the mountains (बड़ी नीली झील). mode 'day' | 'eve'. Bank in front (y ≈ 1000)."""
    if mode == 'eve': _grad(c, '#F29A6A', '#FBE3C0', 0, 700)
    else: _grad(c, '#7EC6EE', '#E4F6FA', 0, 700)
    if mode == 'eve': c.drawCircle(1500, 430, 120, fp('#FFD27A', 120, blur=40)); circ(c, 1500, 430, 80, '#FFB86A', 3)
    else: cloud(c, 400 + (t * 8) % 300, 150, .8); cloud(c, 1400, 110, .7)
    for k, (x, h, col) in enumerate(((200, 380, '#7A8EB8'), (620, 460, '#8A9EC8'), (1100, 420, '#7A8EB8'), (1560, 500, '#8A9EC8'), (1900, 360, '#7A8EB8'))):
        poly(c, [(x - 380, 700), (x, 700 - h), (x + 380, 700)], col, 4)
        poly(c, [(x - 80, 700 - h + 80), (x, 700 - h), (x + 80, 700 - h + 80), (x + 30, 700 - h + 60), (x, 700 - h + 90), (x - 30, 700 - h + 60)], '#FFFFFF', 3)
    _grad(c, '#5AB4E0', '#2A7AB0', 640, 930)
    for k in range(16):
        x0 = (k * 137 + t * 30 * (1 + k % 3)) % 2100 - 90; yy = 680 + (k * 41) % 230; c.drawLine(x0, yy, x0 + 80, yy, ink(3, '#D4F2FC', 170))
    for (lx, ly, f) in ((420, 760, True), (1500, 800, True), (1100, 880, False), (700, 860, True)): lotus_pad(c, lx, ly, 1.1, f, t)
    rect(c, 0, 920, 1920, 1080, '#7EB86A', 0); c.drawLine(0, 922, 1920, 922, ink(4))
    for (bx, by) in ((140, 1000), (1800, 980), (980, 1050)):
        for k in range(5): c.drawLine(bx + k * 12 - 24, by, bx + k * 16 - 40, by - 40 - (k % 2) * 16, ink(5, '#4E8E3A'))

def aasmaan(c, t=0.0, below='jungle', scroll=None, mode='day'):
    """high in the sky with the ground far below (jungle / river / village / mountains) scrolling past"""
    if scroll is None: scroll = t * 60
    if mode == 'eve': _grad(c, '#F2A06A', '#FBE3C8', 0, 1080)
    else: _grad(c, '#6EBEEC', '#D8F0FA', 0, 1080)
    for k in range(6): cloud(c, (k * 460 - scroll * .6) % 2600 - 300, 120 + (k % 3) * 140, .5 + (k % 2) * .25, a=235)
    g = 800
    poly(c, [(0, g), (1920, g - 20), (1920, 1080), (0, 1080)], '#8EC46A', 4)
    r = random.Random(4)
    for k in range(26):
        x0 = (k * 150 - scroll) % 3900 - 300; yy = g + 30 + (k * 37) % 220
        if below == 'mountains': poly(c, [(x0 - 120, yy + 60), (x0, yy - 60), (x0 + 120, yy + 60)], '#8A9EC8', 3)
        else: circ(c, x0, yy, 22 + (k % 3) * 8, '#3E8A3E', 2.5)
    if below in ('jungle', 'river'):
        p = skia.Path(); xx = -scroll % 1600 - 400
        p.moveTo(xx, 1080); p.cubicTo(xx + 300, 950, xx + 500, 900, xx + 900, 820); c.drawPath(p, ink(22, '#4AA0D0'))
    if below == 'village':
        for k in range(8):
            x0 = (k * 260 - scroll) % 2400 - 200; yy = g + 70 + (k % 3) * 60
            rect(c, x0 - 30, yy - 30, x0 + 30, yy + 10, '#C89A64', 2.5); poly(c, [(x0 - 38, yy - 26), (x0, yy - 56), (x0 + 38, yy - 26)], '#B8863E', 2.5)

def wind_lines(c, t, x, y, n=5, d=-1, col='#FFFFFF'):
    for k in range(n):
        xx = x + d * ((t * 700 + k * 140) % 520); c.drawLine(xx, y + k * 30 - 70, xx + d * 110, y + k * 30 - 70, ink(4, col, 190))

def khargosh(c, x, y, s=1.0, t=0.0, face=1.0, talk=False, eyes='dot', mouth=None, pose='stand', arms='down', phase=0.0,
             brow=0.0, run=False, sweat=False):
    """cartoon rabbit (खरगोश). x,y = feet. pose 'stand' | 'run' (stretched, legs spinning) | 'sleep' (lying under a tree)
    arms: down / wave / hip / point / up"""
    d = 1 if face >= 0 else -1
    if mouth is None: mouth = ('open', 'mid', 'smile', 'mid')[int(t * 9) % 4] if talk else 'smile'
    if blink(t, 2.7, phase) and eyes == 'dot' and pose != 'sleep': eyes = 'closed'
    if pose == 'sleep': eyes = 'closed'
    c.save(); c.translate(x, y); c.scale(s * d, s)
    bob = 4 * math.sin(t * 2.4 + phase)
    if pose == 'run': bob = 14 * abs(math.sin(t * 14 + phase)); c.rotate(10)
    if pose == 'sleep':
        oval(c, -150, -110, 110, 0, RAB, 5); circ(c, -150, -60, 22, '#FFFFFF', 3)
        hx, hy = 120, -70
        for k in (-1, 1):
            ep = skia.Path(); ep.addOval(skia.Rect(hx - 200, hy - 30 + k * 26, hx - 30, hy + 12 + k * 26)); shape(c, ep, RAB, 4)
        circ(c, hx, hy, 60, RAB, 5)
        c.drawLine(hx - 6, hy - 8, hx + 18, hy - 8, ink(4)); circ(c, hx + 44, hy + 6, 7, '#E87A8A', .1)
        q = skia.Path(); q.moveTo(hx + 22, hy + 24); q.quadTo(hx + 34, hy + 32, hx + 44, hy + 22); c.drawPath(q, ink(3.5))
        c.restore(); return
    by = -bob
    # feet / legs
    for k, ph in ((-1, 0), (1, math.pi)):
        sw = 34 * math.sin(t * 16 + ph + phase) if pose == 'run' else 0
        oval(c, k * 30 + sw - 40, -22, k * 30 + sw + 46, 2, RAB_D, 4)
    # tail
    circ(c, -66, -90 + by, 24, '#FFFFFF', 3.5)
    oval(c, -64, -200 + by, 64, -16, RAB, 5); oval(c, -36, -170 + by, 40, -40, '#FFFFFF', .1)
    # arms
    hands = {'down': (56, -80), 'wave': (90, -270), 'hip': (64, -110), 'point': (130, -170), 'up': (70, -300)}
    for back in (True, False):
        a = 'down' if back and arms != 'up' else arms
        hx_, hy_ = hands.get(a, hands['down'])
        if a == 'wave': hx_ += 16 * math.sin(t * 9)
        if pose == 'run': hx_, hy_ = (40 + 30 * math.sin(t * 16 + (0 if back else 3)), -130)
        if back: hx_ = -hx_ * .7
        ap = skia.Path(); ap.moveTo(30 if not back else -30, -160 + by); ap.quadTo((hx_ + 30) / 2 + 10, (-160 + hy_) / 2 + by, hx_, hy_ + by * .5)
        c.drawPath(ap, ink(17, INK)); c.drawPath(ap, ink(11, RAB)); circ(c, hx_, hy_ + by * .5, 12, RAB, 3)
    # head + ears
    hy = -262 + by; fx = 14
    for k, rr in ((-1, -12), (1, 10)):
        c.save(); c.translate(k * 26 + fx, hy - 40); c.rotate(rr + (8 * math.sin(t * 3 + phase + k) if pose != 'run' else -40))
        ep = skia.Path(); ep.addOval(skia.Rect(-22, -170, 22, 0)); shape(c, ep, RAB, 4.5); oval(c, -11, -150, 11, -20, RAB_IN, .1)
        c.restore()
    circ(c, fx, hy, 66, RAB, 5)
    for k in (-1, 1): _toon_eye(c, fx + k * 24, hy - 10, 14, eyes, RAB, 3)
    if brow: [c.drawLine(fx + k * 24 - 12, hy - 34 - 6 * brow, fx + k * 24 + 12, hy - 34 + (6 * brow if k < 0 else -2), ink(4)) for k in (-1, 1)]
    circ(c, fx, hy + 18, 9, '#E87A8A', 2)
    my = hy + 36
    if mouth in ('open', 'mid', 'o'):
        h = {'open': 18, 'mid': 9, 'o': 14}[mouth]; oval(c, fx - (8 if mouth == 'o' else 14), my - 2, fx + (8 if mouth == 'o' else 14), my + h, '#7A2A2A', 3)
    elif mouth == 'grin':
        q = skia.Path(); q.moveTo(fx - 22, my - 2); q.quadTo(fx, my + 22, fx + 22, my - 2); q.close(); shape(c, q, '#FFFFFF', 3)
    elif mouth == 'sad':
        q = skia.Path(); q.moveTo(fx - 14, my + 8); q.quadTo(fx, my - 4, fx + 14, my + 8); c.drawPath(q, ink(4))
    else:
        q = skia.Path(); q.moveTo(fx - 14, my); q.quadTo(fx - 6, my + 10, fx, my); q.quadTo(fx + 6, my + 10, fx + 14, my); c.drawPath(q, ink(3.5))
    rect(c, fx - 9, my, fx + 9, my + 14, '#FFFFFF', 2.5, r=2)
    for k in (-1, 1):
        for j in (-1, 1): c.drawLine(fx + k * 30, hy + 22 + j * 6, fx + k * 72, hy + 16 + j * 14, ink(2.5))
    if sweat: oval(c, fx + 60, hy - 50 + (t * 60) % 40, fx + 74, hy - 30 + (t * 60) % 40, '#9AD4F4', 2)
    c.restore()

def finish_line(c, x, y, s=1.0, t=0.0, broken=0.0):
    """two poles with a red ribbon and flags; broken 0..1 = ribbon snapping (winner breaks it)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for px in (-230, 230):
        c.drawLine(px, 0, px, -380, ink(14, '#6A4628'))
        f = skia.Path(); f.moveTo(px, -380); f.lineTo(px + 90 * (1 if px < 0 else -1) * 0 + 80, -350 + 8 * math.sin(t * 6)); f.lineTo(px, -320); f.close(); shape(c, f, '#E8343A' if px < 0 else '#F2C84A', 3)
    if broken <= 0:
        c.drawLine(-230, -170, 230, -170, ink(10, '#E8343A'))
    else:
        for sgn in (-1, 1):
            p = skia.Path(); p.moveTo(sgn * 230, -170); p.quadTo(sgn * 150, -100 * broken - 170 + 160 * broken, sgn * (230 - 200 * (1 - broken * .4)), -170 + 150 * broken)
            c.drawPath(p, ink(10, '#E8343A'))
    dtext_ok = False
    c.restore()

def daud_path(c, t=0.0, mode='day'):
    """race track through the jungle: start/finish lane in the middle, spectators' grass"""
    jungle_path(c, t, mode)


# ================================================================ 2026-12-22 जादुई छड़ी (Akbar-Birbal): servants, sticks, ring, palace rooms, palm
GOPAL = dict(SERVANT, **_c('#5A8EC8'), pagdi='#3A6EA8', jama='#E2ECF6')
SHAMBHU = dict(SERVANT, **_c('#C8A04A'), pagdi='#A8802A', jama='#F4ECD6', moustache=True)
MOTI = dict(SERVANT, skin=SKIN2, skin_d=SKIN2_D, **_c('#D97A9A'), pagdi='#B85A7A', jama='#F8E4EA')
CHHAGAN = dict(SERVANT, **_c('#8A8A8A'), pagdi='#5A5A5A', jama='#ECECEC', moustache=True)
LAKHAN = dict(SERVANT, skin=SKIN2, skin_d=SKIN2_D, **_c('#7E5A3A'), pagdi='#C8402A', jama='#F2E2CC', moustache=True)

def hand_xy(x, y, s, arm='down', side=1):
    """screen position of a character's hand (side -1 = arms[0], +1 = arms[1]) for actor(c, x, y, s, ...)"""
    from core import ARM
    hx_, hy_ = ARM[arm][1]
    return x + (hx_ if side < 0 else -hx_) * s, y + hy_ * s

def chhadi(c, x, y0, y1, s=1.0, hand=None, skin=SKIN, glow=False, t=0.0):
    """a wooden stick standing from y0 (bottom) up to y1 (top) at x; hand=(hx, hy) draws the hand over it"""
    w = 16 * s
    if glow: c.drawRect(skia.Rect(x - 3 * w, y1 - 20, x + 3 * w, y0), fp('#BFA8FF', 60 + 40 * math.sin(t * 5), blur=20 * s))
    rect(c, x - w / 2, y1, x + w / 2, y0, '#A8743E', max(2.5, 4 * s), r=w / 2)
    for k in range(3): c.drawLine(x - w / 4, y1 + (y0 - y1) * (.2 + .3 * k), x + w / 4, y1 + (y0 - y1) * (.25 + .3 * k), ink(2 * s, '#7A4E24'))
    if hand: circ(c, hand[0], hand[1], 13 * s, skin, max(2.5, 4.2 * s))

def angoothi(c, x, y, s=1.0, t=0.0, glow=True):
    """gold ring with a red diamond (x, y = ring centre)"""
    if glow: c.drawCircle(x, y - 40 * s, 110 * s, fp('#FFE08A', 90 + 40 * math.sin(t * 4), blur=34 * s))
    c.save(); c.translate(x, y); c.scale(s, s)
    o = skia.Path(); o.setFillType(skia.PathFillType.kEvenOdd); o.addOval(skia.Rect(-60, -50, 60, 50)); o.addOval(skia.Rect(-42, -34, 42, 34))
    shape(c, o, '#F2C84A', 4)
    p = skia.Path(); p.moveTo(-30, -52); p.lineTo(30, -52); p.lineTo(44, -78); p.lineTo(0, -118); p.lineTo(-44, -78); p.close(); shape(c, p, '#D92A3A', 4)
    poly(c, [(-14, -64), (0, -100), (10, -78)], '#FF8A9A', 0.1)
    c.restore()
    for k in range(4):
        a = t * 2.2 + k * 1.57; sx_, sy_ = x + 95 * s * math.cos(a), y - 50 * s + 60 * s * math.sin(a)
        c.drawLine(sx_ - 10 * s, sy_, sx_ + 10 * s, sy_, ink(3, '#FFFFFF')); c.drawLine(sx_, sy_ - 10 * s, sx_, sy_ + 10 * s, ink(3, '#FFFFFF'))

def chauki(c, x, y, s=1.0):
    """small low carved table (y = floor)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for xx in (-110, 90): rect(c, xx, -90, xx + 20, 0, '#7A4E24', 4)
    rect(c, -140, -120, 140, -86, '#A8743E', 5, r=8); c.drawLine(-120, -103, 120, -103, ink(2.5, '#C9A227'))
    c.restore()

def gamla(c, x, y, s=1.0, t=0.0, dug=0.0):
    """big clay flower pot with a rose plant; dug>0 shows the ring coming out of the soil"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, (dx, h) in enumerate(((-40, 210), (0, 260), (44, 220))):
        c.drawLine(dx * .3, -150, dx, -150 - h, ink(6, '#3E7A2E'))
        for j in (.4, .7): oval(c, dx * j - 28, -150 - h * j - 12, dx * j + 6, -150 - h * j + 10, '#5EA040', 3)
        circ(c, dx, -150 - h, 26, ('#D94F4A', '#F27A9A', '#D94F4A')[k], 3.5); circ(c, dx, -150 - h, 10, '#B3262A', 2)
    p = skia.Path(); p.moveTo(-120, -160); p.lineTo(120, -160); p.lineTo(90, 0); p.lineTo(-90, 0); p.close(); shape(c, p, '#C8703A', 5)
    rect(c, -134, -178, 134, -150, '#B05E2A', 5, r=8); oval(c, -110, -180, 110, -158, '#5A3A22', 3)
    c.restore()
    if dug > 0: angoothi(c, x, y - 190 * s - 70 * s * ease(min(1, dug)), .55 * s, t)

def palang(c, x, y, s=1.0):
    """royal bed with pillows (y = floor)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for xx in (-300, 280): rect(c, xx, -340, xx + 24, 0, '#C9A227', 4)
    rect(c, -310, -200, 310, -120, '#8A3A2A', 5, r=12); rect(c, -300, -236, 300, -196, '#F4EBD6', 4, r=16)
    oval(c, -280, -300, -120, -220, '#E8708E', 4); oval(c, -150, -290, 10, -220, '#F2C84A', 4)
    poly(c, [(-330, -340), (0, -400), (330, -340)], '#B3262A', 5)
    c.restore()

def shahi_kamra(c, t=0.0, night=False, chauki_x=1380, curtain=True):
    """Akbar's bedroom in the palace: arches, a curtain, a bed at left, a small chauki (table) at chauki_x"""
    _grad(c, '#2A2448' if night else '#F6E2B8', '#4A3A5A' if night else '#EBCB92', 0, 760)
    for i, x in enumerate((180, 1740)): _arch(c, x, 760, 240, 520, '#3A3058' if night else '#F9EDD2', '#C9A227')
    w = skia.Path(); w.moveTo(860, 560); w.lineTo(860, 300); w.quadTo(960, 180, 1060, 300); w.lineTo(1060, 560); w.close()
    shape(c, w, '#1A2A58' if night else '#9FD3E6', 6)
    if night:
        c.save(); c.clipPath(w, doAntiAlias=True); _stars(c, t, n=10, y1=560); c.restore()
    if curtain:
        for sx in (-1, 1):
            cp = skia.Path(); x0 = 960 + sx * 140; cp.moveTo(x0, 200); cp.lineTo(x0 + sx * 120, 200); cp.lineTo(x0 + sx * 150, 640); cp.quadTo(x0 + sx * 60, 600, x0, 640); cp.close()
            shape(c, cp, '#7A3E8E', 4)
            for k in range(3): c.drawLine(x0 + sx * (30 + k * 30), 210, x0 + sx * (40 + k * 34), 620, ink(2.5, '#5A2A6E'))
    rect(c, 0, 760, 1920, 1080, '#B3262A', 0)
    for k in range(6): c.drawLine(0, 800 + k * 46, 1920, 800 + k * 46, ink(3, '#C9A227', 110))
    palang(c, 430, 800, .9)
    if chauki_x is not None: chauki(c, chauki_x, 790, .9)
    if night: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A0A30', 70))

def mahal_aangan(c, t=0.0, mode='day'):
    """palace courtyard: sandstone walls with arches, a garden row of flower pots, open sky"""
    _grad(c, '#9FD3E6' if mode == 'day' else '#F4B47A', '#F4E6C8', 0, 760)
    if mode == 'day': circ(c, 1700, 150, 64, '#FFE08A', 4)
    cloud(c, 380 + (t * 8) % 200, 150, .9)
    rect(c, 0, 380, 1920, 760, '#D9825A', 5)
    for x in range(120, 1920, 280): _arch(c, x, 700, 150, 260, '#F3D9B0', '#9E3E26')
    for x in range(0, 1920, 60): rect(c, x + 8, 350, x + 44, 384, '#C65A3A', 3)
    rect(c, 0, 760, 1920, 1080, '#E8D2A8', 0)
    for k in range(10): c.drawLine(k * 220, 760, k * 220 - 160, 1080, ink(2.5, '#C8A878', 150))

def sevak_kothri(c, t=0.0, moon_smile=True):
    """servants' room at night: lamp glow, a window with a smiling moon, mats on the floor"""
    _grad(c, '#3E3048', '#5A4A5E', 0, 760)
    rect(c, 1260, 200, 1620, 500, '#13204A', 6)
    c.save(); c.clipRect(skia.Rect(1266, 206, 1614, 494)); _stars(c, t, n=160, y1=500); c.restore()
    circ(c, 1440, 320, 70, '#FFF2C0', 4)
    if moon_smile:
        for ex in (-22, 22): circ(c, 1440 + ex, 305, 6, INK, .1)
        m = skia.Path(); m.moveTo(1415, 340); m.quadTo(1440, 362, 1465, 340); c.drawPath(m, ink(4))
    c.drawLine(1440, 200, 1440, 500, ink(6, '#5A3E2E')); rect(c, 1240, 490, 1640, 516, '#5A3E2E', 4)
    c.drawCircle(300, 560, 260, fp('#FFC85A', 60 + 10 * math.sin(t * 6), blur=70))
    rect(c, 270, 600, 330, 630, '#8A5A30', 3, r=6); oval(c, 285, 560, 315, 604, '#FFB43A', 0.1)
    rect(c, 0, 760, 1920, 1080, '#6A5040', 0)
    for x0 in (120, 760, 1400): rect(c, x0, 880, x0 + 420, 940, '#C8A06A', 3, r=8)

def hatheli(c, x, y, s=1.0, skin=SKIN, sleeve='#F3D9A0'):
    """a big open palm facing the viewer (x, y = wrist bottom centre)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -90, -20, 90, 160, sleeve, 5, r=20)
    fingers = ((-78, -230, 30, 150), (-28, -300, 30, 200), (24, -310, 30, 210), (74, -270, 28, 170))
    for fx, fy, fw, fh in fingers: rect(c, fx - fw, fy, fx + fw, fy + fh + 40, skin, 5, r=fw)
    th = skia.Path(); th.moveTo(-100, -60); th.quadTo(-200, -120, -190, -190); th.quadTo(-170, -230, -130, -180); th.quadTo(-110, -130, -80, -120); th.close(); shape(c, th, skin, 5)
    palm = skia.Path(); palm.addRRect(skia.RRect.MakeRectXY(skia.Rect(-110, -150, 110, 20), 60, 60)); shape(c, palm, skin, 5)
    for k, (a, b) in enumerate((((-80, -90), (70, -110)), ((-90, -50), (60, -30)), ((-30, -130), (-10, 0)))):
        p = skia.Path(); p.moveTo(*a); p.quadTo((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 18, *b); c.drawPath(p, ink(3.5, SKIN_D))
    c.restore()


# ---------------------------------------------------------------- तारों की सीढ़ी (2026-12-23, परी कथा): star fairy + star queen, staircase of stars, two boxes, starlight palace
GUNGUN = dict(GIRL, **_c('#E8A040'), jama='#E8D2A8', patches=True)          # poor girl who counts stars
GUNGUN_NEW = dict(GIRL, **_c('#7A5AD8'), jama='#C8B8FF', sash='#FFD23A')    # after the magic (starlight dress)
GUNGUN_MAA = dict(WOMAN, **_c('#8A7A5A'), jama='#C8B48A', hat_col='#B8A27E', patches=True)
GUNGUN_MAA_NEW = dict(WOMAN, **_c('#3A8E6E'), jama='#6AC49A', hat_col='#FFD23A')
CHAMELI = dict(SETHANI, **_c('#D94F9A'), jama='#F28AC8', hat_col='#F2C84A', fat=True, pearls=True)   # proud neighbour aunty
CHAMELI_KIND = dict(CHAMELI, **_c('#E8902A'), jama='#F2B860', pearls=False)
TARA_PARI = dict(GIRL, **_c('#F2C84A'), jama='#FFF2B0', sash='#E8A020', bindi=False)            # the little star fairy (use s≈.5)
TARA_PARI_DIM = dict(GIRL, **_c('#A8A090'), jama='#D8D4C8', sash='#8A8478', bindi=False)        # her light gone
TARA_RANI = dict(GIRL, **_c('#7A4AC8'), jama='#D8C8FF', sash='#FFD23A', bindi=False, pearls=True)
DADI_KIDS = (BOY, GIRL, dict(BOY, **_c('#D94F4A')))

def _star_path(x, y, r, rot=0.0, inner=.42, n=5):
    p = skia.Path()
    for j in range(2 * n):
        rr = r if j % 2 == 0 else r * inner; aa = j * math.pi / n - math.pi / 2 + math.radians(rot)
        (p.moveTo if j == 0 else p.lineTo)(x + rr * math.cos(aa), y + rr * math.sin(aa))
    p.close(); return p

def tara(c, x, y, r, col='#FFE45A', glow=0, rot=0.0, a=255, face=False, t=0.0):
    """a cartoon 5-point star; face=True draws a little smiling face"""
    if glow: c.drawCircle(x, y, r * 1.7, fp('#FFF6B0', glow * a / 255, blur=r * .6))
    p = _star_path(x, y, r, rot); c.drawPath(p, fp(col, a)); c.drawPath(p, ink(max(2, r * .08), '#B8841A', a))
    if face:
        for ex in (-.22, .22): circ(c, x + ex * r, y - .02 * r, max(2, .07 * r), '#4A2A10', 0.1)
        m = skia.Path(); m.moveTo(x - .18 * r, y + .14 * r); m.quadTo(x, y + .3 * r, x + .18 * r, y + .14 * r); c.drawPath(m, ink(max(2, .05 * r), '#4A2A10', a))

def taron_ki_seedhi(c, x0, y0, x1, y1, t=0.0, n=14, k=1.0, slide=0.0, chime=None, r=46):
    """staircase of stars from (x0,y0) (bottom step) to (x1,y1) (top, in the sky).
    k 0..1 = how much of it has come down from the top; slide 0..1 morphs it into a glowing slide (फिसलपट्टी);
    chime = index of the step that just rang (it flashes)."""
    if k <= 0: return
    pts = [(lerp(x1, x0, i / (n - 1)), lerp(y1, y0, i / (n - 1))) for i in range(n)]
    m = max(1, int(round(n * k)))
    vis = pts[:m]
    # glowing ribbon behind the steps
    p = skia.Path(); p.moveTo(*vis[0])
    for q in vis[1:]: p.lineTo(*q)
    gp = ink(r * 2.4, '#FFF2A0', 60 + 120 * slide); gp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * .5)); c.drawPath(p, gp)
    if slide > 0: c.drawPath(p, ink(r * 1.3 * slide, '#FFE45A', 230 * slide)); c.drawPath(p, ink(6, '#FFFFFF', 200 * slide))
    for i, (sx, sy) in enumerate(vis):
        if slide >= 1: break
        rr = r * (1.25 if chime == i else 1.0) * (1 - .5 * slide)
        tara(c, sx, sy, rr, '#FFE45A', glow=110 + 80 * math.sin(t * 3 + i), rot=8 * math.sin(t * 2 + i), a=255 * (1 - slide), face=(i % 4 == 1))
        if chime == i: sparkles_around(c, t, sx, sy, r * 1.6, r * 1.2, n=6, col='#FFFFFF', size=12, seed=i)

def step_xy(x0, y0, x1, y1, i, n=14):
    """position (feet) on step i (0 = bottom)"""
    f = i / (n - 1); return lerp(x0, x1, f), lerp(y0, y1, f) - 30

def diya(c, x, y, s=1.0, t=0.0, lit=True, magic=False):
    """a clay oil lamp (दीया); magic = golden never-ending flame with sparkles"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-60, -30); p.quadTo(-50, 14, 0, 14); p.quadTo(50, 14, 60, -30); p.quadTo(70, -40, 80, -44); p.lineTo(40, -34); p.close()
    shape(c, p, '#E2B26A' if magic else '#B8683A', 4)
    oval(c, -56, -40, 56, -22, '#7A3A1A', 3)
    if lit:
        fl = 1 + .1 * math.sin(t * 17)
        c.drawCircle(60, -80, 90 if magic else 60, fp('#FFC85A', 150 if magic else 110, blur=30))
        f = skia.Path(); f.moveTo(48, -44); f.cubicTo(30, -80, 60, -110 * fl, 62, -130 * fl); f.cubicTo(70, -105 * fl, 86, -76, 70, -44); f.close()
        shape(c, f, '#FFD23A' if magic else '#FFB43A', 2.5)
        f2 = skia.Path(); f2.moveTo(56, -48); f2.cubicTo(50, -72, 62, -88 * fl, 63, -98 * fl); f2.cubicTo(68, -82, 74, -66, 66, -48); f2.close(); c.drawPath(f2, fp('#FFF6C8'))
    c.restore()
    if magic and lit: sparkles_around(c, t, x + 60 * s, y - 110 * s, 80 * s, 70 * s, n=5, col='#FFF8C8', size=12 * s + 3, seed=4)

def pitara(c, x, y, s=1.0, t=0.0, kind='small', lid=0.0, glow=False):
    """a box (पिटारा): kind 'big' = huge shining golden one, 'small' = little plain clay one. lid 0..1 opens it. x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    big = kind == 'big'
    w, h = (210, 220) if big else (90, 90)
    body, dark, band = ('#F2C84A', '#C8981A', '#B3262A') if big else ('#C88A5A', '#9A6038', '#E8D2A8')
    if glow or big: c.drawCircle(0, -h * .6, w * 1.3, fp('#FFF2A0' if big else '#FFE8B0', 120 if glow else 60, blur=w * .4))
    rect(c, -w, -h, w, 0, body, 5, r=16 if big else 10)
    c.drawLine(-w, -h * .5, w, -h * .5, ink(10 if big else 6, band, 255))
    if big:
        for k in range(-2, 3): circ(c, k * 80, -h * .5, 12, '#D94F9A' if k % 2 else '#3A9AD8', 3)
    else:
        for k in range(-1, 2): tara(c, k * 50, -h * .5, 12, '#FFE45A')
    c.save(); c.translate(-w, -h); c.rotate(-80 * ease(min(1.0, max(0.0, lid))))
    rect(c, 0, -(44 if big else 26), 2 * w, 0, dark, 5, r=14 if big else 8)
    c.restore()
    rect(c, -16, -h + 6, 16, -h + 40, '#8A6A1A' if big else '#6A4020', 3, r=4)
    c.restore()

def chand_mama(c, x, y, r=120, t=0.0, talk=False):
    """smiling full moon with a face"""
    c.drawCircle(x, y, r * 1.6, fp('#FFFBE0', 90, blur=r * .5))
    circ(c, x, y, r, '#FFF6D0', 5)
    for (cx_, cy_, cr) in ((-.4, -.35, .14), (.45, .3, .1), (-.25, .5, .08)): circ(c, x + cx_ * r, y + cy_ * r, cr * r, '#F2E2A8', 0.1)
    for ex in (-.3, .3): c.drawLine(x + ex * r - .12 * r, y - .12 * r, x + ex * r + .12 * r, y - .12 * r, ink(max(4, .05 * r)))
    m = skia.Path()
    if talk and int(t * 9) % 2: m.addOval(skia.Rect(x - .14 * r, y + .14 * r, x + .14 * r, y + .34 * r)); shape(c, m, '#8A3A2A', 3)
    else: m.moveTo(x - .3 * r, y + .18 * r); m.quadTo(x, y + .46 * r, x + .3 * r, y + .18 * r); c.drawPath(m, ink(max(4, .05 * r)))
    for ex in (-.5, .5): c.drawCircle(x + ex * r, y + .12 * r, .12 * r, fp('#F2A0A0', 120))

def tara_mahal(c, x, y, s=1.0, t=0.0, a=1.0):
    """Gungun's hut turned into a palace of starlight; x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawCircle(0, -300, 560, fp('#FFF2A0', 120 * a, blur=90))
    def tower(cx, w, h):
        rect(c, cx - w, -h, cx + w, 0, '#F4ECFF', 5)
        poly(c, [(cx - w - 20, -h), (cx, -h - w * 2.2), (cx + w + 20, -h)], '#8A6AE0', 5)
        tara(c, cx, -h - w * 2.2 - 30, 32, '#FFE45A', glow=140, rot=t * 20)
        for k in range(3): tara(c, cx, -h + 60 + k * 90, 12, '#FFD23A')
    for cx, w, h in ((-330, 70, 420), (330, 70, 420), (-170, 90, 560), (170, 90, 560)): tower(cx, w, h)
    tower(0, 120, 700)
    rect(c, -400, -300, 400, 0, '#FFF8E4', 5)
    for wx in (-300, -160, 160, 300):
        w_ = skia.Path(); w_.moveTo(wx - 34, -120); w_.lineTo(wx - 34, -200); w_.quadTo(wx, -250, wx + 34, -200); w_.lineTo(wx + 34, -120); w_.close()
        c.drawCircle(wx, -170, 60, fp('#FFD27A', 110, blur=26)); shape(c, w_, '#FFD27A', 4)
    d = skia.Path(); d.moveTo(-70, 0); d.lineTo(-70, -150); d.quadTo(0, -230, 70, -150); d.lineTo(70, 0); d.close(); shape(c, d, '#7A4AC8', 5)
    c.restore()
    sparkles_around(c, t, x, y - 380 * s, 430 * s, 330 * s, n=14, col='#FFF6B0', size=18 * s + 4, seed=6)

def gungun_hut(c, x, y, s=1.0, lit=True):
    """Gungun's small thatched hut (no snow); x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -220, -260, 220, 0, '#C89A64', 5)
    for k in range(5): c.drawLine(-200 + k * 90, -250, -190 + k * 90, -10, ink(2, '#8A6A3A', 120))
    poly(c, [(-270, -240), (0, -430), (270, -240)], '#B8863E', 5)
    for k in range(12): c.drawLine(-250 + k * 45, -244, -20 + k * 5, -420, ink(2, '#8A6A2A', 110))
    rect(c, -50, -170, 50, 0, '#4A2E16', 4)
    rect(c, 90, -190, 170, -110, '#FFD27A' if lit else '#2A3450', 4)
    if lit: c.drawCircle(130, -150, 70, fp('#FFD27A', 70, blur=30))
    rect(c, -190, -140, -120, -100, '#A8865E', 3)
    c.restore()

def chandpur(c, t=0.0, mode='night', home='hut', palace_k=1.0, chameli=True, hut_lit=True, stars=True):
    """village by the river (चाँदपुर): starry sky + moon, river behind, Gungun's hut at left, Chameli's big house at right.
    home: 'hut' | 'palace' | None ; mode 'night' | 'day' | 'dawn'"""
    if mode == 'night':
        _grad(c, '#0E1440', '#3A3A8A', 0, 700)
        if stars:
            r = random.Random(23)
            for k in range(70): c.drawCircle(r.uniform(0, 1920), r.uniform(10, 560), r.uniform(2, 5), fp('#FFFBE0', 150 + 100 * math.sin(t * 2.3 + k)))
            for k in range(6): twinkle(c, r.uniform(100, 1820), r.uniform(40, 420), r.uniform(12, 22), '#FFF6C8', 160 + 90 * math.sin(t * 3 + k))
        _moon(c, 1700, 130)
    elif mode == 'dawn': _grad(c, '#F4C8A0', '#FFF0D8', 0, 700)
    else: _grad(c, '#8FD0EC', '#E8F6FA', 0, 700); circ(c, 1700, 140, 70, '#FFE08A', 4); cloud(c, 700 + (t * 8) % 300, 140, .9)
    far = '#2E4A5A' if mode == 'night' else '#7EB86A'
    p = skia.Path(); p.moveTo(0, 600)
    for k in range(13): p.quadTo(k * 160 + 80, 540 - (k % 3) * 30, k * 160 + 160, 590)
    p.lineTo(1920, 640); p.lineTo(0, 640); p.close(); shape(c, p, far, 4)
    _grad(c, '#2A4A8A' if mode == 'night' else '#5AAAD8', '#1A2A5A' if mode == 'night' else '#3A80B8', 630, 700)
    for k in range(10):
        x0 = (k * 210 + t * 30) % 2100 - 60; c.drawLine(x0, 655 + (k % 3) * 14, x0 + 70, 655 + (k % 3) * 14, ink(3, '#FFF6C8' if mode == 'night' else '#D8F0FA', 150))
    rect(c, 0, 700, 1920, 1080, '#4A5A3A' if mode == 'night' else '#C8A86A', 0); c.drawLine(0, 700, 1920, 700, ink(4, INK, 120))
    if chameli: haveli(c, 1500, 760, .55, t, lit=mode == 'night')
    if home == 'hut': gungun_hut(c, 470, 800, .9, lit=hut_lit)
    elif home == 'palace': tara_mahal(c, 470, 820, .6 * palace_k + .01, t)
    if mode == 'night': c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 40))

def dadi_aangan_raat(c, t=0.0):
    """the frame story: Dadi's courtyard on a starry winter night, a cot, a lamp far from everyone"""
    _grad(c, '#0E1440', '#34407A', 0, 760)
    r = random.Random(31)
    for k in range(80): c.drawCircle(r.uniform(0, 1920), r.uniform(10, 600), r.uniform(2, 5), fp('#FFFBE0', 150 + 100 * math.sin(t * 2 + k)))
    for k in range(5): twinkle(c, r.uniform(200, 1700), r.uniform(40, 400), r.uniform(14, 24), '#FFF6C8', 170 + 80 * math.sin(t * 3 + k))
    _moon(c, 1650, 150)
    rect(c, 0, 560, 1920, 780, '#8A6A48', 5)
    rect(c, 80, 380, 520, 780, '#B8915E', 5); poly(c, [(40, 400), (300, 250), (560, 400)], '#8A6A3A', 5)
    rect(c, 250, 600, 350, 780, '#4A2E16', 4)
    rect(c, 0, 770, 1920, 1080, '#7A6244', 0)
    rect(c, 1780, 720, 1840, 740, '#8A5A2A', 2.5); diya(c, 1800, 720, .7, t)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101830', 40))

def dadi_frame(c, t, talk=False, kids_talk=False, kids_mouth=None, point=False, sleepy=False, x=1180):
    """Dadi on the right with three kids under a quilt on the cot (feet on 1010)"""
    dadi_aangan_raat(c, t)
    khaat(c, 700, 1010, 1.4)
    for i, (kx, spec) in enumerate(zip((520, 700, 880), DADI_KIDS)):
        actor(c, kx, 870, .55, spec, t, face=.4, eyes='closed' if sleepy else ('wide' if kids_mouth == 'o' else 'dot'),
              mouth=kids_mouth or ('open' if kids_talk else 'smile'), talk=kids_talk and kids_mouth is None, phase=i * 1.3)
    razai(c, 700, 870 - 160, w=560, h=150, col='#D94F4A', patched=True)
    actor(c, x, 1010, .9, DADI, t, face=-.4, talk=talk, arms=('down', 'hat') if point else ('down', 'gesture'))

def kaala_badal(c, x, y, s=1.0, t=0.0, rain=True, thunder=False):
    """a grumpy black rain cloud raining on one spot"""
    if rain:
        r = random.Random(3)
        for k in range(26):
            dx = r.uniform(-150, 150) * s; ph = (t * 2.2 + r.uniform(0, 1)) % 1
            c.drawLine(x + dx, y + 40 * s + ph * 420 * s, x + dx - 6 * s, y + 40 * s + ph * 420 * s + 30 * s, ink(4 * s + 1, '#8ACCF0', 220))
    cloud(c, x, y, 1.7 * s, '#4A4A5A', 255)
    for ex in (-30, 30): c.drawLine(x + ex * s - 14 * s, y - 14 * s + (6 if ex < 0 else -6) * s, x + ex * s + 14 * s, y - 14 * s - (6 if ex < 0 else -6) * s, ink(5 * s + 1, '#FFFFFF'))
    m = skia.Path(); m.moveTo(x - 30 * s, y + 30 * s); m.quadTo(x, y + 10 * s, x + 30 * s, y + 30 * s); c.drawPath(m, ink(5 * s + 1, '#FFFFFF'))
    if thunder and int(t * 4) % 3 == 0:
        poly(c, [(x + 60 * s, y + 50 * s), (x + 20 * s, y + 140 * s), (x + 55 * s, y + 140 * s), (x + 10 * s, y + 240 * s), (x + 90 * s, y + 120 * s), (x + 55 * s, y + 120 * s)], '#FFE45A', 3)

def sticky_stars(c, x, y, s, t, face=0.0):
    """naughty little stars stuck on an actor's nose and ears, blinking टिम टिम"""
    hx_, hy_ = _head_xy(x, y, s); nx = hx_ + face * 40 * s
    for k, (dx, dy, rr) in enumerate(((nx - hx_, 10, 26), (-98, -6, 22), (98, -6, 22))):
        on = (math.sin(t * 9 + k * 2) + 1) / 2
        tara(c, hx_ + dx * (s if k else 1), hy_ + dy * s, rr * s * (.8 + .3 * on), '#FFE45A', glow=80 + 150 * on, rot=t * 40)

def kulhadi(c, x, y, s=1.0, metal='iron', rot=0.0, glow=False, t=0.0):
    """an axe (कुल्हाड़ी): metal 'gold' | 'silver' | 'iron'. x,y = the handle's bottom end"""
    head, edge = {'gold': ('#F2C84A', '#FFF2A0'), 'silver': ('#C8D0DA', '#FFFFFF'), 'iron': ('#6A6A72', '#A8A8B0')}[metal]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if glow: c.drawCircle(0, -230, 120, fp('#FFF6B0' if metal == 'gold' else '#E8F2FF', 160, blur=40))
    rect(c, -10, -300, 10, 0, '#8A5A2A', 4, r=6)
    p = skia.Path(); p.moveTo(-6, -290); p.lineTo(-6, -220); p.lineTo(-90, -200); p.quadTo(-120, -250, -96, -310); p.close(); shape(c, p, head, 4)
    c.drawLine(-92, -206, -104, -300, ink(5, edge, 230))
    c.restore()
    if glow: sparkles_around(c, t, x, y - 240 * s, 90 * s, 70 * s, n=5, col='#FFFFFF', size=12 * s + 3, seed=9)

LAKADHARA = dict(FARMER, **_c('#C8683A'), pagdi='#E8B04A', dhoti='#F2EADA', patches=True)
JALPARI = dict(GIRL, **_c('#2AA8A0'), jama='#9AE4DC', sash='#3A7EC8', bindi=False)

def tara_nagar(c, t=0.0, moon=True, palace=True):
    """the city of stars above the clouds: deep violet sky full of stars, smiling चाँद मामा, cloud palace, silver paths"""
    _grad(c, '#140C48', '#6A4AB0', 0, 900)
    r = random.Random(41)
    for k in range(90): c.drawCircle(r.uniform(0, 1920), r.uniform(10, 760), r.uniform(2, 5), fp('#FFFBE0', 150 + 100 * math.sin(t * 2 + k)))
    for k in range(10): tara(c, r.uniform(80, 1840), r.uniform(60, 520), r.uniform(14, 26), '#FFE45A', glow=120, rot=t * 15 + k * 20)
    if moon: chand_mama(c, 1600, 210, 120, t)
    if palace: cloud_palace(c, 860, 760, .85, t)
    for (cx, cy, cs) in ((180, 780, 2.2), (560, 820, 1.8), (1260, 820, 1.9), (1760, 790, 2.3)): cloud(c, cx, cy, cs, '#EEE6FF', 245)
    rect(c, 0, 820, 1920, 1080, '#F4F0FF', 0)
    for k in range(10): cloud(c, k * 220 - 40, 850 + 40 * (k % 2), 1.3, '#FFFFFF', 255)
    p = skia.Path(); p.moveTo(700, 1080); p.quadTo(820, 930, 860, 830); p.lineTo(900, 830); p.quadTo(1000, 930, 1220, 1080); p.close()
    c.drawPath(p, fp('#D8E0F0')); c.drawPath(p, ink(4, '#9AA8C8'))
    for k in range(6): twinkle(c, 860 + (k - 2.5) * 40 * (1 + k * .1), 860 + k * 36, 10, '#FFFFFF', 200)


# ================================================================ 2026-12-24 विक्रम-बेताल 2 (किसकी दुल्हन?) + Short (शेर में जान किसने डाली?)
MADHU = dict(GIRL, **_c('#E8902A'), jama='#F7C46A', sash='#D94F70', pearls=True)          # मधुमालती
KESHAV = dict(OLD_MAN, **_c('#F2E2B8'), dhoti='#F2C84A', tilak=True, glasses=False)        # पंडित केशव (पिताजी)
VAMAN = dict(BOY, **_c('#3E9A4A'), dhoti='#F2EEDC', pagdi='#F2F0E8', pagdi_band='#3E9A4A')                                        # सीधा सादा वामन
GOVIND = dict(BOY, **_c('#E8802A'), dhoti='#F2C84A', tilak=True)                           # पूजा पाठ वाला गोविंद
MADHUSUDAN = dict(BOY, **_c('#3A6EC8'), dhoti='#E8E0CE', glasses=True)                     # पढ़ाकू मधुसूदन
VAIDYA = dict(OLD_MAN, **_c('#8A5A9A'), pagdi='#F2F0E8', glasses=True)                     # वैद्य जी
RISHI = dict(SAGE, **_c('#E8A23A'), dhoti='#F2B84A')                                       # पहाड़ वाले ऋषि
PADHAKU1 = dict(BOY, **_c('#7A4AB8'), dhoti='#ECE4F6', tilak=True)                         # Short: 3 पढ़े लिखे दोस्त + 1 समझदार
PADHAKU2 = dict(BOY, skin=SKIN2, skin_d=SKIN2_D, **_c('#C8402A'), dhoti='#F6E4DC', glasses=True)
PADHAKU3 = dict(BOY, **_c('#2E8A8A'), dhoti='#E2F2F2', pagdi='#F2C84A')
SAMAJHDAR = dict(FARMER, **_c('#E8C84A'), pagdi='#3E9A4A', dhoti='#F7F4EC', moustache=False)

def leti(c, x, y, s, spec, t, k=0.0, **kw):
    """an actor lying on her back on a bed, head to the LEFT (k=0) .. sitting up (k=1).
    x,y = the hip point (on the mattress). Draw a chadar() over the legs afterwards."""
    ang = lerp(90, 0, ease(k))
    c.save(); c.translate(x, y); c.rotate(-ang); actor(c, 0, 150 * s, s, spec, t, bob=0, **kw); c.restore()

def chadar(c, x, y, s=1.0, col='#F2C84A', w=330):
    """a sheet over the legs of a lying actor (x,y = hip point): goes to the right"""
    p = skia.Path(); p.moveTo(x - 30 * s, y - 70 * s); p.quadTo(x + w * .5 * s, y - 110 * s, x + w * s, y - 60 * s)
    p.lineTo(x + w * s, y + 40 * s); p.lineTo(x - 30 * s, y + 40 * s); p.close(); shape(c, p, col, 4)
    for k in range(4): circ(c, x + (40 + k * 80) * s, y - 20 * s, 12 * s, '#E8602A', 2)

def palang(c, x, y, s=1.0, t=0.0, girl=MADHU, k=0.0, sheet='#F7D47A', **kw):
    """the sleeping girl on a flower-decked cot: x,y = cot feet (ground). k: 0 asleep .. 1 sitting up"""
    khaat(c, x, y, 1.25 * s)
    hx, hy = x - 20 * s, y - 175 * s
    rect(c, hx - 230 * s, hy - 14 * s, hx - 70 * s, hy + 22 * s, '#FFFDF6', 3, r=12)      # pillow
    eyes = kw.pop('eyes', 'closed' if k < .5 else 'wide')
    c.save(); c.clipRect(skia.Rect(x - 600 * s, y - 900 * s, x + 600 * s, hy + 30 * s))
    leti(c, hx, hy, .5 * s, girl, t, k, eyes=eyes, **kw); c.restore()
    chadar(c, hx + 60 * s * ease(k), hy + 10 * s, s * 1.0, sheet, w=300 - 40 * ease(k))
    for j in range(9): circ(c, x - 260 * s + j * 65 * s, y - 150 * s, 11 * s, ('#F28A1A', '#F2C21A', '#E86AA8')[j % 3], 1.6)

def neend_jadu(c, t, x, y, a=1.0):
    """blue sleepy sparkles + floating zzz above a sleeper"""
    for k in range(6):
        ph = (t * .4 + k / 6) % 1
        c.drawCircle(x + 120 * math.sin(k * 2.1 + t), y - 260 * ph, 9 + 4 * math.sin(t * 5 + k), fp('#8AB8FF', 220 * a * (1 - ph), blur=3))
    zzz(c, x + 40, y - 120, t)

def neela_phool(c, x, y, s=1.0, t=0.0, glow=True):
    """the glowing blue sleep-flower (जादुई नींद वाला फूल), x,y = stem bottom"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawLine(0, 0, 6 * math.sin(t * 2), -170, ink(6, '#3E8A44'))
    for d in (-1, 1):
        lf = skia.Path(); lf.moveTo(0, -60); lf.quadTo(d * 70, -110, d * 90, -70); lf.quadTo(d * 50, -50, 0, -60); shape(c, lf, '#4E9A4E', 3)
    cx, cy = 6 * math.sin(t * 2), -190
    if glow: c.drawCircle(cx, cy, 110, fp('#7AA8FF', 120 + 50 * math.sin(t * 4), blur=36))
    for k in range(6):
        a = k * math.pi / 3 + t * .3
        p = skia.Path(); p.addOval(skia.Rect(-26, -78, 26, 0))
        c.save(); c.translate(cx, cy); c.rotate(math.degrees(a)); shape(c, p, '#4A6AE8', 3.4); c.restore()
    circ(c, cx, cy, 22, '#F7E08A', 3)
    if glow:
        for k in range(5):
            a = t * 1.3 + k * 1.26; circ(c, cx + 80 * math.cos(a), cy + 60 * math.sin(a), 5, '#FFFFFF', .1)
    c.restore()

def tota(c, x, y, s=1.0, t=0.0, talk=False, face=1, flap=False):
    """a talking green parrot (तोता) sitting on a perch/branch at x,y (feet)"""
    d = 1 if face >= 0 else -1
    c.save(); c.translate(x, y); c.scale(s * d, s)
    bob = 3 * math.sin(t * 3)
    tl = skia.Path(); tl.moveTo(-20, -40); tl.lineTo(-70, 60); tl.lineTo(-40, 64); tl.lineTo(0, -30); tl.close(); shape(c, tl, '#2E8A3E', 3)
    oval(c, -46, -130 + bob, 40, -10, '#4EC04E', 4)
    w = skia.Path(); w.moveTo(-36, -100 + bob)
    if flap and int(t * 8) % 2: w.quadTo(-110, -190, -60, -60)
    else: w.quadTo(-70, -40, -10, -20)
    w.lineTo(-10, -90 + bob); w.close(); shape(c, w, '#2E9A3E', 3)
    circ(c, 10, -150 + bob, 42, '#5ED05E', 4)
    circ(c, 22, -160 + bob, 9, '#1E1610', .1); circ(c, 25, -163 + bob, 3, '#FFFFFF', .1)
    op = 10 if talk and int(t * 9) % 2 else 0
    b = skia.Path(); b.moveTo(44, -170 + bob); b.quadTo(78, -160 + bob, 64, -128 + bob); b.lineTo(46, -140 + bob); b.close(); shape(c, b, '#E8343A', 3)
    b2 = skia.Path(); b2.moveTo(46, -138 + bob + op); b2.lineTo(62, -126 + bob + op); b2.lineTo(44, -122 + bob + op); b2.close(); shape(c, b2, '#B8222A', 2.4)
    c.drawLine(-14, -112 + bob, 40, -120 + bob, ink(4, '#E8343A'))      # red ring on the neck
    for fx in (-10, 12): c.drawLine(fx, -12, fx, 4, ink(4, '#E8A23A'))
    c.restore()

def ganga_ghat(c, t=0.0, mode='eve', diyas=True):
    """Kashi ghat on the Ganga at evening: temple spires, stone steps, river with floating diyas"""
    if mode == 'eve': _grad(c, '#F29A5A', '#F7D8A0', 0, 620); c.drawCircle(1500, 430, 160, fp('#FFE0A0', 170, blur=50)); circ(c, 1500, 430, 70, '#FFC870', 0)
    else: _grad(c, '#8FCBE6', '#EAF4F2', 0, 620)
    for (tx, th, col) in ((260, 300, '#E8C890'), (560, 380, '#E2B880'), (880, 260, '#ECCE98')):
        rect(c, tx - 110, 640 - th * .55, tx + 110, 640, col, 4)
        p = skia.Path(); p.moveTo(tx - 90, 640 - th * .55); p.cubicTo(tx - 70, 640 - th, tx + 70, 640 - th, tx + 90, 640 - th * .55); p.close(); shape(c, p, col, 4)
        c.drawLine(tx, 640 - th - 6, tx, 640 - th - 70, ink(4)); poly(c, [(tx, 640 - th - 70), (tx + 46, 640 - th - 56 + 6 * math.sin(t * 4 + tx)), (tx, 640 - th - 42)], '#F28A1A', 2.4)
    for k in range(5): rect(c, 0, 640 + k * 40, 1920 - k * 0, 680 + k * 40, ('#D8C0A0', '#CCB290')[k % 2], 2.4)
    rect(c, 0, 840, 1920, 1080, '#4A8EC0', 0); c.drawLine(0, 840, 1920, 840, ink(4))
    for k in range(10):
        yy = 880 + k * 20; xx = (k * 233 + t * 30) % 1900
        c.drawLine(xx, yy, xx + 140, yy, ink(3, '#BFE0F4', 150))
    if diyas:
        for k in range(6):
            dx = (200 + k * 300 + t * 22) % 2000 - 40; dy = 900 + (k % 3) * 50 + 4 * math.sin(t * 2 + k)
            poly(c, [(dx - 30, dy), (dx + 30, dy), (dx + 18, dy + 18), (dx - 18, dy + 18)], '#C87A3A', 2.4)
            c.drawCircle(dx, dy - 14, 22, fp('#FFD27A', 150 + 50 * math.sin(t * 8 + k), blur=10)); poly(c, [(dx - 6, dy), (dx, dy - 24), (dx + 6, dy)], '#F2A33A', 1.6)

def pahad(c, t=0.0, hut=True, tree=True):
    """a high green mountain top above the clouds with the rishi's leaf hut + a tree branch (parrot perch at PAHAD_PERCH)"""
    _grad(c, '#9AD0F0', '#EAF6FA', 0, 760)
    for (px, ph, col) in ((200, 520, '#9AB8D0'), (700, 620, '#A8C4DA'), (1500, 560, '#9AB8D0'), (1900, 480, '#A8C4DA')):
        poly(c, [(px - 420, 760), (px, 760 - ph), (px + 420, 760)], col, 0.1)
        poly(c, [(px - 90, 760 - ph + 90), (px, 760 - ph), (px + 90, 760 - ph + 90)], '#FFFFFF', 0.1)
    for k in range(4): cloud(c, (220 + k * 520 + t * 10) % 2100 - 100, 560 + (k % 2) * 60, 1.2, '#FFFFFF', 220)
    p = skia.Path(); p.moveTo(0, 1080); p.lineTo(0, 800); p.quadTo(960, 690, 1920, 800); p.lineTo(1920, 1080); p.close(); shape(c, p, '#7EBA5A', 5)
    for k in range(12): c.drawLine(80 + k * 160, 900 + (k % 3) * 40, 90 + k * 160, 870 + (k % 3) * 40, ink(4, '#4E8E3A'))
    if hut:
        rect(c, 1260, 560, 1700, 830, '#C8A060', 5); poly(c, [(1220, 580), (1480, 400), (1740, 580)], '#8A9A4A', 5)
        for k in range(8): c.drawLine(1250 + k * 62, 580 - 20 * (k % 2), 1280 + k * 58, 510, ink(3, '#5A6A2A'))
        rect(c, 1430, 680, 1530, 830, '#5A3A1E', 4)
    if tree:
        rect(c, 120, 380, 170, 820, '#7A5A3A', 4); c.drawLine(150, 520, 470, 470, ink(18, '#7A5A3A'))
        for (cx, cy, r) in ((60, 320, 130), (240, 300, 120), (150, 220, 120), (420, 430, 70)): circ(c, cx, cy, r, '#4E9A4E', 4)
PAHAD_PERCH = (400, 478)

def dharmpur(c, t=0.0):
    """Pandit Keshav's house by the Yamuna (day): river behind, house with a big door at right, tulsi"""
    _grad(c, '#8FCBE6', '#F4ECD6', 0, 600); circ(c, 360, 150, 66, '#FFE08A', 4); cloud(c, 900 + (t * 8) % 300, 140, 1.0)
    rect(c, 0, 560, 1920, 650, '#5AA0D0', 3)
    for k in range(6): c.drawLine(100 + k * 300 + (t * 20) % 80, 600, 220 + k * 300 + (t * 20) % 80, 600, ink(3, '#CFEAF8', 160))
    rect(c, 1180, 280, 1900, 800, '#EED4A4', 5); poly(c, [(1140, 300), (1540, 150), (1940, 300)], '#C8603A', 5)
    rect(c, 1440, 520, 1640, 800, '#7A4A22', 5); c.drawLine(1540, 520, 1540, 800, ink(4))
    toran_small = [(1440 + j * 25, 520 + 10 * math.sin(j / 8 * math.pi)) for j in range(9)]
    for (tx_, ty_) in toran_small: circ(c, tx_, ty_, 10, '#F28A1A', 1.6)
    rect(c, 1260, 380, 1380, 480, '#9CC9DE', 4); rect(c, 1700, 380, 1820, 480, '#9CC9DE', 4)
    rect(c, 0, 640, 1920, 1080, '#D8BC80', 0); c.drawLine(0, 640, 1920, 640, ink(4))
    tulsi_chaura(c, 1060, 820, .8)
    for k in range(10): c.drawLine(40 + k * 190, 980, 52 + k * 190, 950, ink(4, '#8A9A4A'))

def jungle_kinara(c, t=0.0):
    """edge of the jungle beyond the garden: tall trees, bushes, soft morning light"""
    _grad(c, '#BFE6D2', '#F4F2D6', 0, 760)
    for k, tx in enumerate((150, 520, 1380, 1760)):
        rect(c, tx - 30, 260, tx + 30, 800, '#6A4A2A', 4)
        for (cx, cy, r) in ((tx - 90, 260, 140), (tx + 90, 240, 140), (tx, 150, 150)): circ(c, cx, cy, r, ('#3E8A44', '#4E9A4E')[k % 2], 4)
    for (bx, by) in ((300, 820), (1100, 800), (1600, 830)): jhadi(c, bx, by, .7)
    rect(c, 0, 790, 1920, 1080, '#7EBA5A', 0); c.drawLine(0, 790, 1920, 790, ink(4))
    phool_kyari(c, 160, 520, 900, 0, t)

def vaman_jhopdi(c, t=0.0, weather='sun'):
    """the garden (house off) with Vaman's tiny leaf hut at left; weather 'sun' | 'rain'"""
    bagicha(c, t, house=False, well_x=1600)
    c.save(); c.translate(560, 800); c.scale(.8, .8)
    rect(c, -200, -230, 200, 0, '#C8A060', 5); poly(c, [(-240, -210), (0, -380), (240, -210)], '#8A9A4A', 5)
    rect(c, -50, -140, 50, 0, '#5A3A1E', 4); c.restore()
    if weather == 'rain': rain(c, t, a=150)

# ---------------------------------------------------------------- the lion (शेर), for Shorts + next पंचतंत्र (खरगोश और शेर)
LION, LION_D, MANE = '#E8A73A', '#C8862A', '#A8521E'
def sher(c, x, y, s=1.0, t=0.0, face=1.0, talk=False, eyes='dot', mouth=None, stage='alive', roar=False, walk=False, phase=0.0, brow=0.0):
    """cartoon lion. x,y = feet (ground), faces right if face>=0. ~560 px long, head top ~ -470 at s=1.
    stage: 'bones' (a friendly cartoon skeleton), 'skin' (grey, lifeless, eyes closed), 'alive'. roar = huge open mouth."""
    d = 1 if face >= 0 else -1
    c.save(); c.translate(x, y); c.scale(s * d, s)
    bob = 0 if stage != 'alive' else 4 * math.sin(t * 2.2 + phase)
    if stage == 'bones':
        B = '#F7F2E4'
        for lx in (-170, -110, 120, 180): c.drawLine(lx, -170, lx + 6, -10, ink(14, INK)); c.drawLine(lx, -170, lx + 6, -10, ink(9, B)); circ(c, lx + 6, -8, 12, B, 3)
        c.drawLine(-230, -200, 200, -210, ink(16, INK)); c.drawLine(-230, -200, 200, -210, ink(10, B))
        for k in range(6):
            rx = -170 + k * 62; r = skia.Path(); r.moveTo(rx, -205); r.quadTo(rx + 30, -120, rx + 10, -100); c.drawPath(r, ink(11, INK)); c.drawPath(r, ink(6, B))
        tl = skia.Path(); tl.moveTo(-230, -200); tl.quadTo(-320, -250, -340, -330); c.drawPath(tl, ink(10, INK)); c.drawPath(tl, ink(5, B))
        sk = skia.Path(); sk.addOval(skia.Rect(170, -330, 330, -190)); shape(c, sk, B, 5)
        circ(c, 230, -275, 20, '#3A3A3A', 2); circ(c, 290, -275, 20, '#3A3A3A', 2); poly(c, [(255, -245), (268, -245), (262, -230)], '#3A3A3A', 1)
        for k in range(4): rect(c, 220 + k * 22, -210, 236 + k * 22, -190, '#FFFFFF', 2)
        c.restore(); return
    grey = stage == 'skin'
    body_c, body_d, mane_c = ('#B8B4AC', '#9A968E', '#8A8680') if grey else (LION, LION_D, MANE)
    if grey: eyes = 'closed'
    legs = []
    for k, lx in enumerate((-170, -110, 120, 180)):
        sw = 26 * math.sin(t * 12 + k * math.pi + phase) if walk else 0
        legs.append((lx, sw))
    for lx, sw in legs[::2]: rect(c, lx - 26 + sw, -170 + -bob, lx + 26 + sw, 0, body_d, 4, r=20)
    tl = skia.Path(); tl.moveTo(-230, -230 - bob); tl.cubicTo(-330, -240, -320, -380 + 20 * math.sin(t * 3), -380, -380 + 20 * math.sin(t * 3)); c.drawPath(tl, ink(16, INK)); c.drawPath(tl, ink(10, body_c))
    circ(c, -382, -386 + 20 * math.sin(t * 3), 26, mane_c, 4)
    oval(c, -260, -330 - bob, 230, -130 - bob, body_c, 5); oval(c, -170, -230 - bob, 160, -140 - bob, '#F4D08A' if not grey else '#CCC8C0', .1)
    for lx, sw in legs[1::2]: rect(c, lx - 26 - sw, -170 - bob, lx + 26 - sw, 0, body_c, 4, r=20)
    hx, hy = 250, -340 - bob
    mp = skia.Path()
    for k in range(18):
        a = k / 18 * 2 * math.pi; rr = 150 if k % 2 else 118
        (mp.moveTo if k == 0 else mp.lineTo)(hx + rr * math.cos(a), hy + rr * math.sin(a))
    mp.close(); shape(c, mp, mane_c, 5)
    for ex in (-70, 70): circ(c, hx + ex, hy - 80, 28, body_c, 4)
    circ(c, hx, hy, 98, body_c, 5); oval(c, hx - 50, hy + 10, hx + 60, hy + 80, '#F4D08A' if not grey else '#D4D0C8', 3)
    for k in (-1, 1): _toon_eye(c, hx + 10 + k * 38, hy - 24, 17, eyes, body_c, 3)
    if brow: [c.drawLine(hx + 10 + k * 38 - 16, hy - 56 - 8 * brow * (1 if k < 0 else -1) * 0 - 8 * brow, hx + 10 + k * 38 + 16, hy - 56 + 8 * brow * (1 if k > 0 else -1), ink(5)) for k in (-1, 1)]
    poly(c, [(hx - 2, hy + 14), (hx + 30, hy + 14), (hx + 14, hy + 34)], '#5A3020', 2)
    my = hy + 50
    if mouth is None: mouth = (('open', 'mid', 'smile', 'mid')[int(t * 9) % 4]) if talk else ('flat' if grey else 'smile')
    if roar:
        m = skia.Path(); m.addOval(skia.Rect(hx - 40, my - 14, hx + 70, my + 64)); shape(c, m, '#7A1E1E', 4)
        for k in range(2):
            poly(c, [(hx - 24 + k * 70, my - 8), (hx - 10 + k * 70, my - 8), (hx - 17 + k * 70, my + 18)], '#FFFFFF', 2)
        oval(c, hx - 4, my + 30, hx + 40, my + 58, '#E86A6A', .1)
    elif mouth in ('open', 'mid', 'o'):
        h = {'open': 30, 'mid': 16, 'o': 22}[mouth]; oval(c, hx - 10, my, hx + 40, my + h, '#7A2A2A', 3)
    elif mouth == 'flat': c.drawLine(hx - 10, my + 6, hx + 40, my + 6, ink(4))
    elif mouth == 'sad':
        q = skia.Path(); q.moveTo(hx - 12, my + 14); q.quadTo(hx + 15, my - 4, hx + 42, my + 14); c.drawPath(q, ink(4.5))
    else:
        q = skia.Path(); q.moveTo(hx - 16, my); q.quadTo(hx, my + 14, hx + 14, my); q.quadTo(hx + 28, my + 14, hx + 44, my); c.drawPath(q, ink(4))
    for j in (-1, 1): c.drawLine(hx + 40, hy + 30 + j * 8, hx + 100, hy + 22 + j * 18, ink(2.6))
    c.restore()

def roar_lines(c, x, y, t, dir=1, a=1.0):
    """curved shout lines out of a roaring mouth"""
    for k in range(3):
        r = 60 + ((t * 2 + k / 3) % 1) * 140
        p = skia.Path(); p.addArc(skia.Rect(x - r, y - r, x + r, y + r), -40 if dir > 0 else 140, 80); c.drawPath(p, ink(6, '#FFFFFF', int(230 * a * (1 - (r - 60) / 140))))

def jungle_ped(c, t=0.0, mode='day', by=430):
    """jungle clearing with ONE big climbable tree at left; the branch runs x 680..1000 at height by (feet on it ≈ by + 15)"""
    jungle_path(c, t, mode)
    rect(c, 640, by - 70, 720, 840, '#7A5A3A', 5)
    c.drawLine(680, by + 40, 1000, by, ink(26, '#7A5A3A')); c.drawLine(680, by + 40, 1000, by, ink(18, '#8A6A4A'))
    for (cx, cy, r) in ((560, by - 100, 150), (760, by - 150, 160), (960, by - 70, 130), (680, by - 230, 140)): circ(c, cx, cy, r, '#3E8A44', 5)


# ---------------------------------------------------------------- सिंहासन बत्तीसी 1 (2026-12-25): राजा भोज, चरवाहा चंदू, the buried golden throne with
# 32 putlis, the living putli (रत्नमंजरी), Indra's sabha, apsaras रंभा/उर्वशी, the bumblebee in the garland  +  Short "तेनाली की बिल्ली" (cats, mice, milk)
BHOJ = dict(skin=SKIN, skin_d=SKIN_D, **_c('#1E7E7E'), hair='slick', hair_col='#1E1610', moustache=True,
            crown='#E8B830', jama='#2A9A94', sash='#E8B830', pearls=True, sword=True)            # राजा भोज (teal + gold)
CHANDU = dict(BOY, **_c('#E8902A'), pagdi='#F2D04A', dhoti='#F4EEDC')                            # चरवाहा चंदू
RAMU_K = dict(FARMER, **_c('#D8E4C8'), pagdi='#3E8A44')
SHYAMU_K = dict(FARMER, **_c('#E8D2C0'), pagdi='#C8402A', skin=SKIN, skin_d=SKIN_D)
MANTRI = dict(COURTIER, **_c('#5A4A9E'), pagdi='#3A2A7E', pagdi_band='#F2C84A', jama='#E2DCF4', sash='#C9A227')
PANDIT = dict(RAJPUROHIT, **_c('#F2B860'), dhoti='#FFE0A0', sash='#C8402A')
MAZDOOR = dict(SERVANT, skin=SKIN2, skin_d=SKIN2_D, **_c('#8E6A4A'), pagdi='#D8CFC0', jama=None, dhoti='#E8E0CE')
PUTLI = dict(skin='#F2C452', skin_d='#D09A2A', **_c('#E8A820', '#C08410'), hair='long', hair_col='#B07A1A', tiara='#FFF0A0',
             jama='#F7DA7A', sash='#E05A3A', pearls=True, bindi=True)                            # सुनहरी पुतली रत्नमंजरी
INDRA = dict(skin=SKIN, skin_d=SKIN_D, **_c('#3A7EC8'), hair='slick', hair_col='#1E1610', moustache=True,
             crown='#F2C84A', jama='#EAF2FF', sash='#3A7EC8', pearls=True)                       # देवराज इंद्र
RAMBHA = dict(GIRL, **_c('#E8457A'), jama='#FFB0CC', sash='#F2C84A', tiara='#F2C84A')             # अप्सरा रंभा (pink)
URVASHI = dict(GIRL, **_c('#6A4AC8'), jama='#C8B8FF', sash='#2AB0A0', tiara='#F2C84A')            # अप्सरा उर्वशी (violet)
BUDHIYA = dict(DADI, glasses=False, **_c('#C8B8A0'), jama='#D8CCB8', patches=True, sash='#8E6A4A')

def _doll(c, x, y, h, t, k=0, lit=0.0, item=None):
    """a small golden putli figurine standing on the throne (feet at x,y, height h)"""
    if lit > 0: c.drawCircle(x, y - h * .5, h * .9, fp('#FFE88A', 200 * lit, blur=h * .4))
    d = skia.Path(); d.moveTo(x - h * .26, y); d.lineTo(x + h * .26, y); d.lineTo(x + h * .08, y - h * .62); d.lineTo(x - h * .08, y - h * .62); d.close()
    shape(c, d, '#F2C452', 2.6)
    c.drawLine(x - h * .07, y - h * .58, x - h * .22, y - h * .86, ink(2.6, '#B07A1A')); c.drawLine(x + h * .07, y - h * .58, x + h * .22, y - h * .86, ink(2.6, '#B07A1A'))
    circ(c, x, y - h * .78, h * .15, '#F7D46A', 2.4)
    poly(c, [(x - h * .1, y - h * .9), (x, y - h * 1.04), (x + h * .1, y - h * .9)], '#FFF0A0', 1.8)
    it = item if item is not None else k % 3
    if it == 0: circ(c, x, y - h * .96, h * .08, '#E8457A', 1.6)                     # flower held over the head
    elif it == 1: c.drawCircle(x, y - h * .98, h * .1, fp('#FFB84A', 230, blur=4))     # little diya flame
    else: twinkle(c, x, y - h * .98, h * .09, '#FFFFFF', 230)

def simhasan(c, x, y, s=1.0, t=0.0, glow=0.0, first_gone=False, first_lit=0.0, mud=0.0):
    """the golden throne of king Vikramaditya with its putlis (16 drawn, 'बत्तीस' implied); x,y = middle of the bottom step on the ground.
    glow 0..1 = golden aura; first_gone = the first putli (front-left) has flown off; first_lit = her slot shines; mud 0..1 = still covered in soil"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0:
        c.drawCircle(0, -330, 620, fp('#FFE070', 150 * glow, blur=90))
        for j in range(12):
            a = j * math.pi / 6 + t * .25; c.drawLine(0, -330, 760 * math.cos(a), -330 + 760 * math.sin(a), ink(26, '#FFF2B0', 50 * glow))
    for k, (w, y0) in enumerate(((400, 0), (340, -52), (280, -104))):           # 3 steps
        rect(c, -w, y0 - 52, w, y0, '#E8B830' if k % 2 == 0 else '#F2C84A', 4, r=6)
        for j in range(-3, 4): circ(c, j * w / 3.6, y0 - 26, 7, '#B3262A' if j % 2 else '#2A9AD8', 1.6)
    rect(c, -230, -320, 230, -150, '#E8B830', 5, r=14)                           # seat box
    rect(c, -200, -300, 200, -170, '#F2C84A', 3, r=10)
    for j in range(5): circ(c, -160 + j * 80, -235, 14, ('#B3262A', '#2A9AD8', '#3EA84E', '#2A9AD8', '#B3262A')[j], 2.4)
    rect(c, -210, -345, 210, -315, '#C8202A', 4, r=14)                           # red cushion
    bk = skia.Path(); bk.moveTo(-200, -340); bk.lineTo(-200, -560); bk.cubicTo(-200, -720, 200, -720, 200, -560); bk.lineTo(200, -340); bk.close()
    shape(c, bk, '#E8B830', 5)
    bi = skia.Path(); bi.moveTo(-150, -350); bi.lineTo(-150, -550); bi.cubicTo(-150, -660, 150, -660, 150, -550); bi.lineTo(150, -350); bi.close()
    shape(c, bi, '#C8202A', 3.4)
    circ(c, 0, -560, 38, '#FFF2A0', 3.4); c.drawCircle(0, -560, 50, fp('#FFFFFF', 120 + 60 * math.sin(t * 3), blur=14))
    circ(c, 0, -690, 26, '#B3262A', 3)
    for sx in (-1, 1):                                                           # armrests with lion heads
        rect(c, sx * 230 - 30, -420, sx * 230 + 30, -300, '#F2C84A', 4, r=10)
        circ(c, sx * 236, -440, 42, '#E8A820', 4); circ(c, sx * 236 + sx * 12, -448, 6, INK, .1)
        for j in range(7): a = j * math.pi / 3.5; circ(c, sx * 236 + 50 * math.cos(a), -440 + 50 * math.sin(a), 12, '#C88410', 1.4)
    # putlis: on the steps (front row) and up the back frame
    spots = [(-360, -4), (-300, -56), (-240, -108), (-180, -160), (360, -4), (300, -56), (240, -108), (180, -160),
             (-210, -380), (-215, -470), (-200, -560), (-160, -640), (210, -380), (215, -470), (200, -560), (160, -640)]
    for k, (px, py) in enumerate(spots):
        h = 92 if k < 8 else 70
        if k == 0:
            if first_lit > 0: c.drawCircle(px, py - 50, 90, fp('#FFF6B0', 220 * first_lit, blur=30))
            if first_gone: continue
            _doll(c, px, py, h, t, k, lit=first_lit)
        else: _doll(c, px, py, h, t, k)
    if mud > 0:
        for j in range(26):
            r_ = random.Random(j + 7); mx, my = r_.uniform(-400, 400), r_.uniform(-700, 0)
            if abs(mx) < 230 + 200 * (my > -150) or my > -340:
                c.drawCircle(mx, my, r_.uniform(30, 70), fp('#8A5A30', 220 * mud))
    c.restore()

def putli(c, x, y, s, t, talk=False, hover=True, a=1.0, face=0.0, eyes='dot', mouth=None, arms=('down', 'gesture'), glow=True, spec=None, **kw):
    """the living golden putli (रत्नमंजरी): a golden girl that glows, floats and sparkles. x,y = feet on the ground."""
    fl = (40 + 14 * math.sin(t * 2.1)) * s if hover else 0
    yy = y - fl
    if glow: c.drawCircle(x, yy - 300 * s, 330 * s, fp('#FFE070', 150 * a, blur=60 * s))
    actor(c, x, yy, s, spec or PUTLI, t, talk=talk, face=face, eyes=eyes, mouth=mouth, arms=arms, bob=0, **kw)
    sparkles_around(c, t, x, yy - 290 * s, 250 * s, 270 * s, n=9, col='#FFF8C8', size=12 * s + 5, seed=11)

def tila_khet(c, t=0.0, dug=0.0, glow=0.0, cows=True, mound=True):
    """green fields outside Dhara nagari with the little soil mound (टीला) in the middle; dug 0..1 = dug open (a pit + soil heaps),
    glow 0..1 = golden light from under the ground"""
    _grad(c, '#8FD0F0', '#F6F0D8', 0, 760); circ(c, 1700, 150, 66, '#FFE08A', 4)
    cloud(c, 560 + (t * 6) % 120, 170, .7); cloud(c, 1260, 120, .55)
    poly(c, [(0, 650), (500, 610), (1100, 640), (1920, 600), (1920, 770), (0, 770)], '#7EBC5A', 4)
    for k in range(5):                               # far city of Dhara on the hill line
        bx = 1350 + k * 90; rect(c, bx, 560 - 30 * (k % 2), bx + 60, 640, '#F0D8B0', 3); poly(c, [(bx - 6, 560 - 30 * (k % 2)), (bx + 30, 520 - 30 * (k % 2)), (bx + 66, 560 - 30 * (k % 2))], '#E8B860', 3)
    peepal(c, 230, 770, .95)
    rect(c, 0, 760, 1920, 1080, '#9CC85E', 0)
    for k in range(5): c.drawLine(0, 800 + k * 55, 1920, 780 + k * 60, ink(3, '#7EA84A', 120))
    for k in range(40):
        r_ = random.Random(k + 50); x_ = r_.uniform(0, 1920); y_ = r_.uniform(790, 1060); c.drawLine(x_, y_, x_ + 6, y_ - 22, ink(3, '#6E9A3A'))
    if cows:
        cow(c, 1640, 800, .45, t); cow(c, 1800, 830, .4, t + 1, col='#D8A878')
    if mound and dug < .5:
        p = skia.Path(); p.moveTo(700, 800); p.cubicTo(760, 620, 1160, 620, 1220, 800); p.close(); shape(c, p, '#A8743E', 5)
        for k in range(8): c.drawLine(780 + k * 55, 760 - 30 * math.sin(k / 7 * math.pi), 800 + k * 55, 740 - 30 * math.sin(k / 7 * math.pi), ink(3, '#5E8A3A'))
    elif mound:
        for sx in (-1, 1):
            p = skia.Path(); p.moveTo(960 + sx * 260, 830); p.cubicTo(960 + sx * 300, 700, 960 + sx * 480, 700, 960 + sx * 520, 830); p.close(); shape(c, p, '#8A5A30', 5)
        oval(c, 700, 770, 1220, 850, '#4A2E18', 5)
    if glow > 0:
        c.drawCircle(960, 790, 380, fp('#FFE070', 200 * glow, blur=70))
        for j in range(9):
            a = math.pi + (j + .5) * math.pi / 9; c.drawLine(960, 800, 960 + 900 * math.cos(a), 800 + 900 * math.sin(a), ink(30, '#FFF2B0', 70 * glow))

def kudal(c, x, y, s=1.0, t=0.0, swing=False):
    """digging hoe in the hand at x,y"""
    a = (math.sin(t * 7) * 30 if swing else 0) * math.pi / 180
    c.save(); c.translate(x, y); c.rotate(a * 180 / math.pi); c.scale(s, s)
    c.drawLine(0, 0, 0, 230, ink(10, '#7A5A3A')); c.drawLine(0, 0, 0, 230, ink(3))
    poly(c, [(-10, 220), (70, 230), (64, 290), (-10, 250)], '#9AA2AA', 3.4)
    c.restore()

def lathi(c, x, y, s=1.0):
    """cowherd's stick held at x,y (hand)"""
    c.drawLine(x, y - 160 * s, x + 10 * s, y + 280 * s, ink(9 * s + 2, '#8A5A30')); c.drawLine(x, y - 160 * s, x + 10 * s, y + 280 * s, ink(2))

def bachhda(c, x, y, s=1.0, t=0.0, walk=False):
    """calf (little brown cow)"""
    cow(c, x, y + (6 * abs(math.sin(t * 10)) if walk else 0), s * .55, t, col='#D8A878')

def titli(c, x, y, t, col='#F28AC8', k=0):
    """butterfly fluttering around x,y"""
    fx, fy = x + 70 * math.sin(t * 1.7 + k), y + 40 * math.sin(t * 2.9 + k)
    w = abs(math.sin(t * 14 + k)) * .8 + .2
    for sx in (-1, 1):
        oval(c, fx + sx * 4 - (sx < 0) * 34 * w, fy - 30, fx + sx * 4 + (sx > 0) * 34 * w, fy + 4, col, 2.4)
        oval(c, fx + sx * 4 - (sx < 0) * 24 * w, fy, fx + sx * 4 + (sx > 0) * 24 * w, fy + 24, '#F2C84A', 2)
    c.drawLine(fx, fy - 26, fx, fy + 22, ink(4))

def bhanwra(c, x, y, s=1.0, t=0.0, k=0, path=True):
    """friendly bumblebee (भँवरा) with big eyes and buzzing wings; path=True wanders around x,y"""
    if path: x, y = x + 80 * s * math.sin(t * 2.3 + k), y + 50 * s * math.sin(t * 3.7 + k * 2)
    c.save(); c.translate(x, y); c.scale(s, s)
    wb = 6 * math.sin(t * 50)
    for sx in (-1, 1): oval(c, sx * 6 - 26, -60 + wb, sx * 6 + 26, -20, '#E8F6FF', 2.4)
    oval(c, -40, -26, 40, 26, '#F2C21A', 3.4)
    for bx in (-14, 10): rect(c, bx, -24, bx + 12, 24, '#1E1610', 0)
    circ(c, 44, -4, 20, '#1E1610', 3); circ(c, 50, -10, 8, '#FFFFFF', 1); circ(c, 52, -10, 3.5, INK, .1)
    c.drawLine(-40, 0, -56, 6, ink(3)); c.restore()
    for j in range(3):
        ph = (t * 1.4 + j / 3) % 1
        c.drawLine(x - 60 * s - 30 * ph * s, y - 20 * s + j * 14 * s, x - 80 * s - 30 * ph * s, y - 20 * s + j * 14 * s, ink(2.4, '#5A5A70', 200 * (1 - ph)))

def phool_mala(c, x, y, s=1.0, t=0.0):
    """flower garland hanging from a hand at x,y"""
    for k in range(14):
        a = math.pi * 2 * k / 14; circ(c, x + 46 * s * math.cos(a), y + 64 * s + 62 * s * math.sin(a), 12 * s, ('#F28A1A', '#F2C21A', '#E8457A')[k % 3], 1.6)

def phool_barsat(c, t, t0=0.0, n=40, seed=4, y1=1080):
    """petals raining down (celebration)"""
    r = random.Random(seed)
    for k in range(n):
        x0, sp, ph = r.uniform(0, 1920), r.uniform(120, 220), r.uniform(0, 8)
        yy = ((t - t0) * sp + ph * 140) % (y1 + 60) - 40
        xx = x0 + 30 * math.sin(t * 2 + k)
        circ(c, xx, yy, 9, ('#F28A1A', '#F2C21A', '#E8457A', '#FFFFFF')[k % 4], 1.4)

def indra_sabha(c, t=0.0):
    """Indra's court above the clouds: pastel sky, golden pillars, cloud floor, Indra's throne at the right, a rainbow"""
    _grad(c, '#A8C8FF', '#FCE8F4', 0, 900)
    r = random.Random(9)
    for k in range(26): twinkle(c, r.uniform(0, 1920), r.uniform(20, 520), r.uniform(6, 13), '#FFFFFF', 140 + 100 * math.sin(t * 2 + k))
    rainbow(c, 960, 900, 900, a=150)
    for x in (120, 520, 1400, 1800):
        rect(c, x - 44, 160, x + 44, 820, '#F7E6B0', 5, r=8); rect(c, x - 64, 130, x + 64, 170, '#E8B830', 5, r=6); rect(c, x - 64, 800, x + 64, 840, '#E8B830', 5, r=6)
        for j in range(4): c.drawLine(x - 20 + j * 14, 180, x - 20 + j * 14, 790, ink(2.4, '#D8B860', 160))
    p = skia.Path(); p.moveTo(40, 160); p.cubicTo(500, 40, 1420, 40, 1880, 160); c.drawPath(p, ink(14, '#E8B830'))
    rect(c, 1440, 600, 1760, 820, '#E8B830', 5, r=20); rect(c, 1480, 420, 1720, 620, '#3A7EC8', 5, r=30)
    circ(c, 1600, 400, 40, '#FFF2A0', 4)
    rect(c, 0, 820, 1920, 1080, '#FFFFFF', 0)
    for k in range(11): cloud(c, k * 200 - 40, 850 + 40 * (k % 2), 1.3, '#FFFFFF', 255)
    for k in range(9): cloud(c, k * 240 + 60, 1000, 1.4, '#F4F0FF', 255)

def kangan(c, x, y, s=1.0, t=0.0):
    """a pair of golden bangles"""
    for dx in (-18, 18):
        c.drawOval(skia.Rect(x + dx * s - 34 * s, y - 20 * s, x + dx * s + 34 * s, y + 20 * s), ink(10 * s + 1, '#E8B830'))
    c.drawCircle(x, y, 50 * s, fp('#FFF2B0', 120 + 60 * math.sin(t * 5), blur=16 * s))

def moti_billi(c, x, y, s=1.0, t=0.0, sleep=True):
    """a very fat lazy cat (sleeping); x,y = on the ground"""
    c.save(); c.translate(x, y); c.scale(s, s)
    br = 1 + .04 * math.sin(t * 2.4)
    oval(c, -110 * br, -120 * br, 110 * br, 0, '#E8A04A', 4.4)
    for k in range(3): c.drawLine(-60 + k * 40, -112, -50 + k * 40, -70, ink(5, '#C87A2A'))
    q = skia.Path(); q.moveTo(-100, -30); q.cubicTo(-170, -20, -170, -90, -130, -110); c.drawPath(q, ink(14, '#E8A04A')); c.drawPath(q, ink(2.4))
    circ(c, 100, -70, 50, '#E8A04A', 4.4); poly(c, [(70, -104), (74, -146), (98, -114)], '#E8A04A', 3.4); poly(c, [(108, -114), (130, -146), (138, -100)], '#E8A04A', 3.4)
    if sleep:
        for ex in (84, 116): c.drawArc(skia.Rect(ex - 10, -84, ex + 10, -68), 0, 180, False, ink(3.4))
    else:
        for ex in (84, 116): circ(c, ex, -78, 6, INK, .1)
    c.drawLine(140, -60, 172, -64, ink(2)); c.drawLine(140, -54, 172, -48, ink(2)); circ(c, 100, -62, 5, '#E05A7A', 1)
    c.restore()
    if sleep: zzz(c, x + 120 * s, y - 140 * s, t)

def billi(c, x, y, s=1.0, t=0.0, walk=False, face=1, scared=False):
    """thin, quick grey cat (Tenali's); face=1 looks right, -1 left; scared = fur up, wide eyes"""
    c.save(); c.translate(x, y + (-14 * s * abs(math.sin(t * 12)) if walk else 0)); c.scale(s * face, s)
    for k, lx in enumerate((-40, -20, 20, 40)): c.drawLine(lx, -30, lx + (14 * math.sin(t * 16 + k * 2) if walk else 0), 0, ink(7))
    if scared:
        for k in range(9): c.drawLine(-50 + k * 13, -66, -54 + k * 13, -90, ink(4, '#8A8A90'))
    oval(c, -60, -72, 60, -24, '#9A9AA0', 4)
    q = skia.Path(); q.moveTo(-58, -50); q.cubicTo(-110, -60, -100, -140 if scared else -130, -80, -150 + 8 * math.sin(t * 3)); c.drawPath(q, ink(10, '#9A9AA0')); c.drawPath(q, ink(2))
    circ(c, 66, -90, 36, '#9A9AA0', 4); poly(c, [(42, -116), (48, -148), (66, -122)], '#9A9AA0', 3); poly(c, [(72, -122), (88, -148), (96, -112)], '#9A9AA0', 3)
    if scared:
        for ex in (56, 82): circ(c, ex, -94, 10, '#FFFFFF', 2.4); circ(c, ex + 2, -94, 4, INK, .1)
        oval(c, 70, -76, 84, -62, '#3A1A1A', 2)
    else:
        circ(c, 58, -94, 4.5, INK, .1); circ(c, 82, -94, 4.5, INK, .1); c.drawArc(skia.Rect(62, -82, 80, -70), 0, 180, False, ink(2.4))
    c.drawLine(100, -84, 124, -88, ink(2)); c.drawLine(100, -78, 124, -74, ink(2))
    c.restore()

def chuha(c, x, y, s=1.0, t=0.0, face=1, run=True):
    """little grey mouse"""
    c.save(); c.translate(x, y - (6 * s * abs(math.sin(t * 18)) if run else 0)); c.scale(s * face, s)
    oval(c, -40, -40, 30, 0, '#B8B0B0', 3.4); circ(c, 34, -24, 18, '#B8B0B0', 3); circ(c, 22, -44, 13, '#F2B8C0', 2.4)
    circ(c, 40, -28, 3.5, INK, .1); circ(c, 52, -22, 4, '#E05A7A', 1)
    q = skia.Path(); q.moveTo(-40, -16); q.cubicTo(-80, -10, -80, -50, -100, -40 + 8 * math.sin(t * 9)); c.drawPath(q, ink(3, '#8A7A7A'))
    c.restore()

def bhaap(c, x, y, t, n=3, a=200):
    """steam curls rising from hot milk at x,y"""
    for k in range(n):
        ph = (t * .8 + k / n) % 1
        p = skia.Path(); x0 = x + (k - 1) * 26
        p.moveTo(x0, y); p.cubicTo(x0 + 20, y - 40 - 60 * ph, x0 - 20, y - 70 - 60 * ph, x0 + 6, y - 110 - 80 * ph)
        c.drawPath(p, ink(5, '#FFFFFF', a * (1 - ph)))


# ---------------------------------------------------------------- पंचतंत्र: खरगोश और शेर (2026-12-26): the talking magic well (narrator), deer, elephant,
# the lion's cave, looking down into the well (reflection), inside the well (wet lion)  +  Short "प्यासा कौआ" (clay pot with water level + pebbles)
def khargosh_maa(c, x, y, s=1.0, t=0.0, **kw):
    """Chintu's mother: a light-brown rabbit with a pink ear-bow (same drawing as khargosh, other colours)"""
    g = globals(); old = g['RAB'], g['RAB_D']
    g['RAB'], g['RAB_D'] = '#E2CDB0', '#C2A888'
    try: khargosh(c, x, y, s, t, **kw)
    finally: g['RAB'], g['RAB_D'] = old
    d = 1 if kw.get('face', 1.0) >= 0 else -1
    if kw.get('pose', 'stand') == 'stand':
        bx, by = x + d * (14 - 26) * s, y + (-262 - 40 - 60) * s
        for k in (-1, 1): poly(c, [(bx, by), (bx + k * 34 * s, by - 20 * s), (bx + k * 34 * s, by + 20 * s)], '#F06AA0', 3)
        circ(c, bx, by, 9 * s, '#E8457A', 2)

DEER, DEER_D = '#C8864A', '#A8682E'
def hiran(c, x, y, s=1.0, t=0.0, face=1.0, talk=False, eyes='dot', mouth=None, jump=False, horns=False, phase=0.0, scared=False):
    """cartoon deer (हिरन / हिरनी). x,y = feet, faces right if face>=0. ~470 px tall at s=1. jump=True: leaping arc pose."""
    d = 1 if face >= 0 else -1
    if mouth is None: mouth = ('open', 'mid', 'smile', 'mid')[int(t * 9) % 4] if talk else ('o' if scared else 'smile')
    if blink(t, 3.1, phase) and eyes == 'dot': eyes = 'closed'
    if scared: x += 3 * math.sin(t * 40)
    c.save(); c.translate(x, y); c.scale(s * d, s)
    bob = 4 * math.sin(t * 2.3 + phase)
    if jump: c.rotate(-12)
    by = -bob
    legs = ((-120, 1), (-80, -1), (90, 1), (130, -1))
    for i, (lx, k) in enumerate(legs):
        if i % 2 == 0: continue
        dx = (40 * k if jump else 0)
        c.drawLine(lx, -150 + by, lx + dx, -8, ink(16, INK)); c.drawLine(lx, -150 + by, lx + dx, -8, ink(10, DEER_D)); oval(c, lx + dx - 12, -14, lx + dx + 12, 2, '#3A2A1E', 2)
    tl = skia.Path(); tl.addOval(skia.Rect(-190, -260 + by, -140, -210 + by)); shape(c, tl, '#FFFFFF', 3)
    oval(c, -180, -270 + by, 170, -130 + by, DEER, 5); oval(c, -120, -200 + by, 120, -140 + by, '#F4E2C8', .1)
    for (sx, sy) in ((-110, -235), (-50, -245), (10, -238), (70, -246), (-80, -210), (40, -214)): circ(c, sx, sy + by, 9, '#FFF4E0', .1)
    for i, (lx, k) in enumerate(legs):
        if i % 2 == 1: continue
        dx = (-40 * k if jump else 0)
        c.drawLine(lx, -150 + by, lx + dx, -8, ink(16, INK)); c.drawLine(lx, -150 + by, lx + dx, -8, ink(10, DEER)); oval(c, lx + dx - 12, -14, lx + dx + 12, 2, '#3A2A1E', 2)
    nk = skia.Path(); nk.moveTo(110, -250 + by); nk.lineTo(150, -370 + by); nk.lineTo(200, -360 + by); nk.lineTo(170, -220 + by); nk.close(); shape(c, nk, DEER, 4.5)
    hx, hy = 180, -400 + by
    for k, rr in ((-1, -30), (1, 30)):
        c.save(); c.translate(hx + k * 40, hy - 40); c.rotate(rr + 6 * math.sin(t * 2.6 + phase))
        ep = skia.Path(); ep.addOval(skia.Rect(-16, -70, 16, 0)); shape(c, ep, DEER, 4); oval(c, -8, -60, 8, -10, '#F4B4A4', .1); c.restore()
    if horns:
        for k in (-1, 1):
            hp = skia.Path(); hp.moveTo(hx + k * 18, hy - 50); hp.lineTo(hx + k * 30, hy - 120); hp.moveTo(hx + k * 26, hy - 95); hp.lineTo(hx + k * 52, hy - 110)
            c.drawPath(hp, ink(9, '#7A5A3A'))
    oval(c, hx - 58, hy - 58, hx + 58, hy + 52, DEER, 5)
    oval(c, hx + 10, hy, hx + 90, hy + 56, '#F4E2C8', 4)
    circ(c, hx + 82, hy + 18, 11, '#2A1D12', .1)
    for k in (-1, 1): _toon_eye(c, hx + k * 26, hy - 14, 15, eyes, DEER, 3)
    for k in (-1, 1): c.drawLine(hx + k * 26 - 12, hy - 34, hx + k * 26 + 4, hy - 38, ink(3))
    my = hy + 40
    if mouth in ('open', 'mid', 'o'):
        hh = {'open': 16, 'mid': 8, 'o': 14}[mouth]; oval(c, hx + 44, my - 4, hx + 70, my + hh, '#7A2A2A', 2.5)
    elif mouth == 'sad':
        q = skia.Path(); q.moveTo(hx + 40, my + 8); q.quadTo(hx + 56, my - 4, hx + 72, my + 8); c.drawPath(q, ink(3.5))
    else:
        q = skia.Path(); q.moveTo(hx + 40, my); q.quadTo(hx + 56, my + 12, hx + 72, my); c.drawPath(q, ink(3.5))
    c.restore()

ELE, ELE_D, ELE_IN = '#9AA4B4', '#7E8898', '#E8B4C0'
def hathi(c, x, y, s=1.0, t=0.0, face=1.0, talk=False, eyes='dot', mouth=None, trunk='down', reach=0.0, phase=0.0, hat=True, walk=False):
    """cartoon elephant (हाथी दादा) with a little red cap. x,y = feet, faces right if face>=0. ~620 px tall at s=1.
    trunk: 'down' | 'up' (raised, trumpeting) | 'reach' (long trunk going down by `reach` px, for pulling the lion out)"""
    d = 1 if face >= 0 else -1
    if mouth is None: mouth = ('open', 'mid', 'smile', 'mid')[int(t * 9) % 4] if talk else 'smile'
    if blink(t, 3.4, phase) and eyes == 'dot': eyes = 'closed'
    c.save(); c.translate(x, y); c.scale(s * d, s)
    bob = 4 * math.sin(t * 1.8 + phase); by = -bob
    lx_ = (-200, -110, 90, 180)
    for i, lx in enumerate(lx_):
        if i % 2: continue
        sw = 20 * math.sin(t * 9 + i + phase) if walk else 0
        rect(c, lx - 40 + sw, -220 + by, lx + 40 + sw, 0, ELE_D, 5, r=26)
    tl = skia.Path(); tl.moveTo(-250, -330 + by); tl.quadTo(-300, -280, -290, -200 + 10 * math.sin(t * 3)); c.drawPath(tl, ink(10, INK)); c.drawPath(tl, ink(5, ELE))
    oval(c, -280, -460 + by, 230, -150 + by, ELE, 6)
    for i, lx in enumerate(lx_):
        if not i % 2: continue
        sw = -20 * math.sin(t * 9 + i + phase) if walk else 0
        rect(c, lx - 42 + sw, -220 + by, lx + 42 + sw, 0, ELE, 5, r=26)
        for k in (-1, 0, 1): circ(c, lx + sw + k * 18, -10, 8, '#F4F0E8', 1.5)
    hx, hy = 250, -430 + by
    flap = 10 * math.sin(t * 2.5 + phase)
    ep = skia.Path(); ep.moveTo(hx - 40, hy - 100); ep.cubicTo(hx - 260 - flap, hy - 160, hx - 280 - flap, hy + 120, hx - 40, hy + 80); ep.close(); shape(c, ep, ELE_D, 5)
    ip = skia.Path(); ip.moveTo(hx - 60, hy - 70); ip.cubicTo(hx - 220 - flap, hy - 110, hx - 230 - flap, hy + 90, hx - 60, hy + 50); ip.close(); shape(c, ip, ELE_IN, .1)
    circ(c, hx, hy, 130, ELE, 6)
    # trunk
    tp = skia.Path(); sx, sy = hx + 90, hy + 30
    if trunk == 'up':
        tp.moveTo(sx, sy); tp.cubicTo(sx + 120, sy + 20, sx + 140, sy - 160, sx + 90, sy - 230 + 10 * math.sin(t * 4))
    elif trunk == 'reach':
        tp.moveTo(sx, sy); tp.cubicTo(sx + 90, sy + 40, sx + 120, sy + 140, sx + 110, sy + 160 + reach)
    else:
        tp.moveTo(sx, sy); tp.cubicTo(sx + 70, sy + 60, sx + 60, sy + 200, sx + 100 + 8 * math.sin(t * 2), sy + 260)
    c.drawPath(tp, ink(70, INK)); c.drawPath(tp, ink(60, ELE))
    for k in (-1, 1):
        tk = skia.Path(); tk.moveTo(hx + 40 + k * 20, hy + 80); tk.quadTo(hx + 110 + k * 10, hy + 130, hx + 150 + k * 6, hy + 90); c.drawPath(tk, ink(18, INK)); c.drawPath(tk, ink(12, '#FFFDF2'))
    for k in (-1, 1): _toon_eye(c, hx + 30 + k * 40, hy - 20, 18, eyes, ELE, 3)
    for k in (-1, 1): c.drawLine(hx + 30 + k * 40 - 18, hy - 54, hx + 30 + k * 40 + 14, hy - 58 + k * 2, ink(4))
    if mouth in ('open', 'mid', 'o'):
        hh = {'open': 28, 'mid': 14, 'o': 22}[mouth]; oval(c, hx + 20, hy + 70, hx + 70, hy + 70 + hh, '#7A2A2A', 3)
    else:
        q = skia.Path(); q.moveTo(hx + 10, hy + 72); q.quadTo(hx + 40, hy + 94, hx + 72, hy + 72); c.drawPath(q, ink(4))
    if hat:
        hp = skia.Path(); hp.addOval(skia.Rect(hx - 70, hy - 160, hx + 70, hy - 100)); shape(c, hp, '#D94F4A', 4)
        circ(c, hx, hy - 160, 14, '#F2C84A', 3)
    c.restore()

def bolta_kuan(c, x, y, s=1.0, t=0.0, talk=False, eyes='dot', mouth=None, glow=0.0, ripple=0.0):
    """the old magic jungle well (narrator, कुएँ दादा): round stone wall with moss and vines and a friendly face on its bricks,
    shimmering water on top. x,y = bottom centre. ~260 px tall at s=1; the rim (mundher) top ≈ y - 230*s."""
    if mouth is None: mouth = ('open', 'mid', 'smile', 'mid')[int(t * 8) % 4] if talk else 'smile'
    if blink(t, 3.6) and eyes == 'dot': eyes = 'closed'
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0: c.drawCircle(0, -230, 260, fp('#BFF4FF', 150 * glow, blur=60))
    rect(c, -230, -210, 230, 0, '#A89C8A', 6, r=16)
    for row in range(5):
        yy = -190 + row * 40; off = 40 if row % 2 else 0
        c.drawLine(-230, yy + 20, 230, yy + 20, ink(2.5, INK, 80))
        for k in range(-3, 4): c.drawLine(k * 80 + off, yy - 20, k * 80 + off, yy + 20, ink(2.5, INK, 80))
    for (mx, my, r) in ((-200, -30, 40), (190, -20, 46), (-150, -205, 30), (160, -200, 26)): circ(c, mx, my, r, '#6EA85A', 3)
    vp = skia.Path(); vp.moveTo(-210, -210); vp.cubicTo(-240, -140, -180, -100, -220, -40); c.drawPath(vp, ink(6, '#3E8A44'))
    for k in range(4): circ(c, -215 + 8 * (k % 2), -190 + k * 45, 13, '#4E9A4E', 2)
    oval(c, -250, -250, 250, -190, '#8A7E6C', 6)
    oval(c, -215, -240, 215, -200, '#2E5E8E', 3)
    sh_ = 120 + 60 * math.sin(t * 2.4)
    oval(c, -160, -232, 160, -210, '#5AA8D8', .1)
    for k in range(3):
        rr = ((t * .6 + k / 3 + ripple) % 1)
        p = skia.Path(); p.addOval(skia.Rect(-200 * rr, -221 - 16 * rr, 200 * rr, -221 + 16 * rr)); c.drawPath(p, ink(2.5, '#E8FAFF', int(200 * (1 - rr))))
    twinkle(c, -90 + 40 * math.sin(t), -226, 14, '#FFFFFF', sh_); twinkle(c, 100, -222 + 3 * math.sin(t * 2), 10, '#FFFFFF', 255 - sh_)
    # face on the bricks
    for k in (-1, 1): _toon_eye(c, k * 62, -125, 26, eyes, '#A89C8A', 3)
    for k in (-1, 1): c.drawLine(k * 62 - 26, -168, k * 62 + 22, -172 + k * 3, ink(6, '#6A5A48'))
    oval(c, -120, -86, -80, -66, '#E8A09A', .1); oval(c, 80, -86, 120, -66, '#E8A09A', .1)
    my = -70
    if mouth in ('open', 'mid', 'o'):
        hh = {'open': 40, 'mid': 22, 'o': 30}[mouth]; oval(c, -34, my - 6, 34, my + hh, '#5A2A2A', 4)
    else:
        q = skia.Path(); q.moveTo(-44, my); q.quadTo(0, my + 36, 44, my); c.drawPath(q, ink(6))
    if glow > 0: sparkles_around(c, t, 0, -260, 260, 80, 8, '#FFFFFF', 14)
    c.restore()

def kuan_jungle(c, t=0.0, mode='day', well_x=1220, well_s=1.0, face=True, **kw):
    """jungle clearing with the old talking well. mode 'day' | 'noon' (hot, bright) | 'eve' | 'night' (moon on the water)"""
    if mode == 'night':
        _grad(c, '#101C40', '#2A3A6A', 0, 760); _stars(c, t); _moon(c, 1650, 150)
    elif mode == 'eve': _grad(c, '#F29A5A', '#FBE0B0', 0, 760); circ(c, 1500, 560, 90, '#FFC86A', 4)
    elif mode == 'noon': _grad(c, '#7EC8F2', '#FFF4C8', 0, 760); c.drawCircle(960, 110, 140, fp('#FFF2A0', 160, blur=40)); circ(c, 960, 110, 80, '#FFE45A', 4)
    else: _grad(c, '#8FD0EC', '#E4F6FA', 0, 760); circ(c, 1700, 140, 66, '#FFE08A', 4); cloud(c, 420 + (t * 8) % 300, 150, .9)
    dark = mode == 'night'
    for k, tx in enumerate((110, 430, 1560, 1840)):
        rect(c, tx - 34, 260, tx + 34, 800, '#5A3E26' if dark else '#6A4A2A', 4)
        for (cx, cy, r) in ((tx - 100, 290, 150), (tx + 100, 270, 150), (tx, 170, 160)): circ(c, cx, cy, r, ('#1E4A2E', '#24563A')[k % 2] if dark else ('#3E8A44', '#4E9A4E')[k % 2], 4)
    rect(c, 0, 780, 1920, 1080, '#3E6A3A' if dark else '#8EC46A', 0); c.drawLine(0, 780, 1920, 780, ink(4))
    for (bx, by_) in ((260, 820), (760, 800), (1700, 830)): jhadi(c, bx, by_, .7, t, night=dark)
    for k in range(9): c.drawLine(60 + k * 210, 1000, 70 + k * 210, 960, ink(4, '#2E6A30'))
    if well_x is not None:
        if face: bolta_kuan(c, well_x, 900, well_s, t, **kw)
        else:
            c.save(); bolta_kuan(c, well_x, 900, well_s, t, eyes='closed', mouth='smile'); c.restore()
    if dark: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', 60))

KUAN_RIM = 900 - 230      # feet of a character standing on the well's rim (kuan_jungle, well_s=1)

def sher_gufa(c, t=0.0, mode='day'):
    """the lion's rocky cave on a hill: big dark mouth at right, bones nowhere (kids!), a flat rock at the entrance"""
    _grad(c, '#F7C37A' if mode == 'noon' else '#9AD2EE', '#FFF0C8' if mode == 'noon' else '#EAF6FA', 0, 700)
    if mode == 'noon': c.drawCircle(400, 120, 130, fp('#FFF2A0', 170, blur=40)); circ(c, 400, 120, 76, '#FFE45A', 4)
    p = skia.Path(); p.moveTo(700, 1080); p.lineTo(900, 380); p.quadTo(1200, 160, 1500, 260); p.quadTo(1800, 300, 1920, 420); p.lineTo(1920, 1080); p.close(); shape(c, p, '#A88A6A', 6)
    for (rx, ry, r) in ((1050, 520, 70), (1700, 480, 60), (1320, 330, 50)): circ(c, rx, ry, r, '#B89A7A', 3)
    cave = skia.Path(); cave.moveTo(1150, 820); cave.quadTo(1160, 470, 1400, 450); cave.quadTo(1640, 470, 1650, 820); cave.close(); shape(c, cave, '#2A1E1A', 6)
    rect(c, 0, 800, 1920, 1080, '#C8B07A', 0); c.drawLine(0, 800, 1920, 800, ink(4))
    oval(c, 1060, 780, 1740, 840, '#9A8466', 4)
    for (bx, by_) in ((180, 820), (520, 830)): jhadi(c, bx, by_, .8, t)
    rect(c, 300, 300, 350, 810, '#7A5A3A', 4); circ(c, 260, 300, 130, '#4E9A4E', 4); circ(c, 400, 260, 120, '#3E8A44', 4)

def kuan_jhaank(c, t=0.0, who='sher', angry=False, roar=False, ripple=0.0, echo=0.0, magic=0.0):
    """looking DOWN into the well: brick ring, round water mirror with `who`'s reflection (sher | khargosh | None).
    the face fills the frame centre (~ 960, 560)"""
    _grad(c, '#1A2230', '#3A4A5A', 0, 1080)
    for r in range(9):
        rr = 760 - r * 40
        circ(c, 960, 560, rr, ('#8A7E6C', '#7A6E5C')[r % 2], 3)
    circ(c, 960, 560, 400, '#1E4E7E', 6)
    c.save(); c.clipPath(skia.Path().addCircle(960, 560, 396))
    _grad(c, '#2E6E9E', '#1A3E6E', 160, 960)
    wob = 6 * math.sin(t * 3) + ripple * 30 * math.sin(t * 9)
    c.save(); c.translate(960, 560); c.scale(1, -1 if False else 1); c.translate(-960, -560)
    if who == 'sher':
        c.save(); c.translate(wob, 0); sher(c, 960 - 250 * 1.9 + 0, 560 + 340 * 1.9, 1.9, t, face=1, eyes='wide' if (angry or roar) else 'dot', brow=1 if angry else 0, roar=roar, phase=1.3); c.restore()
    elif who == 'khargosh':
        c.save(); c.translate(wob, 0); khargosh(c, 945, 560 + 262 * 2.0, 2.0, t, face=1, eyes='happy' if magic > .3 else 'wide', mouth='grin' if magic > .3 else 'o'); c.restore()
    c.restore()
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#4AA0D0', 70))
    for k in range(3):
        rr = ((t * .5 + k / 3) % 1) * 400
        c.drawCircle(960, 560, rr, ink(3, '#E8FAFF', int(140 * (1 - rr / 400))))
    if magic > 0:
        c.drawCircle(960, 560, 400, fp('#E8FFFF', 120 * magic, blur=60)); sparkles_around(c, t, 960, 560, 330, 300, 10, '#FFFFFF', 18)
    c.restore()
    if echo > 0: roar_lines(c, 960, 560, t, 1, echo); roar_lines(c, 960, 560, t + .5, -1, echo)

def kuan_andar(c, t=0.0, lion=True, wet=True, peek=True, shiver=True, splash_t=None, trunk=0.0):
    """INSIDE the well, looking from the side: tall stone walls, the sky circle up top, water to the lion's waist at the bottom.
    peek: Chintu's head over the rim at the top. trunk: 0..1 the elephant's trunk coming down."""
    _grad(c, '#3A3A48', '#5A5A6A', 0, 1080)
    for row in range(14):
        yy = row * 80; off = 60 if row % 2 else 0
        c.drawLine(0, yy, 1920, yy, ink(3, '#2A2A34'))
        for k in range(-1, 18): c.drawLine(k * 120 + off, yy, k * 120 + off, yy + 80, ink(3, '#2A2A34'))
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#8A7E6C', 120))
    p = skia.Path(); p.addOval(skia.Rect(560, -120, 1360, 140)); c.drawPath(p, fp('#9AD2EE')); c.drawPath(p, ink(6))
    if peek:
        khargosh(c, 960, 190, .5, t, face=1, eyes='dot', mouth='grin', arms='down')
        rect(c, 560, 110, 1360, 190, '#8A7E6C', 5)
    if trunk > 0:
        tp = skia.Path(); tp.moveTo(1180, 60); tp.cubicTo(1200, 300, 1160, 500, 1120, 120 + trunk * 640)
        c.drawPath(tp, ink(70, INK)); c.drawPath(tp, ink(60, ELE))
    if lion:
        lx = 860 + (3 * math.sin(t * 40) if shiver else 0)
        sher(c, lx, 1040, .95, t, face=1, eyes='half' if wet else 'dot', mouth='sad', phase=.4)
        if wet:
            for k in range(6): oval(c, lx - 200 + k * 90, 650 + (t * 200 + k * 40) % 300, lx - 188 + k * 90, 670 + (t * 200 + k * 40) % 300, '#9AD4F4', 2)
    _water(c, t, 880, '#4A90C0', '#2A5E8E', 230) if '_water' in globals() else rect(c, 0, 880, 1920, 1080, '#3A80B0', 0)
    if splash_t is not None: splash(c, 960, 880, t, splash_t, 2.0)

def gajar(c, x, y, s=1.0, rot=0.0):
    """carrot"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for k in (-1, 0, 1): oval(c, k * 14 - 10, -110, k * 14 + 10, -50, '#3E9A4A', 3)
    poly(c, [(-26, -60), (26, -60), (0, 60)], '#F28A1A', 4)
    for k in range(3): c.drawLine(-14 + k * 6, -30 + k * 26, 4 + k * 4, -32 + k * 26, ink(3))
    c.restore()

def ghada(c, x, y, s=1.0, t=0.0, level=.2, stones=0, xray=True, shake=0.0):
    """clay pot (घड़ा) for प्यासा कौआ. x,y = bottom. xray=True shows a cut-away window with the water level (0..1) and `stones` pebbles.
    neck/mouth top ≈ y - 330*s."""
    c.save(); c.translate(x + shake * 6 * math.sin(t * 30), y); c.scale(s, s)
    body = skia.Path(); body.moveTo(-70, -300); body.cubicTo(-80, -260, -200, -250, -200, -140); body.cubicTo(-200, -40, -110, 0, 0, 0)
    body.cubicTo(110, 0, 200, -40, 200, -140); body.cubicTo(200, -250, 80, -260, 70, -300); body.close()
    shape(c, body, '#C8683A', 6)
    oval(c, -90, -340, 90, -290, '#B0582E', 5); oval(c, -64, -330, 64, -302, '#3A1E12', 2)
    c.drawLine(-190, -160, 190, -160, ink(4, '#F2C890'))
    if xray:
        c.save(); c.clipPath(body)
        rect(c, -200, -300, 200, 0, '#F2D4B0', 0)
        wy = lerp(-20, -300, level) + 4 * math.sin(t * 3)
        rect(c, -200, wy, 200, 0, '#4AA0D8', 0); c.drawLine(-200, wy, 200, wy, ink(4, '#E8FAFF'))
        for k in range(stones):
            row, col = divmod(k, 4)
            pathar(c, -110 + col * 72 + (row % 2) * 30, -22 - row * 40, .5, k) if 'pathar' in globals() else circ(c, -110 + col * 72, -22 - row * 40, 22, '#9A9AA0', 3)
        c.restore(); c.drawPath(body, ink(6))
    c.restore()


# ---------------------------------------------------------------- अकबर-बीरबल: कुएँ का पानी किसका? (2026-12-27) + Short: बैंगन की तारीफ़
MADHAV = dict(KISAN, **_c('#5A9AD0'), pagdi='#F2F0E8', dhoti='#F4F0E4')                      # the kind farmer
GOVARDHAN = dict(SETH, **_c('#8E4AA8'), pagdi='#F2C84A', pagdi_band='#D94F4A', jama='#EEDCF6', sash='#F2C84A',
                 fat=True, pearls=True)                                                            # the clever-crooked well owner
GOVARDHAN_KIND = dict(GOVARDHAN, pagdi='#F2F0E8', pearls=False)                                    # after he changes
GAON1 = dict(FARMER, **_c('#E8783A'), pagdi='#D94F4A')
GAON2 = dict(WOMAN, **_c('#C84A7A'), jama='#E87AA8', hat_col='#F2C84A')

def meetha_kuan(c, x, y, s=1.0, t=0.0, glow=0.0, tiles=True, flowers=True):
    """the 'magic sweet well': painted stone well with a little tiled roof and a pulley (same pulley / rim geometry as kuan(),
    so kuan_balti works with it). glow 0..1 = blue-gold shimmer rising from the water. x,y = bottom centre"""
    if glow > 0:
        c.drawCircle(x, y - 200 * s, 330 * s, fp('#9AE0FF', 90 * glow + 30 * glow * math.sin(t * 3), blur=60))
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -190, -160, 190, 0, '#C8BCA8', 5, r=14)
    r = random.Random(3)
    for row in range(4):
        yy = -150 + row * 38
        c.drawLine(-190, yy + 36, 190, yy + 36, ink(2, INK, 70))
        for k in range(6):
            xx = -190 + ((k + (row % 2) * .5) * 76) % 380
            c.drawLine(xx, yy, xx, yy + 36, ink(2, INK, 60))
    rect(c, -194, -104, 194, -82, '#D94F4A', 3, r=4)                      # painted band
    for k in range(9): circ(c, -168 + k * 42, -93, 7, '#F2C84A', 2)
    oval(c, -195, -188, 195, -134, '#C8BCA8', 5); oval(c, -165, -180, 165, -142, '#2E5E8E', 4)
    if glow > 0:
        oval(c, -140, -174, 140, -148, '#BFF0FF', 0)
        for k in range(3): circ(c, -80 + k * 80 + 10 * math.sin(t * 2 + k), -162, 6, '#FFFFFF', 0)
    for sx in (-1, 1):
        rect(c, sx * 165 - 13, -470, sx * 165 + 13, -170, '#8A5A30', 4)
        if flowers:
            for k in range(5): circ(c, sx * 165, -440 + k * 60, 11, ('#F28A1A', '#F2C84A')[k % 2], 2)
    rect(c, -185, -440, 185, -410, '#8A5A30', 4); circ(c, 0, -400, 26, '#8A8A90', 4); circ(c, 0, -400, 8, '#5A5A60', 2)
    if tiles:
        poly(c, [(-250, -460), (0, -600), (250, -460)], '#C8502A', 5)
        for k in range(1, 5): c.drawLine(-250 + k * 50, -460 - k * 28, 250 - k * 50, -460 - k * 28, ink(2.5, INK, 90))
        circ(c, 0, -605, 14, '#F2C84A', 3)
    if flowers:
        for k, fx in enumerate((-235, -215, 215, 238)):
            circ(c, fx, -12, 26, '#4E8E44', 3); circ(c, fx, -32, 13, ('#E8343A', '#F28A1A', '#F2C84A', '#E86AB0')[k], 2)
    c.restore()
    if glow > 0: sparkles_around(c, t, x, y - 260 * s, 200 * s, 120 * s, 7, '#FFFFFF', 14 * s, 9)

def fasal(c, x0, x1, y, t=0.0, kind='green', rows=3, s=1.0):
    """rows of wheat in a field from x0..x1 starting at ground y. kind: dry | green | gold (gold glows + sparkles)"""
    col, ear = {'dry': ('#B8945A', '#A07A40'), 'green': ('#5AAE48', '#7AC85A'), 'gold': ('#D8A838', '#F2C84A')}[kind]
    r = random.Random(int(x0) + rows)
    if kind == 'gold': c.drawRect(skia.Rect(x0, y - 120 * s, x1, y + rows * 40 * s), fp('#FFE08A', 70 + 20 * math.sin(t * 2), blur=40))
    for row in range(rows):
        yy = y + row * 42 * s; n = int((x1 - x0) / (26 * s))
        for k in range(n):
            if kind == 'dry' and r.random() < .45: continue
            xx = x0 + k * 26 * s + r.uniform(-6, 6); h = (70 if kind != 'dry' else 40) * s * (1 + .25 * row) * r.uniform(.8, 1.15)
            sway = 6 * s * math.sin(t * 1.6 + xx * .02)
            c.drawLine(xx, yy, xx + sway, yy - h, ink(4.2 * s, col))
            if kind != 'dry': oval(c, xx + sway - 6 * s, yy - h - 22 * s, xx + sway + 6 * s, yy - h + 4 * s, ear, 1.6)
    if kind == 'gold': sparkles_around(c, t, (x0 + x1) / 2, y - 40, (x1 - x0) / 2, 50, 9, '#FFF6C8', 13, 4)

def haripur_khet(c, t=0.0, mode='day', crop='green', well_x=1300, well_s=.95, glow=0.0, tree=True, huts=True):
    """Madhav's fields with the magic sweet well (ground line 1010; well at well_x). mode: day | dawn | eve | night;
    crop: dry | green | gold | None (bare)."""
    sky = {'day': ('#8FCBE8', '#EAF4E0'), 'dawn': ('#F6B07A', '#FBE6C0'), 'eve': ('#E88A5A', '#F6D09A'), 'night': ('#0E1838', '#2E3E6A')}[mode]
    _grad(c, sky[0], sky[1], 0, 760)
    if mode == 'night': _stars(c, t); _moon(c, 1600, 140)
    elif mode == 'dawn': c.drawCircle(300, 640, 150, fp('#FFD27A', 160, blur=40)); circ(c, 300, 640, 90, '#FFC85A', 4)
    elif mode == 'eve': circ(c, 1600, 560, 90, '#F8A050', 4)
    else: circ(c, 1650, 150, 70, '#FFE08A', 4); cloud(c, 420 + 20 * math.sin(t * .2), 170, .8); cloud(c, 1150, 120, .6)
    for x0, h, col in ((200, 220, '#9AB88A'), (800, 260, '#8AAE7A'), (1500, 200, '#9AB88A')):
        p = skia.Path(); p.moveTo(x0 - 500, 760); p.quadTo(x0, 760 - h * 2, x0 + 500, 760); p.close(); shape(c, p, col, 4)
    if huts:
        for i, hxp in enumerate((560, 700, 1720)):
            rect(c, hxp - 55, 660, hxp + 55, 760, '#C89A64', 4); poly(c, [(hxp - 72, 666), (hxp, 600), (hxp + 72, 666)], '#B8863E', 4)
            rect(c, hxp - 14, 710, hxp + 14, 760, '#5A3A1E', 3)
    rect(c, 0, 760, 1920, 1080, '#B89A62' if crop == 'dry' else '#9AB86A', 0)
    rect(c, 0, 760, 1920, 790, '#8AA85A' if crop != 'dry' else '#A88A52', 0)
    if crop:
        fasal(c, 20, well_x - 260, 800, t, crop, 3); fasal(c, well_x + 260, 1920, 800, t, crop, 3)
    rect(c, 0, 960, 1920, 1080, '#C8A468', 0); c.drawLine(0, 960, 1920, 960, ink(4, '#8E7448'))   # मेड़ / path
    if tree: mango_tree(c, 180, 965, .8, t, fruit=True)
    meetha_kuan(c, well_x, 1000, well_s, t, glow)
    if mode == 'night': c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1030', 90))

def kuan_neeche(c, t=0.0, level=1.0, bucket=0.0, face=None, shimmer=True):
    """looking DOWN into the well: stone rings narrowing to a round shimmering water surface.
    level 0..1 (1 = full, lots of water); bucket 0..1 = a bucket on a rope going down (0 none); face = spec reflected in the water"""
    _grad(c, '#2A2018', '#120C08', 0, 1080)
    for k in range(7):
        r = 900 - k * 95; circ(c, 960, 540, r, ('#8A7E6A', '#7A6E5A')[k % 2], 5)
        for a in range(0, 360, 30):
            ang = math.radians(a + k * 15); c.drawLine(960 + (r - 95) * math.cos(ang), 540 + (r - 95) * math.sin(ang),
                                                         960 + r * math.cos(ang), 540 + r * math.sin(ang), ink(2, INK, 80))
    wr = 240 + 60 * level
    circ(c, 960, 540, wr, '#2E6E9E', 5)
    c.drawCircle(960, 540, wr - 10, fp('#4AA0D0', 160))
    if face: actor(c, 960, 540 + 380 * .55, .55, face, t, eyes='wide', mouth='o')
    for k in range(3):
        rr = (t * 60 + k * 70) % (wr - 20); c.drawCircle(960, 540, rr, ink(3, '#BFE8FF', 140 * (1 - rr / wr)))
    if shimmer: sparkles_around(c, t, 960, 540, wr * .7, wr * .7, 8, '#FFFFFF', 14, 2)
    if bucket > 0:
        by = lerp(-100, 540, bucket); c.drawLine(960, -10, 960, by - 40, ink(4, '#C8A060'))
        circ(c, 960, by, 70, '#8A9AA8', 5); circ(c, 960, by, 50, '#3A6A98', 3)

def patta(c, x, y, s=1.0, t=0.0, thumbs=0, glow=False, water=False, rot=0.0):
    """the sale deed (पट्टा): a paper scroll 'आज से ये कुआँ माधव का है' with up to 2 thumb prints. x,y = centre.
    water=True circles the empty space where 'पानी' is NOT written (with a red '?')."""
    from doc import text as dtext, SERIF
    if glow: c.drawCircle(x, y, 300 * s, fp('#FFE08A', 120, blur=50))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(c, -260, -170, 260, 170, '#F6E8C4', 5, r=8)
    for sy in (-1, 1): rect(c, -285, sy * 170 - 22, 285, sy * 170 + 22, '#D8C08A', 4, r=20)
    dtext(c, 'पट्टा', 0, -95, 54, SERIF, '#7A3E1E', 'center', 255, wght=700)
    dtext(c, 'आज से ये कुआँ', 0, -25, 46, SERIF, '#2A1D12', 'center', 255)
    dtext(c, 'माधव का है', 0, 35, 46, SERIF, '#2A1D12', 'center', 255)
    for k in range(min(thumbs, 2)):
        tx = -195 + k * 390; oval(c, tx - 26, 80, tx + 26, 140, '#5A6AB8', 0)
        for j in range(4): oval(c, tx - 20 + j * 4, 86 + j * 6, tx + 20 - j * 4, 134 - j * 6, None, 1.5) if False else c.drawOval(skia.Rect(tx - 20 + j * 4, 86 + j * 6, tx + 20 - j * 4, 134 - j * 6), ink(1.6, '#2A2A6A', 160))
    if water:
        c.drawOval(skia.Rect(-120, 66, 120, 146), ink(6, '#D94F4A')); dtext(c, 'पानी?', 0, 122, 44, SERIF, '#D94F4A', 'center', 255, wght=700)
    c.restore()

def ashrafi_rain(c, t, t0, x, y0, y1, n=12, dur=1.4, spread=260, seed=6):
    """gold coins falling into a hand / heap between t0 and t0+dur"""
    r = random.Random(seed)
    for k in range(n):
        d = r.uniform(0, dur * .6); k_ = (t - t0 - d) / (dur * .4)
        if 0 <= k_ <= 1:
            xx = x + r.uniform(-spread / 2, spread / 2) * (1 - k_ * .7); yy = lerp(y0, y1, k_ * k_)
            coin(c, xx, yy, .8, t)

def murga(c, x, y, s=1.0, t=0.0, crow=False, face=1):
    """a rooster (मुर्ग़ा) on a wall / ground; crow=True opens the beak with 'कुकड़ूँ कूँ'"""
    from doc import text as dtext, SERIF
    c.save(); c.translate(x, y); c.scale(s * face, s)
    for lx in (-14, 14): c.drawLine(lx, -50, lx, 0, ink(5, '#E8A020'))
    for k, col in enumerate(('#2E6E4A', '#D94F4A', '#3A3A8A')):
        p = skia.Path(); p.moveTo(-60, -110); p.quadTo(-150 - k * 10, -200 + k * 30, -120 + k * 15, -60 + k * 6); p.close(); shape(c, p, col, 4)
    oval(c, -75, -140, 70, -45, '#E8783A', 5)
    circ(c, 60, -170, 42, '#F2A04A', 5)
    for k in range(3): circ(c, 45 + k * 16, -215 - (k == 1) * 8, 14, '#E8343A', 3)
    oval(c, 70, -150, 86, -118, '#E8343A', 2.5)
    circ(c, 72, -178, 7, INK, 0)
    if crow:
        poly(c, [(98, -180), (138, -186), (100, -168)], '#F2C84A', 3); poly(c, [(98, -166), (134, -150), (100, -160)], '#F2C84A', 3)
    else: poly(c, [(98, -180), (132, -170), (98, -160)], '#F2C84A', 3)
    c.restore()
    if crow: dtext(c, 'कुकड़ूँ कूँ!', x + 160 * s * face, y - 260 * s + 8 * math.sin(t * 9), 54 * s / .8, SERIF, '#D94F4A', 'center', 255, wght=700)

def baingan(c, x, y, s=1.0, t=0.0, rot=0.0, crown=False, face=False, sad=False, bharva=False):
    """a big purple brinjal (बैंगन) with its green cap. x,y = centre. crown=True turns the green cap into a glowing little crown,
    face=True gives it eyes + a smile (sad=True a frown); bharva = split and stuffed (on a plate)"""
    if crown: c.drawCircle(x, y - 120 * s, 90 * s, fp('#FFE08A', 120 + 40 * math.sin(t * 4), blur=30))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = skia.Path(); p.moveTo(0, -110); p.cubicTo(70, -110, 95, 40, 55, 95); p.cubicTo(25, 135, -25, 135, -55, 95); p.cubicTo(-95, 40, -70, -110, 0, -110); p.close()
    shape(c, p, '#6A2E8A', 5)
    c.drawOval(skia.Rect(-38, -70, -14, 20), fp('#A86AC8', 160))
    if bharva: c.drawLine(0, -60, 0, 100, ink(8, '#C8502A')); c.drawLine(0, -60, 0, 100, ink(3, '#F2A04A'))
    if crown:
        poly(c, [(-60, -100), (-60, -150), (-32, -125), (0, -165), (32, -125), (60, -150), (60, -100)], '#F2C84A', 4)
        for k in (-60, 0, 60): circ(c, k, -152 - (k == 0) * 14, 9, '#E8343A', 2)
    else:
        for k in (-1, 0, 1):
            q = skia.Path(); q.moveTo(0, -112); q.quadTo(k * 55, -125, k * 70 + (0 if k else 6), -80 if k else -70); q.quadTo(k * 25, -100, 0, -112); shape(c, q, '#4E8E44', 3.5)
        rect(c, -9, -150, 9, -112, '#4E8E44', 3, r=4)
    if face:
        for ex in (-24, 24): circ(c, ex, -10, 13, '#FFFFFF', 3); circ(c, ex + 2, -8, 6, INK, 0)
        m = skia.Path()
        if sad: m.moveTo(-26, 50); m.quadTo(0, 28, 26, 50)
        else: m.moveTo(-26, 34); m.quadTo(0, 60, 26, 34)
        c.drawPath(m, ink(5))
    c.restore()

def thali(c, x, y, s=1.0, t=0.0, n=1, steam=True, empty=False):
    """a brass thali with roti, a katori and (n) bharva baingan; x,y = centre of the plate (seen slightly from above)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -230, -60, 230, 60, '#D8A838', 5); oval(c, -200, -46, 200, 46, '#F2C84A', 3)
    if not empty:
        oval(c, -170, -30, -60, 20, '#E8C88A', 3); circ(c, 120, -6, 40, '#C8502A', 4)
    c.restore()
    if not empty:
        for k in range(n): baingan(c, x - 10 + k * 50, y - 20, .42 * s, t, rot=80, bharva=True)
        if steam: bhaap(c, x, y - 60 * s, t, 3, 160)


# ---------------------------------------------------------------- 2026-12-28 गौरी और जादुई जूती (desi retelling of Cinderella) + सुनहरी मछली Short
GAURI = dict(GIRL, **_c('#8A8F9E'), jama='#CFC4B0', sash='#8A7A5A', patches=True, bindi=False)          # poor Gauri (add raakh() smudges)
GAURI_RANI = dict(GIRL, **_c('#3A8AD8'), jama='#BFE6FF', sash='#F2C84A', tiara='#F2C84A', pearls=True)   # Gauri after the magic
SAUTELI_MAA = dict(SETHANI, **_c('#6A2E8E'), jama='#A04AC0', hat_col='#2E9A6A', fat=True, pearls=True)   # proud (comic) stepmother
PINKI = dict(GIRL, **_c('#F2509A'), jama='#FF9ACB', sash='#F2C84A', pearls=True, fat=True)              # stepsister 1 (tight lehenga)
TINKI = dict(GIRL, **_c('#F29A1A'), jama='#FFD27A', sash='#7A4AC8', thin=True)                          # stepsister 2 (tall hairdo: joora())
RAJKUMAR = dict(skin=SKIN, skin_d=SKIN_D, **_c('#2E5AA8'), hair='slick', hair_col='#1E1610', crown='#F2C84A', jewel='#D94F4A',
                jama='#F4EBD6', sash='#2E5AA8', pearls=True)                                              # राजकुमार आदित्य
PARI_MAA = dict(GIRL, **_c('#5A6AD8'), jama='#CBD6FF', sash='#F2C84A', hair='bun', hair_col='#EEEAE4', bindi=True, glasses=True)  # परी माँ (use pari(spec=PARI_MAA))
PM = dict(spec=PARI_MAA, tiara='star', glow_col='#BFD8FF', wing_col='#DCE8FF')                            # pari(c, x, y, s, t, **PM)
MACHHUARA = dict(OLD_MAN, **_c('#3A7EC8'), dhoti='#E8E0CE', glasses=False, patches=True)                  # Short: the old fisherman
AMMA = dict(DADI_NOSPECS, **_c('#C8683A'), jama='#E8A070', hat_col='#E8B04A', patches=True)              # Short: his wife (patched)
AMMA_RANI = dict(DADI_NOSPECS, **_c('#B3262A'), jama='#F2C84A', hat_col='#D94F70', pearls=True, crown='#F2C84A')

def raakh(c, x, y, s, face=0.0, a=150):
    """grey ash smudges on a face (actor at x,y,s)"""
    hx_, hy_ = _head_xy(x, y, s); hx_ += face * 30 * s
    for dx, dy, r in ((-48, 20, 16), (52, 30, 13), (10, -60, 11), (-20, 50, 9)):
        c.drawCircle(hx_ + dx * s, hy_ + dy * s, r * s, fp('#5A5A60', a, blur=4 * s))

def joora(c, x, y, s, face=0.0, h=1.0, t=0.0, col='#1E1610'):
    """Tinki's comically tall hairdo, stacked buns with flowers (call after actor)"""
    hx_, hy_ = _head_xy(x, y, s); hx_ += face * 10 * s
    wob = 6 * math.sin(t * 3) * s
    for k in range(4):
        r = (62 - k * 8) * s; cy = hy_ - (110 + k * 80 * h) * s
        circ(c, hx_ + wob * k * .5, cy, r, col, 3.5)
        circ(c, hx_ + wob * k * .5 + r * .7, cy, 12 * s, ('#F25A9A', '#FFFFFF', '#F2C84A', '#5AB4E8')[k], 2)

def kaddu(c, x, y, s=1.0, t=0.0, gold=False, face=False):
    """a big round pumpkin (x,y = bottom centre)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    col, d = ('#F2C84A', '#C9A227') if gold else ('#F28A1A', '#C8641A')
    for dx, w in ((-90, 110), (90, 110), (-40, 120), (40, 120), (0, 120)):
        oval(c, dx - w, -230, dx + w, 0, col, 4.5)
    for dx in (-120, -50, 50, 120): c.drawLine(dx * .9, -200, dx, -30, ink(3, d, 160))
    p = skia.Path(); p.moveTo(-10, -225); p.quadTo(-20, -290, 20, -310); p.quadTo(10, -270, 14, -225); p.close(); shape(c, p, '#5A7A2A', 3.5)
    lf = skia.Path(); lf.moveTo(14, -260); lf.cubicTo(60, -330, 140, -300, 120, -250); lf.cubicTo(90, -240, 50, -240, 14, -260); lf.close(); shape(c, lf, '#4E9A3A', 3)
    if face:
        for ex in (-50, 50): circ(c, ex, -130, 14, INK, .1)
        m = skia.Path(); m.moveTo(-50, -80); m.quadTo(0, -40, 50, -80); c.drawPath(m, ink(5))
    c.restore()

def kaddu_bel(c, x0, x1, y, t=0.0, flowers=True):
    """pumpkin vine along the ground from x0 to x1 (leaves + yellow flowers)"""
    p = skia.Path(); p.moveTo(x0, y)
    n = max(2, int((x1 - x0) / 120))
    for k in range(n): p.quadTo(x0 + (k + .5) * (x1 - x0) / n, y - 40 * (1 if k % 2 else -.3), x0 + (k + 1) * (x1 - x0) / n, y)
    c.drawPath(p, ink(6, '#4E7A2A'))
    for k in range(n * 2):
        lx = x0 + (k + .5) * (x1 - x0) / (n * 2); ly = y - 20 - 14 * (k % 2) + 4 * math.sin(t * 2 + k)
        lf = skia.Path(); lf.addOval(skia.Rect(lx - 46, ly - 70, lx + 46, ly)); shape(c, lf, ('#4E9A3A', '#5AAE48')[k % 2], 3)
        c.drawLine(lx, ly, lx, ly - 60, ink(2, '#2E6A2A', 120))
        if flowers and k % 3 == 1:
            for j in range(5):
                a_ = j * 1.2566
                circ(c, lx + 30 + 16 * math.cos(a_), ly - 80 + 16 * math.sin(a_), 12, '#FFD23A', 2)
            circ(c, lx + 30, ly - 80, 8, '#E8A020', 1.5)

def rath(c, x, y, s=1.0, t=0.0, glow=True, roll=0.0):
    """golden pumpkin chariot (सोने का रथ), x,y = ground under the wheels; roll = wheel rotation (radians)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow: c.drawCircle(0, -300, 420, fp('#FFF2A0', 110 + 40 * math.sin(t * 4), blur=60))
    c.drawLine(-260, -150, 260, -150, ink(14, '#B8841A'))
    for wx in (-190, 190):
        circ(c, wx, -110, 110, '#FFE9A0', 6, '#8A5A10'); circ(c, wx, -110, 20, '#C9A227', 4)
        for k in range(8):
            a_ = roll + k * math.pi / 4; c.drawLine(wx, -110, wx + 100 * math.cos(a_), -110 + 100 * math.sin(a_), ink(5, '#B8841A'))
    for dx, w in ((-110, 170), (110, 170), (-50, 190), (50, 190), (0, 190)):
        oval(c, dx - w, -560, dx + w, -150, '#F2C84A', 5, '#8A5A10')
    for dx in (-200, -90, 90, 200): c.drawLine(dx * .9, -520, dx, -190, ink(4, '#C9A227'))
    _arch(c, 0, -230, 170, 230, '#BFE6FF', '#8A5A10')
    c.drawLine(0, -450, 0, -230, ink(4, '#8A5A10')); c.drawLine(-85, -340, 85, -340, ink(4, '#8A5A10'))
    for sx in (-1, 1):
        q = skia.Path(); q.moveTo(sx * 250, -380); q.cubicTo(sx * 330, -420, sx * 330, -300, sx * 280, -300); c.drawPath(q, ink(8, '#C9A227'))
    p = skia.Path(); p.moveTo(0, -560); p.quadTo(-30, -640, 20, -680); p.quadTo(60, -640, 10, -600); c.drawPath(p, ink(10, '#C9A227'))
    tara(c, 20, -690, 30, '#FFE45A', glow=180, rot=t * 40)
    c.restore()
    if glow: sparkles_around(c, t, x, y - 330 * s, 300 * s, 230 * s, n=10, col='#FFF8C8', size=16 * s + 4, seed=5)

def ghoda(c, x, y, s=1.0, t=0.0, run=False, face=1, white=True, talk=False, eyes='dot'):
    """a cartoon horse in side view, big friendly eye; x,y = hooves; face=1 looks right"""
    c.save(); c.translate(x, y - (14 * s * abs(math.sin(t * 9)) if run else 0)); c.scale(s * face, s)
    body, d, mane = ('#FFFFFF', '#D8DCE6', '#F2C84A') if white else ('#B8763E', '#8A5A2A', '#3A2418')
    for k, lx in enumerate((-110, -70, 80, 120)):
        sw = (26 * math.sin(t * 12 + k * 1.7)) if run else 0
        c.drawLine(lx, -170, lx + sw, -10, ink(26, INK)); c.drawLine(lx, -170, lx + sw, -10, ink(18, d if k % 2 else body))
        rect(c, lx + sw - 16, -18, lx + sw + 16, 4, '#5A4A3A', 3, r=4)
    q = skia.Path(); q.moveTo(-160, -250); q.cubicTo(-240, -240 + 20 * math.sin(t * 5), -250, -140, -220, -110); c.drawPath(q, ink(22, mane))
    oval(c, -180, -320, 170, -150, body, 5)
    nk = skia.Path(); nk.moveTo(90, -300); nk.lineTo(150, -440); nk.lineTo(230, -420); nk.lineTo(180, -230); nk.close(); shape(c, nk, body, 5)
    poly(c, [(165, -490), (180, -555), (210, -490)], body, 4)
    hd = skia.Path(); hd.addRRect(skia.RRect.MakeRectXY(skia.Rect(150, -505, 340, -395), 50, 50)); shape(c, hd, body, 5)
    oval(c, 280, -470, 345, -395, d, 3)
    for k in range(5): circ(c, 150 - k * 14, -470 + k * 40, 20, mane, 3)
    if eyes == 'closed': c.drawLine(215, -465, 250, -465, ink(5))
    else: circ(c, 232, -462, 17, '#FFFFFF', 3); circ(c, 236, -462, 9, INK, .1); circ(c, 239, -466, 3, '#FFFFFF', .1)
    circ(c, 322, -440, 6, INK, .1)
    if talk and int(t * 9) % 2: oval(c, 290, -420, 335, -398, '#8A3A3A', 3)
    else: c.drawLine(295, -408, 332, -412, ink(4))
    c.drawLine(150, -310, 270, -430, ink(6, '#D94F4A')); circ(c, 150, -310, 10, '#F2C84A', 3)
    plume = skia.Path(); plume.moveTo(185, -545); plume.cubicTo(150, -650, 235, -660, 205, -560); plume.close(); shape(c, plume, '#F28AC8', 3)
    c.restore()

def chooha(c, x, y, s=1.0, t=0.0, face=1, talk=False, col='#B8B0B0', cap=None, run=False, eyes='dot'):
    """Chintu / Mintu: bigger cartoon mouse standing up, big ears + eyes (x,y = feet). cap = colour of a tiny topi"""
    c.save(); c.translate(x, y - (10 * s * abs(math.sin(t * 14)) if run else 0)); c.scale(s * face, s)
    q = skia.Path(); q.moveTo(-40, -30); q.cubicTo(-130, -20, -120, -120, -170, -100 + 10 * math.sin(t * 6)); c.drawPath(q, ink(5, '#8A7A7A'))
    for lx in (-22, 22): c.drawLine(lx, -40, lx + (8 * math.sin(t * 14 + lx) if run else 0), 0, ink(7, '#8A7A7A'))
    oval(c, -60, -170, 60, -30, col, 4); oval(c, -32, -140, 32, -50, '#F2E6E6', 0.1)
    for ex in (-46, 46): circ(c, ex, -250, 40, col, 4); circ(c, ex, -250, 24, '#F2B8C0', 0.1)
    circ(c, 0, -205, 58, col, 4)
    for ex in (-20, 20):
        if eyes == 'closed': c.drawLine(ex - 9, -215, ex + 9, -215, ink(4))
        elif eyes == 'wide': circ(c, ex, -218, 13, '#FFFFFF', 2.5); circ(c, ex, -218, 6, INK, .1)
        else: circ(c, ex, -216, 8, INK, .1); circ(c, ex + 3, -219, 2.5, '#FFFFFF', .1)
    circ(c, 0, -192, 9, '#E05A7A', 2)
    for sx in (-1, 1):
        for k in (-1, 1): c.drawLine(sx * 12, -190, sx * 50, -194 + k * 10, ink(1.5, INK, 180))
    if talk and int(t * 9) % 2: oval(c, -10, -180, 10, -164, '#8A3A3A', 2)
    else: m = skia.Path(); m.moveTo(-12, -176); m.quadTo(0, -166, 12, -176); c.drawPath(m, ink(3))
    if cap: poly(c, [(-34, -252), (34, -252), (0, -300)], cap, 3)
    c.restore()

def jooti(c, x, y, s=1.0, t=0.0, rot=0.0, glow=True, face=1):
    """the sparkling glass mojari (जादुई जूती), x,y = sole centre"""
    if glow: c.drawCircle(x, y - 40 * s, 120 * s, fp('#CFF4FF', 150 + 60 * math.sin(t * 5), blur=30 * s))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * face, s)
    p = skia.Path(); p.moveTo(-90, 0); p.lineTo(70, 0); p.quadTo(120, -4, 130, -40); p.quadTo(150, -70, 120, -80)
    p.quadTo(118, -50, 80, -50); p.quadTo(20, -80, -50, -76); p.quadTo(-100, -70, -96, -30); p.close()
    c.drawPath(p, fp('#DFF6FF', 200)); c.drawPath(p, ink(4, '#5A9AC8'))
    c.drawLine(-90, 2, 72, 2, ink(7, '#C9A227'))
    m = skia.Path(); m.moveTo(-50, -76); m.quadTo(10, -60, 70, -52); c.drawPath(m, ink(4, '#F2C84A'))
    for k in range(4): circ(c, -40 + k * 30, -40, 6, ('#F28AC8', '#FFFFFF', '#5AB4E8', '#F2C84A')[k], 1.5)
    c.drawLine(-60, -60, -20, -30, ink(3, '#FFFFFF', 220))
    c.restore()
    if glow: sparkles_around(c, t, x, y - 50 * s, 120 * s, 70 * s, n=5, col='#FFFFFF', size=10 * s + 3, seed=9)

def jhadu(c, x, y, s=1.0, rot=0.0):
    """a broom (झाड़ू): x,y = the bristle end"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawLine(0, -60, 0, -300, ink(10, '#8A5A2A'))
    p = skia.Path(); p.moveTo(-14, -70); p.lineTo(-50, 20); p.lineTo(50, 20); p.lineTo(14, -70); p.close(); shape(c, p, '#D8B460', 3.5)
    for k in range(-3, 4): c.drawLine(k * 4, -60, k * 14, 18, ink(2, '#A8843A'))
    rect(c, -16, -80, 16, -60, '#D94F4A', 3, r=3)
    c.restore()

def jhoomar(c, x, y, s=1.0, t=0.0):
    """a crystal chandelier hanging from the top (x,y = centre of the lowest ring)"""
    c.drawLine(x, 0, x, y - 150 * s, ink(4 * s + 1, '#C9A227'))
    c.drawCircle(x, y - 60 * s, 220 * s, fp('#FFF2B0', 90 + 30 * math.sin(t * 3 + x), blur=50 * s))
    for k, (w, yy) in enumerate(((150, -150), (210, -60), (150, 0))):
        oval(c, x - w * s, y + (yy - 18) * s, x + w * s, y + (yy + 18) * s, '#F2C84A', 3)
        for j in range(7):
            xx = x + (j - 3) * w / 3.4 * s
            poly(c, [(xx - 8 * s, y + (yy + 16) * s), (xx + 8 * s, y + (yy + 16) * s), (xx, y + (yy + 50) * s)], '#DFF6FF', 2)
            if k < 2:
                rect(c, xx - 6 * s, y + (yy - 50) * s, xx + 6 * s, y + (yy - 18) * s, '#FFFDF0', 1.5)
                c.drawCircle(xx, y + (yy - 60) * s, 9 * s, fp('#FFD23A', 220 + 35 * math.sin(t * 9 + j)))

def rang_mahal(c, t=0.0, swing=False):
    """the palace hall at night, decorated for the prince's birthday: arches with the full moon outside, gold pillars,
    chandeliers, marble floor with a carpet, marigold toran"""
    _grad(c, '#5A2A7A', '#8A4A9A', 0, 760)
    for k, x in enumerate((260, 760, 1160, 1660)):
        _arch(c, x, 700, 300, 520, '#1A1E4A', '#C9A227')
        c.save(); c.clipPath(skia.Path().addRect(skia.Rect(x - 150, 180, x + 150, 700)))
        r = random.Random(k)
        for j in range(12): c.drawCircle(x + r.uniform(-140, 140), r.uniform(220, 680), r.uniform(2, 4), fp('#FFFBE0', 150 + 100 * math.sin(t * 2 + j)))
        if k == 2: c.drawCircle(x, 360, 120, fp('#F4F0DC', 60, blur=40)); circ(c, x, 360, 60, '#F4F0DC', 3)
        c.restore()
    for x in (40, 510, 960, 1410, 1880):
        rect(c, x - 34, 140, x + 34, 760, '#F2C84A', 5, v='#8A5A10'); rect(c, x - 48, 120, x + 48, 150, '#C9A227', 4); rect(c, x - 48, 740, x + 48, 770, '#C9A227', 4)
        for yy in range(200, 740, 90): c.drawLine(x - 34, yy, x + 34, yy + 30, ink(3, '#C9A227'))
    toran(c, 60, '#F28A1A')
    rect(c, 0, 760, 1920, 1080, '#F2E6F0', 0)
    for k in range(9): c.drawLine(k * 240 - 400, 1080, k * 240 - 120 + (k - 4) * 60, 760, ink(2, '#D8C0D8'))
    for yy in (840, 950): c.drawLine(0, yy, 1920, yy, ink(2, '#D8C0D8'))
    p = skia.Path(); p.moveTo(800, 760); p.lineTo(1120, 760); p.lineTo(1300, 1080); p.lineTo(620, 1080); p.close(); shape(c, p, '#C8283A', 0.1)
    c.drawLine(800, 760, 620, 1080, ink(6, '#F2C84A')); c.drawLine(1120, 760, 1300, 1080, ink(6, '#F2C84A'))
    for x in (480, 1440): jhoomar(c, x, 300, .9, t)
    jhoomar(c, 960, 360, 1.1, t)

STEP_TOP, STEP_BOT, N_STEPS = 600, 1010, 8
def seedhi_y(i): return STEP_TOP + (STEP_BOT - STEP_TOP) * i / N_STEPS          # ground y of step i (0 = top)
def seedhi_s(i, s0=.55, s1=.8): return lerp(s0, s1, i / N_STEPS)                  # actor scale on step i (perspective)

def mahal_bahar(c, t=0.0, clock_h=11.75, lamps=True, moon=True):
    """palace front at night: the full moon, domes, a clock tower (big clock shows clock_h), wide stairs down to the
    front yard. Characters on step i: y = seedhi_y(i), s = seedhi_s(i)."""
    _grad(c, '#0E1440', '#3A3A8A', 0, 700); _stars(c, t, 60, 500); rect(c, 0, 600, 1920, 1080, '#2E4A3A', 0)
    for x in range(40, 1920, 140): circ(c, x, 640 + 20 * (x % 3), 60, '#3A6A4A', 3)
    if moon: c.drawCircle(1620, 160, 160, fp('#F4F0DC', 60, blur=50)); circ(c, 1620, 160, 80, '#F4F0DC', 3)
    rect(c, 260, 260, 1660, 620, '#F2E2C4', 5)
    for dx in (360, 760, 1160, 1560):
        _arch(c, dx, 600, 150, 240, '#FFD27A', '#8A5A10')
    for dx, r in ((380, 120), (1540, 120)):
        q = skia.Path(); q.moveTo(dx - r, 260); q.cubicTo(dx - r, 100, dx + r, 100, dx + r, 260); q.close(); shape(c, q, '#F7E8C8', 5)
        c.drawLine(dx, 140, dx, 80, ink(5, '#C9A227')); circ(c, dx, 76, 10, '#F2C84A', 3)
    rect(c, 820, 40, 1100, 620, '#F7E8C8', 5); poly(c, [(800, 40), (960, -60), (1120, 40)], '#D94F4A', 5)
    ghadi(c, 960, 190, 1.25, clock_h); c.drawCircle(960, 190, 150, fp('#FFF6C8', 40, blur=30))
    _arch(c, 960, 620, 180, 300, '#FFD27A', '#8A5A10')
    for i in range(N_STEPS):
        y0, y1 = seedhi_y(i), seedhi_y(i + 1); w0, w1 = 260 + i * 80, 300 + (i + 1) * 80
        rect(c, 960 - w1, y0, 960 + w1, y1, ('#F4ECDD', '#E6DAC4')[i % 2], 3)
    rect(c, 0, 1010, 1920, 1080, '#3A5A3A', 0)
    if lamps:
        for i in (1, 4, 7):
            for sx in (-1, 1):
                lx = 960 + sx * (330 + i * 80); ly = seedhi_y(i)
                c.drawLine(lx, ly, lx, ly - 110, ink(6, '#8A5A10')); c.drawCircle(lx, ly - 120, 40, fp('#FFD27A', 160, blur=16)); circ(c, lx, ly - 120, 14, '#FFE9A0', 3)

def sonpur_ghar(c, t=0.0, mode='day', bel=True, kaddu_big=True, glow=0.0):
    """the stepmother's house (a pink haveli) and its front yard with the pumpkin vine on the left.
    mode day / night; glow 0..1 = blue fairy light over the yard"""
    if mode == 'night': _grad(c, '#101848', '#3A3A7A', 0, 760); _stars(c, t, 50, 420); _moon(c, 1700, 140)
    else: _grad(c, '#9FD3E6', '#EAF4F2', 0, 760); circ(c, 1700, 140, 70, '#FFE08A', 4)
    haveli(c, 1250, 790, 1.05, t, lit=mode == 'night')
    if mode == 'night': c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#0A1040', 70))
    rect(c, 0, 760, 1920, 1080, '#C8A46A' if mode == 'day' else '#6A5A4A', 0)
    for k in range(12): c.drawLine(k * 170, 820 + (k % 3) * 60, k * 170 + 60, 830 + (k % 3) * 60, ink(3, '#A8844A' if mode == 'day' else '#5A4A3A'))
    tulsi_chaura(c, 760, 900, .8)
    if bel: kaddu_bel(c, 0, 640, 1000, t)
    if kaddu_big: kaddu(c, 120, 1040, .72, t)
    if glow > 0:
        c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#5AA8FF', 55 * glow))
        c.drawCircle(700, 700, 600 * glow, fp('#BFE8FF', 70 * glow, blur=90))

def nyota(c, x, y, s=1.0, t=0.0, open_k=1.0):
    """the royal invitation scroll with a seal (x,y = centre)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    h = 40 + 200 * open_k
    rect(c, -160, -h / 2, 160, h / 2, '#FFF4D6', 4)
    for yy in (-h / 2, h / 2): rect(c, -185, yy - 16, 185, yy + 16, '#C9A227', 4, r=12)
    if open_k > .6:
        for k in range(4): c.drawLine(-110, -60 + k * 36, 110 - (k == 3) * 60, -60 + k * 36, ink(4, '#B88A5A'))
        circ(c, 90, 70, 26, '#D94F4A', 3)
    c.restore()

def mirchi_chhat(c, t=0.0):
    """the roof in the sun with red chillies spread out to dry"""
    chhat(c, t, 'day', crows=False, neem=True)
    r = random.Random(4)
    rect(c, 400, 900, 1500, 1010, '#F2E6C8', 3, r=8)
    for k in range(60): mirchi(c, r.uniform(430, 1470), r.uniform(920, 995), .6, '#D93A2A', r.uniform(-1, 1))

def lehar(c, x, y, s=1.0, t=0.0, k=1.0):
    """a big curling river wave (Short: the angry river), x,y = bottom centre, k = 0..1 rise"""
    c.save(); c.translate(x, y); c.scale(s, s * max(.05, k))
    p = skia.Path(); p.moveTo(-500, 0); p.cubicTo(-420, -300, -100, -520, 120, -460); p.cubicTo(300, -420, 320, -260, 200, -230)
    p.cubicTo(120, -210, 60, -300, 120, -330); p.cubicTo(-40, -330, -200, -160, -160, 0); p.close(); shape(c, p, '#3A8AD8', 5)
    for k_ in range(5): circ(c, 180 + 30 * math.cos(t * 3 + k_), -440 + k_ * 28, 22 - k_ * 2, '#FFFFFF', 2)
    c.restore()


# ================================================================== HORROR DAYS (owner 2026-12-28): cartoon bhoot kahani pieces
# Night palette, a ruined haveli, a chudail (long hair, backward feet, glowing eyes), clocks stuck at 3:33, lanterns,
# cobwebs, lightning, shadows. Cartoon only: no gore, no blood. First used in 2026-12-29_sooni-haveli.
NIGHT_TOP, NIGHT_BOT = '#04050C', '#18223C'
ARJUN = dict(_c('#34557E'), skin=SKIN, skin_d=SKIN_D, hair='slick', hair_col='#1E1610', shirt='#D8E2EE', tie='#34557E')
AMMA_BHOOT = dict(DADI_NOSPECS, **_c('#2C2A34'), jama='#3A3644', sash='#6A2434', hat_col='#1C1824', bindi=True)
MADAN = dict(_c('#E6DCC4'), skin=SKIN, skin_d=SKIN_D, hair='slick', hair_col='#1E1610', shirt='#F4EEDC', tie='#E6DCC4', jama='#EEE6D0')
CONDUCTOR = dict(_c('#7A5E3E'), skin=SKIN2, skin_d=SKIN2_D, hair='slick', hair_col='#1E1610', moustache=True, hat='cap', hat_col='#4A3A2A')
DRIVER = dict(_c('#5A6A4A'), skin=SKIN2, skin_d=SKIN2_D, hair='slick', hair_col='#1E1610', moustache=True, pagdi='#C8B48A')
GAON_BABA = dict(OLD_MAN, **_c('#E8E2D0'), dhoti='#F2ECDC', topi='#F7F4EC')
MEERA = dict(_c('#7A3A5A'), skin=SKIN, skin_d=SKIN_D, hair='long', hair_col='#1E1610', hat='veil', hat_col='#C8506A', jama='#9A4A6A', bindi=True)
TRAIN_BABA = dict(OLD_MAN, **_c('#5A5A64'), dhoti='#D8D2C4', glasses=True)

def flicker(t, seed=0.0, depth=.25):
    """0..1 lantern flicker factor"""
    v = math.sin(t * 13 + seed) * .5 + math.sin(t * 7.3 + seed * 2) * .3 + math.sin(t * 23 + seed * 3) * .2
    return 1 - depth * (.5 + .5 * v)

def glow_eyes(c, x, y, s, face=0.0, col='#FFD23A', a=1.0, bob=None, t=0.0, phase=0.0, size=1.0):
    """glowing eyes painted over an actor(...) drawn at x, y, s (same face)"""
    if a <= 0: return
    if bob is None: bob = 4 * math.sin(t * 2.2 + phase)
    hy = y + (HEAD_CY - bob) * s - 6 * s
    for ex0 in (-30, 30):
        ex = x + (ex0 + face * 40) * s
        c.drawCircle(ex, hy, 46 * s * size, fp(col, 150 * a, blur=22 * s + 4))
        c.drawOval(skia.Rect(ex - 15 * s * size, hy - 11 * s * size, ex + 15 * s * size, hy + 11 * s * size), fp(col, 255 * a))
        c.drawOval(skia.Rect(ex - 6 * s * size, hy - 6 * s * size, ex + 6 * s * size, hy + 6 * s * size), fp('#FFFFF0', 255 * a))

def parchhai(c, fn, a=150, dx=0, dy=0, sx=1.0, sy=1.0, ox=960, oy=1000, skew=0.0, blur=5, col=(4, 3, 10)):
    """draw fn(c) as a dark shadow silhouette (on a wall): offset, scaled about (ox, oy), sheared by skew"""
    p = skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.ColorSetARGB(int(a), *col), skia.BlendMode.kSrcIn),
                   ImageFilter=skia.ImageFilters.Blur(blur, blur))
    c.saveLayer(None, p); c.translate(ox + dx, oy + dy); c.scale(sx, sy)
    if skew: c.skew(skew, 0)
    c.translate(-ox, -oy); fn(c); c.restore()

def faded(c, a, fn):
    """draw fn(c) with opacity a (0..1)"""
    if a <= 0: return
    if a >= 1: fn(c); return
    c.saveLayerAlpha(None, int(255 * a)); fn(c); c.restore()

def bijli(c, t, t0, dur=.7, bolt=True, x=1300):
    """lightning: two quick white flashes + a bolt in the sky"""
    k = t - t0
    if not 0 <= k <= dur: return
    a = max(0, 1 - k / .12) + .7 * max(0, 1 - abs(k - .25) / .1)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#E8F0FF', 200 * min(1, a)))
    if bolt and k < .4:
        r = random.Random(int(t0 * 10)); p = skia.Path(); px, py = x, 0; p.moveTo(px, py)
        while py < 520: px += r.uniform(-70, 70); py += r.uniform(40, 90); p.lineTo(px, py)
        c.drawPath(p, ink(10, '#FFFFFF', 230)); c.drawPath(p, fp('#BFD8FF', 160, blur=14) if False else ink(28, '#BFD8FF', 90))

def lalten(c, x, y, s=1.0, t=0.0, lit=1.0, glow=True):
    """hurricane lantern (लालटेन); x,y = bottom centre"""
    f = flicker(t, x * .01)
    if lit and glow: c.drawCircle(x, y - 120 * s, 330 * s, fp('#FFB040', 70 * lit * f, blur=60 * s + 10))
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -62, -36, 62, 0, '#6A5A3A', 4); rect(c, -54, -60, 54, -30, '#8A7A4A', 4, r=6)
    g = skia.Path(); g.moveTo(-40, -60); g.cubicTo(-70, -110, -60, -170, -26, -200); g.lineTo(26, -200); g.cubicTo(60, -170, 70, -110, 40, -60); g.close()
    shape(c, g, '#FFE8A0' if lit else '#8A9AA8', 4)
    if lit:
        c.drawCircle(0, -120, 50, fp('#FFF4C8', 230 * f, blur=12))
        fl = skia.Path(); fl.moveTo(-10, -96); fl.quadTo(-12, -130, 0, -150 * f); fl.quadTo(12, -130, 10, -96); fl.close(); c.drawPath(fl, fp('#FF9A2A'))
    for xx in (-46, 46): c.drawLine(xx, -60, xx * .6, -200, ink(4, '#5A4A2A'))
    rect(c, -34, -224, 34, -200, '#6A5A3A', 4, r=4)
    h = skia.Path(); h.addArc(skia.Rect(-56, -300, 56, -190), 180, 180); c.drawPath(h, ink(5, '#4A3A2A'))
    c.restore()

def jaala(c, x, y, s=1.0, flip=1, a=140):
    """corner cobweb; x,y = the corner"""
    c.save(); c.translate(x, y); c.scale(s * flip, s)
    for k in range(7):
        ang = math.radians(k * 15); c.drawLine(0, 0, 260 * math.cos(ang), 260 * math.sin(ang), ink(2.2, '#D8DCE8', a))
    for r_ in (60, 110, 160, 215):
        p = skia.Path()
        for k in range(7):
            ang = math.radians(k * 15); px, py = r_ * math.cos(ang), r_ * math.sin(ang)
            if k == 0: p.moveTo(px, py)
            else:
                ang0 = math.radians((k - .5) * 15); p.quadTo(r_ * .86 * math.cos(ang0), r_ * .86 * math.sin(ang0), px, py)
        c.drawPath(p, ink(2, '#D8DCE8', a))
    c.restore()

def chamgadad(c, t, n=5, y=260, seed=1, spd=1.0):
    """bats flapping across the sky"""
    r = random.Random(seed)
    for k in range(n):
        x = (r.uniform(0, 1920) + t * 160 * spd * r.uniform(.7, 1.3)) % 2200 - 140
        yy = y + r.uniform(-120, 120) + 24 * math.sin(t * 3 + k)
        chamgadad_1(c, x, yy, .55 + .3 * r.random(), t + k)

def chamgadad_1(c, x, y, s=1.0, t=0.0):
    """one flapping bat silhouette"""
    f = math.sin(t * 16)
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1):
        p = skia.Path(); p.moveTo(0, 0); p.cubicTo(sx * 30, -30 * f - 10, sx * 70, -50 * f - 20, sx * 100, -40 * f)
        p.quadTo(sx * 80, -10 * f + 10, sx * 66, 4); p.quadTo(sx * 50, -6, sx * 40, 10); p.quadTo(sx * 24, 2, 0, 14); p.close(); c.drawPath(p, fp('#05040A'))
    c.drawOval(skia.Rect(-12, -14, 12, 22), fp('#05040A')); poly(c, [(-10, -10), (-6, -24), (-2, -10)], '#05040A', 0); poly(c, [(10, -10), (6, -24), (2, -10)], '#05040A', 0)
    c.restore()

def sukha_ped(c, x, y, s=1.0, col='#0A0A12'):
    """a dead, leafless tree silhouette; x,y = foot of the trunk"""
    c.save(); c.translate(x, y); c.scale(s, s)
    tr = skia.Path(); tr.moveTo(-40, 0); tr.cubicTo(-30, -200, -60, -320, -20, -460); tr.lineTo(20, -460); tr.cubicTo(30, -300, 20, -200, 40, 0); tr.close()
    c.drawPath(tr, fp(col))
    def br(x0, y0, ang, ln, w, d):
        if d == 0 or ln < 20: return
        x1, y1 = x0 + ln * math.cos(ang), y0 + ln * math.sin(ang)
        c.drawLine(x0, y0, x1, y1, ink(w, col))
        br(x1, y1, ang - .45, ln * .68, w * .65, d - 1); br(x1, y1, ang + .38, ln * .62, w * .65, d - 1)
    br(0, -440, -math.pi / 2 - .5, 200, 22, 5); br(0, -440, -math.pi / 2 + .55, 190, 20, 5); br(-10, -300, -math.pi + .5, 170, 16, 4)
    c.restore()

def sooni_haveli_building(c, x, y, s=1.0, t=0.0, lamp=1.0, day=False, ruin=False):
    """the big dark haveli with broken windows; one upper window has a lantern (lamp 0..1). x,y = bottom centre"""
    wall, edge = ('#6A5E58', '#3A302C') if day else ('#232436', '#0A0A14')
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -460, -520, 460, 0, wall, 5, ); rect(c, -500, -560, 500, -510, '#3A3248' if not day else '#5A4A44', 5)
    for dx in (-330, 0, 330):          # domes / chhatris
        q = skia.Path(); q.moveTo(dx - 95, -560); q.cubicTo(dx - 95, -690, dx + 95, -690, dx + 95, -560); q.close(); shape(c, q, '#2E2C44' if not day else '#7A6A60', 5)
        c.drawLine(dx, -668, dx, -720, ink(5)); circ(c, dx, -724, 8, '#4A4A5A', 3)
    if ruin:
        poly(c, [(-95 + 330, -560), (-20 + 330, -640), (40 + 330, -600), (95 + 330, -560)], '#9AA8C0' if day else NIGHT_TOP, 0)
    r = random.Random(5)
    for row, yy in enumerate((-440, -230)):
        for k, dx in enumerate((-340, -170, 170, 340)):
            w = skia.Path(); w.moveTo(dx - 48, yy + 130); w.lineTo(dx - 48, yy + 36); w.quadTo(dx, yy - 24, dx + 48, yy + 36); w.lineTo(dx + 48, yy + 130); w.close()
            lit = (row == 0 and k == 2)
            shape(c, w, '#FFC860' if (lit and lamp > 0) else ('#2A2A30' if day else '#06060C'), 4)
            if lit and lamp > 0: c.drawCircle(dx, yy + 80, 120, fp('#FFB040', 110 * lamp * flicker(t), blur=40))
            elif not lit:     # broken pane: jagged glass + a hanging shutter
                g = skia.Path(); g.moveTo(dx - 48, yy + 70); g.lineTo(dx - 20, yy + 50); g.lineTo(dx - 8, yy + 90); g.lineTo(dx + 22, yy + 60); g.lineTo(dx + 48, yy + 80)
                c.drawPath(g, ink(3, '#5A6A8A', 200))
                if (k + row) % 2: c.save(); c.translate(dx + 48, yy + 40); c.rotate(18 + 3 * math.sin(t * 2 + k)); rect(c, 0, 0, 30, 90, '#3A2A2A', 3); c.restore()
    d = skia.Path(); d.moveTo(-90, 0); d.lineTo(-90, -200); d.quadTo(0, -300, 90, -200); d.lineTo(90, 0); d.close(); shape(c, d, '#2A1A14' if not day else '#5A3A2A', 5)
    c.drawLine(0, -265, 0, 0, ink(4))
    for k in range(9):    # cracks + creepers
        cx_, cy_ = r.uniform(-440, 440), r.uniform(-500, -40)
        p = skia.Path(); p.moveTo(cx_, cy_); p.lineTo(cx_ + r.uniform(-30, 30), cy_ + 40); p.lineTo(cx_ + r.uniform(-30, 30), cy_ + 80)
        c.drawPath(p, ink(3, '#0A0A10', 160))
    for k in range(4):
        vx = r.uniform(-450, 450); vp = skia.Path(); vp.moveTo(vx, -520)
        for j in range(6): vp.lineTo(vx + 16 * math.sin(j * 1.3 + k), -520 + j * 55)
        c.drawPath(vp, ink(5, '#1E2A1E' if not day else '#4A6A3A', 220))
    c.restore()

def haveli_bahar(c, t=0.0, mode='night', lamp=1.0, rain_a=0.0, flash_t=None, bats=True, near=False):
    """exterior: the सूनी हवेली on a hill. mode night | dawn | day (ruin in daylight). near=True: closer, bigger haveli"""
    if mode == 'night':
        _grad(c, NIGHT_TOP, NIGHT_BOT, 0, 880); _stars(c, t, 30, 380)
        c.drawCircle(1500, 210, 260, fp('#C8D8FF', 40, blur=70)); circ(c, 1500, 210, 110, '#E8ECF4', 3)
        circ(c, 1470, 190, 18, '#D0D6E2', 0); circ(c, 1530, 240, 12, '#D0D6E2', 0)
        for k in range(3): c.drawOval(skia.Rect(((k * 700 + t * 18) % 2600) - 400, 120 + k * 70, ((k * 700 + t * 18) % 2600) + 100, 190 + k * 70), fp('#0A0E1C', 200, blur=12))
    elif mode == 'dawn':
        _grad(c, '#3A3060', '#F2A060', 0, 880); c.drawCircle(1500, 820, 300, fp('#FFD890', 160, blur=80)); circ(c, 1500, 820, 90, '#FFE8A8', 0)
    else:
        _grad(c, '#9AB8D8', '#F2E8D0', 0, 880)
    hill_col = '#0C0E18' if mode == 'night' else ('#3A3040' if mode == 'dawn' else '#7A8A5A')
    p = skia.Path(); p.moveTo(-50, 1080); p.lineTo(-50, 820); p.cubicTo(500, 640, 1300, 640, 1980, 860); p.lineTo(1980, 1080); p.close(); c.drawPath(p, fp(hill_col))
    if near: sooni_haveli_building(c, 960, 860, 1.25, t, lamp, day=(mode != 'night'), ruin=(mode == 'day'))
    else: sooni_haveli_building(c, 900, 700, .72, t, lamp, day=(mode != 'night'), ruin=(mode == 'day'))
    sukha_ped(c, 260, 900, 1.15, '#05050A' if mode == 'night' else '#2A2020')
    if mode == 'night':
        if bats: chamgadad(c, t, 4, 300)
        _mist(c, t, 880, 34); _mist(c, t * .7, 1000, 26)
        if rain_a: rain(c, t, rain_a, 120)
        if flash_t is not None: bijli(c, t, flash_t)
        vignette(c, 1920, 1080, .55) if False else None

def bus(c, x, y, s=1.0, t=0.0, lights=True, smoke=0.0):
    """an old village bus seen from the side; x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -460, -330, 460, -70, '#B8462E', 5, r=30); rect(c, -460, -130, 460, -70, '#E8C45A', 4, r=10)
    for k in range(6): rect(c, -400 + k * 130, -290, -300 + k * 130, -170, '#1A2030' if lights else '#2A3A4A', 4, r=8)
    if lights:
        for k in range(6): c.drawRect(skia.Rect(-396 + k * 130, -286, -304 + k * 130, -174), fp('#FFD27A', 70))
        c.drawCircle(470, -120, 90, fp('#FFF0B0', 120, blur=30)); circ(c, 452, -120, 18, '#FFF4C8', 3)
    rect(c, 330, -300, 440, -80, '#9A3A26', 4, r=8)
    for wx in (-300, 290): circ(c, wx, -60, 62, '#1A1A1E', 5); circ(c, wx, -60, 24, '#8A8A92', 3)
    rect(c, -470, -350, 470, -330, '#7A2A1A', 4, r=6)
    c.restore()
    if smoke:
        for k in range(5): c.drawCircle(x + 470 * s + k * 30, y - 260 * s - k * 60 - 30 * math.sin(t * 2 + k), (40 + k * 18) * s, fp('#9AA0AA', 120 * smoke, blur=12))

def jungle_sadak(c, t=0.0, rain_a=170, flash_t=None, dark=0.0):
    """a road through a dark, rainy jungle at dusk/night"""
    _grad(c, '#0A0E1C', '#2A3450', 0, 700)
    for k, x in enumerate(range(-80, 2020, 150)):
        h = 520 + 140 * math.sin(k * 2.1); w = 120 + 30 * math.cos(k)
        poly(c, [(x - w, 760), (x, 760 - h), (x + w, 760)], '#0E1A16' if k % 2 else '#132420', 3, '#060A08')
    rect(c, 0, 740, 1920, 1080, '#141A14', 0)
    p = skia.Path(); p.moveTo(700, 740); p.lineTo(1220, 740); p.lineTo(1920, 1080); p.lineTo(0, 1080); p.close(); c.drawPath(p, fp('#2A2A30'))
    for k in range(6): c.drawLine(960, 760 + k * 60, 960, 790 + k * 60 + k * 10, ink(8 + k * 2, '#8A8A70', 150))
    _mist(c, t, 760, 30)
    if rain_a: rain(c, t, rain_a, 140)
    if dark: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 255 * dark))
    if flash_t is not None: bijli(c, t, flash_t)

def ghadi_333(c, x, y, s=1.0, t=0.0, style=0, h=3 + 33 / 60, run=False, glow=0.0):
    """wall clock (styles 0..3: round, square, oval with pendulum, sunburst). h = hours; run=True ticks the second hand"""
    if glow: c.drawCircle(x, y, 150 * s, fp('#FFE8A0', 120 * glow, blur=30))
    c.save(); c.translate(x, y); c.scale(s, s)
    if style == 0: circ(c, 0, 0, 92, '#5A3A24', 6); circ(c, 0, 0, 76, '#E8DEC4', 4)
    elif style == 1: rect(c, -92, -92, 92, 92, '#3A2A1E', 6, r=14); circ(c, 0, 0, 74, '#DCD2B8', 4)
    elif style == 2:
        oval(c, -84, -100, 84, 100, '#6A4A2A', 6); circ(c, 0, -14, 64, '#E8DEC4', 4)
        sw = 20 * math.sin(t * 3) if run else 0
        c.save(); c.translate(0, 50); c.rotate(sw); c.drawLine(0, 0, 0, 120, ink(5, '#C9A227')); circ(c, 0, 128, 22, '#C9A227', 4); c.restore()
        c.translate(0, -14); c.scale(.84, .84)
    else:
        for k in range(16): a = k * math.pi / 8; c.drawLine(0, 0, 120 * math.cos(a), 120 * math.sin(a), ink(10, '#8A6A2A'))
        circ(c, 0, 0, 86, '#A8843A', 5); circ(c, 0, 0, 70, '#EEE4CA', 4)
    for k in range(12): a = k * math.pi / 6; c.drawLine(58 * math.sin(a), -58 * math.cos(a), 68 * math.sin(a), -68 * math.cos(a), ink(4))
    a = (h % 12) * math.pi / 6; c.drawLine(0, 0, 36 * math.sin(a), -36 * math.cos(a), ink(9))
    m = (h % 1) * 2 * math.pi; c.drawLine(0, 0, 56 * math.sin(m), -56 * math.cos(m), ink(5))
    if run: sa = int(t) * math.pi / 30; c.drawLine(0, 0, 60 * math.sin(sa), -60 * math.cos(sa), ink(2.5, '#B3262A'))
    circ(c, 0, 0, 7, INK, .1)
    if not run: c.drawLine(-40, -50, 10, 30, ink(2, '#5A5040', 140))      # a crack in the glass
    c.restore()

def bada_ghadi(c, x, y, s=1.0, t=0.0, h=3 + 33 / 60, run=False, key=False, glow=0.0):
    """tall grandfather clock (the hall's biggest clock, with a keyhole); x,y = bottom centre"""
    if glow: c.drawCircle(x, y - 520 * s, 260 * s, fp('#FFE8A0', 140 * glow, blur=50))
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -130, -820, 130, 0, '#4A2A18', 6, r=10); rect(c, -150, -880, 150, -800, '#5A3420', 6, r=16)
    poly(c, [(-150, -880), (0, -960), (150, -880)], '#5A3420', 6)
    circ(c, 0, -690, 105, '#C9A227', 5); circ(c, 0, -690, 90, '#EEE4CA', 4)
    for k in range(12): a = k * math.pi / 6; c.drawLine(72 * math.sin(a), -690 - 72 * math.cos(a), 84 * math.sin(a), -690 - 84 * math.cos(a), ink(5))
    a = (h % 12) * math.pi / 6; c.drawLine(0, -690, 44 * math.sin(a), -690 - 44 * math.cos(a), ink(11))
    m = (h % 1) * 2 * math.pi; c.drawLine(0, -690, 70 * math.sin(m), -690 - 70 * math.cos(m), ink(6))
    circ(c, 0, -690, 9, INK, .1); circ(c, 40, -640, 7, '#1A1A1A', 2)          # keyhole
    rect(c, -80, -560, 80, -90, '#2A160C', 5, r=8)
    sw = 16 * math.sin(t * 2.6) if run else 6
    c.save(); c.translate(0, -560); c.rotate(sw); c.drawLine(0, 0, 0, 360, ink(7, '#C9A227')); circ(c, 0, 380, 44, '#D4AF3A', 5); c.restore()
    if key: rect(c, 34, -664, 46, -616, '#E8C860', 3); circ(c, 40, -600, 18, '#E8C860', 3)
    c.restore()

def chabi(c, x, y, s=1.0, rot=0.0, glow=0.0):
    """the old iron key"""
    if glow: c.drawCircle(x, y, 90 * s, fp('#FFD870', 160 * glow, blur=26))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    circ(c, 0, -60, 30, '#C9A23A', 5); circ(c, 0, -60, 12, '#2A1A0A', 2)
    rect(c, -7, -32, 7, 70, '#C9A23A', 4); rect(c, 7, 40, 30, 52, '#C9A23A', 3); rect(c, 7, 60, 24, 70, '#C9A23A', 3)
    c.restore()

def tasveer(c, x, y, s=1.0, t=0.0, a=255, faded_=False):
    """old framed photo: Amma + a young man (Madan), '1986' under it. x,y = centre"""
    from doc import text as dtext, SERIF
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -190, -230, 190, 230, '#7A5A2A', 6, r=6); rect(c, -160, -200, 160, 170, '#C8B898', 4)
    c.save(); c.clipRect(skia.Rect(-160, -200, 160, 170))
    c.drawRect(skia.Rect(-160, -200, 160, 170), fp('#B8A888'))
    actor(c, -60, 330, .62, AMMA_BHOOT, 0.0, face=.2, mouth='smile', bob=0)
    actor(c, 70, 330, .66, MADAN, 0.0, face=-.2, mouth='smile', bob=0)
    c.drawRect(skia.Rect(-160, -200, 160, 170), fp('#8A6A3A', 90))
    c.restore()
    dtext(c, '1986', 0, 214, 40, SERIF, '#F2E6C8', 'center', a, wght=700)
    c.restore()
    jaala(c, x + 190 * s, y - 230 * s, .4 * s, -1, 120)

def gudiya(c, x, y, s=1.0, t=0.0, turn=0.0, glow=0.0):
    """an old cloth doll sitting (x,y = seat). turn 0..1: the head swivels to look at the viewer (eyes glow with glow)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-60, 0); p.quadTo(-70, -90, -30, -120); p.lineTo(30, -120); p.quadTo(70, -90, 60, 0); p.close(); shape(c, p, '#8A3A4A', 4)
    for k in range(5): c.drawLine(-50 + k * 25, -10, -40 + k * 20, -100, ink(2, '#5A1A2A', 120))
    for sx in (-1, 1): c.drawLine(sx * 30, -105, sx * 70, -50, ink(9, '#E8C8A8')); c.drawLine(sx * 30, -10, sx * 50, 30, ink(10, '#E8C8A8'))
    c.translate(0, -175); c.rotate(-25 * (1 - turn) + 8 * turn)
    circ(c, 0, 0, 62, '#EAD2B4', 4)
    hp = skia.Path(); hp.addArc(skia.Rect(-66, -66, 66, 66), 180, 180); hp.close(); shape(c, hp, '#3A2418', 4)
    for sx in (-1, 1): circ(c, sx * 62, 10, 20, '#3A2418', 3)
    fx = 26 * (turn - 1)
    for ex in (-22, 22):
        circ(c, ex + fx, 8, 12, '#1A1A1E', 2.5); c.drawLine(ex + fx - 7, 1, ex + fx + 7, 15, ink(2, '#8A8A8A')); c.drawLine(ex + fx + 7, 1, ex + fx - 7, 15, ink(2, '#8A8A8A'))
    if glow:
        for ex in (-22, 22): c.drawCircle(ex + fx, 8, 22, fp('#FF4A3A', 200 * glow, blur=8))
    m = skia.Path(); m.moveTo(fx - 16, 34); m.quadTo(fx, 44 + 6 * turn, fx + 16, 34); c.drawPath(m, ink(3, '#7A1A1A'))
    for k in range(-1, 2): c.drawLine(fx + k * 8, 33, fx + k * 8, 41, ink(1.6, '#7A1A1A'))
    c.restore()

def chudail(c, x, y, s=1.0, t=0.0, talk=False, laugh=False, arms='reach', face=0.0, eyes=1.0, a=1.0, feet=True, dirn=1, smoke=0.0):
    """the चुड़ैल: tall, floating, floor-length black hair, pale grey face, red glowing eyes, BACKWARD feet (heels to the front,
    toes to the back: dirn = the way she faces/moves, toes point to -dirn). Cartoon, no gore. x,y = ground under her feet."""
    def body(c):
        fl = 10 * math.sin(t * 1.7)
        c.save(); c.translate(x, y - 20 * s + fl * s); c.scale(s, s)
        c.drawCircle(0, -420, 430, fp('#6AFFB0', 26, blur=60))
        hair = '#08080C'
        hb = skia.Path(); hb.moveTo(-96, -800); hb.cubicTo(-170, -560, -200, -260, -210, -30)
        for k in range(8): hb.lineTo(-210 + k * 60, -30 + (22 if k % 2 else -6) + 10 * math.sin(t * 3 + k))
        hb.lineTo(210, -30); hb.cubicTo(200, -260, 170, -560, 96, -800); hb.close(); shape(c, hb, hair, 4, '#000000')
        d = skia.Path(); d.moveTo(-74, -620); d.lineTo(74, -620); d.cubicTo(130, -400, 170, -200, 180, -60)
        for k in range(9): d.lineTo(180 - k * 45, -60 + (34 if k % 2 else 0) + 8 * math.sin(t * 4 + k))
        d.cubicTo(-170, -200, -130, -400, -74, -620); d.close(); shape(c, d, '#3E5248', 4, '#0A140E')
        for k in range(-2, 3): c.drawLine(k * 22, -600, k * 50, -80, ink(2.4, '#1E2E26', 140))
        def arm(side, mode):
            sx, sy = side * 66, -590
            if mode == 'reach': ex, ey, hx_, hy_ = side * 150, -520, side * 200, -600
            elif mode == 'knock': ex, ey, hx_, hy_ = (side * 150, -680, side * 150, -800) if side > 0 else (side * 110, -440, side * 120, -330)
            elif mode == 'up': ex, ey, hx_, hy_ = side * 160, -720, side * 200, -860
            else: ex, ey, hx_, hy_ = side * 110, -430, side * 120, -300
            p = skia.Path(); p.moveTo(sx, sy); p.quadTo(ex, ey, hx_, hy_); c.drawPath(p, ink(16, '#3E5248')); c.drawPath(p, ink(9, '#B8C4BC'))
            ang = math.atan2(hy_ - ey, hx_ - ex)
            for k in range(4):
                fa = ang + (k - 1.5) * .28; c.drawLine(hx_, hy_, hx_ + 46 * math.cos(fa), hy_ + 46 * math.sin(fa), ink(5, '#B8C4BC'))
                c.drawLine(hx_ + 46 * math.cos(fa), hy_ + 46 * math.sin(fa), hx_ + 58 * math.cos(fa + .3), hy_ + 58 * math.sin(fa + .3), ink(3, '#2A2A2A'))
        if isinstance(arms, tuple): arm(-1, arms[0]); arm(1, arms[1])
        else: arm(-1, arms); arm(1, arms)
        fx = face * 26
        fc = skia.Path(); fc.addOval(skia.Rect(-70 + fx, -810, 70 + fx, -620)); shape(c, fc, '#B4C2BA', 4)
        c.drawOval(skia.Rect(-56 + fx, -720, 56 + fx, -640), fp('#8A9A92', 110))
        for ex in (-28, 28):
            c.drawOval(skia.Rect(ex + fx - 22, -744, ex + fx + 22, -712), fp('#1A1A20'))
            if eyes > 0:
                c.drawCircle(ex + fx, -728, 40, fp('#FF2A1A', 160 * eyes, blur=16))
                c.drawOval(skia.Rect(ex + fx - 14, -737, ex + fx + 14, -719), fp('#FF3A2A', 255 * eyes)); circ(c, ex + fx, -728, 4, '#FFF4E0', 0.1)
            c.drawLine(ex + fx - 22, -760 - (6 if ex < 0 else -6) * -1, ex + fx + 22, -760 + (8 if ex < 0 else -8), ink(5, '#1A1A20'))
        if laugh or (talk and int(t * 9) % 2):
            m = skia.Path(); m.moveTo(-32 + fx, -676); m.quadTo(fx, -630, 32 + fx, -676); m.close(); shape(c, m, '#1A0A10', 3)
            for k in range(5): poly(c, [(-24 + fx + k * 12, -674), (-18 + fx + k * 12, -662), (-12 + fx + k * 12, -674)], '#F2F0E0', 0)
        else:
            m = skia.Path(); m.moveTo(-30 + fx, -672); m.quadTo(fx, -656, 30 + fx, -678); c.drawPath(m, ink(4, '#1A0A10'))
        for sx in (-1, 1):       # front strands over the shoulders and the sides of the face
            st = skia.Path(); st.moveTo(sx * 10 + fx, -812); st.cubicTo(sx * 70 + fx, -800, sx * 92 + fx, -700, sx * 66, -560)
            st.cubicTo(sx * 60, -420, sx * 80, -300, sx * 70, -200); st.lineTo(sx * 110, -210); st.cubicTo(sx * 120, -400, sx * 110, -560, sx * 98 + fx, -700)
            st.cubicTo(sx * 92 + fx, -790, sx * 60 + fx, -830, sx * 10 + fx, -812); st.close(); shape(c, st, hair, 3, '#000000')
        if feet:
            for k, fxx in enumerate((-50, 50)):
                c.drawLine(fxx, -70, fxx, -10, ink(14, '#B4C2BA'))
                ft = skia.Path(); ft.addOval(skia.Rect(fxx - 40, -26, fxx + 40, 6)); ft.offset(-dirn * 20, 0); shape(c, ft, '#B4C2BA', 3.5)
                for j in range(4): circ(c, fxx - dirn * (58 + j * 3), -16 + j * 7, 8 - j, '#B4C2BA', 2.4)     # toes at the back
                circ(c, fxx + dirn * 14, -8, 16, '#A8B6AE', 2.4)                                               # heel at the front
        c.restore()
    faded(c, a, body)
    if smoke > 0:
        r = random.Random(9)
        for k in range(26):
            px, py = x + r.uniform(-220, 220) * s, y - r.uniform(0, 860) * s - smoke * 260 * s
            c.drawCircle(px, py, (40 + 90 * smoke) * s, fp('#8A9AA0', 160 * (1 - smoke) + 40, blur=20))

def ulte_pair(c, t=0.0, k=1.0):
    """insert close-up: her backward feet on the wet ground, toes pointing back"""
    _grad(c, '#0A0E16', '#1E2A2E', 0, 1080); rect(c, 0, 760, 1920, 1080, '#141C1A', 0)
    for j in range(8): oval(c, 200 + j * 220, 900 + 40 * (j % 2), 340 + j * 220, 930 + 40 * (j % 2), '#2A3A44', 0)
    d = skia.Path(); d.moveTo(560, -40); d.lineTo(1360, -40); d.lineTo(1420, 420)
    for j in range(12): d.lineTo(1420 - j * 76, 420 + (40 if j % 2 else 0) + 10 * math.sin(t * 4 + j))
    d.close(); shape(c, d, '#3E5248', 5)
    for fxx in (780, 1140):
        c.drawLine(fxx, 420, fxx, 740, ink(60, '#B4C2BA')); c.drawLine(fxx, 420, fxx, 740, ink(4, '#2A2A2A', 90))
        ft = skia.Path(); ft.addOval(skia.Rect(fxx - 60, 700, fxx + 200, 830)); shape(c, ft, '#B4C2BA', 5)    # foot goes to the RIGHT (back)
        for j in range(5): circ(c, fxx + 200 + j * 4, 726 + j * 22, 26 - j * 3, '#B4C2BA', 4)                # toes at the back
        oval(c, fxx - 110, 700, fxx + 10, 820, '#A8B6AE', 5)                                                  # heel at the front
    rain(c, t, 120, 70)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 90 * (1 - k)))

def haveli_hall(c, t=0.0, lamp=1.0, dawn=0.0, ruin=0.0, run=False, h=3 + 33 / 60, ring=0.0, portrait=True, big_clock=True, clock_glow=0.0, key_in=False):
    """the hall with the 12 clocks (all stuck at 3:33), the old photo and the tall clock. lamp = lantern light 0..1,
    dawn = golden morning light 0..1, ruin = the empty dusty ruin seen in the morning 0..1, ring = clocks shaking (chiming)"""
    _grad(c, '#2A1E2A', '#140E16', 0, 1080)
    for k in range(5): rect(c, -40 + k * 420, 140, 60 + k * 420, 1080, '#22181E', 0)       # pillars
    for k in range(4): _arch(c, 220 + k * 420, 760, 300, 520, '#1A1218', '#0E0A0E')
    rect(c, 0, 0, 1920, 130, '#1A1016', 0); c.drawLine(0, 130, 1920, 130, ink(8, '#3A2A2A'))
    for k in range(12):          # floor tiles
        x0 = -200 + k * 200; p = skia.Path(); p.moveTo(x0, 860); p.lineTo(x0 + 200, 860); p.lineTo(x0 + 260 + (k - 6) * 40, 1080); p.lineTo(x0 + 60 + (k - 6) * 40, 1080); p.close()
        c.drawPath(p, fp('#2E2228' if k % 2 else '#241A20'))
    c.drawLine(0, 860, 1920, 860, ink(6, '#120A0E'))
    pos = [(170, 260, 0), (420, 200, 1), (660, 300, 2), (1260, 300, 3), (1500, 210, 0), (1760, 280, 1),
           (290, 520, 3), (560, 560, 0), (1360, 560, 1), (1640, 500, 2), (120, 720, 1), (1830, 700, 3)]
    for k, (cx_, cy_, st) in enumerate(pos):
        jx = 5 * math.sin(t * 40 + k) * ring
        ghadi_333(c, cx_ + jx, cy_, .62 + .08 * (k % 3), t + k * .3, st, h, run, glow=clock_glow)
    if portrait: tasveer(c, 960, 380, .8, t)
    if big_clock: bada_ghadi(c, 1120 if portrait else 960, 880, .78, t, h, run, key=key_in, glow=clock_glow)
    jaala(c, 0, 130, 1.0, 1); jaala(c, 1920, 130, 1.0, -1)
    if ruin > 0:
        r = random.Random(2)
        c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#8A7A6A', 90 * ruin))
        for k in range(10):
            cx_, cy_ = r.uniform(0, 1920), r.uniform(150, 840); p = skia.Path(); p.moveTo(cx_, cy_)
            for j in range(4): p.lineTo(cx_ + r.uniform(-40, 40), cy_ + 40 * (j + 1))
            c.drawPath(p, ink(4, '#0A0606', 200 * ruin))
        poly(c, [(700, 0), (1100, 0), (1000, 120), (820, 90)], '#C8D8F0', 0)    # hole in the roof
        for k in range(6): rect(c, 700 + r.uniform(0, 400), 820 + r.uniform(0, 160), 760 + r.uniform(0, 400), 840 + r.uniform(0, 170), '#4A3A30', 3)
        jaala(c, 0, 130, 1.8, 1, 200); jaala(c, 1920, 130, 1.8, -1, 200); jaala(c, 760, 130, 1.0, 1, 160)
        for k in range(40): c.drawCircle(r.uniform(700, 1200), (r.uniform(0, 1000) + t * 12) % 1000, 2.5, fp('#FFF2D0', 160 * ruin))
    if dawn > 0:
        for k in range(4):
            p = skia.Path(); p.moveTo(760 + k * 90, 0); p.lineTo(840 + k * 90, 0); p.lineTo(1300 + k * 200, 1080); p.lineTo(1100 + k * 200, 1080); p.close()
            c.drawPath(p, fp('#FFD890', 70 * dawn, blur=20))
        c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFB860', 60 * dawn))
    dark = (1 - lamp) * .75 + .25 * (1 - flicker(t)) * lamp
    if dawn < 1 and ruin < 1: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#05030A', 255 * min(.85, dark) * (1 - max(dawn, ruin))))

def darwaza_andar(c, t=0.0, shake=0.0, crack=1.0, lamp=1.0, dawn=0.0, open_k=0.0):
    """the big old door seen from inside the hall, with an iron कुंडी; moonlight through the crack; shake 0..1"""
    _grad(c, '#24181E', '#120C10', 0, 1080)
    rect(c, 0, 900, 1920, 1080, '#1E161A', 0)
    jx = 8 * math.sin(t * 50) * shake
    c.save(); c.translate(jx, 0)
    rect(c, 560, 60, 1360, 920, '#3A2416', 8, r=4)
    for side, x0 in ((-1, 580), (1, 966)):
        w = 374 * (1 - .8 * open_k) if side > 0 else 374
        rect(c, x0, 80, x0 + 374, 900, '#5A3820', 6)
        for k in range(5): c.drawLine(x0 + 20 + k * 80, 90, x0 + 20 + k * 80, 890, ink(3, '#2A1A0E', 160))
        for yy in (220, 480, 760):
            rect(c, x0 + 10, yy, x0 + 364, yy + 30, '#2A2A30', 4)
            for k in range(5): circ(c, x0 + 40 + k * 74, yy + 15, 8, '#6A6A72', 2)
    if crack or open_k:
        cw = 10 + 400 * open_k
        c.drawRect(skia.Rect(962, 90, 962 + cw, 900), fp('#BFD0F0', 220 * max(crack, open_k)))
        c.drawRect(skia.Rect(900, 90, 1030 + cw, 900), fp('#9AB4F0', 50 * max(crack, open_k), blur=30))
    kx = 966
    rect(c, kx - 70, 520, kx + 70, 546, '#4A4A52', 4, r=6); circ(c, kx + 80, 533, 18, '#5A5A62', 4); circ(c, kx - 110, 533, 30, '#3A3A42', 5)
    c.restore()
    jaala(c, 560, 60, .8, 1); jaala(c, 1360, 60, .8, -1)
    if dawn: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFB860', 70 * dawn))
    dark = (1 - lamp) * .7 + .2 * (1 - flicker(t))
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#05030A', 255 * min(.8, dark) * (1 - dawn)))

def darwaza_bahar(c, t=0.0, rain_a=160, flash_t=None, open_k=0.0, inside_lamp=0.0):
    """outside the haveli's front door at night: stone steps, arch, rain"""
    _grad(c, NIGHT_TOP, '#1A2236', 0, 1080)
    rect(c, 0, 0, 1920, 1080, '#1E2030', 0)
    for k in range(14):
        for j in range(8): rect(c, (k * 150 + (j % 2) * 75) - 40, j * 120, (k * 150 + (j % 2) * 75) + 106, j * 120 + 116, '#232638', 2, v='#14161E')
    _arch(c, 960, 960, 760, 940, '#2A1A14', '#0A0606')
    rect(c, 620, 200, 1300, 960, '#4A2E1A', 6)
    if open_k > 0:
        ow = 680 * open_k; c.drawRect(skia.Rect(960 - ow / 2, 200, 960 + ow / 2, 960), fp('#FFB860', 220 * min(1, open_k * 2)))
        c.drawRect(skia.Rect(960 - ow / 2 - 60, 200, 960 + ow / 2 + 60, 960), fp('#FFB860', 90, blur=40))
    else:
        c.drawLine(960, 200, 960, 960, ink(5))
        for yy in (340, 600, 840): rect(c, 640, yy, 1280, yy + 26, '#2A2A30', 3)
    for k in range(3): rect(c, 520 - k * 60, 960 + k * 40, 1400 + k * 60, 1000 + k * 40, '#3A3A48', 4)
    jaala(c, 580, 30, .9, 1); jaala(c, 1340, 30, .9, -1)
    if rain_a: rain(c, t, rain_a, 130)
    if flash_t is not None: bijli(c, t, flash_t, bolt=False)

def jhiri(c, t, inner, w=150, x=960):
    """'peeking through the crack': inner(c, t) seen through a narrow vertical slit, the rest of the frame dark wood"""
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#140A06'))
    for k in range(16): c.drawLine(k * 130, 0, k * 130 + 20, 1080, ink(3, '#2A1A0E', 180))
    c.save(); p = skia.Path(); p.moveTo(x - w / 2, 0); p.lineTo(x + w / 2, 0); p.lineTo(x + w / 2 + 30, 1080); p.lineTo(x - w / 2 + 10, 1080); p.close()
    c.clipPath(p, doAntiAlias=True); inner(c, t); c.restore()
    c.drawPath(p, ink(8, '#0A0503'))

def thali(c, x, y, s=1.0, full=True, t=0.0):
    """steel plate with roti, dal and aloo sabzi"""
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -150, -46, 150, 46, '#C8CED6', 5); oval(c, -126, -36, 126, 36, '#DDE2E8', 2)
    if full:
        oval(c, -110, -26, -10, 20, '#F2D7A0', 3); c.drawCircle(-70, -6, 6, fp('#B8864A'))
        oval(c, 0, -30, 70, 0, '#B8BEC6', 3); oval(c, 6, -28, 64, -6, '#E8B83A', 0)
        oval(c, 40, 0, 120, 30, '#B8BEC6', 3); oval(c, 46, 2, 114, 26, '#C8862E', 0)
        for k in range(3): c.drawLine(-20 + k * 20, -40 - 10 * math.sin(t * 2 + k), -14 + k * 20, -90 - 14 * math.sin(t * 2 + k), ink(3, '#E8E8F0', 90))
    c.restore()

def kursi(c, x, y, s=1.0):
    """old wooden chair (empty); x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -90, -560, -64, 0, '#4A2A16', 4); rect(c, 64, -560, 90, 0, '#4A2A16', 4)
    rect(c, -90, -560, 90, -520, '#5A3420', 4, r=8); rect(c, -90, -420, 90, -390, '#5A3420', 4)
    rect(c, -110, -260, 110, -230, '#5A3420', 4, r=6); rect(c, -100, -230, -78, 0, '#4A2A16', 4)
    c.restore()

def khana_kamra(c, t=0.0, lamp=1.0, plates=2):
    """dining room: low table with two thalis, an empty chair, a window with rain and lightning"""
    _grad(c, '#2A1E22', '#160E12', 0, 1080)
    rect(c, 1260, 160, 1700, 600, '#0A0E1C', 7, r=10)
    c.save(); c.clipRect(skia.Rect(1264, 164, 1696, 596)); rain(c, t, 170, 50); c.restore()
    c.drawLine(1480, 160, 1480, 600, ink(7, '#3A2A1A')); c.drawLine(1260, 380, 1700, 380, ink(7, '#3A2A1A'))
    rect(c, 0, 860, 1920, 1080, '#22181C', 0)
    kursi(c, 1500, 900, 1.0)
    rect(c, 360, 780, 1660, 830, '#5A3420', 5, r=8); rect(c, 400, 830, 440, 960, '#4A2A16', 4); rect(c, 1580, 830, 1620, 960, '#4A2A16', 4)
    thali(c, 700, 770, 1.0, t=t)
    if plates > 1: thali(c, 1400, 770, 1.0, t=t)
    lalten(c, 1040, 780, .7, t)
    jaala(c, 0, 0, 1.0, 1)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#05030A', 255 * min(.8, (1 - lamp) * .7 + .2 * (1 - flicker(t)))))

def seedhi_andhera(c, t=0.0, lamp=1.0, doll_turn=0.0, doll_glow=0.0, doll=True):
    """the dark staircase with a moonlit window and the doll sitting on a step"""
    _grad(c, '#1E1820', '#0E0A10', 0, 1080)
    rect(c, 1300, 120, 1620, 480, '#1A2440', 6, r=150); c.drawRect(skia.Rect(1306, 126, 1614, 474), fp('#8AA0D0', 60, blur=20))
    c.drawLine(1460, 120, 1460, 480, ink(6, '#2A1A1A'))
    for k in range(9):
        x0 = 200 + k * 150; y0 = 1000 - k * 95
        rect(c, x0, y0, x0 + 460, y0 + 95, '#3A2A26' if k % 2 else '#32241F', 4)
    for k in range(9): c.drawLine(260 + k * 150, 990 - k * 95, 260 + k * 150, 820 - k * 95, ink(8, '#5A3A26'))
    c.drawLine(260, 820, 1460, -40, ink(14, '#6A4A2A'))
    if doll: gudiya(c, 860, 1000 - 4 * 95, .9, t, doll_turn, doll_glow)
    jaala(c, 0, 0, 1.2, 1)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#05030A', 255 * min(.8, (1 - lamp) * .7 + .25 * (1 - flicker(t)))))

def kalai_ghadi(c, t=0.0, h=3 + 33 / 60, bus_bg=True):
    """close-up: a wrist watch stopped at 3:33 (inside the bus in the morning)"""
    if bus_bg:
        _grad(c, '#E8D8B8', '#C8A880', 0, 1080)
        for k in range(3): rect(c, 100 + k * 620, 120, 560 + k * 620, 520, '#BFE0F0', 6, r=20)
    else: _grad(c, '#1A1420', '#0A080E', 0, 1080)
    p = skia.Path(); p.moveTo(-100, 640); p.cubicTo(400, 560, 1200, 560, 2020, 680); p.lineTo(2020, 1020); p.cubicTo(1200, 920, 400, 920, -100, 1000); p.close()
    shape(c, p, SKIN, 6); c.drawPath(p, fp(SKIN_D, 60))
    rect(c, 820, 560, 1100, 1000, '#3A2A22', 5, r=20)
    circ(c, 960, 780, 150, '#C8C8D0', 7); circ(c, 960, 780, 126, '#F4F0E8', 4)
    for k in range(12): a = k * math.pi / 6; c.drawLine(960 + 100 * math.sin(a), 780 - 100 * math.cos(a), 960 + 116 * math.sin(a), 780 - 116 * math.cos(a), ink(5))
    a = (h % 12) * math.pi / 6; c.drawLine(960, 780, 960 + 60 * math.sin(a), 780 - 60 * math.cos(a), ink(11))
    m = (h % 1) * 2 * math.pi; c.drawLine(960, 780, 960 + 96 * math.sin(m), 780 - 96 * math.cos(m), ink(6))
    circ(c, 960, 780, 10, INK, .1); c.drawLine(900, 700, 1010, 830, ink(2.5, '#9A9AA0', 160))

def thaila(c, x, y, s=1.0):
    """shoulder bag; x,y = bag centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -60, -40, 60, 50, '#7A5A3A', 4, r=12); rect(c, -60, -40, 60, -6, '#6A4A2A', 3, r=10); c.restore()

def torch(c, x, y, s=1.0, on=True, ang=0.0, beam=700):
    """hand torch with a beam (ang in radians, 0 = to the right)"""
    if on:
        p = skia.Path(); p.moveTo(x, y); p.lineTo(x + beam * math.cos(ang - .22), y + beam * math.sin(ang - .22)); p.lineTo(x + beam * math.cos(ang + .22), y + beam * math.sin(ang + .22)); p.close()
        c.drawPath(p, fp('#FFF4C8', 70, blur=16))
    c.save(); c.translate(x, y); c.rotate(math.degrees(ang)); c.scale(s, s); rect(c, -70, -12, 0, 12, '#2A2A30', 3, r=4); rect(c, -6, -18, 12, 18, '#5A5A62', 3, r=4); c.restore()

def dhuan(c, t, t0, x, y, dur=2.0, r=400, col='#A8B4BC'):
    """a puff of smoke spreading out and fading (the chudail dissolving)"""
    k = (t - t0) / dur
    if not 0 <= k <= 1: return
    rr = random.Random(11)
    for j in range(22):
        ang = rr.uniform(0, 6.28); d = r * k * rr.uniform(.3, 1)
        c.drawCircle(x + d * math.cos(ang), y + d * math.sin(ang) * .8 - 200 * k, (60 + 120 * k) * rr.uniform(.6, 1.2), fp(col, 200 * (1 - k), blur=24))

def subah_kiran(c, t, k=1.0, x=960, y=-100):
    """golden god-rays of the first morning light"""
    for j in range(7):
        a0 = math.radians(50 + j * 12); p = skia.Path(); p.moveTo(x, y)
        p.lineTo(x + 2200 * math.cos(a0), y + 2200 * math.sin(a0)); p.lineTo(x + 2200 * math.cos(a0 + .08), y + 2200 * math.sin(a0 + .08)); p.close()
        c.drawPath(p, fp('#FFE0A0', 90 * k, blur=18))

TT = dict(_c('#1C1C26'), skin=SKIN2, skin_d=SKIN2_D, hair='slick', hair_col='#1E1610', moustache=True, shirt='#F4F4F0', tie='#1C1C26')

def train_bahar(c, t, mode='night', speed=1.0, x0=0, x1=1920):
    """what the train window shows: night trees/poles scrolling (mode night), a dark platform (station) or dawn fields"""
    if mode == 'dawn': _grad(c, '#F2B878', '#F8E2B8', 0, 1080)
    else: _grad(c, '#04060E', '#141C30', 0, 1080)
    if mode != 'station':
        off = t * 900 * speed
        for k in range(14):
            x = (k * 260 - off) % 2340 - 210
            col = '#0A100E' if mode == 'night' else '#6A8A4A'
            poly(c, [(x - 90, 760), (x, 380 + (k * 53) % 140), (x + 90, 760)], col, 0)
        for k in range(6):
            x = (k * 420 - off * 1.6) % 2520 - 300; c.drawLine(x, 300, x, 1080, ink(12, '#050608' if mode == 'night' else '#4A3A2A'))
        rect(c, 0, 740, 1920, 1080, '#0A0C10' if mode == 'night' else '#8AA05A', 0)
    _stars(c, t, 20, 300) if mode == 'night' else None

def train_dibba(c, t, mode='night', speed=1.0, light=1.0, cx=650, shake=1.0):
    """inside an empty old train compartment (made for the Short's 600 px window): green walls, a window at cx,
    a flickering tube light, benches facing each other at cx-230 / cx+230 (seated actors: y = GS-40, then bench_front)."""
    sy = 3 * math.sin(t * 22) * shake * (speed > 0)
    c.save(); c.translate(0, sy)
    rect(c, -20, -20, 1940, 1100, '#2E4A3E', 0)
    c.save(); c.clipRect(skia.Rect(cx - 130, 250, cx + 130, 600))
    if mode == 'station':
        c.translate(cx, 250); c.scale(.42, .42); c.translate(-cx, -100); bhoolpur(c, t, cx, board=True, fog=.6)
    else: train_bahar(c, t, mode, speed)
    c.restore()
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 130, 250, cx + 130, 600), 22, 22)); c.drawPath(p, ink(12, '#1A2A22'))
    for k in range(4): c.drawLine(cx - 130, 300 + k * 80, cx + 130, 300 + k * 80, ink(4, '#1A2A22', 200))
    rect(c, -20, 880, 1940, 1100, '#3A3A34', 0)
    for side in (-1, 1):
        bx = cx + side * 250
        rect(c, bx - 110, 460, bx + 110, 720, '#5A2A1E', 5, r=14)
        rect(c, bx - 120, 700, bx + 120, 780, '#6A3424', 5, r=12)
        rect(c, bx - 120, 240, bx + 120, 266, '#4A4A44', 4)
    fl = flicker(t, 3, .5) * light
    rect(c, cx - 120, 150, cx + 120, 178, '#F4F8F0' if fl > .6 else '#8A9A90', 3, r=10)
    if fl > .6: c.drawCircle(cx, 170, 200, fp('#E8FFF0', 40, blur=40))
    c.drawRect(skia.Rect(-20, -20, 1940, 1100), fp('#000008', 255 * min(.85, .2 + .5 * (1 - fl))))
    c.restore()

def bench_front(c, t, cx=650, side=-1):
    """the seat edge drawn over a seated actor's legs"""
    bx = cx + side * 250; sy = 3 * math.sin(t * 22)
    rect(c, bx - 120, 770 + sy, bx + 120, 900 + sy, '#3A2016', 5)

def bhoolpur(c, t, cx=650, eyes=1.0, crowd=True, wave=True, fog=1.0, board=True, board_y=160):
    """the station that isn't on any map: dark platform, a dim lamp, the board 'भूलपुर', silent people with green glowing eyes"""
    from doc import text as dtext, SERIF
    _grad(c, '#030409', '#10162A', 0, 1080)
    rect(c, -20, 820, 1940, 1100, '#22222A', 0); c.drawLine(-20, 820, 1940, 820, ink(10, '#E8D85A', 160))
    for x in (cx - 420, cx + 420):
        c.drawLine(x, 820, x, 260, ink(10, '#2A2A30')); c.drawCircle(x, 260, 140, fp('#B8E0A0', 60 * flicker(t, x), blur=40)); circ(c, x, 260, 20, '#D8F0C0', 3)
    if board:
        by = board_y; c.drawLine(cx - 150, by + 140, cx - 150, 820, ink(8, '#2A2A30')); c.drawLine(cx + 150, by + 140, cx + 150, 820, ink(8, '#2A2A30'))
        rect(c, cx - 200, by, cx + 200, by + 140, '#E8D23A', 6, r=6)
        dtext(c, 'भूलपुर', cx, by + 102, 92, SERIF, '#14100A', 'center', 255, wght=700)
    if crowd:
        r = random.Random(7)
        for k in range(7):
            x = cx - 330 + k * 110 + r.uniform(-20, 20); y = 830 + (k % 2) * 20; s = .48 + .05 * (k % 3)
            spec = (OLD_MAN, WOMAN, FARMER, GAON_BABA, WOMAN, SERVANT, OLD_MAN)[k]
            arm = ('down', 'gesture') if wave and (k % 2 == 0) else ('down', 'down')
            def fn(cc, x=x, y=y, s=s, spec=spec, arm=arm): actor(cc, x, y, s, spec, t, face=0, eyes='dot', mouth='flat', arms=arm, phase=k)
            parchhai(c, fn, 255, ox=x, oy=y, blur=1, col=(46, 56, 80))
            if wave and k % 2 == 0:
                hx_, hy_ = hand_xy(x, y, s, 'gesture', 1); c.drawCircle(hx_ + 6 * math.sin(t * 6 + k), hy_, 8, fp('#3A3A44'))
            glow_eyes(c, x, y, s, 0, '#5AFF8A', eyes, t=t, phase=k)
    if fog: _mist(c, t, 820, 40 * fog); _mist(c, t * .6, 980, 30 * fog)

def tikat(c, x, y, s=1.0, t=0.0, glow=0.0):
    """an old yellowed card ticket printed 1975"""
    from doc import text as dtext, SERIF
    if glow: c.drawCircle(x, y, 140 * s, fp('#FFE8A0', 120 * glow, blur=30))
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-8)
    rect(c, -110, -60, 110, 60, '#E8D8A8', 4, r=6); c.drawLine(-110, -24, 110, -24, ink(2.5, '#8A6A3A'))
    dtext(c, 'भूलपुर', 0, -32, 30, SERIF, '#4A3A1A', 'center', 255, wght=700)
    dtext(c, '1975', 0, 40, 52, SERIF, '#8A2A1A', 'center', 255, wght=700)
    c.restore()


# ================================================================== HORROR DAY 2 (2026-12-30): पुराने कुएँ का रहस्य
# A village with 100 houses and not one mirror, every pot covered, an old well with a cut rope; wet footprints; the
# "कुएँ वाली" who wears other people's faces (no reflection, wet hem); a pocket mirror shows her real face. Cartoon, no gore.
NEHA = dict(_c('#2A6A7A'), skin=SKIN, skin_d=SKIN_D, hair='long', hair_col='#1E1610', jama='#3A8A9A', sash='#E8B04A', bindi=True)
NEHA_JAL = dict(NEHA, skin='#A8BEC2', skin_d='#86A0A6', sash='#6A8A7A', jama='#2A5A62')          # the water double
KAKI = dict(DADI_NOSPECS, **_c('#5A2A3A'), jama='#7A3A4A', sash='#3A5A3A', hat_col='#3E6A4A', bindi=True)
KAKI_JAL = dict(KAKI, skin='#A8BEC2', skin_d='#86A0A6', hat_col='#2A4A3E', jama='#3A4A54')
BHOLA = dict(OLD_MAN, **_c('#6A5A44'), dhoti='#D8D0B8', jama='#8A7A5A')
NEHA_MAA = dict(WOMAN, **_c('#8A4A6A'), hat_col='#D8A0B8', jama='#A85A7A', glasses=True)
KAMLA_DULHAN = dict(GIRL, **_c('#B3262A'), jama='#D94F4A', hat='veil', hat_col='#E8343A', bindi=True)
BHOLA_JAWAN = dict(_c('#E8E2D0'), skin=SKIN2, skin_d=SKIN2_D, hair='slick', hair_col='#1E1610', moustache=True, pagdi='#E8A020', dhoti='#F2ECDC', jama='#F2ECDC')
BUS_DRIVER = DRIVER

def geela_haath(c, x, y, s=1.0, ang=-90.0, t=0.0, a=1.0):
    """a pale, wet hand with long thin fingers reaching (x,y = wrist; ang = direction in degrees, -90 = up)"""
    def body(cc):
        cc.save(); cc.translate(x, y); cc.rotate(ang + 90); cc.scale(s, s)
        p = skia.Path(); p.moveTo(-34, 260); p.lineTo(-30, 0); p.lineTo(30, 0); p.lineTo(34, 260); p.close(); shape(cc, p, '#9EB4B8', 4, '#2A3A40')
        oval(cc, -52, -90, 52, 20, '#A8BEC2', 4, v='#2A3A40')
        for k, (fx, L) in enumerate(((-42, 120), (-16, 150), (12, 150), (38, 125))):
            cc.drawLine(fx, -70, fx * 1.25, -70 - L, ink(15, '#2A3A40')); cc.drawLine(fx, -70, fx * 1.25, -70 - L, ink(10, '#A8BEC2'))
            cc.drawLine(fx * 1.25, -70 - L, fx * 1.25 + 4, -70 - L - 16, ink(4, '#1A2428'))
        cc.drawLine(48, -20, 90, -80, ink(15, '#2A3A40')); cc.drawLine(48, -20, 90, -80, ink(10, '#A8BEC2'))
        for k in range(4):
            dy = ((t * 120 + k * 70) % 260)
            circ(cc, -20 + k * 14, 20 + dy, 6, '#BFE0F0', 1.5)
        cc.restore()
    faded(c, a, body)

def geele_nishan(c, pts, t=0.0, k=1.0, s=1.0, a=220):
    """wet bare footprints along a list of points (alternating left/right), the first k (0..1) of them visible"""
    n = len(pts)
    for i, (px, py) in enumerate(pts):
        if i >= n * k: break
        side = -1 if i % 2 else 1
        if i + 1 < n: ang = math.degrees(math.atan2(pts[i + 1][1] - py, pts[i + 1][0] - px))
        else: ang = math.degrees(math.atan2(py - pts[i - 1][1], px - pts[i - 1][0])) if i else 0
        sc = s * (.55 + .45 * (py - 700) / 380) if py > 700 else s * .5
        c.save(); c.translate(px, py + side * 14 * sc); c.rotate(ang + 90); c.scale(sc, sc * .55)
        sh = .7 + .3 * math.sin(t * 3 + i)
        c.drawOval(skia.Rect(-22, -40, 22, 40), fp('#1E3440', a))
        c.drawOval(skia.Rect(-14, -30, 6, 10), fp('#9AD0E8', 90 * sh))
        for j in range(5): c.drawCircle(-16 + j * 8, -50 - (3 - abs(j - 1.5)) * 3, 6, fp('#1E3440', a))
        c.restore()

def purana_kuan(c, x, y, s=1.0, t=0.0, lid=0.0, bells=False, glow=0.0, moon=0.0, rope=True, night=True):
    """the old village well: dark stones + moss, a broken wooden frame with a CUT rope; lid 0 = the round stone lid leans
    against it, 1 = the lid sits on top (bells = bells tied on it); glow = green light from inside. x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow: c.drawCircle(0, -200, 420, fp('#5AFF9A', 70 * glow, blur=80))
    for sx in (-1, 1):
        rect(c, sx * 170 - 14, -470, sx * 170 + 14, -170, '#4A3622', 4)
    p = skia.Path(); p.moveTo(-200, -480); p.lineTo(60, -470); p.lineTo(110, -500); p.lineTo(200, -476); p.lineTo(200, -450); p.lineTo(-200, -452); p.close(); shape(c, p, '#4A3622', 4)
    circ(c, 0, -440, 24, '#5A5A60', 4)
    if rope:
        rp = skia.Path(); rp.moveTo(0, -416); rp.quadTo(8 * math.sin(t * 1.3), -330, 4 * math.sin(t * 1.3), -300); c.drawPath(rp, ink(5, '#8A6A3A'))
        for k in range(3): c.drawLine(4 * math.sin(t * 1.3), -300, -10 + k * 10, -282, ink(2.5, '#8A6A3A'))
    stone = '#5A5650' if night else '#8A8478'
    rect(c, -200, -180, 200, 0, stone, 5, r=12)
    for row in range(4):
        yy = -180 + row * 45; off = 50 if row % 2 else 0
        c.drawLine(-200, yy, 200, yy, ink(2.5, INK, 110))
        for k in range(5): c.drawLine(-200 + off + k * 100, yy, -200 + off + k * 100, yy + 45, ink(2.5, INK, 110))
    for (mx, my, r) in ((-150, -20, 34), (-60, -150, 24), (120, -60, 30), (170, -160, 20)): c.drawCircle(mx, my, r, fp('#3E5A34', 200))
    oval(c, -200, -205, 200, -155, '#1A1A22' if lid < .99 else stone, 5)
    if moon: c.drawOval(skia.Rect(-40, -195, 40, -168), fp('#FFF6C8', 230 * moon)); c.drawCircle(0, -182, 60, fp('#FFF6C8', 90 * moon, blur=20))
    if glow: c.drawOval(skia.Rect(-180, -200, 180, -160), fp('#7AFFB0', 160 * glow, blur=6))
    if lid > 0:
        ly = lerp(-60, -200, lid); lx = lerp(260, 0, lid)
        if lid < .99:
            c.save(); c.translate(lx, ly + 60 * (1 - lid)); c.rotate(70 * (1 - lid)); oval(c, -190, -30, 190, 30, '#6A665E', 5); c.restore()
        else:
            oval(c, -210, -235, 210, -170, '#6A665E', 5); oval(c, -150, -222, 150, -186, '#7A766E', 2)
            if bells:
                for k in range(5):
                    bx = -160 + k * 80; sw = 6 * math.sin(t * 4 + k)
                    c.drawLine(bx, -200, bx + sw, -140, ink(2.5, '#D8C08A'))
                    poly(c, [(bx + sw - 14, -120), (bx + sw - 9, -146), (bx + sw + 9, -146), (bx + sw + 14, -120)], '#E8C040', 2.5)
    elif rope is not None:                       # the heavy round stone lid lying flat on the ground beside the well
        oval(c, 200, -40, 520, 26, '#4A4640', 5); oval(c, 200, -56, 520, 10, '#6A665E', 5); oval(c, 270, -40, 450, -6, '#7A766E', 2)
    c.restore()

def _hut_n(c, x, y, s, lit=False, cloth=True, door=True, col='#7A5A40'):
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -150, -230, 150, 0, col, 5); poly(c, [(-185, -220), (0, -360), (185, -220)], '#5A4028', 5)
    if door: rect(c, -40, -150, 40, 0, '#2A1A10', 4)
    rect(c, 70, -170, 130, -110, '#FFD27A' if lit else '#141418', 3)
    if lit: c.drawCircle(100, -140, 70, fp('#FFB040', 60, blur=20))
    if cloth:                                    # a covered matka at the door
        poly(c, [(-120, 0), (-128, -40), (-110, -76), (-70, -76), (-52, -40), (-60, 0)], '#9A5A36', 3)
        oval(c, -126, -96, -54, -70, '#D8D0C0', 3)
    c.restore()

def dhundhpur(c, t=0.0, mode='night', well=True, well_x=980, well_s=1.0, prints=0.0, path='peepal', lid=0.0, bells=False,
              glow=0.0, moon_sky=True, moon_well=0.0, fog=1.0, lit=True):
    """the village square of धुंधपुर: huts with covered pots (no mirrors anywhere), a peepal at the left, the old well in the
    middle. mode 'eve' | 'night' | 'amavas' (no moon, darker) | 'dawn' | 'day'. prints 0..1 wet footprints from the well along
    path 'peepal' (to the tree) | 'lane' (to the right, towards Kaki's door) | 'kaki'"""
    if mode == 'day': _grad(c, '#9AD0E8', '#F2EAD0', 0, 760)
    elif mode == 'dawn': _grad(c, '#F2A86A', '#FBE6B8', 0, 760); c.drawCircle(1500, 640, 200, fp('#FFE08A', 160, blur=50))
    elif mode == 'eve': _grad(c, '#3A2A4A', '#D8805A', 0, 760); circ(c, 1500, 600, 80, '#FFB86A', 3)
    else:
        _grad(c, '#02030A' if mode == 'amavas' else NIGHT_TOP, '#141C30', 0, 760); _stars(c, t, 40, 400)
        if mode == 'night' and moon_sky: _moon(c, 1650, 150)
    dark = mode in ('night', 'amavas')
    for i, (hx, hy, hs) in enumerate(((150, 760, .9), (560, 720, .7), (1380, 720, .7), (1780, 760, .9), (980, 680, .5))):
        _hut_n(c, hx, hy, hs, lit=dark and lit and i in (1, 3), col='#4A3A30' if dark else '#B88A5A')
    rect(c, 0, 760, 1920, 1080, '#2A2A26' if dark else '#B8986A', 0); c.drawLine(0, 760, 1920, 760, ink(4))
    # peepal (bare-ish at night)
    c.save(); c.translate(330, 1000); rect(c, -40, -520, 40, 0, '#3A2A1A' if dark else '#6A4A2A', 5)
    for (cx, cy, r) in ((-170, -540, 160), (170, -550, 160), (0, -700, 190), (-60, -480, 120), (90, -470, 120)):
        circ(c, cx, cy, r, '#1A2E22' if dark else '#4E8E44', 5)
    c.restore()
    if prints > 0:
        if path == 'peepal': pts = [(lerp(well_x - 120, 420, j / 13), 1000 + 30 * math.sin(j * .7)) for j in range(14)]
        else: pts = [(lerp(well_x + 160, 1840, j / 13), 1000 - 10 * j + 30 * math.sin(j * .7)) for j in range(14)]
        geele_nishan(c, pts, t, prints, 1.1, 200 if dark else 150)
    if well: purana_kuan(c, well_x, 990, well_s, t, lid=lid, bells=bells, glow=glow, moon=moon_well, night=dark)
    if fog and dark: _mist(c, t, 900, 40 * fog); _mist(c, t * .7 + 30, 1000, 30 * fog)
    if dark: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#05060E', 110 if mode == 'amavas' else 60))
    if mode == 'dawn': c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#FFB860', 40))

def kaki_ghar(c, t=0.0, lamp=1.0, mode='night', niche=True, window=True):
    """inside Kaki's mud house: covered matkas, a pale square on the wall where a mirror used to hang (2 nails), a charpai,
    a small window (night / day), the lantern"""
    day = mode == 'day'
    _grad(c, '#8A6A4A' if day else '#3A2A22', '#6A5038' if day else '#1E1612', 0, 880)
    rect(c, 0, 860, 1920, 1080, '#7A5A3A' if day else '#2A1E16', 0); c.drawLine(0, 860, 1920, 860, ink(4))
    if window:
        rect(c, 1360, 260, 1660, 520, '#BFE0F0' if day else '#0A0E1C', 6, r=6)
        if not day: _moon(c, 1560, 330) if False else c.drawCircle(1560, 330, 30, fp('#F4F0DC', 200))
        c.drawLine(1510, 260, 1510, 520, ink(5, '#3A2A1A')); c.drawLine(1360, 390, 1660, 390, ink(5, '#3A2A1A'))
    if niche:
        rect(c, 520, 250, 760, 470, '#A88A6A' if day else '#4A3A2E', 0, r=4)
        for nx in (560, 720): circ(c, nx, 262, 6, '#2A2A2A', 2)
        c.drawLine(560, 262, 640, 230, ink(2, '#5A4A3A')); c.drawLine(720, 262, 640, 230, ink(2, '#5A4A3A'))
    for k, mx in enumerate((200, 330, 1800)):
        poly(c, [(mx - 70, 880), (mx - 85, 820), (mx - 60, 760), (mx + 60, 760), (mx + 85, 820), (mx + 70, 880)], '#9A5A36', 4)
        oval(c, mx - 80, 740, mx + 80, 780, '#D8D0C0', 4); c.drawLine(mx - 70, 766, mx + 70, 766, ink(3, '#B8402A'))
    khaat(c, 1050, 980, 1.0)
    if lamp: lalten(c, 880, 870, .6, t, lit=lamp)
    if not day: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#05030A', 255 * .22 * (1 - flicker(t)) + 40 * (1 - lamp)))

def aaina(c, x, y, s=1.0, t=0.0, spec=None, face_kw=None, real=False, glow=0.0, crack=False):
    """Neha's mother's small round pocket mirror (open, brass case); inside: spec's face (or the कुएँ वाली's real face if real)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow: c.drawCircle(0, 0, 260, fp('#E8F4FF', 120 * glow, blur=50))
    circ(c, 0, 0, 150, '#C9A227', 6); circ(c, 0, 0, 128, '#D8E4EC', 4)
    c.save(); c.clipPath(skia.Path().addCircle(0, 0, 124), doAntiAlias=True)
    _grad(c, '#B8C8D4', '#7A8A98', -130, 130)
    if real: bina_chehra(c, 0, 40, .55, t)
    elif spec: actor(c, 0, 0 + 419 * .55 + 10, .55, spec, t, bob=0, **(face_kw or {}))
    c.drawLine(-90, -60, -30, -110, ink(10, '#FFFFFF', 90)); c.drawLine(-100, -20, -60, -50, ink(6, '#FFFFFF', 70))
    if crack:
        for a_ in (20, 80, 150, 230, 300): c.drawLine(10, -10, 10 + 140 * math.cos(math.radians(a_)), -10 + 140 * math.sin(math.radians(a_)), ink(3, '#FFFFFF', 180))
    c.restore()
    c.restore()

def bina_chehra(c, x, y, s=1.0, t=0.0, a=1.0, scream=False):
    """the कुएँ वाली's real face: a white, wet, eyeless face (dark hollows), dripping wet hair. x,y = chin"""
    def body(cc):
        cc.save(); cc.translate(x, y); cc.scale(s, s)
        hb = skia.Path(); hb.moveTo(-170, -380); hb.cubicTo(-260, -200, -250, 40, -220, 220); hb.lineTo(220, 220); hb.cubicTo(250, 40, 260, -200, 170, -380)
        hb.quadTo(0, -470, -170, -380); hb.close(); shape(cc, hb, '#06080A', 4, '#000000')
        fc = skia.Path(); fc.addOval(skia.Rect(-130, -360, 130, 10)); shape(cc, fc, '#E4ECEC', 4)
        for ex in (-50, 50):
            cc.drawOval(skia.Rect(ex - 34, -230, ex + 34, -170), fp('#0A0E12')); cc.drawCircle(ex, -200, 44, fp('#0A0E12', 120, blur=14))
        if scream:
            cc.drawOval(skia.Rect(-40, -120, 40, -10), fp('#0A0E12'))
        else:
            m = skia.Path(); m.moveTo(-40, -70); m.quadTo(0, -60, 40, -74); cc.drawPath(m, ink(5, '#1A2024'))
        for sx in (-1, 1):
            st = skia.Path(); st.moveTo(sx * 20, -370); st.cubicTo(sx * 110, -350, sx * 140, -200, sx * 120, 60); st.lineTo(sx * 160, 60); st.cubicTo(sx * 180, -200, sx * 150, -360, sx * 20, -370); st.close()
            shape(cc, st, '#06080A', 3, '#000000')
        for k in range(6):
            dy = ((t * 90 + k * 50) % 200)
            circ(cc, -120 + k * 48, -10 + dy, 7, '#BFE0F0', 1.5)
        cc.restore()
    faded(c, a, body)

def kuan_jhaank2(c, t=0.0, spec=None, smile=0.0, glow=0.0, hand=0.0, moon=0.0, ripple=0.0, empty=False, real=False, dark=1.0):
    """looking DOWN into the old well at night: dark stone rings to a round black-green water mirror. spec = the reflected face
    (it may smile when the real person doesn't: smile 0..1, glow = green eyes); hand 0..1 = a wet hand rising out of the water"""
    _grad(c, '#0A0C10', '#1A1E24', 0, 1080)
    for k in range(7):
        r = 900 - k * 85; circ(c, 960, 540, r, ('#3A3A36', '#2E2E2A')[k % 2], 4)
        for a_ in range(0, 360, 30):
            ang = math.radians(a_ + k * 15); c.drawLine(960 + (r - 85) * math.cos(ang), 540 + (r - 85) * math.sin(ang), 960 + r * math.cos(ang), 540 + r * math.sin(ang), ink(2, INK, 90))
    for (mx, my) in ((640, 300), (1300, 760), (700, 820), (1250, 260)): c.drawCircle(mx, my, 40, fp('#2E4A2A', 180))
    wr = 380
    circ(c, 960, 540, wr, '#0E2A2A', 6)
    c.save(); c.clipPath(skia.Path().addCircle(960, 540, wr - 4), doAntiAlias=True)
    _grad(c, '#12343A', '#06181C', 160, 920)
    if moon: c.drawCircle(1100, 360, 70, fp('#FFF6C8', 230 * moon)); c.drawCircle(1100, 360, 130, fp('#FFF6C8', 80 * moon, blur=30))
    wob = 5 * math.sin(t * 2.3) + ripple * 25 * math.sin(t * 9)
    if spec and not empty:
        c.save(); c.translate(wob, 0)
        mouth = 'smile' if smile > .5 else 'flat'
        actor(c, 960, 540 + 419 * 1.5 + 40, 1.5, spec, t, bob=0, eyes='dot' if glow < .3 else 'half', mouth=mouth)
        if smile > .5:
            m = skia.Path(); m.moveTo(960 - 60, 540 + 60); m.quadTo(960, 540 + 110 + 30 * smile, 960 + 60, 540 + 60); c.drawPath(m, ink(7, '#1A0A10'))
        if glow: glow_eyes(c, 960, 540 + 419 * 1.5 + 40, 1.5, 0, '#5AFF8A', glow, bob=0)
        c.restore()
    if real: bina_chehra(c, 960 + wob, 820, 1.0, t)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#2A6A6A', 50))
    for k in range(3):
        rr = ((t * .4 + k / 3) % 1) * wr; c.drawCircle(960, 540, rr, ink(3, '#BFF0E8', int(110 * (1 - rr / wr))))
    c.restore()
    if hand > 0:
        geela_haath(c, 960 + 300, lerp(980, 560, ease(hand)), 1.6, -70, t)
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#000000', 60 * dark * (1 - flicker(t, 2))))

def parat(c, t=0.0, kaki_hand=True, ripple=0.0, shock=0.0):
    """close-up from above: the brass परात full of water. Neha's face is reflected on the left; on the right, where Kaki leans
    over (her hand on the rim), the water shows NOTHING"""
    _grad(c, '#7A5A3A', '#5A4028', 0, 1080)
    circ(c, 960, 560, 520, '#C9A227', 7); circ(c, 960, 560, 470, '#B8901E', 4)
    c.save(); c.clipPath(skia.Path().addCircle(960, 560, 466), doAntiAlias=True)
    _grad(c, '#8AB4C8', '#5A88A0', 100, 1020)
    wob = 4 * math.sin(t * 2) + ripple * 20 * math.sin(t * 8)
    c.save(); c.translate(wob, 0); actor(c, 700, 560 + 419 * 1.1 + 30, 1.1, NEHA, t, bob=0, face=.3, eyes='wide' if shock > .5 else 'dot', mouth='o' if shock > .5 else 'flat'); c.restore()
    for k in range(3):
        rr = ((t * .35 + k / 3) % 1) * 300; c.drawCircle(1230, 560, rr, ink(3, '#E8FAFF', int(120 * (1 - rr / 300))))
    c.drawLine(560, 260, 760, 180, ink(12, '#FFFFFF', 60))
    c.restore()
    if kaki_hand:
        hx, hy = 1440, 330
        p = skia.Path(); p.moveTo(1920, 140); p.quadTo(1660, 220, hx + 40, hy); c.drawPath(p, ink(70, KAKI['jama'])); c.drawPath(p, ink(4, INK))
        oval(c, hx - 50, hy - 36, hx + 60, hy + 40, KAKI['skin'], 4)
        for j in range(4): c.drawLine(hx - 40 + j * 22, hy + 20, hx - 50 + j * 22, hy + 70, ink(14, KAKI['skin'])); c.drawLine(hx - 40 + j * 22, hy + 20, hx - 50 + j * 22, hy + 70, ink(2, INK, 120))
        for k in range(3):
            dy = ((t * 80 + k * 40) % 120); circ(c, 1560 + k * 30, 200 + dy, 7, '#BFE0F0', 1.5)

def kalai_nishan(c, t=0.0, k=1.0):
    """close-up: Neha's wrist on the pillow with a cold, wet, blue-grey handprint (fingers) around it"""
    _grad(c, '#3A2E2A', '#1E1814', 0, 1080)
    oval(c, 200, 600, 1800, 1150, '#D8D0C0', 5)
    p = skia.Path(); p.moveTo(-40, 520); p.lineTo(1300, 600); p.lineTo(1300, 820); p.lineTo(-40, 860); p.close(); shape(c, p, NEHA['jama'], 5)
    rect(c, 1260, 560, 1700, 840, SKIN, 5, r=110)
    for j in range(4): oval(c, 1640, 560 + j * 66, 1820, 620 + j * 66, SKIN, 4)
    if k > 0:
        for j in range(4): c.drawRoundRect(skia.Rect(1340 + j * 70, 540, 1376 + j * 70, 860), 18, 18, fp('#4A7A9A', 150 * k))
        c.drawRoundRect(skia.Rect(1330, 760, 1600, 830), 30, 30, fp('#4A7A9A', 120 * k))
        for j in range(5):
            dy = ((t * 50 + j * 30) % 140); circ(c, 1360 + j * 60, 860 + dy, 8, '#BFE0F0', 1.5)

def bus_khidki(c, t=0.0, mode='day'):
    """inside a moving bus: a window with fields/trees sliding past, a seat back in front"""
    _grad(c, '#3A4A5A', '#24303C', 0, 1080)
    rect(c, 300, 140, 1620, 700, '#9AD0E8' if mode == 'day' else '#1A2A3A', 8, r=30)
    c.save(); c.clipRect(skia.Rect(306, 146, 1614, 694))
    _grad(c, '#9AD0E8', '#E8F0D8', 146, 600); rect(c, 300, 560, 1620, 700, '#7AB45A', 0)
    for k in range(6):
        tx = (1700 - (t * 260 + k * 320) % 1800)
        rect(c, tx - 14, 380, tx + 14, 580, '#6A4A2A', 3); circ(c, tx, 360, 80, '#3E8A44', 4)
    c.restore()
    c.drawLine(960, 140, 960, 700, ink(10, '#5A6A7A'))
    rect(c, 0, 760, 1920, 1080, '#7A2A2A', 6, r=40)

def neha_haath_aaina(c, t, x=960, y=620, s=1.6, **kw):
    """Neha's hand holding the open pocket mirror up (insert)"""
    p = skia.Path(); p.moveTo(x + 600, 1200); p.quadTo(x + 300, y + 400, x + 40, y + 150 * s / 1.6); c.drawPath(p, ink(110, NEHA['jama'])); c.drawPath(p, ink(5, INK))
    oval(c, x - 40, y + 90 * s / 1.6, x + 120, y + 230 * s / 1.6, SKIN, 5)
    aaina(c, x, y, s, t, **kw)

# ---- Short 2026-12-30 "खिड़की वाली गुड़िया": Riya's room with the window, the kabadi shop (shorts coordinates around cx)
RIYA = dict(_c('#6A3A8A'), skin=SKIN, skin_d=SKIN_D, hair='long', hair_col='#1E1610', jama='#8A5AAA', sash='#F2A0C8', bindi=True)
KABADI = dict(OLD_MAN, **_c('#7A6A4A'), dhoti='#E0D8C4', topi='#F2EEE4', glasses=True)

def gudiya_wink(c, x, y, s=1.0, t=0.0, k=1.0):
    """gudiya(..., turn=1) plus her right eye closing in a wink (k 0..1)"""
    gudiya(c, x, y, s, t, 1.0)
    if k <= 0: return
    ex, ey = x + 22 * s, y - 175 * s + 8 * s
    c.drawCircle(ex, ey, 16 * s * k, fp('#EAD2B4'))
    p = skia.Path(); p.moveTo(ex - 14 * s, ey); p.quadTo(ex, ey + 9 * s, ex + 14 * s, ey); c.drawPath(p, ink(3 * s, '#1A1A1E'))

def riya_kamra(c, t=0.0, cx=650, mode='night', doll=True, turn=0.0, wall=False, glow=0.0, blue=0.0, outside=None, shake=0.0, chair=True):
    """Riya's small room: a window on the LEFT (cx-150), a chair on the right (cx+140) with the old doll on it.
    turn: doll looks 0 = at the window, 1 = at the viewer; wall=True: turned towards the wall (right). outside(c, t) draws in the window"""
    night = mode == 'night'
    _grad(c, '#2A2236' if night else '#E8D8C0', '#120E18' if night else '#C8B494', 0, 1080)
    rect(c, 0, 830, 1920, 1080, '#1E1820' if night else '#9A7A5A', 0); c.drawLine(0, 830, 1920, 830, ink(4))
    wx0, wy0, wx1, wy1 = cx - 280, 270, cx - 40, 560
    jx = 6 * math.sin(t * 50) * shake
    rect(c, wx0 - 16 + jx, wy0 - 16, wx1 + 16 + jx, wy1 + 16, '#4A3424', 6, r=6)
    rect(c, wx0 + jx, wy0, wx1 + jx, wy1, '#0A1020' if night else '#A8D8F0', 4)
    c.save(); c.clipRect(skia.Rect(wx0 + jx, wy0, wx1 + jx, wy1))
    if night:
        _stars(c, t, 12, wy1); c.drawCircle(wx0 + 60, wy0 + 60, 26, fp('#F4F0DC', 180))
    else:
        circ(c, wx1 - 60, wy0 + 70, 34, '#FFE08A', 3)
    if outside: outside(c, t)
    c.restore()
    c.drawLine((wx0 + wx1) / 2 + jx, wy0, (wx0 + wx1) / 2 + jx, wy1, ink(6, '#4A3424')); c.drawLine(wx0 + jx, (wy0 + wy1) / 2, wx1 + jx, (wy0 + wy1) / 2, ink(6, '#4A3424'))
    if chair:
        x = cx + 150
        rect(c, x - 70, 560, x + 70, 600, '#6A4428', 4); rect(c, x - 70, 380, x - 50, 600, '#6A4428', 4); rect(c, x + 50, 380, x + 70, 600, '#6A4428', 4)
        rect(c, x - 70, 380, x + 70, 400, '#6A4428', 4)
        for xx in (x - 62, x + 62): c.drawLine(xx, 600, xx, 830, ink(12, '#4A2E18'))
        if doll:
            c.save()
            if wall: c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0)
            gudiya(c, x, 570, 1.05, t, turn, glow)
            c.restore()
            if blue:
                for ex in (-22, 22): c.drawCircle(x + (ex + 26 * (turn - 1)) * 1.05, 570 - 175 * 1.05 + 8 * 1.05, 34 * blue, fp('#5AB4FF', 230 * blue, blur=10))
                c.drawCircle(x, 420, 200 * blue, fp('#5AB4FF', 50 * blue, blur=40))
    if night: c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#05030A', 50))

def kabadi_dukaan(c, t=0.0, cx=650, doll=True):
    """the junk shop (कबाड़ी की दुकान) by day: shelves of old things, a cycle wheel, pots, a lamp, the doll on the shelf"""
    _grad(c, '#E8C890', '#C8A060', 0, 1080)
    rect(c, 0, 830, 1920, 1080, '#8A6A42', 0); c.drawLine(0, 830, 1920, 830, ink(4))
    for k, yy in enumerate((330, 520, 700)):
        rect(c, cx - 300, yy, cx + 300, yy + 18, '#6A4428', 4)
    for (px, py, r) in ((cx - 230, 330, 36), (cx - 120, 330, 30), (cx + 220, 330, 34)):
        poly(c, [(px - r, py), (px - r - 8, py - r), (px - r * .6, py - 2 * r), (px + r * .6, py - 2 * r), (px + r + 8, py - r), (px + r, py)], '#9A5A36', 3)
    circ(c, cx + 60, 450, 60, None, 5) if False else c.drawCircle(cx + 60, 455, 60, ink(8, '#3A3A40'))
    for a_ in range(0, 360, 45): c.drawLine(cx + 60, 455, cx + 60 + 60 * math.cos(math.radians(a_)), 455 + 60 * math.sin(math.radians(a_)), ink(2, '#3A3A40'))
    lalten(c, cx - 200, 520, .45, t, lit=0)
    rect(c, cx + 150, 620, cx + 260, 700, '#5A6A7A', 4, r=6)
    if doll: gudiya(c, cx - 60, 520, .6, t, .5)
    rect(c, cx - 300, 40, cx + 300, 140, '#B3262A', 5, r=8)
    from doc import text as dtext, SERIF
    dtext(c, 'कबाड़ी', cx, 115, 64, SERIF, '#FFF2C8', 'center', 255, wght=700)


# ================================================================ विक्रम-बेताल 3 (2026-12-31): वीरवर, राजा रूपसेन, भाग्य-दीप, भाग्य-परी, पत्थर बनना
ROOPSEN = dict(skin=SKIN, skin_d=SKIN_D, **_c('#2E6E9E'), hair='slick', hair_col='#1E1610', moustache=True,
               crown='#F2C84A', jama='#3A8AC8', sash='#F2C84A', pearls=True)
ROOPSEN_CHADAR = dict(ROOPSEN, **_c('#2A2A3A'), jama='#34344A', sash='#4A4A60', pearls=False)       # in a dark shawl, following secretly
VEERVAR = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#7A3A1A'), hair='slick', hair_col='#1E1610', moustache=True,
               pagdi='#E8602A', pagdi_band='#F2C84A', jama='#D8B070', sash='#7A2A1A', sword=True)
VEERVAR_PAHRA = dict(VEERVAR, spear=True)                                                            # on guard with a spear
DHARMAVATI = dict(skin=SKIN, skin_d=SKIN_D, **_c('#8E3A6E'), hair='long', hair_col='#1E1610', hat='veil', hat_col='#E89AC0',
                  jama='#B84A8A', bindi=True)
SATYAVEER = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#E8902A'), hair='slick', hair_col='#1E1610', pagdi='#E8602A', dhoti='#F4ECD8')
JASOOS = dict(skin=SKIN, skin_d=SKIN_D, **_c('#3A3A4A'), hair='slick', hair_col='#1E1610', moustache=True, pagdi='#2A2A36', jama='#5A5A6A')
BHAGYA_PARI = dict(PARI_GOLD)
BHAGYA_PARI_DIM = dict(GIRL, **_c('#9A9488'), jama='#C8C2B4', sash='#8A8478', bindi=False)          # her light almost gone

def _grey(col):
    if not isinstance(col, str) or not col.startswith('#') or len(col) != 7: return col
    r, g, b = (int(col[i:i + 2], 16) for i in (1, 3, 5)); v = int(.3 * r + .59 * g + .11 * b); v = int(96 + v * .5)
    return f'#{v:02x}{v:02x}{min(255, v + 8):02x}'
def patthar(spec):
    """the same costume, all in grey stone"""
    return {k: _grey(v) for k, v in spec.items()}

def patthar_actor(c, x, y, s, spec, t, k=1.0, cracks=0.0, **kw):
    """actor turning to stone from the feet up: k = 0 normal .. 1 all stone (a golden glow line climbs up);
    cracks 0..1 = the stone breaks open with golden light (when he comes back)."""
    if k > 0: kw['bob'] = 0
    top_y = y + (HEAD_CY - HEAD_R - 110) * s
    if k < 1: actor(c, x, y, s, spec, t, **kw)
    if k > 0:
        cut = y + 30 * s - (y + 30 * s - top_y) * min(1, k)
        c.save(); c.clipRect(skia.Rect(x - 420 * s, cut, x + 420 * s, y + 80 * s))
        kws = dict(kw); kws['talk'] = False
        if k >= 1: kws['eyes'] = 'closed'; kws['mouth'] = kws.get('mouth') or 'flat'
        actor(c, x, y, s, patthar(spec), t, **kws)
        for j in range(6):                                                      # little stone speckles
            r_ = random.Random(j * 7 + 3); px, py = x + r_.uniform(-80, 80) * s, y + r_.uniform(-700, -60) * s
            if py > cut: circ(c, px, py, 6 * s, '#8A8A90', 0.1)
        c.restore()
        if k < 1:
            c.drawRect(skia.Rect(x - 240 * s, cut - 14 * s, x + 240 * s, cut + 14 * s), fp('#FFE08A', 190, blur=14 * s + 3))
            sparkles_around(c, t, x, cut, 220 * s, 40 * s, n=5, col='#FFF4B0', size=12 * s + 4, seed=11)
    if cracks > 0:
        r_ = random.Random(5)
        for j in range(5):
            p = skia.Path(); px, py = x + r_.uniform(-60, 60) * s, y - 40 * s; p.moveTo(px, py)
            for q in range(7): px += r_.uniform(-40, 40) * s; py -= r_.uniform(60, 110) * s * cracks; p.lineTo(px, py)
            c.drawPath(p, ink(14 * s + 2, '#FFE08A', 120 * cracks)); c.drawPath(p, ink(4 * s + 1, '#FFFBE0', 255 * cracks))
        c.drawCircle(x, y - 400 * s, 420 * s, fp('#FFE8A0', 140 * cracks, blur=60))

def bhagya_deep(c, x, y, s=1.0, t=0.0, flame=1.0, gold=0.0, talk=False, eyes='dot', face=True, mouth=None):
    """भाग्य-दीप: a tall brass lamp on a stand with a friendly face on its bowl (it narrates the story).
    x,y = foot of the stand; flame 0 (out) .. 1 normal .. 2 huge; gold 0..1 = golden magic glow."""
    fl = 1 + .12 * math.sin(t * 15) + .06 * math.sin(t * 37)
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -120, -40, 120, 10, '#B8841A', 5, '#6A4A10')                       # base
    poly(c, [(-60, -30), (60, -30), (24, -300), (-24, -300)], '#D8A030', 5)
    for yy in (-120, -210): oval(c, -46, yy - 14, 46, yy + 14, '#F2C84A', 4, '#6A4A10')
    bowl = skia.Path(); bowl.moveTo(-150, -330); bowl.quadTo(-140, -230, 0, -230); bowl.quadTo(140, -230, 150, -330); bowl.close()
    shape(c, bowl, '#F2C84A', 5); oval(c, -150, -350, 150, -310, '#8A5A10', 4)
    if face:                                                                     # its face
        ey = -290
        if eyes == 'closed':
            for ex in (-44, 44): c.drawLine(ex - 14, ey, ex + 14, ey, ink(6))
        else:
            for ex in (-44, 44):
                circ(c, ex, ey, 17 if eyes == 'wide' else 13, '#FFFFFF', 3.4); circ(c, ex + 3, ey + 2, 7, INK, 0.1)
        m = mouth or (('open', 'mid', 'smile', 'mid')[int(t * 9) % 4] if talk else 'smile')
        if m == 'open': oval(c, -16, -262, 16, -238, '#7A2A1A', 3.4)
        elif m == 'o': circ(c, 0, -252, 13, '#7A2A1A', 3.4)
        elif m == 'mid': oval(c, -20, -258, 20, -244, '#7A2A1A', 3.2)
        elif m == 'sad':
            p = skia.Path(); p.moveTo(-22, -244); p.quadTo(0, -266, 22, -244); c.drawPath(p, ink(5))
        else:
            p = skia.Path(); p.moveTo(-24, -260); p.quadTo(0, -236, 24, -260); c.drawPath(p, ink(5))
        for ex in (-70, 70): c.drawCircle(ex, -270, 14, fp('#F28A6A', 120))
    c.restore()
    fx, fy = x, y - 352 * s
    if flame > 0:
        f = flame * fl
        glow_col = '#FFD66A' if gold <= 0 else '#FFE89A'
        c.drawCircle(fx, fy - 80 * s * f, (150 + 260 * gold) * s * max(.4, flame), fp(glow_col, 120 + 100 * gold, blur=50 * s + 10))
        p = skia.Path(); p.moveTo(fx - 40 * s * f, fy); p.cubicTo(fx - 60 * s * f, fy - 90 * s * f, fx, fy - 140 * s * f, fx + 4 * s, fy - 210 * s * f)
        p.cubicTo(fx + 30 * s * f, fy - 140 * s * f, fx + 60 * s * f, fy - 80 * s * f, fx + 40 * s * f, fy); p.close()
        shape(c, p, '#FFD23A' if gold > .3 else '#FFB43A', 3)
        p2 = skia.Path(); p2.moveTo(fx - 18 * s * f, fy - 6 * s); p2.cubicTo(fx - 22 * s * f, fy - 60 * s * f, fx, fy - 90 * s * f, fx + 2 * s, fy - 120 * s * f)
        p2.cubicTo(fx + 16 * s * f, fy - 70 * s * f, fx + 24 * s * f, fy - 40 * s * f, fx + 18 * s * f, fy - 6 * s); p2.close(); c.drawPath(p2, fp('#FFF6C8'))
        if gold > 0: sparkles_around(c, t, fx, fy - 120 * s, 220 * s, 180 * s, n=9, col='#FFF8C8', size=14 * s + 4, seed=9)
    else:
        for k in range(3): c.drawCircle(fx + 10 * math.sin(t * 2 + k) * s, fy - (40 + 50 * k) * s - (t * 30 % 50) * s, (16 + 8 * k) * s, fp('#C8C8D0', 90 - 25 * k, blur=8))

def deep_pahadi(c, t=0.0, mode='night', rain=True, seat=True, lamp_x=1180):
    """the little hill outside Vardhaman with a stone pedestal for the lamp (draw bhagya_deep at (lamp_x, 760) after).
    mode: night (storm) | dawn (pink sky) | gold (sunrise, everything bright)"""
    top, bot = {'night': ('#0C1430', '#2A3458'), 'dawn': ('#3A3A6A', '#E8A08A'), 'gold': ('#F6C86A', '#FFF0C8')}[mode]
    _grad(c, top, bot, 0, 800)
    if mode == 'night': _stars(c, t, 30, 300)
    if mode != 'night': c.drawCircle(400, 760, 260 if mode == 'gold' else 160, fp('#FFE08A', 200 if mode == 'gold' else 120, blur=60))
    for (px, ph, col) in ((150, 300, '#1E2A48'), (700, 220, '#26324E'), (1700, 280, '#1E2A48')):
        poly(c, [(px - 400, 820), (px, 820 - ph), (px + 400, 820)], col if mode == 'night' else ('#6A5A7A' if mode == 'dawn' else '#C8A070'), 0.1)
    for k in range(8): rect(c, 300 + k * 70, 700 - (k % 3) * 30, 340 + k * 70, 800, '#3A3A5A' if mode == 'night' else '#8A6A6A', 2)   # far city roofs
    p = skia.Path(); p.moveTo(0, 1080); p.lineTo(0, 860); p.quadTo(700, 740, 1300, 760); p.quadTo(1700, 770, 1920, 840); p.lineTo(1920, 1080); p.close()
    shape(c, p, {'night': '#2E4A3A', 'dawn': '#4E6A4A', 'gold': '#7EAA5A'}[mode], 5)
    for k in range(10): c.drawLine(60 + k * 190, 930 + (k % 3) * 40, 70 + k * 190, 900 + (k % 3) * 40, ink(4, '#1E3A2A' if mode == 'night' else '#3E6A2A'))
    rect(c, lamp_x - 110, 700, lamp_x + 110, 770, '#8A8478' if mode != 'night' else '#5A5A64', 5, r=8)      # pedestal
    rect(c, lamp_x - 140, 760, lamp_x + 140, 790, '#7A746A' if mode != 'night' else '#4A4A54', 5, r=6)
    if seat: oval(c, 380, 820, 640, 900, '#6A6A74' if mode == 'night' else '#9A948A', 5)                  # stone where the fairy sits
    for bx in (1650, 1800): circ(c, bx, 820, 90, '#24402E' if mode == 'night' else '#4E8A3E', 5)          # bushes (the king hides here)
    if rain and mode == 'night':
        globals()['rain'](c, t, 150, 120)

def jhaadi(c, x, y, s=1.0, mode='night'):
    """a big bush in front (to hide behind)"""
    col = '#24402E' if mode == 'night' else '#4E8A3E'
    for dx, dy, r in ((-120, 0, 110), (0, -50, 130), (120, 0, 110), (-60, 30, 100), (60, 30, 100)): circ(c, x + dx * s, y + dy * s, r * s, col, 5)

def sikka_dher(c, x, y, s=1.0, t=0.0, n=20):
    """a heap of shining gold coins (1000 सोने के सिक्के)"""
    r_ = random.Random(4)
    c.drawCircle(x, y - 60 * s, 200 * s, fp('#FFE08A', 120, blur=40))
    for k in range(n):
        row = int(math.sqrt(k)); px = x + (r_.uniform(-1, 1) * (160 - row * 30)) * s; py = y - row * 34 * s
        oval(c, px - 34 * s, py - 14 * s, px + 34 * s, py + 14 * s, '#F2C84A', 3, '#8A5A10')
    sparkles_around(c, t, x, y - 80 * s, 180 * s, 90 * s, n=6, col='#FFFFFF', size=14 * s + 3, seed=2)

# ---- for the Short "मुकुट किसका?" (4 friends + the green rakshas, बैताल पच्चीसी)
RAKSHAS = dict(skin='#5AA05A', skin_d='#3E7E3E', **_c('#6A3A8E'), hair='slick', hair_col='#1E2A16', moustache=True, dhoti='#8E3AA8', fat=True)
CHANDA = dict(GIRL, **_c('#E05AA8'), jama='#F2A0C8', tiara='#F2C84A')
JYOTISHI = dict(SAGE, **_c('#E8C84A'), dhoti='#F2D86A')
BADHAI = dict(skin=SKIN2, skin_d=SKIN2_D, **_c('#8A5A3A'), hair='slick', hair_col='#1E1610', moustache=True, pagdi='#C8A060', dhoti='#E8DCC0')
TIRANDAAZ = dict(skin=SKIN, skin_d=SKIN_D, **_c('#2E8A3E'), hair='slick', hair_col='#1E1610', pagdi='#2E6A2E', pagdi_band='#F2C84A', jama='#7EB86A', sash='#7A3A1A')

def raakshas_seeng(c, x, y, s, face=0.0, bob=None, t=0.0, phase=0.0, arrow=False):
    """horns + two little white tusks over actor(..., RAKSHAS); arrow = a whistle arrow stuck in the right horn"""
    if bob is None: bob = 4 * math.sin(t * 2.2 + phase)
    hxp, hyp = _head_xy(x, y, s, bob); hxp += face * 6 * s
    for sd in (-1, 1):
        p = skia.Path(); p.moveTo(hxp + sd * 50 * s, hyp - 80 * s); p.quadTo(hxp + sd * 120 * s, hyp - 130 * s, hxp + sd * 110 * s, hyp - 210 * s)
        p.quadTo(hxp + sd * 80 * s, hyp - 130 * s, hxp + sd * 20 * s, hyp - 96 * s); p.close(); shape(c, p, '#F4ECD0', 4)
    for sd in (-1, 1): poly(c, [(hxp + (face * 30 + sd * 22) * s, hyp + 46 * s), (hxp + (face * 30 + sd * 30) * s, hyp + 80 * s), (hxp + (face * 30 + sd * 38) * s, hyp + 46 * s)], '#FFFFFF', 2.4)
    if arrow:
        ax, ay = hxp + 112 * s, hyp - 190 * s
        c.drawLine(ax - 200 * s, ay + 30 * s, ax, ay, ink(7 * s + 2, '#8A5A2A'))
        poly(c, [(ax - 200 * s, ay + 30 * s), (ax - 240 * s, ay + 10 * s), (ax - 230 * s, ay + 50 * s)], '#E8402A', 2)

def dhanush(c, x, y, s=1.0, pull=0.0):
    """a bow held upright at the hand (x,y); pull 0..1 draws the string back"""
    p = skia.Path(); p.moveTo(x, y - 170 * s); p.quadTo(x + 90 * s, y, x, y + 170 * s); c.drawPath(p, ink(12 * s + 2, '#8A5A2A'))
    sx = x - 70 * s * pull
    c.drawLine(x, y - 170 * s, sx, y, ink(3, '#F4ECD8')); c.drawLine(sx, y, x, y + 170 * s, ink(3, '#F4ECD8'))
    if pull > 0:
        c.drawLine(sx, y, sx + 230 * s, y, ink(7 * s + 2, '#8A5A2A')); poly(c, [(sx + 230 * s, y - 14 * s), (sx + 270 * s, y), (sx + 230 * s, y + 14 * s)], '#E8402A', 2)

def udta_rath(c, x, y, s=1.0, t=0.0, fly=True):
    """the carpenter's wooden flying chariot with flapping wings; x,y = bottom centre"""
    fa = math.sin(t * 9) if fly else .2
    for sd in (-1, 1):
        c.save(); c.translate(x + sd * 150 * s, y - 230 * s); c.scale(sd * s, s); c.rotate(-20 * fa)
        w = skia.Path(); w.moveTo(0, 0); w.cubicTo(120, -160, 300, -170, 330, -90); w.cubicTo(250, -60, 140, -20, 0, 20); w.close()
        shape(c, w, '#F4ECD8', 4)
        for k in range(3): c.drawLine(60 + k * 70, -20 - k * 20, 120 + k * 70, -100 - k * 10, ink(3, '#B8A27E'))
        c.restore()
    c.save(); c.translate(x, y); c.scale(s, s)
    for wx in (-130, 130): circ(c, wx, -60, 60, '#C8903A', 5, '#5A3A1A'); circ(c, wx, -60, 12, '#5A3A1A', 2)
    poly(c, [(-210, -110), (210, -110), (240, -290), (-240, -290)], '#B8783A', 5)
    for k in range(5): c.drawLine(-200 + k * 100, -120, -220 + k * 110, -280, ink(3, '#7A4A22'))
    rect(c, -250, -310, 250, -280, '#8A5A2A', 4, r=6)
    p = skia.Path(); p.moveTo(240, -290); p.quadTo(330, -330, 300, -400); c.drawPath(p, ink(10, '#8A5A2A'))
    c.restore()

def pahad_saat(c, t=0.0, mode='day', rakshas_cave=True):
    """the 7th mountain: rocky peak with the rakshas' cave (sky: day / evening)"""
    _grad(c, '#8EC5E0' if mode == 'day' else '#E87A4A', '#F4E8C8' if mode == 'day' else '#F6C86A', 0, 760)
    if mode != 'day': c.drawCircle(1600, 640, 150, fp('#FFD23A', 230, blur=30))
    for k in range(7):
        px = 100 + k * 300; ph = 300 + 60 * (k % 3)
        poly(c, [(px - 260, 780), (px, 780 - ph), (px + 260, 780)], '#9A9AB0' if k % 2 else '#8A8AA0', 3)
    p = skia.Path(); p.moveTo(0, 1080); p.lineTo(0, 830); p.quadTo(960, 760, 1920, 830); p.lineTo(1920, 1080); p.close(); shape(c, p, '#8A7A6A', 5)
    if rakshas_cave:
        oval(c, 1180, 520, 1560, 860, '#1A1410', 6)
    for k in range(6): circ(c, 100 + k * 340, 880 + (k % 2) * 40, 40, '#6A5A4A', 3)


# ================================================================ घमंडी हाथी और नटखट बंदर (2026-12-31b): जादुई आम का पेड़, नदी का टापू, मधुमक्खियाँ, तीतर
def sona_aam(c, x, y, s=1.0, t=0.0, glow=1.0):
    """the golden magic mango (सोने का आम) hanging from its stalk at x,y"""
    if glow > 0: c.drawCircle(x, y + 40 * s, 110 * s, fp('#FFE45A', 150 * glow + 40 * math.sin(t * 5) * glow, blur=30 * s + 6))
    c.drawLine(x, y - 10 * s, x, y + 6 * s, ink(5 * s + 1, '#5A3A1A'))
    oval(c, x - 34 * s, y, x + 34 * s, y + 84 * s, '#FFCC22', 4, '#8A5A10')
    oval(c, x - 18 * s, y + 12 * s, x - 2 * s, y + 40 * s, '#FFF6B0', 0.1)
    p = skia.Path(); p.moveTo(x, y + 4 * s); p.quadTo(x + 40 * s, y - 20 * s, x + 54 * s, y + 2 * s); p.quadTo(x + 30 * s, y + 10 * s, x, y + 4 * s); p.close()
    shape(c, p, '#4E9A3E', 3)
    if glow > 0: sparkles_around(c, t, x, y + 40 * s, 90 * s, 80 * s, n=5, col='#FFFFFF', size=10 * s + 4, seed=13)

def ped_chehra(c, x, y, s=1.0, t=0.0, talk=False, eyes='dot', mouth=None):
    """a friendly face on a tree trunk (the narrator tree). x,y = centre of the face"""
    m = mouth or (('open', 'mid', 'smile', 'mid')[int(t * 9) % 4] if talk else 'smile')
    if blink(t, 3.7, 1.3) and eyes == 'dot': eyes = 'closed'
    for ex in (-38, 38):
        if eyes == 'closed': c.drawLine(x + (ex - 16) * s, y, x + (ex + 16) * s, y, ink(6 * s + 1))
        else:
            r = 22 if eyes == 'wide' else 18
            circ(c, x + ex * s, y, r * s, '#FFFFFF', 4 * s + 1); circ(c, x + (ex + 3) * s, y + 3 * s, 9 * s, INK, 0.1)
    for ex in (-46, 46): c.drawLine(x + (ex - 18) * s, y - 40 * s, x + (ex + 18) * s, y - 46 * s, ink(6 * s + 1, '#3A2414'))
    my = y + 52 * s
    if m == 'open': oval(c, x - 22 * s, my - 14 * s, x + 22 * s, my + 18 * s, '#5A2A1A', 4 * s + 1)
    elif m == 'mid': oval(c, x - 24 * s, my - 8 * s, x + 24 * s, my + 10 * s, '#5A2A1A', 4 * s + 1)
    elif m == 'o': circ(c, x, my, 16 * s, '#5A2A1A', 4 * s + 1)
    else:
        p = skia.Path(); p.moveTo(x - 30 * s, my - 8 * s); p.quadTo(x, my + 22 * s, x + 30 * s, my - 8 * s); c.drawPath(p, ink(6 * s + 1, '#3A2414'))
    for ex in (-64, 64): c.drawCircle(x + ex * s, y + 30 * s, 16 * s, fp('#E87A5A', 90))

AAM_TOP = (0, -830)            # golden mango (relative to the tree's foot, × s)
AAM_HIVE = (-250, -520)        # beehive under the left branch
def aam_ped(c, x, y, s=1.0, t=0.0, mango=True, glow=1.0, hive=True, talk=False, eyes='dot', mouth=None, shake=0.0, face=True, mangoes=0):
    """the magic mango tree on the island: tall trunk with a face, round crown, the ONE golden mango at the very top,
    a beehive on the left branch. shake 0..1 wobbles it. mangoes = n ordinary yellow mangoes (the happy ending)."""
    wob = shake * 14 * math.sin(t * 30)
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(wob * .2)
    p = skia.Path(); p.moveTo(-70, 0); p.quadTo(-60, -300, -40, -520); p.lineTo(40, -520); p.quadTo(60, -300, 70, 0); p.close(); shape(c, p, '#7A5032', 5)
    for k in range(4): c.drawLine(-30 + k * 20, -80 - k * 40, -26 + k * 20, -160 - k * 40, ink(3, '#5A3A22'))
    c.drawLine(-30, -480, -260, -560, ink(30, '#7A5032')); c.drawLine(30, -480, 260, -580, ink(30, '#7A5032'))
    for (cx, cy, r) in ((-260, -620, 170), (260, -640, 170), (-120, -760, 200), (120, -770, 200), (0, -700, 220)):
        circ(c, cx, cy, r, '#3E8E3E', 5)
    for (cx, cy, r) in ((-160, -700, 70), (160, -720, 70), (0, -800, 80)): c.drawCircle(cx, cy, r, fp('#5AAE4A', 200))
    for k in range(mangoes):
        r_ = random.Random(k * 3 + 1); mx, my = r_.uniform(-330, 330), r_.uniform(-860, -560)
        oval(c, mx - 22, my, mx + 22, my + 54, '#F2B830', 3, '#8A5A10')
    c.restore()
    if face: ped_chehra(c, x + wob * s, y - 300 * s, 1.15 * s, t, talk=talk, eyes=eyes, mouth=mouth)
    if hive: chhatta(c, x + AAM_HIVE[0] * s + wob * s, y + AAM_HIVE[1] * s, s, t)
    if mango: sona_aam(c, x + AAM_TOP[0] * s + wob * s, y + AAM_TOP[1] * s, s, t, glow)

def chhatta(c, x, y, s=1.0, t=0.0, bees=True):
    """beehive (मधुमक्खियों का छत्ता) hanging at x,y (top)"""
    c.drawLine(x, y - 10 * s, x, y + 10 * s, ink(5 * s + 1, '#5A3A1A'))
    for k in range(5):
        w = (40 + 18 * math.sin(math.pi * (k + .5) / 5)) * s; yy = y + 10 * s + k * 26 * s
        oval(c, x - w, yy, x + w, yy + 34 * s, '#E8B040' if k % 2 else '#D89A2A', 3.4 * s + .6, '#7A4A10')
    circ(c, x, y + 100 * s, 10 * s, '#3A2410', 0.1)
    if bees: makkhi_jhund(c, x, y + 70 * s, t, n=4, r=80 * s, s=s * .8)

def makkhi_jhund(c, x, y, t, n=10, r=160, s=1.0, seed=2):
    """a swarm of cartoon bees buzzing around x,y"""
    rr = random.Random(seed)
    for k in range(n):
        ph = rr.uniform(0, 6.28); sp = rr.uniform(2.2, 4.0)
        bx = x + r * math.cos(t * sp + ph) * rr.uniform(.5, 1.0); by = y + r * .6 * math.sin(t * sp * 1.3 + ph) * rr.uniform(.5, 1.0)
        for sd in (-1, 1): c.drawOval(skia.Rect(bx - 6 * s + sd * 8 * s, by - 22 * s, bx + 6 * s + sd * 8 * s, by - 4 * s), fp('#FFFFFF', 200))
        oval(c, bx - 16 * s, by - 10 * s, bx + 16 * s, by + 10 * s, '#FFD23A', 2.4 * s + .4)
        for j in (-5, 4): c.drawLine(bx + j * s, by - 9 * s, bx + j * s, by + 9 * s, ink(4 * s + .5, INK))

def tapu_nadi(c, t=0.0, mode='day', tree=True, tree_x=1500, tree_s=.9, **kw):
    """wide river with the island on the right (the magic mango tree stands on it) and the near bank on the left.
    Near bank: actors at y ≈ 1010, x < 520. In the river: y ≈ 1010 with water_front(c, t, 900) drawn after them.
    Island: y ≈ 900 around tree_x. mode: day | eve (sunset) | night"""
    sky = {'day': ('#8FD0EC', '#E4F6FA'), 'eve': ('#F28A4A', '#FCD8A0'), 'night': ('#1E2A5A', '#3A4A7A')}[mode]
    _grad(c, sky[0], sky[1], 0, 640)
    if mode == 'day': circ(c, 300, 140, 62, '#FFE08A', 4)
    if mode == 'eve': c.drawCircle(700, 600, 120, fp('#FFD23A', 220, blur=20))
    if mode == 'night': _stars(c, t); _moon(c, 300, 140)
    for k in range(6): circ(c, 100 + k * 360, 640, 180, '#6AAE5A' if mode != 'night' else '#2A4A3A', 4)
    _water(c, t, 620, '#5AB0DA' if mode == 'day' else ('#E8A060' if mode == 'eve' else '#2A3A6A'), '#2A6E9E' if mode != 'night' else '#14203E')
    p = skia.Path(); p.moveTo(tree_x - 380, 960); p.quadTo(tree_x, 820, tree_x + 420, 940); p.lineTo(tree_x + 420, 1000); p.quadTo(tree_x, 1030, tree_x - 380, 960); p.close()
    shape(c, p, '#E8D090', 5)
    p2 = skia.Path(); p2.moveTo(tree_x - 330, 940); p2.quadTo(tree_x, 830, tree_x + 400, 920); p2.lineTo(tree_x + 400, 950); p2.quadTo(tree_x, 900, tree_x - 330, 960); p2.close()
    shape(c, p2, '#7EBA5A', 0.1)
    b = skia.Path(); b.moveTo(0, 1080); b.lineTo(0, 860); b.quadTo(420, 850, 560, 1080); b.close(); shape(c, b, '#7EBA5A', 5)
    _reeds(c, 520, 1000, 6, 1.0, t)
    if tree: aam_ped(c, tree_x, 900, tree_s, t, **kw)

def water_front(c, t, y0=900, a=200, col='#3A8AC0', x0=0, x1=1920):
    """the river in front of an actor wading in it (draw after the actor): water from y0 down (between x0..x1) + ripples"""
    c.save(); c.clipRect(skia.Rect(x0, y0 - 20, x1, 1080))
    p = skia.Path(); p.moveTo(x0, y0)
    for k in range(int((x1 - x0) / 40) + 2): p.lineTo(x0 + k * 40, y0 + 8 * math.sin(t * 3 + k))
    p.lineTo(x1, 1080); p.lineTo(x0, 1080); p.close(); c.drawPath(p, fp(col, a))
    for k in range(10):
        xx = x0 + (k * 211 + t * 40) % max(1, (x1 - x0)); c.drawLine(xx, y0 + 14 + (k % 3) * 40, xx + 90, y0 + 14 + (k % 3) * 40, ink(4, '#CFEAF8', 180))
    c.restore()

def chhilka(c, x, y, s=1.0):
    """banana peel on the ground"""
    for a_ in (-50, 0, 50):
        c.save(); c.translate(x, y); c.rotate(a_); oval(c, -14 * s, -70 * s, 14 * s, 0, '#F2D23A', 3, '#8A6A10'); c.restore()
    circ(c, x, y, 10 * s, '#C8A020', 2)

def titar(c, x, y, s=1.0, t=0.0, face=1, talk=False, eyes='dot', mouth=None, hop=False):
    """a little brown partridge (तीतर) with a speckled round body, a crest and a red eye-stripe. x,y = feet"""
    d = 1 if face >= 0 else -1
    if hop: y -= 20 * s * abs(math.sin(t * 7))
    c.save(); c.translate(x, y); c.scale(s * d, s)
    for lx in (-14, 14): c.drawLine(lx, 0, lx, -40, ink(5, '#C86A2A'))
    oval(c, -80, -150, 70, -34, '#A8784A', 5, INK)
    for k in range(9): circ(c, -50 + (k % 3) * 32, -120 + (k // 3) * 28, 6, '#F4ECD8', 0.1)
    oval(c, -110, -130, -50, -80, '#7A5232', 4)               # tail
    circ(c, 50, -170, 52, '#B8885A', 5)
    c.drawLine(40, -222, 30, -262, ink(5, '#7A5232')); circ(c, 28, -266, 10, '#7A5232', 3)
    c.drawLine(30, -176, 92, -176, ink(8, '#D8402A', 230))
    if blink(t, 3.0, x * .01) and eyes == 'dot': eyes = 'closed'
    if eyes == 'closed': c.drawLine(56, -180, 76, -180, ink(5))
    else: circ(c, 66, -180, 12 if eyes != 'wide' else 15, '#FFFFFF', 3); circ(c, 69, -179, 6, INK, 0.1)
    op = (.2 + .5 * abs(math.sin(t * 11))) if talk else (.5 if mouth == 'o' else 0)
    poly(c, [(96, -170 - 8 * op), (128, -160), (96, -150)], '#F2A030', 3); poly(c, [(96, -152), (122, -150 + 10 * op), (96, -140 + 6 * op)], '#E8902A', 3)
    c.restore()

# ================================================================ सिंहासन बत्तीसी 2: जादुई कलश (2027-01-01)
CHITRALEKHA = dict(PUTLI, jama='#FFD0E4', sash='#7A4AC8', tiara='#FFE8F4')                     # दूसरी पुतली चित्रलेखा (pink + violet)
VIKRAM_VESH = dict(skin=SKIN, skin_d=SKIN_D, **_c('#7A5A3A'), hair='slick', hair_col='#1E1610', moustache=True,
                   pagdi='#E8D8B0', pagdi_band='#B3262A', jama='#A8845A', sash='#B3262A')          # विक्रम, भेस बदले (मुसाफ़िर)
KALASH_DEVI = dict(PARI_GOLD, jama='#FFF4C8', sash='#E8702A')
PYASA_BUDHA = dict(OLD_MAN, **_c('#C8B8A0'), jama='#E0D4BC', patches=True)
BAHELIYA = dict(FARMER, **_c('#5E7E3A'), pagdi='#2E5A2A', beard=True, jama='#C8D8A8')             # चिड़िया बेचने वाला बहेलिया
KABOOTAR = '#9AA0B0'

def akshay_kalash(c, x, y, s=1.0, t=0.0, talk=False, eyes='dot', mouth=None, glow=1.0, face=True):
    """अक्षय कलश: a round golden pot with a friendly face, mango leaves + a coconut on top. x,y = bottom centre (on the ground)."""
    if glow > 0:
        c.drawCircle(x, y - 200 * s, 330 * s, fp('#FFE070', (110 + 30 * math.sin(t * 3)) * glow, blur=60 * s))
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, -110, -26, 110, 10, '#B8841A', 5, '#6A4A10')                                    # foot ring
    body = skia.Path(); body.moveTo(-70, -10); body.cubicTo(-230, -60, -220, -330, -80, -340)
    body.lineTo(80, -340); body.cubicTo(220, -330, 230, -60, 70, -10); body.close(); shape(c, body, '#F2C84A', 6)
    c.drawPath(skia.Path().addOval(skia.Rect(-150, -300, -60, -120)), fp('#FFF4B0', 120))        # shine
    for yy, col in ((-110, '#E05A3A'), (-130, '#C8402A')): c.drawLine(-180, yy, 180, yy, ink(7, col, 200))
    rect(c, -78, -380, 78, -336, '#E8B030', 5); oval(c, -100, -400, 100, -366, '#F7D46A', 5)       # neck + rim
    for k in range(5):                                                                        # mango leaves
        a_ = -1.0 + k * .5; c.save(); c.translate(0, -390); c.rotate(math.degrees(a_) + 2 * math.sin(t * 2 + k))
        lf = skia.Path(); lf.moveTo(0, 0); lf.quadTo(30, -60, 0, -130); lf.quadTo(-30, -60, 0, 0); shape(c, lf, '#4E9A3E', 3.5); c.restore()
    circ(c, 0, -440, 52, '#B8783A', 5); c.drawLine(-20, -470, 0, -486, ink(4, '#6A4A2A'))   # coconut
    if face:
        ey = -230
        if eyes == 'closed':
            for ex in (-56, 56): c.drawLine(ex - 18, ey, ex + 18, ey, ink(6))
        else:
            for ex in (-56, 56):
                circ(c, ex, ey, 24 if eyes == 'wide' else 19, '#FFFFFF', 4); circ(c, ex + 3, ey + 3, 10, INK, 0.1); circ(c, ex + 7, ey - 3, 3.5, '#FFFFFF', 0.1)
        m = mouth or (('open', 'mid', 'smile', 'mid')[int(t * 9) % 4] if talk else 'smile')
        if m == 'open': oval(c, -24, -192, 24, -156, '#7A2A1A', 4)
        elif m == 'o': circ(c, 0, -176, 18, '#7A2A1A', 4)
        elif m == 'mid': oval(c, -26, -186, 26, -166, '#7A2A1A', 4)
        else:
            q = skia.Path(); q.moveTo(-34, -186); q.quadTo(0, -150, 34, -186); c.drawPath(q, ink(6))
        for ex in (-100, 100): c.drawCircle(ex, -196, 20, fp('#F28A6A', 120))
    c.restore()
    if glow > 0: sparkles_around(c, t, x, y - 240 * s, 260 * s, 230 * s, n=8, col='#FFF8C8', size=12 * s + 4, seed=21)

ANAJ = {'chawal': ('#FFFFFF', '#E8E0C8', 8), 'gehun': ('#E8B040', '#B8841A', 9), 'paani': ('#8ED0F4', '#4AA0E0', 10), 'laddoo': ('#F0A040', '#C87820', 22)}
def anaj_dhara(c, x, y, s=1.0, t=0.0, kind='chawal', dx=420, drop=380, n=46, heap=True, a=255):
    """an endless magic stream pouring from the kalash rim (x,y) in an arc to the ground (x+dx, y+drop), with a growing heap."""
    col, col2, r = ANAJ[kind]
    if kind == 'paani':
        p = skia.Path(); p.moveTo(x, y); p.quadTo(x + dx * .55, y - 140 * s, x + dx, y + drop); c.drawPath(p, ink(34 * s, '#4AA0E0', a * .8)); c.drawPath(p, ink(20 * s, '#BFE8FF', a * .9))
    for k in range(n):
        u = (t * 1.3 + k / n) % 1.0
        px = x + dx * u + 14 * s * math.sin(k * 7.1); py = y - 140 * s * 4 * u * (1 - u) * .55 + (drop + 140 * s * .3) * u * u - 30 * s * u * (1 - u) + 10 * s * math.cos(k * 3.3)
        circ(c, px, py, r * s, col if k % 3 else col2, 2 if r > 15 else 0.1)
    if heap:
        hx, hy = x + dx, y + drop
        hp = skia.Path(); hp.moveTo(hx - 170 * s, hy); hp.quadTo(hx, hy - 150 * s, hx + 170 * s, hy); hp.close()
        if kind == 'paani': c.drawPath(skia.Path().addOval(skia.Rect(hx - 220 * s, hy - 30 * s, hx + 220 * s, hy + 30 * s)), fp('#7EC6EE', 220))
        else:
            shape(c, hp, col2 if kind != 'chawal' else '#F4F0E4', 4)
            for k in range(14): circ(c, hx - 120 * s + (k * 37 % 240) * s, hy - 20 * s - (k * 23 % 90) * s * (1 - abs((k * 37 % 240) - 120) / 160), r * s * .9, col, 2 if r > 15 else .1)

def sona_hans(c, x, y, s=1.0, t=0.0, **kw):
    """the golden talking swan (the kalash in disguise): hans() in gold + sparkles"""
    global SWAN, SWAN_D
    a_, b_ = SWAN, SWAN_D; SWAN, SWAN_D = '#F7D46A', '#E0A830'
    try:
        c.drawCircle(x, y - 120 * s, 230 * s, fp('#FFE070', 120, blur=50 * s))
        hans(c, x, y, s, t, **kw)
    finally: SWAN, SWAN_D = a_, b_
    sparkles_around(c, t, x, y - 120 * s, 200 * s, 160 * s, n=7, col='#FFF8C8', size=10 * s + 4, seed=5)

def surahi(c, x, y, s=1.0, empty=False):
    """clay water pot (सुराही); x,y = bottom centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    b = skia.Path(); b.moveTo(-30, 0); b.cubicTo(-110, -20, -110, -150, -26, -160); b.lineTo(-18, -240); b.lineTo(18, -240); b.lineTo(26, -160)
    b.cubicTo(110, -150, 110, -20, 30, 0); b.close(); shape(c, b, '#C8703A', 5)
    oval(c, -30, -256, 30, -232, '#D8884A', 4); c.drawLine(-70, -90, 70, -90, ink(4, '#8A4A1A'))
    if not empty: c.drawCircle(-40, -110, 14, fp('#FFFFFF', 90))
    c.restore()

def registan(c, t=0.0):
    """तपता रेगिस्तान: hot orange sky, a big shimmering sun, sand dunes, a dry khejri tree"""
    _grad(c, '#F6A04A', '#FBE0A0', 0, 760)
    c.drawCircle(1560, 210, 220, fp('#FFE070', 170, blur=60)); circ(c, 1560, 210, 110, '#FFD23A', 5)
    for x0, h, col in ((300, 180, '#E8B060'), (1100, 230, '#E0A458'), (1800, 160, '#E8B060')):
        p = skia.Path(); p.moveTo(x0 - 700, 800); p.quadTo(x0, 800 - h * 2, x0 + 700, 800); p.close(); shape(c, p, col, 5)
    rect(c, 0, 780, 1920, 1080, '#F2C878', 0); c.drawLine(0, 780, 1920, 780, ink(4, '#B8843A'))
    for k in range(6):
        yy = 860 + k * 36; p = skia.Path(); p.moveTo(0, yy)
        for xx in range(0, 1960, 80): p.lineTo(xx, yy + 8 * math.sin(xx * .01 + k))
        c.drawPath(p, ink(3, '#D8A458', 160))
    c.drawLine(260, 790, 250, 560, ink(16, '#7A5032'))                                            # khejri
    for (bx, by, ex, ey) in ((250, 620, 160, 520), (252, 600, 360, 500), (250, 570, 230, 470)): c.drawLine(bx, by, ex, ey, ink(9, '#7A5032'))
    for (cx_, cy_) in ((160, 510), (360, 490), (230, 460)): circ(c, cx_, cy_, 44, '#9AA858', 3)
    for k in range(5):                                                                            # heat shimmer
        yy = 700 + k * 22; xx = (t * 60 + k * 300) % 2100 - 100
        c.drawLine(xx, yy, xx + 160, yy, ink(3, '#FFF2C8', 120))

def gufa_dwar(c, t=0.0, open_k=0.0, glow=0.0, talk=False, eyes='dot'):
    """the 7th mountain's cave: rocky cliff, a round stone door with a face (it talks); open_k 0..1 rolls it left,
    golden light pours out. Ground y 900 (stand at x < 700 or x > 1250)."""
    _grad(c, '#6A8EC8', '#E8D8F0', 0, 910)
    for x0, h, col in ((200, 300, '#8A9AC0'), (1700, 340, '#8A9AC0')):
        p = skia.Path(); p.moveTo(x0 - 500, 820); p.lineTo(x0, 820 - h * 1.6); p.lineTo(x0 + 500, 820); p.close(); shape(c, p, col, 4)
    p = skia.Path(); p.moveTo(380, 1080); p.lineTo(560, 260); p.quadTo(960, 60, 1360, 260); p.lineTo(1560, 1080); p.close(); shape(c, p, '#9A8270', 6)
    for (rx, ry, r) in ((640, 420, 60), (1280, 400, 54), (980, 210, 46), (560, 700, 50), (1400, 680, 56)): circ(c, rx, ry, r, '#AE9682', 3)
    hole = skia.Path().addCircle(960, 640, 230); c.drawPath(hole, fp('#1A1210'))
    if open_k > 0 or glow > 0:
        g = max(open_k, glow)
        c.drawCircle(960, 640, 260 + 160 * g, fp('#FFE070', 200 * g, blur=60))
        c.save(); c.clipPath(hole, doAntiAlias=True); c.drawRect(skia.Rect(700, 400, 1220, 880), fp('#FFF0A0', 255 * open_k)); c.restore()
        for k in range(10):
            a_ = -math.pi + k * math.pi / 9; c.drawLine(960, 640, 960 + 1200 * math.cos(a_), 640 + 1200 * math.sin(a_), ink(30, '#FFF2A0', 50 * open_k))
    c.drawPath(hole, ink(7))
    dx = -470 * ease(open_k)
    c.save(); c.translate(960 + dx, 640); c.rotate(-120 * ease(open_k))
    circ(c, 0, 0, 226, '#8A8A90', 6)
    for (rx, ry, r) in ((-90, -100, 30), (110, 90, 26), (-120, 110, 20), (130, -110, 22)): circ(c, rx, ry, r, '#9A9AA2', 3)
    if eyes == 'closed':
        for ex in (-70, 70): c.drawLine(ex - 26, -40, ex + 26, -40, ink(8))
    else:
        for ex in (-70, 70): circ(c, ex, -40, 30 if eyes == 'wide' else 24, '#FFFFFF', 5); circ(c, ex + 4, -36, 12, INK, .1)
    c.drawLine(-110, -86, -36, -74, ink(10, '#4A4A52')); c.drawLine(110, -86, 36, -74, ink(10, '#4A4A52'))     # stony brows
    m = ('open', 'mid')[int(t * 9) % 2] if talk else 'flat'
    if m == 'open': oval(c, -40, 40, 40, 100, '#2A1A1A', 5)
    elif m == 'mid': oval(c, -44, 56, 44, 86, '#2A1A1A', 5)
    else: c.drawLine(-50, 70, 50, 70, ink(8))
    c.restore()
    rect(c, 0, 900, 1920, 1080, '#8A7462', 0); c.drawLine(0, 900, 1920, 900, ink(4))

def gufa_andar(c, t=0.0, gold=1.0):
    """inside the cave: dark rock walls, glowing crystals, golden light, a flat stone pedestal (top at y 820, x 960)"""
    _grad(c, '#2A1E2E', '#4A3A3A', 0, 1080)
    c.drawCircle(960, 560, 700, fp('#FFD060', 110 * gold, blur=120))
    for k, (x, y, h, col) in enumerate(((180, 900, 260, '#7AD0F0'), (330, 940, 180, '#C89AF0'), (1640, 920, 240, '#7AD0F0'), (1780, 960, 170, '#F09AC8'), (120, 300, -180, '#C89AF0'), (1800, 260, -200, '#7AD0F0'))):
        c.drawCircle(x, y - h * .5, 90, fp(col, 90 + 40 * math.sin(t * 2 + k), blur=30))
        poly(c, [(x - 40, y), (x, y - h), (x + 40, y)], col, 4)
    for (sx, sy, sh) in ((520, 0, 160), (760, 0, 110), (1200, 0, 140), (1420, 0, 100)): poly(c, [(sx - 40, sy), (sx, sy + sh), (sx + 40, sy)], '#5A4A4A', 4)
    rect(c, 0, 940, 1920, 1080, '#3A2E2A', 0); c.drawLine(0, 940, 1920, 940, ink(4))
    rect(c, 760, 820, 1160, 960, '#8A7A6A', 6, r=18); c.drawLine(760, 850, 1160, 850, ink(3, '#6A5A4A'))
    sparkles_around(c, t, 960, 500, 700, 300, n=12, col='#FFF2A0', size=12, seed=33)

def kabootar(c, x, y, s=1.0, t=0.0, paint=1.0, face=1, fly=False, talk=False, eyes='dot', drip=0.0):
    """a pigeon (कबूतर); paint 0..1 = painted in 4 bright colours ('rare bird'), drip 0..1 = the colours running off in drops.
    x,y = feet (or body centre when fly)."""
    d = 1 if face >= 0 else -1
    c.save(); c.translate(x, y); c.scale(s * d, s)
    if not fly:
        for lx in (-16, 16): c.drawLine(lx, 0, lx, -34, ink(6, '#D8604A'))
        c.translate(0, -34)
    else: c.translate(0, 8 * math.sin(t * 8))
    tail = skia.Path(); tail.moveTo(-70, -60); tail.lineTo(-170, -40); tail.lineTo(-160, -100); tail.close(); shape(c, tail, KABOOTAR, 4)
    oval(c, -100, -150, 80, -10, KABOOTAR, 5)
    circ(c, 70, -170, 52, '#8A90A2', 5)
    c.drawPath(skia.Path().addOval(skia.Rect(20, -140, 90, -100)), fp('#6AB89A', 170))          # neck sheen
    wa = 30 * math.sin(t * 9) if fly else 0
    c.save(); c.translate(-10, -100); c.rotate(-wa - (40 if fly else 0))
    wg = skia.Path(); wg.moveTo(-70, 0); wg.cubicTo(-40, -50, 60, -40, 70, 0); wg.cubicTo(40, 30, -40, 30, -70, 0); shape(c, wg, '#7E8496', 4)
    for k in (-30, 0, 30): c.drawLine(k, -6, k - 8, 18, ink(3, '#4A4E5A'))
    c.restore()
    if paint > 0:                                                                                # the fake paint
        a = 255 * paint
        for (path_fn, col) in ((lambda: skia.Path().addCircle(70, -170, 49), '#E8302A'), (lambda: skia.Path().addOval(skia.Rect(-96, -146, 76, -14)), '#F2C820')):
            c.drawPath(path_fn(), fp(col, a))
        c.save(); c.translate(-10, -100); c.rotate(-wa - (40 if fly else 0)); c.drawPath(skia.Path().addOval(skia.Rect(-66, -36, 66, 22)), fp('#2A6AE8', a)); c.restore()
        c.drawPath(tail, fp('#2AB04A', a))
    if drip > 0:
        for k in range(9):
            u = (t * 1.1 + k / 9) % 1; col = ('#E8302A', '#F2C820', '#2A6AE8', '#2AB04A')[k % 4]
            circ(c, -90 + k * 22, -20 + 130 * u, 8, col, 1.5)
    if eyes == 'closed': c.drawLine(80, -186, 100, -186, ink(5))
    else: circ(c, 88, -186, 13 if eyes != 'wide' else 16, '#FFFFFF', 3); circ(c, 91, -185, 6, '#C8402A', 0.1); circ(c, 91, -185, 3, INK, 0.1)
    op = 10 * abs(math.sin(t * 11)) if talk else 0
    poly(c, [(116, -178 - op * .4), (150, -168), (116, -160)], '#E8C8A0', 3); poly(c, [(116, -160), (144, -158 + op), (116, -150 + op * .5)], '#D8B890', 3)
    c.restore()

def rang_ungli(c, x, y, s=1.0):
    """four bright paint smudges (fingertips), to show on a hand at x,y"""
    for k, col in enumerate(('#E8302A', '#F2C820', '#2A6AE8', '#2AB04A')): circ(c, x - 30 * s + k * 20 * s, y - 6 * s * (k % 2), 10 * s, col, 2)

def hari_barsat(c, t=0.0, a=170):
    """happy first rain over the village: drops + a soft grey-blue veil"""
    c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#4A6A9A', 40)); rain(c, t, a, 110)


# ---------------------------------------------------------------- पंचतंत्र: नीला सियार (2027-01-02) + Short "हाथी और चूहे"
SIYAR, SIYAR_D, SIYAR_IN = '#C8965A', '#A8763A', '#F4E2C4'          # natural jackal
NEEL, NEEL_D, NEEL_IN = '#3A62D8', '#2A48A8', '#9AB8F4'             # indigo-dyed
DOG_COLS = (('#B87A4A', '#8E5A30', '#F4E8D8'), ('#E8E0D0', '#C8BCA8', '#FFFFFF'), ('#5A4A3E', '#3E3028', '#C8B8A0'))
def siyar(c, x, y, s=1.0, t=0.0, face=1.0, talk=False, eyes='dot', mouth=None, blue=0.0, howl=0.0, walk=False, run=False,
          phase=0.0, crown=False, mala=False, scared=False, brow=0.0, drip=0.0, dog=None, sit=False, wet=False, old=False):
    """cartoon jackal (सियार). x,y = feet, faces right if face>=0. ~430 px tall at s=1 (head top ~ -430).
    blue 0..1 = how much of the indigo dye is on him (1 = the blue king; in between = patchy / washing off).
    howl 0..1 lifts the head to the moon with an 'o' mouth. run = fast legs + bounce. dog = 0/1/2 -> a village dog instead.
    crown / mala = the fake king's crown and garland. drip = blue drops falling (just out of the vat / in the rain)."""
    d = 1 if face >= 0 else -1
    if dog is not None: col, cold, colin = DOG_COLS[dog % 3]
    else:
        col, cold, colin = _mix(SIYAR, NEEL, blue), _mix(SIYAR_D, NEEL_D, blue), _mix(SIYAR_IN, NEEL_IN, blue)
        if old: col, cold = _mix(col, '#B8B0A4', .45), _mix(cold, '#9A9288', .45)
    if mouth is None:
        mouth = ('open', 'mid', 'smile', 'mid')[int(t * 9) % 4] if talk else ('o' if howl > .5 or scared else 'smile')
    if blink(t, 3.2, phase) and eyes == 'dot': eyes = 'closed'
    if scared: x += 3 * math.sin(t * 40)
    bob = (14 * abs(math.sin(t * 12 + phase)) if run else 3 * math.sin(t * 2.2 + phase))
    c.save(); c.translate(x, y); c.scale(s * d, s)
    by = -bob
    sw = lambda k: (30 * math.sin(t * (16 if run else 10) + k * math.pi + phase) if (walk or run) else 0)
    legs = ((-120, 0), (-80, 1), (80, 0), (120, 1))
    def leg(i, lx, k, cc):
        dx = sw(k); top = -150 + by
        c.drawLine(lx, top, lx + dx, -14, ink(30, INK)); c.drawLine(lx, top, lx + dx, -14, ink(22, cc)); oval(c, lx + dx - 20, -22, lx + dx + 22, 2, cc, 3.5)
    for i, (lx, k) in enumerate(legs):
        if i % 2: leg(i, lx, k, cold)
    # tail
    tw = 14 * math.sin(t * 3 + phase)
    tl = skia.Path(); tl.moveTo(-150, -250 + by); tl.cubicTo(-260, -290, -330, -170 + tw, -350, -70 + tw)
    tl.cubicTo(-300, -60 + tw, -240, -120, -150, -170 + by); tl.close()
    if dog is not None:
        tl = skia.Path(); tl.moveTo(-150, -230 + by); tl.cubicTo(-220, -260, -240, -330 + tw, -190, -350 + tw); tl.cubicTo(-200, -320, -190, -270, -150, -205 + by); tl.close()
    shape(c, tl, col, 4.5)
    if dog is None: c.drawPath(skia.Path().addOval(skia.Rect(-356, -120 + tw, -312, -70 + tw)), fp(colin))
    # body
    oval(c, -180, -280 + by, 160, -130 + by, col, 5); oval(c, -110, -190 + by, 110, -135 + by, colin, .1)
    if dog == 1: oval(c, -100, -270 + by, 0, -200 + by, '#B87A4A', .1)
    for i, (lx, k) in enumerate(legs):
        if not i % 2: leg(i, lx, k, col)
    if mala:
        for k in range(11):
            a = math.pi * (.15 + .7 * k / 10); circ(c, 150 + 70 * math.cos(a) - 20, -250 + by + 80 * math.sin(a), 13, ('#F28A1A', '#F2C21A', '#E8457A')[k % 3], 1.6)
    # neck + head (rotated up for howling)
    hx, hy = 185, -330 + by
    nk = skia.Path(); nk.moveTo(100, -260 + by); nk.lineTo(150, -360 + by); nk.lineTo(230, -340 + by); nk.lineTo(170, -220 + by); nk.close(); shape(c, nk, col, 4.5)
    c.save(); c.translate(hx, hy); c.rotate(-40 * howl + (4 * math.sin(t * 2.6 + phase) if not howl else 0)); c.translate(-hx, -hy)
    # ears
    for k, ex in ((-1, -34), (1, 26)):
        if dog is not None:
            ep = skia.Path(); ep.moveTo(hx + ex - 20, hy - 40); ep.quadTo(hx + ex - 44, hy + 10, hx + ex - 20, hy + 40); ep.quadTo(hx + ex + 10, hy, hx + ex + 14, hy - 44); ep.close(); shape(c, ep, cold, 4)
        else:
            ep = skia.Path(); ep.moveTo(hx + ex - 26, hy - 44); ep.lineTo(hx + ex + 4 + 6 * math.sin(t * 2 + k), hy - 130); ep.lineTo(hx + ex + 28, hy - 40); ep.close(); shape(c, ep, col, 4)
            ip = skia.Path(); ip.moveTo(hx + ex - 12, hy - 50); ip.lineTo(hx + ex + 4 + 6 * math.sin(t * 2 + k), hy - 108); ip.lineTo(hx + ex + 16, hy - 48); ip.close(); c.drawPath(ip, fp('#F2B4A4'))
    # snout (drawn first, the head covers its base)
    sl = 120 if dog is None else 80
    sn = skia.Path(); sn.moveTo(hx + 20, hy - 30); sn.quadTo(hx + sl, hy - 10, hx + sl + 10, hy + 18); sn.quadTo(hx + sl - 20, hy + 46, hx + 20, hy + 44); sn.close(); shape(c, sn, col, 4.5)
    c.drawPath(skia.Path().addOval(skia.Rect(hx + 10, hy + 14, hx + sl - 10, hy + 44)), fp(colin))
    circ(c, hx, hy, 66, col, 5)
    circ(c, hx + sl + 6, hy + 14, 14, '#2A1D12', .1); circ(c, hx + sl + 2, hy + 9, 4, '#FFFFFF', .1)
    # eyes + brows
    for k in (-1, 1): _toon_eye(c, hx + 18 + k * 24, hy - 14, 15 if not old else 13, eyes, col, 3)
    if brow: [c.drawLine(hx + 18 + k * 24 - 14, hy - 40 - 8 * brow * (k < 0), hx + 18 + k * 24 + 14, hy - 40 - 8 * brow * (k > 0) + 8 * brow, ink(4.5)) for k in (-1, 1)]
    if old:
        for k in (-1, 1): circ(c, hx + 18 + k * 24, hy - 14, 19, None, 3) if False else c.drawCircle(hx + 18 + k * 24, hy - 14, 19, ink(3, '#5A4A3A'))
        c.drawLine(hx + 24, hy - 14, hx + 12, hy - 14, ink(3, '#5A4A3A'))
    my = hy + 34
    if mouth in ('open', 'mid', 'o'):
        hh = {'open': 22, 'mid': 11, 'o': 30}[mouth]; w0 = 60 if mouth != 'o' else 70
        oval(c, hx + w0, my - 4, hx + w0 + (44 if mouth != 'o' else 36), my + hh, '#7A2A2A', 3)
    elif mouth == 'sad':
        q = skia.Path(); q.moveTo(hx + 50, my + 10); q.quadTo(hx + 76, my - 6, hx + 104, my + 10); c.drawPath(q, ink(4))
    elif mouth == 'grin':
        q = skia.Path(); q.moveTo(hx + 40, my - 2); q.quadTo(hx + 80, my + 30, hx + 116, my - 2); q.close(); shape(c, q, '#FFFFFF', 3.5)
    else:
        q = skia.Path(); q.moveTo(hx + 44, my); q.quadTo(hx + 76, my + 16, hx + 108, my); c.drawPath(q, ink(4))
    if crown:
        cp = [(hx - 50, hy - 52), (hx - 50, hy - 104), (hx - 28, hy - 78), (hx - 4, hy - 118), (hx + 20, hy - 78), (hx + 42, hy - 104), (hx + 42, hy - 52)]
        poly(c, cp, '#F2C84A', 4); circ(c, hx - 4, hy - 70, 9, '#D94F4A', 2)
    c.restore()
    if drip > 0:
        for k in range(8):
            u = (t * 1.3 + k / 8) % 1; circ(c, -150 + k * 45, -140 + 150 * u, 9, '#3A62D8', 2)
    c.restore()

def hauz(c, x, y, s=1.0, t=0.0, col='#2A3E9E', ripple=0.0, splash_k=0.0, front=True):
    """a dyer's big clay vat (हौज़) full of dye, x,y = bottom centre, ~300 wide x 260 tall at s=1"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if front:
        p = skia.Path(); p.moveTo(-160, -250); p.quadTo(-180, -60, -120, 0); p.lineTo(120, 0); p.quadTo(180, -60, 160, -250); p.close(); shape(c, p, '#B8683A', 5)
        for k in (-1, 0, 1): c.drawLine(-150, -200 + k * 60 + 60, 150, -200 + k * 60 + 60, ink(3, '#8A4A2A', 140))
    oval(c, -170, -280, 170, -225, '#C8784A', 5); oval(c, -150, -272, 150, -234, col, 2)
    for k in range(3):
        r = ((t * .8 + k / 3) % 1) if ripple else 0
        if ripple: c.drawOval(skia.Rect(-140 * r, -253 - 16 * r, 140 * r, -253 + 16 * r), ink(3, '#FFFFFF', int(160 * (1 - r) * ripple)))
    if splash_k > 0:
        a = int(255 * max(0, 1 - splash_k))
        for j in range(12):
            ang = math.pi + j * math.pi / 11; r = 40 + 320 * splash_k
            dx, dy = r * math.cos(ang), -260 + r * .8 * math.sin(ang) + 420 * splash_k * splash_k
            c.drawOval(skia.Rect(dx - 16, dy - 24, dx + 16, dy + 24), fp(col, a))
    c.restore()

def rangrez_aangan(c, t=0.0, mode='night', vat_x=1100, vat_col='#2A3E9E', wind=1.0):
    """the dyer's (रंगरेज़) yard at the edge of the town: mud walls, colourful cloths on lines, 3 vats (red, yellow, indigo at vat_x)"""
    if mode == 'night':
        _grad(c, '#0E1838', '#2E3E6A', 0, 700); _stars(c, t, 40, 400); _moon(c, 1650, 150)
    else:
        _grad(c, '#8FD0EC', '#F4ECD0', 0, 700)
    rect(c, 0, 560, 1920, 1080, '#8E6A4A' if mode == 'night' else '#C8A06A', 0)
    mud_wall(c, 0, 1920, 700, 240)
    for k, x in enumerate((140, 1760)):
        rect(c, x - 110, 330, x + 110, 700, '#A8785A' if mode == 'night' else '#C89A64', 5); poly(c, [(x - 140, 340), (x, 230), (x + 140, 340)], '#8A5E3A', 5)
        rect(c, x - 28, 580, x + 28, 700, '#3A2614', 4)
    c.drawLine(0, 380, 1920, 350, ink(4, '#5A4A3A'))
    for k in range(9):
        cx = 120 + k * 210; cc = ('#E8302A', '#F2C820', '#2A48C8', '#E8457A', '#2AB04A', '#F28A1A')[k % 6]
        sw_ = 10 * math.sin(t * 2 * wind + k)
        p = skia.Path(); p.moveTo(cx - 80, 376 - k * 3.3); p.lineTo(cx + 80, 370 - k * 3.3); p.lineTo(cx + 80 + sw_, 530 - k * 3); p.lineTo(cx - 80 + sw_, 540 - k * 3); p.close(); shape(c, p, cc, 3.5)
    rect(c, 0, 700, 1920, 1080, '#A8825A' if mode == 'night' else '#D4B07A', 4)
    for vx, vc in ((420, '#C8302A'), (720, '#E8B820')):
        hauz(c, vx, 1000, .7, t, vc)
    if vat_x is not None: hauz(c, vat_x, 1000, 1.0, t, vat_col, ripple=.6)
    if mode == 'night': c.drawRect(skia.Rect(0, 0, 1920, 1080), fp('#101838', 70))

def pathar_singhasan(c, x, y, s=1.0, t=0.0, flowers=True):
    """a rock throne in the jungle, decorated with flowers (x,y = bottom centre; the seat top at y - 250*s)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-230, 0); p.lineTo(-210, -250); p.lineTo(-170, -480); p.quadTo(0, -540, 170, -480); p.lineTo(210, -250); p.lineTo(230, 0); p.close()
    shape(c, p, '#8E8A84', 5)
    rect(c, -250, -270, 250, -220, '#A8A49C', 5, r=18); rect(c, -250, -220, 250, 0, '#9A968E', 5, r=10)
    for (a, b, r) in ((-140, -120, 20), (90, -80, 26), (-40, -380, 22), (120, -420, 14)): circ(c, a, b, r, '#7E7A74', .1)
    rect(c, -200, -268, 200, -240, '#C8302A', 3, r=10)
    if flowers:
        for k in range(15):
            a = math.pi * (1.05 + .9 * k / 14); circ(c, 190 * math.cos(a), -330 + 190 * math.sin(a), 16, ('#F28A1A', '#F2C21A', '#E8457A')[k % 3], 2)
    c.restore()

def jaal(c, x, y, w=600, h=420, t=0.0, cut=0.0, sag=1.0):
    """a hunter's rope net draped like a dome over something (x = centre, y = ground, h = dome height).
    cut 0..1 = how much the mice have gnawed open (a growing gap in the middle, loose rope ends)."""
    def top(u): return y - h * (math.sin(math.pi * u) ** .6) + 6 * math.sin(t * 2 + u * 9)
    gap = cut * .28
    cols, rows = 14, 7
    for j in range(cols + 1):
        u = j / cols
        if abs(u - .5) < gap: continue
        p = skia.Path(); p.moveTo(x - w / 2 + u * w, top(u))
        p.lineTo(x - w / 2 + u * w + (u - .5) * 40, y); c.drawPath(p, ink(5, '#8A6A3A'))
    for i in range(1, rows + 1):
        v = i / rows
        p = skia.Path(); first = True
        for k in range(61):
            u = k / 60
            px = x - w / 2 + u * w + (u - .5) * 40 * v; py = top(u) + (y - top(u)) * v * 0 + (y - top(u)) * (v - 1 / rows) if False else top(u) * (1 - v) + y * v
            if abs(u - .5) < gap: first = True; continue
            (p.moveTo if first else p.lineTo)(px, py); first = False
        c.drawPath(p, ink(4.5, '#8A6A3A'))
    p = skia.Path(); first = True
    for k in range(61):
        u = k / 60
        if abs(u - .5) < gap: first = True; continue
        (p.moveTo if first else p.lineTo)(x - w / 2 + u * w, top(u)); first = False
    c.drawPath(p, ink(7, '#6A4A2A'))
    if cut > 0:
        for k in range(6):
            yy = y - h * (.2 + .12 * k); xx = x + (-1 if k % 2 else 1) * gap * w
            c.drawLine(xx, yy, xx + (-1 if k % 2 else 1) * 30, yy + 30 + 6 * math.sin(t * 4 + k), ink(4, '#8A6A3A'))
