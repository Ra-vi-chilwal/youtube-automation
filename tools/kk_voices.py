"""Kissa-Kothri's own 4 narrator voices (owner picked all 4 on 2026-12-24; rotate one per day, see daily_style.py).
They are mixes of Kokoro's Hindi voice styles (free, Apache-2.0), added as extra entries to Kokoro's voices file,
so every tool can use them by name:  voice.py ... --voice kk2   ·   Short(..., voice='kk3').
Run once after setup (setup.sh does it). Safe to run again."""
import os, sys, numpy as np
PATH = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else '~/.hds/kokoro/voices-v1.0.bin')
MIXES = {   # name: {kokoro voice: weight}           gender
    'kk1': {'hf_beta': 1.0},                          # F  (sample 1, the 24 Dec video voice)
    'kk2': {'hf_alpha': .6, 'hf_beta': .4},           # F  (sample 2)
    'kk3': {'hm_psi': .7, 'hm_omega': .3},            # M  (sample 3)
    'kk4': {'hf_beta': .75, 'hm_psi': .25},           # F, a bit deeper (sample 4)
}
v = dict(np.load(PATH))
for name, mix in MIXES.items():
    v[name] = sum(w * v[k] for k, w in mix.items()).astype(np.float32)
with open(PATH, 'wb') as f: np.savez(f, **v)
print('kk voices ready:', ', '.join(MIXES), 'in', PATH)
