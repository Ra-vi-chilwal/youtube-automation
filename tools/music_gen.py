"""Original background music for Kissa-Kothri (all synthesized in code, so no licence or Content ID issues).

    python3 ~/yt/tools/music_gen.py <style> <out.mp3> [--seed N] [--secs 75]

Styles (each a different instrument set, tempo and scale; --seed changes the melody, so every day sounds new):
  bansuri   soft flute melody over a gentle dholak-like beat (jungle / Panchatantra)
  marimba   bouncy wooden mallets + claps (funny / Tenali / Birbal)
  musicbox  slow music box + warm pad (fairy tale / lullaby feel)
  sitar     plucked sitar-like line over a tanpura drone + tabla-ish taps (court / raja)
  rahasya   mysterious but friendly: low drone, bells, soft heartbeat (Vikram-Betaal)
  ukulele   strummed chords + whistle tune (happy, light)
The engine loops the file, levels it and ducks it under the voice; Short.render(music=...) does the same.
Credit line for the description: "Music: original background music made for Kissa-Kothri."
"""
import sys, os, subprocess, argparse, tempfile
import numpy as np

SR = 44100

def midi(n): return 440.0 * 2 ** ((n - 69) / 12)
def env(n, a=.01, d=.25, s=.0, r=.08):
    t = np.arange(n) / SR; e = np.minimum(1, t / max(a, 1e-4))
    dec = np.exp(-(t - a).clip(0) / max(d, 1e-4)) * (1 - s) + s
    e = np.where(t < a, e, dec)
    rel = np.minimum(1, (n / SR - t) / max(r, 1e-4)).clip(0)
    return e * rel

def tone(f, dur, kind='flute', vib=0.0):
    n = int(dur * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * f * t + (vib * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t * 3) if vib else 0)
    if kind == 'flute':
        w = np.sin(ph) + .25 * np.sin(2 * ph) + .08 * np.sin(3 * ph); w += .04 * np.random.default_rng(1).standard_normal(n)
        return w * env(n, .06, .9, .6, .12)
    if kind == 'marimba':
        w = np.sin(ph) * np.exp(-t * 7) + .35 * np.sin(4 * ph) * np.exp(-t * 18) + .2 * np.sin(10 * ph) * np.exp(-t * 40)
        return w * env(n, .002, 2, 0, .03)
    if kind == 'musicbox':
        w = np.sin(ph) * np.exp(-t * 3.5) + .4 * np.sin(2.01 * ph) * np.exp(-t * 6) + .25 * np.sin(5.4 * ph) * np.exp(-t * 12)
        return w * env(n, .002, 4, 0, .05)
    if kind == 'pluck':          # Karplus-Strong string (sitar-ish with a buzz)
        p = max(2, int(SR / f)); buf = np.random.default_rng(int(f)).uniform(-1, 1, p); out = np.zeros(n)
        for i in range(n):
            out[i] = buf[i % p]; buf[i % p] = .5 * (buf[i % p] + buf[(i + 1) % p]) * .996
        out = out + .15 * np.tanh(out * 6)
        return out * env(n, .002, 3, 0, .05)
    if kind == 'pad':
        w = sum(np.sin(ph * (1 + d)) for d in (-.004, 0, .004)) / 3 + .2 * np.sin(2 * ph)
        return w * env(n, dur * .3, 9, .9, dur * .3)
    if kind == 'whistle':
        return (np.sin(ph) + .05 * np.sin(2 * ph)) * env(n, .03, .9, .7, .1)
    if kind == 'bell':
        w = np.sin(ph) * np.exp(-t * 1.6) + .5 * np.sin(2.76 * ph) * np.exp(-t * 3) + .3 * np.sin(5.4 * ph) * np.exp(-t * 5)
        return w * env(n, .002, 6, 0, .1)
    if kind == 'strum':
        return tone(f, dur, 'pluck') * .8
    return np.sin(ph) * env(n)

def drum(kind, dur=.4):
    n = int(dur * SR); t = np.arange(n) / SR; rng = np.random.default_rng(7)
    if kind == 'dha':   return (np.sin(2 * np.pi * (90 + 60 * np.exp(-t * 30)) * t) * np.exp(-t * 9) + .3 * rng.standard_normal(n) * np.exp(-t * 60))
    if kind == 'na':    return (np.sin(2 * np.pi * 420 * t) * np.exp(-t * 22) + .4 * np.sin(2 * np.pi * 860 * t) * np.exp(-t * 30))
    if kind == 'clap':  return rng.standard_normal(n) * np.exp(-t * 35) * .6
    if kind == 'shaker':return rng.standard_normal(n) * np.exp(-t * 60) * .25
    if kind == 'heart': return np.sin(2 * np.pi * 55 * t) * np.exp(-t * 14)
    return np.zeros(n)

SCALES = {'major_pent': [0, 2, 4, 7, 9], 'minor_pent': [0, 3, 5, 7, 10], 'bhairav': [0, 1, 4, 5, 7, 8, 11], 'kafi': [0, 2, 3, 5, 7, 9, 10],
          'major': [0, 2, 4, 5, 7, 9, 11]}
