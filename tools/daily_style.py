"""Today's variety plan (owner 2026-12-21: no templated look — change voice, music and Short look every day).

    python3 ~/yt/tools/daily_style.py [YYYY-MM-DD] [series]
    series: panchatantra | akbar | pari | betaal | raja   (today's series from the CURRENT MODE rotation)

Prints (and as JSON with --json) which voice, music, Short look, narration device and Short hook to use.
Rotations have different lengths, so the same combination does not come back for weeks.
Follow it, and write the plan into notes.txt and the done.txt line ("style: ...").
"""
import sys, json, datetime

VOICES = ['kk1', 'kk2', 'kk3', 'kk4']      # owner 2026-12-24: our own 4 mixed voices (tools/kk_voices.py), one per day: 24 Dec kk1, 25 kk2, 26 kk3, 27 kk4, ...
MALE = {'kk3'}
# owner 2026-12-29 (live, after listening to samples): from 2026-12-30 use only the 3 pure Kokoro voices he liked —
# hf_beta (female), hm_omega (male), hm_psi (male). Rejected: Chatterbox, the kk mixes, hf_alpha.
PURE = ['hm_omega', 'hf_beta', 'hm_psi']
PURE_FROM = datetime.date(2026, 12, 30)
SHORT_LOOKS = ['pill', 'karaoke', 'sticker', 'classic', 'karaoke', 'pill', 'sticker']
MUSIC = {
    'panchatantra': ['bansuri', 'marimba', 'ukulele', 'errigal'],
    'akbar':        ['marimba', 'sitar', 'ukulele', 'errigal'],
    'pari':         ['musicbox', 'bansuri', 'ukulele'],
    'betaal':       ['rahasya', 'sitar', 'rahasya', 'errigal'],
    'raja':         ['sitar', 'marimba', 'bansuri', 'errigal'],
}
NARRATION = [
    'सीधा कथावाचक (warm storyteller, the classic way)',
    'दादी/नानी सुनाती है: a cartoon दादी opens and closes the film with 2-3 kids around her (use DADI-style specs), the tale in between',
    'कहानी का एक किरदार ख़ुद सुनाता है (first person: "मैं हूँ कम्बू कछुआ..."), still kid-friendly',
    'बच्चों से बात करता कथावाचक: asks the viewer 2-3 small questions during the story ("बताओ, अब क्या होगा?") and pauses',
    'कहानी की कोई चीज़ सुनाती है (पेड़, नदी, चाँद, सिंहासन, कुआँ...) as a friendly narrator',
]
SHORT_HOOKS = [
    'सवाल से शुरू (a question in the first 1-2 s)',
    'किरदार सीधे कैमरे से बात करता है (a character speaks to the viewer first)',
    'सबसे मज़ेदार पल पहले, फिर "ये कैसे हुआ?" (start on the funniest moment, then rewind)',
    'पहेली: tell the setup, ask "बताओ आगे क्या होगा?", 1 s pause, then the twist',
    'गिनती/रेस: a countdown or race against time drives the Short',
]

def plan(day, series):
    i = (day - datetime.date(2026, 12, 22)).days
    j = (day - datetime.date(2026, 12, 24)).days
    v = VOICES[j % 4]; sv = 'kk2' if v in MALE else 'kk3'      # the Short gets a voice of the other gender
    if day >= PURE_FROM:
        v = PURE[(day - PURE_FROM).days % 3]; sv = 'hf_beta' if v != 'hf_beta' else 'hm_psi'
    mus = MUSIC.get(series, MUSIC['panchatantra']); m = mus[(i // 5) % len(mus)]
    sm_opts = [x for x in mus if x != 'errigal' and x != m] or ['marimba']   # Shorts: never errigal (a claim blocks Shorts > 1 min)
    sm = sm_opts[(i // 5) % len(sm_opts)]
    return dict(date=day.isoformat(), series=series, video_voice=v, short_voice=sv,
                video_music=m, short_music=sm, music_seed=int(day.strftime('%Y%m%d')),
                short_look=SHORT_LOOKS[i % len(SHORT_LOOKS)], narration=NARRATION[i % len(NARRATION)],
                short_hook=SHORT_HOOKS[(i * 2 + 1) % len(SHORT_HOOKS)])

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    day = datetime.date.fromisoformat(args[0]) if args else datetime.date.today()
    p = plan(day, args[1] if len(args) > 1 else 'panchatantra')
    if '--json' in sys.argv: print(json.dumps(p, ensure_ascii=False)); sys.exit()
    for k, v in p.items(): print(f'{k:12s} {v}')
    print('\nHow to use:')
    print(f"  voice : python3 $CHS_ENGINE/../scripts/voice.py script.txt vo.wav --voice {p['video_voice']} --lang hi --speed 0.92 --doc-speed 0.86")
    print(f"  short : Short(D, 'short_script.txt', voice='{p['short_voice']}', style='{p['short_look']}', speed=1.0)")
    for kind, m in (('music/ (video)', p['video_music']), ('short music', p['short_music'])):
        if m == 'errigal': print(f'  {kind}: cp ~/yt/music/errigal.mp3   (credit: Kevin MacLeod, CC BY 4.0)')
        else: print(f"  {kind}: python3 ~/yt/tools/music_gen.py {m} <file>.mp3 --seed {p['music_seed']}   (credit: original music made for Kissa-Kothri)")
