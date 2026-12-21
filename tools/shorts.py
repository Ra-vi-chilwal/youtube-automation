"""Vertical YouTube Short (1080x1920, 30 fps) from the cartoon cast — independent of the 16:9 film engine.

    sys.path.insert(0, os.path.expanduser('~/yt/tools')); from shorts import Short
    sh = Short(folder, 'short_script.txt')        # makes short_vo.wav + short_words.json with the Kokoro voice (hf_alpha)
    T, E = sh.cue, sh.end                           # same as the film: start / end time of a phrase
    sh.scene(0, lambda c, t: (courtyard(c, t), actor(c, 960, 1010, .8, BIRBAL, t, talk=sh.talking(t, 'बीरबल बोले', 'पक जाएगी'))), cx=960)
    sh.scene(T('अगले दिन'), ..., cx=700, zoom=(1.0, 1.1))
    sh.title('बीरबल की खिचड़ी', until=3.0)          # big title at the top for the first seconds
    sh.render('short.mp4', music='music/errigal.mp3')

Each scene draws on the normal 1920x1080 set coordinates; the Short shows a 9:16 window of it, centred on cx
(about 600 px of set width is visible), scaled up to fill the 1920 px height. Keep characters within cx ± 280.
Big Hindi subtitles (3–4 words at a time) are burned in automatically.

INSTAGRAM SAFE ZONE (2026-12-06): Instagram posts/feed crop the vertical video to the centre (square on desktop,
4:5 in the app). Everything important must sit in the central square, screen y 420..1500 = set y 240..845.
So in Shorts put feet on the ground at  GS = 830  (not 1010), heads then land around screen y 600-700,
subtitles sit at the top of that square (y≈450, above the heads, never over props on the ground); the title is at y≈270.
"""
import os, sys, re, json, math, subprocess
sys.path.insert(0, os.environ.get('CHS_ENGINE', os.path.expanduser('~/yt/.studio/complete-history-studio/engine')))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, skia
from cartoon import *
from doc import text as dtext, tw, SERIF, CINZEL

SW, SH, FPS = 1080, 1920, 30
K_ = SH / 1080.0          # set scale so a 1080-tall set fills 1920
GS = 830                  # ground line for characters in Shorts (Instagram-safe)
SUB_Y, TITLE_Y = 450, 270    # subtitles at the top of the central square (above the heads), title just above it

STYLES = {   # rotate daily so the Shorts never look templated (owner 2026-12-21)
    'classic': dict(font=SERIF, sub_size=84, accent='#120A04', button='#E8343A'),          # dark box, cream text (the old look)
    'pill':    dict(font=SERIF, sub_size=80, accent='#2E8A3E', button='#2E8A3E'),          # white pill, dark text, coloured rim
    'karaoke': dict(font=CINZEL, sub_size=92, accent='#FFD600', button='#7A3AA8'),         # no box, outlined words, spoken word turns yellow
    'sticker': dict(font=SERIF, sub_size=80, accent='#FFD600', button='#E8602A'),          # tilted yellow sticker with a hard shadow
}

def outlined(c, s, x, y, size, tf, col, align='center', r=8, a=255):
    """text with a thick dark outline (drawn as offset copies)"""
    for k in range(16):
        ang = k * math.pi / 8; dtext(c, s, x + r * math.cos(ang), y + r * math.sin(ang), size, tf, '#120A04', align, a)
    dtext(c, s, x, y, size, tf, col, align, a)

def _norm(s): return re.sub(r'[^a-z0-9ऀ-ॿ]+', ' ', s.lower()).strip()