STYLES = {
    'bansuri':  dict(bpm=84, scale='major_pent', lead='flute', vib=4.0, root=62, drums=[('dha', 0), ('na', 1), ('na', 1.5), ('dha', 2), ('na', 3)], pad=True, drone=False),
    'marimba':  dict(bpm=108, scale='major', lead='marimba', root=60, drums=[('clap', 1), ('clap', 3), ('shaker', .5), ('shaker', 1.5), ('shaker', 2.5), ('shaker', 3.5)], pad=False, bass=True),
    'musicbox': dict(bpm=72, scale='major', lead='musicbox', root=72, drums=[], pad=True, drone=False),
    'sitar':    dict(bpm=80, scale='kafi', lead='pluck', root=62, drums=[('dha', 0), ('na', .75), ('na', 1.5), ('dha', 2), ('na', 2.5), ('na', 3.25)], pad=False, drone=True),
    'rahasya':  dict(bpm=66, scale='minor_pent', lead='bell', root=69, drums=[('heart', 0), ('heart', .4)], pad=True, drone=True),
    'ukulele':  dict(bpm=100, scale='major_pent', lead='whistle', root=72, drums=[('shaker', k * .5) for k in range(8)] + [('clap', 1), ('clap', 3)], pad=False, strum=True),
}
CHORDS = [[0, 4, 7], [5, 9, 12], [7, 11, 14], [9, 12, 16], [2, 5, 9]]

def place(buf, x, t, g=1.0, pan=0.0):
    i = int(t * SR); j = min(len(buf), i + len(x))
    if j <= i: return
    buf[i:j, 0] += x[:j - i] * g * (1 - max(0, pan)); buf[i:j, 1] += x[:j - i] * g * (1 + min(0, pan))

def make(style, secs=75.0, seed=1):
    st = STYLES[style]; rng = np.random.default_rng(seed)
    beat = 60 / st['bpm']; bar = 4 * beat; nbars = int(secs / bar); N = int((nbars * bar + 4) * SR)
    out = np.zeros((N, 2)); sc = SCALES[st['scale']]; root = st['root'] + int(rng.integers(-2, 3))
    prog = [CHORDS[k] for k in ([0, 3, 1, 2] if rng.random() < .5 else [0, 1, 3, 2])]
    if rng.random() < .4: prog = [CHORDS[k] for k in (0, 4, 1, 2)]
    # a 2-bar motif, repeated with small variations -> catchy but changes with the seed
    deg = [int(rng.integers(0, len(sc) * 2)) for _ in range(8)]
    rhythm = rng.choice([[1, 1, .5, .5, 1, 1, 1, 2], [.5, .5, 1, .5, .5, 1, 2, 2], [1, .5, .5, 1, 1, .5, .5, 3], [1.5, .5, 1, 1, 1.5, .5, 2, 0]])
    for b in range(nbars):
        t0 = b * bar; ch = prog[b % 4]
        if st.get('pad'):
            for n_ in ch: place(out, tone(midi(root - 12 + n_), bar * 1.1, 'pad'), t0, .10)
        if st.get('drone'):
            for n_ in (root - 24, root - 17, root - 12): place(out, tone(midi(n_), bar * 1.05, 'pad'), t0, .09)
        if st.get('bass'):
            for k in range(4): place(out, tone(midi(root - 24 + ch[0] + (7 if k % 2 else 0)), beat * .9, 'marimba'), t0 + k * beat, .35)
        if st.get('strum'):
            for k in range(4):
                for j, n_ in enumerate(ch): place(out, tone(midi(root - 12 + n_), beat * 1.2, 'pluck'), t0 + k * beat + j * .018, .10, pan=-.2)
        for (d, at) in st['drums']: place(out, drum(d), t0 + at * beat, .5 if d in ('dha', 'heart') else .3, pan=.15)
        # melody: play the motif on bars 2-3 of every 4, rest on others (breathing room under the voice)
        if b % 4 in (1, 2) and b > 0:
            t = t0; var = int(rng.integers(-1, 2)) if b % 8 == 2 else 0
            for k, (dg, du) in enumerate(zip(deg, rhythm)):
                if du <= 0 or t >= t0 + 2 * bar: break
                dg2 = dg + (var if k > 5 else 0); octv, i = divmod(dg2, len(sc))
                f = midi(root + sc[i] + 12 * octv)
                place(out, tone(f, du * beat * 1.05, st['lead'], st.get('vib', 0.0)), t, .22, pan=-.1)
                t += du * beat
    # simple room reverb (two feedback delays)
    for dly, g in ((.113, .28), (.171, .22)):
        d = int(dly * SR)
        for _ in range(3): out[d:] += out[:-d] * g; g *= .5
    out /= np.abs(out).max() + 1e-9; out *= .8
    fade = int(1.5 * SR); out[:fade] *= np.linspace(0, 1, fade)[:, None]; out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    return out

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('style', choices=sorted(STYLES)); ap.add_argument('out')
    ap.add_argument('--seed', type=int, default=1); ap.add_argument('--secs', type=float, default=75)
    a = ap.parse_args()
    import soundfile as sf
    x = make(a.style, a.secs, a.seed); tmp = tempfile.mktemp(suffix='.wav'); sf.write(tmp, x, SR)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-b:a', '160k', a.out], check=True); os.remove(tmp)
    print('wrote', a.out)