class Short:
    def __init__(self, folder, script, voice='hf_alpha', speed=1.05, remake=False, style='classic'):
        """style: look of subtitles / title / end card, one of STYLES (rotate it daily, see tools/daily_style.py)"""
        self.dir = folder; self.scenes = []; self.titles = []; self.style = style
        assert style in STYLES, f'style must be one of {sorted(STYLES)}'
        vo, wj = os.path.join(folder, 'short_vo.wav'), os.path.join(folder, 'short_words.json')
        if remake or not os.path.exists(wj):
            import tempfile, shutil
            engine = os.environ['CHS_ENGINE']; tmp = tempfile.mkdtemp(prefix='shortvo_')   # own folder: never touch the film's words.json
            shutil.copy(os.path.join(folder, script), os.path.join(tmp, 'script.txt'))
            subprocess.run([sys.executable, os.path.join(engine, '..', 'scripts', 'voice.py'), 'script.txt', 'vo.wav',
                            '--voice', voice, '--lang', 'hi', '--flat', '--speed', str(speed)], check=True, cwd=tmp)
            shutil.copy(os.path.join(tmp, 'vo.wav'), vo); shutil.copy(os.path.join(tmp, 'words.json'), wj); shutil.rmtree(tmp)
        self.vo = vo; self.words = json.load(open(wj, encoding='utf-8'))
        self._txt = ''; self._map = []
        for i, w in enumerate(self.words):
            n = _norm(w[2]) + ' '; self._map += [i] * len(n); self._txt += n
        self.end_time = self.words[-1][1] + 1.0

    def _find(self, phrase, nth=1):
        q = _norm(phrase); k = -1
        for _ in range(nth):
            k = self._txt.find(q, k + 1)
            if k < 0: raise KeyError(f'phrase not in short voice: {phrase}')
        return self._map[k], self._map[k + len(q) - 1]
    def cue(self, phrase, nth=1): return self.words[self._find(phrase, nth)[0]][0]
    def end(self, phrase, nth=1): return self.words[self._find(phrase, nth)[1]][1]
    def talking(self, t, a, b=None): return self.cue(a) <= t <= self.end(b or a)

    def scene(self, t0, draw, cx=960, zoom=(1.0, 1.06), cy=540): self.scenes.append((t0, draw, cx, zoom, cy)); self.scenes.sort(key=lambda s: s[0])
    def title(self, s, until=3.0, sub=None): self.titles.append((s, until, sub))
    def endcard(self, image, label='पूरी कहानी', last=4.0):
        """Short -> long video pull (owner 2026-12-15): for the last `last` seconds show the long video's thumbnail
        small inside the Instagram-safe central square with a 'पूरी कहानी ▶' button under it."""
        self._end = (skia.Image.open(image), label, last)

    def _endcard(self, c, t):
        if not getattr(self, '_end', None): return
        img, label, last = self._end; t0 = self.end_time - last
        if t < t0: return
        a = ease(min(1, (t - t0) / .4)); sc = .8 + .2 * a
        w = 800; h = w * img.height() / img.width(); cx, cy = SW / 2, 1010
        c.save(); c.translate(cx, cy); c.scale(sc, sc)
        c.drawRect(skia.Rect(-SW, -SH, SW, SH), fp('#120A04', 110 * a))
        r = skia.Rect(-w / 2, -h / 2, w / 2, h / 2)
        c.drawRRect(skia.RRect.MakeRectXY(r.makeOutset(14, 14), 26, 26), fp('#FFFFFF', 255 * a))
        p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(r, 16, 16), True); c.drawImageRect(img, r, skia.SamplingOptions(skia.FilterMode.kLinear), p); c.restore()
        pulse = 1 + .05 * math.sin(t * 7)
        c.save(); c.translate(0, h / 2 + 105); c.scale(pulse, pulse)
        bw = tw(label, 70, SERIF) + 170
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-bw / 2, -62, bw / 2, 62), 62, 62), fp(STYLES[self.style]['button'], 255 * a))
        dtext(c, label, -38, 24, 70, SERIF, '#FFFFFF', 'center', 255 * a, wght=700)
        tx = bw / 2 - 80; tri = skia.Path(); tri.moveTo(tx - 16, -26); tri.lineTo(tx + 26, 0); tri.lineTo(tx - 16, 26); tri.close()
        c.drawPath(tri, fp('#FFFFFF', 255 * a))
        c.restore(); c.restore()

    def _draw_scene(self, c, i, t):
        t0, draw, cx, zoom, cy = self.scenes[i]
        t1 = self.scenes[i + 1][0] if i + 1 < len(self.scenes) else self.end_time
        u = min(1, max(0, (t - t0) / max(.1, t1 - t0))); z = zoom[0] + (zoom[1] - zoom[0]) * ease(u)
        c.save(); c.translate(SW / 2, SH / 2); c.scale(K_ * z, K_ * z); c.translate(-cx, -cy); draw(c, t); c.restore()

    def _subs(self, c, t):
        if self.style != 'classic': return self._subs_styled(c, t)
        return self._subs_classic(c, t)

    def _chunks_(self):
        if not hasattr(self, '_chunks'):
            self._chunks = []; cur = []
            n = 3 if self.style == 'karaoke' else 4
            for w in self.words:
                cur.append(w)
                if len(cur) >= n or w[2].endswith(('.', '?', '!', ',')): self._chunks.append(cur); cur = []
            if cur: self._chunks.append(cur)
        return self._chunks

    def _subs_styled(self, c, t):
        st = STYLES[self.style]
        for ch in self._chunks_():
            if ch[0][0] - .05 <= t <= ch[-1][1] + .15:
                ws = [w[2].rstrip('.,') for w in ch]; s = ' '.join(ws)
                size = st['sub_size']
                while tw(s, size, st['font']) > SW - 140: size -= 4
                if self.style == 'karaoke':      # no box: white words, the word being spoken turns yellow, thick outline
                    sp = tw(' ', size, st['font']); widths = [tw(w, size, st['font']) for w in ws]
                    x = SW / 2 - (sum(widths) + sp * (len(ws) - 1)) / 2
                    for w, wd, wt in zip(ws, widths, ch):
                        on = wt[0] - .05 <= t <= wt[1] + .05
                        outlined(c, w, x + wd / 2, SUB_Y + size * .95, size * (1.08 if on else 1), st['font'], '#FFD600' if on else '#FFFFFF', 'center', 9)
                        x += wd + sp
                    return
                w_ = tw(s, size, st['font']) + 80; y0 = SUB_Y
                if self.style == 'pill':
                    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(SW / 2 - w_ / 2, y0, SW / 2 + w_ / 2, y0 + size + 54), (size + 54) / 2, (size + 54) / 2), fp('#FFFFFF', 240))
                    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(SW / 2 - w_ / 2, y0, SW / 2 + w_ / 2, y0 + size + 54), (size + 54) / 2, (size + 54) / 2), ink(6, st['accent']))
                    dtext(c, s, SW / 2, y0 + size * .98, size, st['font'], '#2A1D12', 'center', 255)
                elif self.style == 'sticker':
                    c.save(); c.translate(SW / 2, y0 + (size + 50) / 2); c.rotate(-2.5)
                    c.drawRect(skia.Rect(-w_ / 2 + 10, -(size + 50) / 2 + 10, w_ / 2 + 10, (size + 50) / 2 + 10), fp('#120A04', 200))
                    c.drawRect(skia.Rect(-w_ / 2, -(size + 50) / 2, w_ / 2, (size + 50) / 2), fp(st['accent']))
                    c.drawRect(skia.Rect(-w_ / 2, -(size + 50) / 2, w_ / 2, (size + 50) / 2), ink(5, '#120A04'))
                    dtext(c, s, 0, size * .42, size, st['font'], '#120A04', 'center', 255); c.restore()
                return

    def _subs_classic(self, c, t):
        # chunks of up to 4 words, split at sentence ends
        if not hasattr(self, '_chunks'):
            self._chunks = []; cur = []
            for w in self.words:
                cur.append(w)
                if len(cur) >= 4 or w[2].endswith(('.', '?', '!', ',')): self._chunks.append(cur); cur = []
            if cur: self._chunks.append(cur)
        for ch in self._chunks:
            if ch[0][0] - .05 <= t <= ch[-1][1] + .15:
                s = ' '.join(w[2] for w in ch).rstrip('.,')
                size = 84
                while tw(s, size, SERIF) > SW - 120: size -= 4
                w_ = tw(s, size, SERIF) + 70
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(SW / 2 - w_ / 2, SUB_Y, SW / 2 + w_ / 2, SUB_Y + size + 50), 30, 30), fp('#120A04', 170))
                dtext(c, s, SW / 2, SUB_Y + size * .95, size, SERIF, '#FFF6D8', 'center', 255, wght=700)
                return

    def frame(self, c, t):
        c.clear(skia.ColorWHITE)
        i = max([k for k, s in enumerate(self.scenes) if s[0] <= t] or [0])
        if i > 0 and t < self.scenes[i][0] + .35:
            self._draw_scene(c, i - 1, t)
            c.saveLayerAlpha(None, int(255 * ease((t - self.scenes[i][0]) / .35))); self._draw_scene(c, i, t); c.restore()
        else: self._draw_scene(c, i, t)
        for (s, until, sub) in self.titles:
            if t < until + .4 and self.style != 'classic':
                self._title_styled(c, t, s, until, sub); continue
            if t < until + .4:
                a = min(1, (until + .4 - t) / .4)
                size = 120
                while tw(s, size, SERIF) > SW - 100: size -= 6
                c.drawRect(skia.Rect(0, TITLE_Y, SW, TITLE_Y + 40 + size + (80 if sub else 30)), fp('#120A04', 150 * a))
                dtext(c, s, SW / 2, TITLE_Y + 30 + size, size, SERIF, '#FFD600', 'center', 255 * a, wght=700)
                if sub: dtext(c, sub, SW / 2, TITLE_Y + 120 + size, 54, SERIF, '#FFFFFF', 'center', 255 * a, wght=600)
        self._endcard(c, t)
        self._subs(c, t)

    def _title_styled(self, c, t, s, until, sub):
        st = STYLES[self.style]; a = min(1, (until + .4 - t) / .4); pop_ = .7 + .3 * ease(min(1, t / .35))
        size = 124
        while tw(s, size, CINZEL) > SW - 140: size -= 6
        c.save(); c.translate(SW / 2, TITLE_Y + 40 + size / 2); c.scale(pop_, pop_)
        if self.style == 'karaoke':
            outlined(c, s, 0, size * .4, size, CINZEL, '#FFD600', 'center', 12, 255 * a)
        elif self.style == 'pill':
            w_ = tw(s, size, CINZEL) + 110
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w_ / 2, -size * .62, w_ / 2, size * .62), size * .62, size * .62), fp(st['accent'], 255 * a))
            dtext(c, s, 0, size * .38, size, CINZEL, '#FFFFFF', 'center', 255 * a)
        else:
            c.rotate(-3); w_ = tw(s, size, CINZEL) + 90
            c.drawRect(skia.Rect(-w_ / 2 + 12, -size * .6 + 12, w_ / 2 + 12, size * .6 + 12), fp('#120A04', 210 * a))
            c.drawRect(skia.Rect(-w_ / 2, -size * .6, w_ / 2, size * .6), fp('#FFFFFF', 255 * a))
            dtext(c, s, 0, size * .38, size, CINZEL, '#D94F4A', 'center', 255 * a)
        c.restore()

    def still(self, t, out):
        s = skia.Surface(SW, SH); self.frame(s.getCanvas(), t); s.makeImageSnapshot().save(out, skia.kPNG)

    def render(self, out, music=None, music_db=-21):
        n = int(self.end_time * FPS); tmp = os.path.join(self.dir, '_short_video.mp4')
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{SW}x{SH}', '-r', str(FPS), '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
        surf = skia.Surface(SW, SH)
        for f in range(n):
            self.frame(surf.getCanvas(), f / FPS)
            ff.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        ff.stdin.close(); ff.wait()
        if music and os.path.exists(music):
            fc = f'[1:a]volume={music_db}dB,aloop=loop=-1:size=2e9,atrim=0:{self.end_time:.2f},afade=t=out:st={self.end_time - 1.5:.2f}:d=1.5[m];[2:a]apad[v];[v][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]'
            cmd = ['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', music, '-i', self.vo, '-filter_complex', fc, '-map', '0:v', '-map', '[a]',
                   '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out]
        else:
            cmd = ['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', self.vo, '-map', '0:v', '-map', '1:a', '-af', 'loudnorm=I=-14:TP=-1.5',
                   '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out]
        subprocess.run(cmd, check=True); os.remove(tmp)
        return out
