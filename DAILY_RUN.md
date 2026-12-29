# DAILY RUN: make today's Hindi cartoon kahani (video + Short) and deliver it

You run unattended in a fresh cloud session every morning for Ravindar's **Hindi history/documentary YouTube channel**. Nobody is watching, so never ask questions: decide, and note your decisions in `notes.txt`. The result he receives is **video.mp4 + thumbnail.jpg + upload.txt**, sent with SendUserFile. He uploads them himself.

Time budget: about 2.5 hours in total. The render itself takes ~40 minutes for 10 minutes of film.

## ★★★★★ OWNER 2026-12-29 — VOICES (every day from 2026-12-30, horror days and normal days)
Only the 3 pure Kokoro voices the owner picked: **hf_beta (female), hm_omega, hm_psi (male)** — `tools/daily_style.py` rotates them
(video voice + a different Short voice; video `--speed 0.92 --doc-speed 0.86`, Short `speed=1.0`). This replaces the kk1..kk4 rotation below.
No kk mixes, no hf_alpha, no Chatterbox. Don't install other TTS models without the owner asking.

## ★★★★★ OWNER 2026-12-29 — NEW WAY OF TELLING THE KAHANI (researched 2026-12-29; horror days first, the general rules every day)
Owner (live): "kahani sunane ka tarika bhi change karo… horror kahani start kaise hoti hai, kaise sunayi jaati hai, poora flow". Research
(sources in episodes/2026-12-29_sooni-haveli/sources.md, "Narration research") turned into rules. Write the script to THIS flow, then read it
aloud once in your head as a listener and cut whatever slows it.
**A. Opening (first 10–30 s) — no greeting, no "आज की कहानी है", no channel name before the hook.**
   1. Drop into the scariest moment already happening, in the PRESENT tense ("दरवाज़े पर दस्तक हो रही है…"), in 3–5 very short sentences.
   2. Before the monster: one small, ordinary thing that is WRONG (a clock that doesn't tick, a neighbour standing still in the rain at 2 AM).
   3. End the hook on an open question the video answers only at the end ("तो फिर… बाहर कौन था?"). Then a 1-line promise, e.g.
      "इस रात का सच, कहानी के आख़िर में पता चलेगा." Only after that the title card / narrator name (≤ 1 line).
**B. Middle — dread, not shocks.**
   4. One creepy RULE of the place + ONE recurring small anomaly that comes back every chapter, a little worse each time.
   5. Clues in threes, each stronger (seen → heard → touched); the viewer should guess a sliver before the hero does (that's dread).
   6. Escalate by ADDING a new threat or a ticking clock ("सुबह होने में अभी तीन घंटे बाक़ी थे"), never by repeating the same scare.
   7. Silence beats: after every scare line a "…" pause line, then a quiet, ordinary sentence (relief) before the next build.
   8. Sound and touch over sight: name one specific sound/smell per scene (पायल की छम, गीली मिट्टी की गंध, ठंडी हवा) — sparse, precise.
   9. Hide the monster: show parts first (shadow, feet, hair, eyes in the dark); the full look only at the mid-point shock.
   10. The hero doubts himself once ("शायद मेरा वहम था…") — then the next clue proves it wasn't.
**C. Reveal + ending.**
   11. Explain late and only half: the twist must be set up by the clues (re-watchable), small and personal beats big and loud.
   12. Never "it was all a dream / in his head", never "the narrator was dead all along" (overused).
   13. Climax: the hero beats it with something planted early (yesterday: the key + the stopped clocks). Violence always off screen.
   14. Last 15 s: a quiet aftermath, then ONE chilling final image/line (yesterday: the watch stopped at 3:33), then the viewer question.
**D. Narration / voice (write it for the ear).**
   15. Sentences ≤ 10 words in the hook and at every scare; longer, calm sentences only in the relief beats.
   16. Climaxes in the present tense even in a past-tense story ("मैं कुंडी छूता हूँ… और तभी…").
   17. Speak to the listener 2–3 times ("सोचिए, आप उस वक़्त वहाँ होते…", "आप होते तो क्या करते?") — open loops keep them watching.
   18. Every chapter ends on a cliff line ("और तब मैंने देखा… उसकी कोई परछाईं नहीं थी."), and the next chapter's first line answers it.
   19. Max 1–2 jump scares per video; the rest is build-up. Put "…" before every reveal word so the voice pauses.
   20. Normal (non-horror) days: rules 1, 3, 15, 17, 18 apply to every kahani too (hook in present tense, open question, short lines, talk to
       the viewer, cliff line at each chapter end) — keep the kids' tone and happy ending there.

## ★★★★ OWNER 2026-12-28 — HORROR DAYS: 2026-12-29 and 2026-12-30 only (overrides everything below on those two dates)
Owner (2026-12-28, live): "kyunki kahani wali videos chal nahi rahi" (the kids-kahani videos aren't getting views) — so try horror. Sent https://www.youtube.com/watch?v=cHGUXF9-Mds — "mujhe iss type ki video chahiye … agle 2 din horror video bna ke do".
His answers: style = **cartoon bhoot kahani** (bhootiya haveli / chudail / bhoot, darr + suspense, the secret comes out at the end);
audience = **adults — Made for kids = NO**; **the Short is horror too**.
**The reference (from the owner's screenshot, 2026-12-28; the page itself can't be fetched — rate limit / youtube.com blocked):**
"40 थालियों में मांस, सिर्फ़ 1 में रोटी! 😨 | पिशाचों के गाँव का रहस्य | | Hindi Horror Story-Part 1" — channel **Kyu Gatha** (@kyugatha),
**1.1M views, 9.8K likes, uploaded 23 Dec 2026** (a 5-day-old video at 1.1M = what is working right now). Description opens: "इस गाँव में 10 साल से
किसी ने पलक नहीं झपकाई… क्योंकि पिशाच पलक नहीं झपकाते।" and "पूरे गाँव में इंसान सिर्फ़ एक है: एक बच्चा…". What makes it work (copy the
FORMAT, never its story, title wording or characters):
   - **Title hook = one strange, specific, countable detail + a mystery**: "<number> <ordinary things>, सिर्फ़ 1 <odd one out>! 😨 | <जगह> का रहस्य | Hindi Horror Story" (one complete story, no "Part").
   - **A creepy RULE of a place** (nobody blinks, everyone eats meat but one plate has roti…) that the viewer slowly decodes; the "normal-looking"
     people are the monsters; the hero is the only human and doesn't know it at first.
   - **First-person narration** by the hero ("मैंने पूछा, अम्मा तुमने मुझे खाया क्यों नहीं?") with quoted dialogue; short sentences; cliff-lines like "क्योंकि…".
   - **Huge face close-ups**: a wrinkled old woman with a dark shawl, bindi, **glowing yellow eyes**, the moon behind; dark blue-black palette;
     slow push-ins; big Hindi subtitles with the key word highlighted in yellow.
   - **Owner's correction (2026-12-28, live): "ye video nhi, iss type m achi horror kahani or clear and good voice m".** So: NOT a copy and
     NOT a Part 1/Part 2 of that video — on each of the 2 days make ONE COMPLETE, really good ORIGINAL horror kahani of this type (creepy place
     rule + only-human hero + slow reveal + strong ending), a different story each day. Our story must be our own (not पिशाचों का गाँव, not the
     40-plates idea): e.g. a village where nobody's shadow falls / every clock stops at 3:33 / a house where the old amma serves one extra plate.
     Look: 2D cartoon (tools/cartoon.py) pushed toward the reference — dark night palette, giant close-ups (s 1.6–2.4) with glowing eyes,
     slow zooms, long creepy stares, whispers and silence in the mix.
   - **"Achi kahani":** plan it before writing — a hook in the first 10 s, 3 rising creepy clues the viewer can notice, a mid-point shock, a
     twist the clues fairly set up, and a satisfying ending (escape / the curse broken / a last chilling line). Read the script once as a viewer
     and cut anything confusing or slow.
   - **"Clear and good voice":** ONE pure Kokoro voice, never a kk mix. **Owner 2026-12-29 (after samples): only hf_beta (female), hm_omega,
     hm_psi (male)** — daily_style.py now rotates exactly these (video `--speed 0.92 --doc-speed 0.86`, Short `speed=1.0`); use what it prints.
     Rejected by the owner: Chatterbox (Resemble AI), the kk1..kk4 mixes, hf_alpha.
     Write for the ear: short sentences, everyday Hindi words, numbers as words, a "." after every sentence, no long English words, "…" pauses
     before reveals. Keep the music low under the voice (rahasya, quieter than usual) so every word is clear. After voicing, check words.json:
     if any sentence is read too fast or a word is garbled, rewrite that sentence and re-voice.

1. **On 2026-12-29 and 2026-12-30 make a cartoon horror kahani instead of the series rotation.** The rotation pauses: when finding the next
   series, skip `HORROR` lines in done.txt. On 2026-12-31 resume with विक्रम-बेताल कहानी 3 (after the परी day of 2026-12-28) — unless the owner says otherwise.
2. **Trend check (same ★★★ rule, horror version):** WebSearch + vidIQ for big Hindi horror-cartoon / bhoot-kahani channels and their recent uploads;
   write real numbers in sources.md and pick the kind of horror tale that is working (bhootiya haveli, chudail, purana kuan, raat ki train, gudiya…).
   Two different tales on the two days (e.g. day 1 a haunted haveli/village, day 2 a different setting). Never invent numbers.
3. **Story:** an ORIGINAL cartoon bhoot kahani (or a public-domain folk ghost tale, said honestly) — cold open on the scariest moment, then
   suspense that builds over 5–7 chapters, a twist/reveal at the end (the ghost's secret, why it haunts, how it is freed or defeated), ~7–9 min.
   Scary atmosphere is fine (dark night, whispers, footsteps, a shadow at the window, a sudden face, creepy laughter), but **cartoon only, no gore,
   no blood, no killing shown, no self-harm/suicide, no harm to children, no real place or real person presented as truly haunted, no religious
   or caste angle, no black-magic how-to.** End with a one-line सीख or a chilling last line + the question to the viewer + the channel outro line.
   The दादी frame and the "for kids" tone rules don't apply on these two days; keep the narration device from daily_style.py if it fits a horror tale.
4. **Look:** 100% cartoon from tools/cartoon.py, night palette, fog, moonlight, flicker. Reuse forest_night, cremation_ground, haveli/haveli_andar,
   hut_room_night, kuan, ullu, betaal()-style spirits; ADD and commit horror pieces (a chudail with long hair + backward feet, a bhootiya haveli
   with broken windows, a ghost/saaya, a doll, lantern, cobwebs, flicker/lightning effects, a jump-scare zoom). Same quality rules as ★★★ 3
   (new scene every ~4 s, close-ups, movement, one "scare" moment per chapter instead of the wow effect). Check every still before rendering.
5. **Voice / music:** run `python3 ~/yt/tools/daily_style.py <today> betaal` and use only its Short look + narration device (voices: see the "clear and good voice" rule above); music for BOTH video and Short =
   `music_gen.py rahasya` (video seed = music_seed, Short seed = music_seed + 1). Never a song or a copyrighted track.
6. **Short:** its OWN complete horror mini-tale (hook in the first 1–2 s, scare, twist, chilling or relieved ending), 50–90 s, Instagram-safe
   (feet on GS, everything in the central square), ends with the pull line to the long video + endcard. Not a trailer.
7. **Thumbnails:** dark, one scary-but-cartoon face big (≥ 40% of the height), one glow (green/red eyes, lantern), max 3 huge words.
8. **upload.txt:** title style "<कहानी का नाम> | Horror Story in Hindi | Bhoot Ki Kahani | Hindi Horror Cartoon | Darawani Kahani";
   CHECKLIST **Made for kids = NO** · Language Hindi · Category Film & Animation · "Altered or synthetic content" = YES (AI voice) ·
   in the SHORT block also Made for kids = NO; Instagram caption with horror hashtags. Pinned comment line is allowed again (comments are on).
9. **done.txt line:** `YYYY-MM-DD | HORROR | <कहानी> | type: horror | <title> | SHORT: <short title> | style: …`.
10. These 2 days are a test: in notes.txt and the delivery message say what to compare after 2–3 days in YouTube Studio (views in the first 48 h,
   CTR, average view duration vs the last kahani videos) so the owner can decide whether horror stays. In the delivery message also say: "ye 2 horror din hain, Made for kids = NO rakhna"; on 2026-12-30 add that from 2026-12-31 the normal series come back.

## ★★★ OWNER 2026-12-24 — longer, better Shorts + make the kind of story that is working NOW (applies from 2026-12-25, on top of everything below)
Owner: "ab youtube ne shorts ki limit 3min kr di h… achi achi video dikhana… ek baar search kena kis type ki kahani youtube pe chal rhi h ussi type ki create kena".
1. **Shorts can be up to 3 minutes** (YouTube Help "Understand three-minute YouTube Shorts": square/vertical videos uploaded since 2024-10-15, up to 3 min, are Shorts).
   - New Short length: **50–90 s** — a real mini-tale with more scenes, more dialogue and a proper twist, not a rushed 35 s summary. Never over 2:50.
     Voice `speed=1.08`–1.12 (clearer for kids; no more squeezing to 1.18). ≈ 140–220 words.
   - Hook still in the first 1–2 s, a new scene every 2–4 s (don't hold one picture longer than ~5 s), the twist before the last 15 s,
     the pull line + end card in the last ~4 s.
   - Why not longer by default: length data disagrees (quso.ai, 108k Shorts: median views peak at 11–30 s and fall after 45 s; Virlo, Oct 2026:
     90 s–3 min did best for 100K–1M-sub channels, about even for small ones). So 50–90 s, and go past 90 s only when the tale truly needs it.
   - Over 1 minute, ANY copyright claim blocks the Short worldwide (YouTube Help) → only our own `music_gen.py` music (never a song, never errigal on Shorts).
   - Instagram Reels also take up to 3 minutes; the Instagram-safe square rule (feet on GS, 420..1500) still applies.
2. **Trend check every run (before picking the tale):** look at the vidIQ pages of the big Hindi story channels (@hindikahaniyan, Hindi Fairy Tales
   UCsyoNsqE37tZIkuvqVPTa7g, Moral Stories in Hindi, Maha Cartoon TV, Top Toonz Hindi…) — their **recent 30 uploads**, not only the all-time top —
   and note the 3 best recent titles + views in sources.md. Then, inside today's series, pick the tale / angle closest to what is working.
   Found on 2026-12-24 (vidIQ, @hindikahaniyan, Dec 24): all-time top = magic / fairy tales ("रॅपन्ज़ेल" 213.67M, "स्लीपिंग ब्यूटी" 161.93M,
   "जादुई बकरी" 113.54M, "जादुई मछली" 112.73M) + the stepmother story "सौतेली माँ" 177.13M; recent best = "गांव में मंचूरियन" 966.4K
   (village-food comedy — the owner banned that kind on 2026-12-15, so don't make it; the owner was told this number). Top Toonz Hindi top: "गाय के दूध की Chori" 41.26M.
   So: **put जादू in every series** — a magic object/animal (जादुई बकरी, सुनहरी मछली, जादुई घड़ा…), a clear hero vs a greedy/proud rival,
   a big wonder moment, a happy ending. On the परी day, desi retellings of famous public-domain fairy tales (Rapunzel → "लंबे बालों वाली राजकुमारी",
   Sleeping Beauty, Cinderella, the golden fish / goose) are allowed and pull the most views — say honestly that it is a retelling.
   Keep the owner's 5-series rotation and his bans (no village comedy, nothing scary) — the trend only picks WHICH tale and how it's told.
3. **Better-looking videos ("achi achi video"):**
   - Long video: ≥ 1 new scene every ~4 s; at least 1 close-up (s 1.3–1.6) per 3 scenes; a wide establishing shot at every new place;
     characters move (walk in/out, jump, laugh-bounce) in at least half the scenes; every chapter has one "wow" effect (magic_burst, sparkles, transformation).
   - Expressions must match the line (wide eyes + 'o' mouth on surprise, closed eyes + laugh, tears on sad, brow on angry).
   - New set or new prop for every chapter; never the same background more than ~3 scenes in a row.
   - Check the stills contact sheets for EVERY scene before rendering; fix anything cut off, overlapping, too small or empty-looking.
   - Thumbnails: the faces big (fill ≥ 40% of the height), one bright magic glow, max 3 huge words.

## ★★ VARIETY RULES (owner 2026-12-21) — apply on top of CURRENT MODE, every day
Shorts from 2026-12-18 on got "Shown in feed" ≈ 2-3 (YouTube didn't distribute them). YouTube confirmed a Shorts 0-views issue on 2026-12-21,
and its July 2026 policy says "generic, repetitive, or template-based content … with little variation from video to video" can't be monetized.
Owner agreed: **never look templated — change voice, music and the Short's look every day. Keep the same 5 series (owner's answer 2026-12-21: "5 hi rakho").**
1. First run `python3 ~/yt/tools/daily_style.py <today> <series>` (series = panchatantra | akbar | pari | betaal | raja). Follow its plan exactly:
   - **Voice:** video `--voice <video_voice>`, Short `Short(..., voice=<short_voice>)` — the Short always uses the other gender.
     **Owner 2026-12-24: our own 4 voices kk1..kk4** (mixes of Kokoro styles, made by `tools/kk_voices.py`, which setup.sh runs) rotate one per day:
     24 Dec kk1 → 25 kk2 → 26 kk3 → 27 kk4 → kk1 … (kk3 = male; the Short gets kk3, or kk2 on kk3 days). Use exactly what daily_style.py prints.
   - **Music:** `python3 ~/yt/tools/music_gen.py <style> music/bg.mp3 --seed <music_seed>` (original, synthesized in code: bansuri, marimba,
     musicbox, sitar, rahasya, ukulele) or `errigal` when the plan says so. Put only ONE track in the episode's `music/`; the Short gets its own
     (`short_music`) passed to `sh.render(music=...)`. Credit line in upload.txt: "Music: original background music made for Kissa-Kothri."
     (keep the Kevin MacLeod line only when errigal is used).
   - **Short look:** `Short(..., style=<short_look>)` — classic / pill / karaoke / sticker (subtitles, title and end-card button change).
   - **Narration device** (long video) and **Short hook format**: write the script that way (they rotate: storyteller / दादी / a character in
     first person / talking to the kids / an object narrates; Short: question / character to camera / funniest moment first / पहेली / race).
   - Vary scenes too: don't reuse the same opening line ("आज की कहानी है") or the same title card every day; use the plan's device.
2. **Shorts = famous tales** with instant recognition (the ones that worked: टोपी चोर बंदर 1.1k, लकीर छोटी करो 555, सबसे कोमल रानी 331; obscure ones
   got ~5). Pick the best-known short tale of the series.
3. **Research the platform, not only topic demand:** each run, one WebSearch for current YouTube Shorts issues / policy changes (e.g. "YouTube Shorts
   views issue <month year>") and note what you found in notes.txt; if there's a known issue, mention it in the delivery message.
4. Record the plan in notes.txt and append `| style: <video_voice>/<short_voice>, music <video_music>/<short_music>, look <short_look>` to the done.txt line.

## ★ CURRENT MODE (owner's decision, 2026-12-15) — read this first, it overrides the rest
**Every day: one fully-CARTOON Hindi kahani for kids (long video) + one YouTube Short. No history videos, and NO more
"लालची ___ वाला / गाँव में ___" village-comedy stories — the owner found them boring (2026-12-15: "ye bhut boring stories h").
The only invented stories allowed are the परी / जादुई fairy tales of series 5 (owner 2026-12-17: "Mujhe fairy tales typ ki story chahiye").**

1. **Topic: rotate the 5 series, one per day, in this order (continue from the last KAHANI line in done.txt):**
   **पंचतंत्र → अकबर-बीरबल → परी / जादुई कहानी → विक्रम-बेताल → राजा-महाराजा → पंचतंत्र …**
   (Owner 2026-12-17 added series 5 and the first fairy tale comes right after अकबर-बीरबल, i.e. on 2026-12-18. From then on just keep this order.)
   1. **पंचतंत्र / जंगल की कहानी (animals)** — बंदर और मगरमच्छ done 2026-12-16 (animals now in cartoon.py: `monkey()`, `magar()`, `nadi()`, `jamun_tree()`, `bargad()`; see that episode). Then: बातूनी कछुआ और दो हंस · खरगोश और शेर (कुएँ वाली) · नीला सियार ·
      बगुला और केकड़ा · बंदर और कील (लकड़ी का खूँटा) · प्यासा कौआ · हाथी और चूहे · शेर, ऊँट, सियार और कौआ · चतुर लोमड़ी / सियार · मूर्ख गधा · then other पंचतंत्र / हितोपदेश / जातक animal tales.
   2. **अकबर-बीरबल** — next किस्सा from the list in section 2b (बीरबल की खिचड़ी is done): कौवों की गिनती · हथेली पर बाल क्यों नहीं · बैंगन की तारीफ़ · लकीर छोटी करो · जादुई छड़ी · कुएँ का पानी किसका · …
   3. **विक्रम-बेताल** — बैताल पच्चीसी in order (video 1 = the frame story + tale 1), always ending on Betaal's question and Vikram's answer; tell old adult parts in a family-friendly way.
      कहानी 1 (frame story + पद्मावती, 'बेताल का पहला सवाल') done 2026-12-19 — reuse `betaal_tree()`, `betaal_ride()` (Betaal on Vikram's shoulder), YOGI, VAJRA, BUDDHI, PADMA… from cartoon.py; next = कहानी 2.
   4. **राजा-महाराजा** — तेनालीराम और राजा कृष्णदेवराय के किस्से · सिंहासन बत्तीसी (राजा भोज / विक्रमादित्य) · राजा और चतुर मंत्री · जातक/लोककथाओं के राजा वाले किस्से (e.g. राजा और बंदर, सोने का हंस).
   5. **परी / जादुई कहानी (Hindi fairy tale, "Hindi Kahaniya" style)** — owner's choice 2026-12-17 ("Hindi kahaniyan typ"). A NEW invented magic tale each time, the kind
      that tops the big Hindi story channels: vidIQ `@hindikahaniyan` (11.4M subs, 4.61B views, Dec 7 2026) top videos "Jadui Baas Ka Ghar" 16.34M,
      "सोने का जादुई पेड़ | Magical Tree" 9.17M, "4 Garib Betiya | Garib Vs Amir Hindi Fairy Tales" 8.35M, "Jadui Do Raste" 5.43M.
      - **It must feel like a pari-katha, not a village comedy:** a kind poor hero (often a girl/boy/old woman), a real fairy (परी) or magic being
        (जादुई पेड़, बोलने वाला पंछी, जादुई घर/दरवाज़ा/रास्ता, चाँद की परी, बादलों का महल), a magic test of goodness, a wonder (a hut turns into a palace,
        a golden tree, a flying carpet/chariot), a greedy or proud rival who copies the hero and gets a funny (never cruel) comeuppance, a big happy ending and a सीख.
        Lots of colour, sparkle and wonder; dialogue; a little suspense. Not scary.
      - Idea pool (pick a new one, never a theme already in done.txt — मटका, कढ़ाई, पतंग, ऊन, पेड़ of the 12-0x originals are used):
        जादुई बाँस का घर · बादलों वाली परी · सोने के सेब का पेड़ · जादुई दो रास्ते · चाँद पर दादी की झोपड़ी · बोलने वाला तोता और परी रानी ·
        जादुई दर्पण · परी का बटुआ · बर्फ़ की परी (winter) · तारों की सीढ़ी · जादुई जूतियाँ · सात रंग का पंछी · then your own in the same style.
        You may also retell a classic fairy tale desi-style (सिंड्रेला → "गरीब की बेटी और परी", सोने का हंस, लालपरी, अलादीन) if it fits; then say so honestly.
      - बर्फ़ की परी done 2026-12-18 (pari(), PARI_BARF/PINK/GOLD, barf_gaon, barf_mahal, pari_lok, udti_palki, magic_burst, snowman… now in cartoon.py; see that episode).
      - Look: new `pari()` fairy in `tools/cartoon.py` (wings, wand with sparkles, crown, glow, floating; `talk=`) plus sets like `pari_lok` (clouds, rainbow, palace)
        and magic props (sparkle burst, transformation glow). Build them on the first fairy day and commit them. Reuse village/hut sets for the "before".
      - Title style: "<कहानी का नाम> | Hindi Kahani | Jadui Kahaniya | Hindi Fairy Tales | Cartoon". Source line: "ये किस्सा-कोठरी की अपनी परी कथा है."
      - Short on fairy days: its own quick परी/जादुई mini-tale (same fairy, a wish + twist + happy ending), ending with the pull line to the video.
      - done.txt line: `YYYY-MM-DD | KAHANI | परी कथा: <कहानी> | type: fairy | <title> | SHORT: <short title>`.
   - Tell the classic story faithfully (its real plot and characters, told in your own words with lots of dialogue and comedy). Say its source honestly in 1 line
     ("ये कहानी पंचतंत्र से है…", "अकबर-बीरबल के किस्से लोककथाएँ हैं…"). Never copy another channel's script or title wording. Never repeat a tale in done.txt.
   - Still check demand on vidIQ (e.g. `@hindikahaniyan`, `@mahacartoontv`, Moral Stories in Hindi) for the series you're doing today, and write the real numbers in notes.txt and the delivery message. Never invent numbers.
     Known on 2026-12-14/15: Moral Stories in Hindi (3.06M) top videos are animal tales — "बुद्धिमान ऊंट खरगोश और दुष्ट शेर" 19.34M, "बंदर कटहल चोर खरगोश और हिरण" 14.73M; Maha Cartoon TV "शरारती गिलहरी | पंचतंत्र की कहानियां" 4.29M.
   - **Animals:** `tools/cartoon.py` has almost no talking animals yet (cat, cow, bull, fish, chidiya). For पंचतंत्र days draw proper cartoon animal characters in code (monkey, crocodile, lion, rabbit, jackal, crow, tortoise, swans, elephant…) with big eyes, a talking mouth (`talk=`), simple poses, and a river/jungle/tree set; reuse and commit them so later days get faster.
   - Kings/courts: AKBAR, BIRBAL, COURTIER, VIKRAM, `betaal()`, darbar, palace_terrace, cremation_ground (keep it friendly, not scary) already exist; add Tenali/Krishnadevaraya costumes when needed.
   - Title style: "<कहानी का नाम> | Panchatantra Hindi Kahani | Moral Story | Cartoon" (or "| Akbar Birbal Hindi Kahani", "| Vikram Betal Kahani 3", "| Tenali Raman Hindi Kahani").
   - done.txt line: `YYYY-MM-DD | KAHANI | <series>: <कहानी> | type: classic | <title> | SHORT: <short title>`.
2. **Script:** kids-friendly Hindi, simple words, lots of dialogue, the classic tale's own twist and a "सीख" (Vikram-Betal: Betaal's question + Vikram's answer). About **7–9 minutes (~950–1,200 words)**, 5–7 chapters with `[CHAPTER: अध्याय एक | ...]`. Open on the most exciting moment, then "आज की कहानी है ___". End with the सीख, a question to the viewer, and the channel outro line `ऐसी ही और कहानियों के लिए, सब्सक्राइब कीजिए किस्सा-कोठरी.` No real history facts, dates or maps needed. Nothing scary, no violence, no meanness to children, no bad words.
3. **Look: 100% cartoon.** Every shot is a cartoon scene from `tools/cartoon.py` (cast: FARMER, MILKMAN, SETH, SETHANI, WOMAN, OLD_MAN, BOY, GIRL, DADI-style specs, AKBAR/BIRBAL/kings if needed; sets: village, market, house_inside(rich=), courtyard, river_day, darbar, forest_night…; props: cow, glow_pot, magic_tree, coins, khichdi_rig). **No paintings, photos or maps anywhere**, and `Doc(film, chapter_map=None, ...)` so chapter cards are plain. Add new sets/props/costumes to `tools/cartoon.py` when the story needs them and commit them. Template: `episodes/2026-12-03_birbal-khichdi/episode_cartoon.py` (the `X` actor class, `scene()`, `S()`, talk ranges, walking, bubbles). Children are characters at s ≈ 0.6.
4. **Short (every day) — its OWN complete story (owner's rule, 2026-12-06).** Shorts get the most reach and also go to Instagram as a Reel.
   - **Never a trailer/summary of the long video.** Tell a DIFFERENT short classic tale with a full arc: hook question in the first 1–2 s → setup → twist → funny/happy ending → one-line सीख. Own title.
   - **Short → long-video funnel (owner 2026-12-15: "kis type ke short se log videos bhi dekhne aate h", researched):**
     YouTube's own guide says the Short must make sense on its own, should "match the viewer's intent" of the long video it links to, and should put a verbal + visual cue to the long video in its **last ~5 s**; vidIQ calls this "a doorway, not a dead end" (sources: blog.youtube/creator-and-artist-stories/youtube-related-videos-traffic-guide/, vidiq.com/blog/post/youtube-shorts-for-brands/). So:
     1. **Same series as today's video** (Panchatantra video → a quick Panchatantra/animal Short; Akbar-Birbal video → a quick Birbal किस्सा; Vikram-Betal → a short riddle-style किस्सा with Betaal; राजा day → a quick Tenali किस्सा). Same main characters/look, so a viewer who liked it wants the long one.
     2. **Complete story, but ends with a pull**: after the सीख, the last line is `<long video's character> की पूरी कहानी देखो, नीचे लिंक पर! किस्सा-कोठरी.` (replaces the old last line), and for the last ~4 s show the long video's thumbnail.jpg small inside the central square with "पूरी कहानी ▶" (done 2026-12-16: `sh.endcard(os.path.join(D, 'thumbnail.jpg'), 'पूरी कहानी', last=4.2)` — make thumbnail.jpg before rendering the Short).
     3. Hook = a question or a funny/surprising picture in the first 1–2 s (e.g. "बंदर ने अपना दिल पेड़ पर क्यों छोड़ दिया?").
     4. In upload.txt's SHORT block add `RELATED VIDEO (set in YouTube Studio > Content > the Short > Related video): <today's video title>`. Note for the owner: this needs "advanced features" on the channel; YouTube's help page says nothing about made-for-kids videos, so if the option is greyed out, the end-card + spoken line still do the job.
   - **Length 50–90 s** (owner 2026-12-24, see ★★★ above; ≈ 140–220 words at `Short(..., speed=1.1)`). Check `ffprobe`: never over 2:50. Last line: the "पूरी कहानी देखो, नीचे लिंक पर! किस्सा-कोठरी." pull line above.
   - **Alignment / Instagram crop (it was cutting the video):** Instagram shows the vertical video cropped to the centre (square on desktop, 4:5 in the app). `tools/shorts.py` now draws subtitles (y≈450) at the top of the central square and the short title (y≈270, first 2.6 s only) just above it; put every character's feet on `GS` (830), not 1010, keep them within cx ± 280, and props on the ground at GS too. Check stills with the square y 420..1500 drawn on them: faces, props and words all inside.
   - Template: `episodes/2026-12-06_garib-alav/short.py` (`python3 short.py stills`, then `python3 short.py` → `short.mp4`, ~3 min).
5. **Two separate thumbnails (owner's rule, 2026-12-06): never reuse one for the other.**
   - `thumbnail.jpg` = the long video's thumbnail, **1280×720 (16:9)**: cartoon, the 2 main characters big, funny expressions, the key prop, 2–3 huge words. Script `thumb.py`.
   - `short_thumbnail.jpg` = the Short's own thumbnail for the Short's own story, **1080×1920 (9:16, vertical)**, also the Instagram Reel cover: big words and the main character's face inside the central square y 420..1500 (Instagram crops to it), nothing important under the bottom ~300 px. Script `short_thumb.py`. Template: `episodes/2026-12-06_garib-alav/short_thumb.py`.
   - Look at both before sending. On kids' videos never put fire touching or under a character.
6. **upload.txt:** as in section 7, but checklist **Made for kids = YES** · Language Hindi · Category Film & Animation · "Altered or synthetic content" = YES (AI voice) · no pinned-comment line (comments are off on kids videos). Title style: "<कहानी का नाम> | Hindi Kahani | Moral Story | Cartoon". Add a second block for the Short:
   ```
   ===== SHORT =====  (the Short's own story)
   SHORT TITLE: <max ~60 chars, Hindi + #shorts>
   SHORT DESCRIPTION: <1–2 lines + "पूरी कहानी चैनल पर" + 3 hashtags incl. #shorts>
   SHORT TAGS: <8–12 tags>
   CHECKLIST: Made for kids = YES · "Altered or synthetic content" = YES

   ===== INSTAGRAM (same short.mp4 as a Reel, cover = short_thumbnail.jpg) =====
   CAPTION: <1–2 lines Hindi + emoji, the सीख, 5–6 hashtags>
   ```
7. **Deliver:** SendUserFile (proactive): `video.mp4`, `short.mp4`, `thumbnail.jpg` (video), `short_thumbnail.jpg` (Short), `upload.txt`. Then the Hinglish message: today's story + type, one real number for that type, "video + short + dono alag thumbnails + upload.txt bhej diye, YouTube Studio mein upload karke 6-8 PM IST schedule kar do (Short bhi)".
8. Log line: `YYYY-MM-DD | KAHANI | <कहानी> | type: <लालची/जादुई/गरीब-अमीर/...> | <title used>`. Commit `episode.py`, `short.py`, `thumb.py`, `short_thumb.py`, both scripts, `notes.txt`, `upload.txt`, `sources.md` (the demand numbers), `thumbnail.jpg`, `short_thumbnail.jpg`, and any `tools/cartoon.py` changes.

## 0. Setup (~5 min)
```bash
git clone --depth 1 https://github.com/Ra-vi-chilwal/youtube-automation ~/yt && cd ~/yt
bash setup.sh && source .studio/env.sh
```
- If the clone already exists, `git pull` it instead.
- `setup.sh` downloads the free Complete History Studio skill, applies `patches/hindi.patch`, and installs the Hindi fonts and the Kokoro voice.
- Read the skill's `SKILL.md` and its `references/doc.md`. Use `examples/kohinoor/` as your template; it's a working Hindi film.

## 1. Topic
**Format of the day:** see **CURRENT MODE** above: every day is a cartoon KAHANI for kids + a Short. The HISTORY rules in this section and section 2 are paused. A folder in `queue/` always wins, whatever the day.

1. If `queue/` has a folder dated today or earlier that isn't listed in `log/done.txt`, use the oldest one. Its `script.txt` is already written and fact-checked; don't rewrite it.
2. Otherwise pick a **trending** topic, so views come in.
   - Search for what Indian-history videos are getting views **right now**. Sources: vidIQ public stats pages (`vidiq.com/youtube-stats/channel/...`) of big Hindi history/story channels and their recent uploads, YouTube search results, and news hooks (an anniversary this week, a film or series release, a news story about a monument).
   - Write down the real numbers you saw (video title, views, upload date, outlier score). **Never invent numbers.**
   - Choose a topic with proven demand that **isn't in `log/done.txt`** and has plenty of public-domain art. Avoid topics that are mainly communal or political flashpoints, or that are graphic.
   - Prefer specific story angles ("X का Y से फ़रार", "Z का आख़िरी दिन", "क्या सच में ...?") over broad "history of" titles.
3. Folder: `episodes/<YYYY-MM-DD>_<english-slug>/`. Copy the queue folder into it if you used one.

## 2. Research and script (skip if the queue gave you a script)
- Use 8–15 searches, reliable sources first (Britannica, World History Encyclopedia, Smithsonian, reputable historians and newspapers, Indian government culture portals). Write `sources.md` listing every date, number, name and quote with its source.
- Write `script.txt` in Hindi (Devanagari), ~1,150–1,300 words (about 9–10 minutes at the documentary pace):
  - Cold open on the most dramatic true moment (exact date and place), then "ये है ___ की पूरी कहानी".
  - Chapter lines in exactly this form: `[CHAPTER: अध्याय एक | <title>]` (7–9 chapters).
  - End with a question to the viewer, then "कमेंट में ज़रूर बताना".
  - **Channel outro (every video, history and KAHANI, also queue scripts):** the script's very last line is always
    `ऐसी ही और कहानियों के लिए, सब्सक्राइब कीजिए किस्सा-कोठरी.` (the channel is **Kissa-Kothri**, @Kissa-Kothri).
    If a queued script lacks it, add only this line at the end. Show `statement(..., 'सब्सक्राइब करें', sub='किस्सा-कोठरी')` on it in episode.py,
    and keep the last ~15 s calm (a slow push on one picture) so the YouTube end screen fits there.
  - Mark legends ("कहते हैं", "ये किस्सा है, सबूत नहीं") and say where historians disagree. Cut anything you couldn't verify.
  - Keep a neutral, respectful tone on religion, caste and politics. No gore.
  - Use a different storytelling device from the last line of `log/done.txt` (an object narrating, a city, a witness, or a straight storyteller), so the channel never looks templated.
  - End sentences with "." (not "।"). The voice splits sentences on ".".

## 2b. KAHANI rules (used every day, together with CURRENT MODE above; where they differ, CURRENT MODE wins)
- **Series order (the owner's choice, from 2026-12-03): first the complete अकबर-बीरबल series, then विक्रम-बेताल. No alternating.**
  - **Now: अकबर-बीरबल.** One well-known किस्सा per video (or 2 short linked ones), lots of dialogue and Birbal's wit. Never repeat one already in done.txt. Title: "<किस्से का नाम> | <hook> | Akbar Birbal Hindi Kahani". Go roughly in this order, skipping any already done:
    बीरबल की खिचड़ी (done 2026-12-03) · कौवों की गिनती · हथेली पर बाल क्यों नहीं · बैंगन की तारीफ़ · लकीर छोटी करो · जादुई छड़ी (चोर पकड़ना) · कुएँ का पानी किसका · मुर्गी पहले या अंडा · रेत और चीनी · बादशाह की मूँछ किसने खींची · मूर्खों की सूची · तीन सवाल · स्वर्ग की यात्रा · अकबर-बीरबल की पहली मुलाक़ात · then other well-known किस्से with proven demand.
    The **last** Akbar-Birbal video is the series finale: the real Birbal's story (Mahesh Das to Raja Birbal, death in 1586) told as history, with sources. After it, write `SERIES DONE: Akbar-Birbal` in the done.txt line.
  - **After that: विक्रम-बेताल.** Follow the 25 tales of बैताल पच्चीसी in order, one tale per video (tale number in the title, e.g. "विक्रम-बेताल | कहानी 3"), and always end on Betaal's question and Vikram's answer. Video 1 tells the frame story (the yogi, the fruits with rubies, the tree in the burning ground) with tale 1. Tale 1 and some later tales have adult parts in the old texts: tell them in a family-friendly way and note that in notes.txt.
  - After both: the owner decides; until then use the other pools below.
- Other tales (Panchatantra and the rest below) only if both series are done, or the queue says so.
- Choose a classic Indian tale (or 2–3 short linked tales) with proven demand. Check what story videos are getting views now, the same way as in section 1. Good pools:
  - पंचतंत्र and हितोपदेश
  - जातक कथाएँ
  - विक्रम-बेताल (बैताल पच्चीसी) and सिंहासन बत्तीसी
  - अकबर-बीरबल and तेनालीराम (folklore)
  - regional लोक कथाएँ
  - stories behind proverbs ("…वाली कहावत कैसे बनी")
- Style: told like a grandmother's / दास्तानगो's story. Warm and dramatic, with dialogue and suspense, and a clear "सीख" at the end. Open on the most gripping moment of the story, then "आज की कहानी है ___". End with the सीख, the question to the viewer, "कमेंट में ज़रूर बताना", and the channel outro line from section 2.
- **Tell the complete story. Never cut it short.** Aim for **10–11 minutes (~1,350–1,550 words)**. If the story is naturally shorter, add its setting (Akbar's court and Fatehpur Sikri, or Ujjain and Vikramaditya), a second related किस्सा, or the story behind it. Don't pad it with repetition. Use 6–9 chapters with the same `[CHAPTER: अध्याय एक | <title>]` lines.
- Be honest about where a tale comes from, in one or two lines ("ये कहानी पंचतंत्र से है, जिसका श्रेय विष्णु शर्मा को दिया जाता है"; "अकबर-बीरबल के किस्से लोककथाएँ हैं, इतिहास नहीं").
- **Look: CARTOON (the owner's choice, from 2026-12-03).** KAHANI videos are acted out by cartoon characters so viewers stay interested. Use `~/yt/tools/cartoon.py` (built on the studio's puppet engine; all original, drawn in code):
  ```python
  sys.path.insert(0, os.path.expanduser('~/yt/tools')); from cartoon import *
  def court(c, t):
      darbar(c, t)
      a0, a1 = says(film, 'जहाँपनाह, ये तो')                 # mouth moves while this line is spoken
      actor(c, 1510, 760, .62, AKBAR, t, face=-.4, arms=('down', 'gesture'))
      actor(c, 760, 1010, .9, BIRBAL, t, face=.4, talk=a0 <= t <= a1, arms=('chin', 'down'))
      speech(c, t, a0, a1 + .5, 'जहाँपनाह, ये तो...', 760, 140, tail=(-.2, 1))
  doc.scene(T('...'), toon(court), paper_bg=False)
  ```
  - Cast: AKBAR, BIRBAL, COURTIER, COURTIER2, SOLDIER, POOR_MAN, SERVANT, QUEEN, VIKRAM, SAGE, `betaal()` (a friendly-spooky white spirit). Make new costumes with the same spec keys (pagdi, crown, jama, dhoti, sash, beard, tilak…).
  - Sets: `darbar`, `courtyard`, `palace_terrace`, `village`, `night_pond_set`, `forest_night`, `cremation_ground`, plus props like `khichdi_rig`. Write new sets/props in cartoon.py when a story needs them (commit them).
  - Act every sentence out: a new pose, expression (`eyes='wide'`, `mouth='o'`, `brow`), a character walking in (`walk=True` + `lerp` on x), or a new set. `talk=` on whoever is speaking; a `speech()` bubble for the 1–2 key lines of each scene (short, ≤ 8 words). Cut between wide shots and close-ups (s = 1.3–1.6, feet below the frame) via `toon(..., push=, focus=)`.
  - About 80% cartoon. Real public-domain paintings only for the short honest bits (the real Akbar/Birbal facts, Fatehpur Sikri, "ये किस्सा लोककथा है"), with captions. Chapter cards and `statement` text stay as they are.
  - Full working example: `episodes/2026-12-03_birbal-khichdi/episode_cartoon.py` (the `X` actor class and `scene()` builder with talk ranges, walking, banks/water, bubbles). Copy it as the template. Watch out: `T()` ignores punctuation, so a phrase like 'और बीरबल?' can match an earlier line; use longer unique phrases.
  - Check `stills` for every scene: faces not cut off, bubbles inside the frame and not over faces, Hindi joined correctly.
- No violence against children and no scary content. Keep it family-friendly. On the upload checklist write "Not made for kids" (general/family audience). Do NOT mark it as kids content unless it really targets children.
- Title style: "<कहानी का नाम> | <hook> | Hindi Kahani". Hashtags: #HindiKahani #Panchatantra, etc.
- In `log/done.txt` write the format: `YYYY-MM-DD | KAHANI | …` (history lines get `HISTORY`).

## 3. Voice and timings (~8 min)
```bash
python3 $CHS_ENGINE/../scripts/voice.py script.txt vo.wav --voice <video_voice from daily_style.py> --lang hi
```
- Voice: rotate as `tools/daily_style.py` says (owner 2026-12-21: male and female voices, different every day).
- **Background music (every video):** one track in the episode's `music/` folder before rendering — from `tools/music_gen.py` or errigal, as `tools/daily_style.py` says. The engine loops it, levels it and ducks it under the voice, replacing the generated score. Don't commit the episode's `music/` copy.
This writes `vo.wav`, `words.json` (word timings, in the script's own words, so `T('<exact Hindi phrase>')` works) and `chapters.json`.

## 4. Pictures (15–30 per film)
```bash
python3 ~/yt/tools/pics.py search "Aurangzeb portrait"
#  → prints ids like wiki:File:..., met:123, cma:456, aic:789
# put the ones you want in imgs.txt as   name|id   then:
python3 ~/yt/tools/pics.py getlist imgs.txt m2
```
- Wikimedia often answers 429 (too many requests). The tool retries, but use the museum ids (met/cma/aic) as the backup.
- Never use AI images or modern illustrations. (The cartoon scenes drawn in code by `tools/cartoon.py` are our own and are the KAHANI look; they are fine.) Look at each picture (Read the jpg) before you use it.
- If you only get a few pictures, lean on maps, `statement`, `year_title` and different crops of the same painting.

## 5. Edit file `episode.py` (copy the pattern of examples/kohinoor/episode.py)
- `ENGINE = os.environ['CHS_ENGINE']`, the `A()` helper (it skips missing images), `ParchmentMap` boxes, and `chapter_subs` keyed by the exact chapter titles.
- A new picture or map with almost every sentence. Show a map whenever a place is named. Map labels are in Hindi.
- **Every caption, name_card and credit must match the picture actually on screen.** If `A()` fell back to another image or skipped one, change or drop its caption.
- `python3 episode.py info` must list no bad cues.
- `python3 episode.py stills 3 30 60 ...` (one time per scene). Read the contact sheet and fix any cut-off or overlapping text, wrong places, broken Devanagari, or mismatched captions.

## 6. Render (~40 min)
```bash
python3 episode.py all 2        # → episode_final.mp4
```
- If the file is larger than 190 MB, re-encode it: `ffmpeg -i episode_final.mp4 -c:v libx264 -preset veryfast -crf 27 -c:a copy video.mp4`. Otherwise just rename it to `video.mp4`.
- Spot-check 6 frames from the final file.

## 7. thumbnail.jpg and upload.txt
- **thumbnail.jpg** (KAHANI days: **cartoon thumbnail** — render the 2 main characters big from `tools/cartoon.py` in the story's key set with the key prop, funny expressions (shocked king, smug Birbal), and 2–3 big words; see `episodes/2026-12-03_birbal-khichdi/thumbnail_cartoon.jpg`). HISTORY days: 1280×720. Use the strongest public-domain picture, darkened on one side, with a maximum of 3 big Devanagari words in RozhaOne (`$DEVA_FONTS`), yellow or white, with a thick dark outline. Use Pillow with `layout_engine=ImageFont.Layout.RAQM` so the Hindi joins correctly. Look at it.
- **upload.txt**, plain text, ready to paste:
```
TITLE: <best title — Hindi + a few English keywords, curiosity, no false claims>
ALT TITLES: <2 more>

DESCRIPTION:
<2-line hook>

⏱ Chapters
0:00 <cold open>
<one line per chapter, REAL times from chapters.json, rounded down>

📚 Sources
<from sources.md>

🖼 Picture credits
<every m2/*.credit.txt actually used>
Maps: Natural Earth (public domain); historical borders: historical-basemaps by A. Ourednik
Narration voice: Kokoro (Apache-2.0)
Music: "Errigal" by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0 License, http://creativecommons.org/licenses/by/4.0/

<3–5 hashtags>

TAGS: <15–20 comma-separated: Hindi, Hinglish and English>
PINNED COMMENT: <a question that drives comments>
CHECKLIST: Not made for kids · Language Hindi · Category Education · "Altered or synthetic content" = YES (AI voice) · Schedule 6–8 PM IST
```

## 8. Deliver
1. Send it with SendUserFile, status "proactive": `video.mp4`, `thumbnail.jpg`, `upload.txt`.
2. Then send a SendUserMessage in Hinglish, 3–4 lines: today's topic, why it should get views (one real number), "video + thumbnail + upload.txt bhej diye, YouTube Studio mein upload karke 6–8 PM schedule kar do", and anything he must check.

## 9. Save the log
- Append one line to `log/done.txt`: `YYYY-MM-DD | HISTORY or KAHANI | <topic in Hindi> | narrator: <device> | <title used>`.
- Commit `episodes/<folder>/` (script.txt, sources.md, episode.py, imgs.txt, upload.txt, notes.txt only; never mp4/wav/m2) and `log/done.txt`, then `git push`. If the push fails, say so in the message and paste the done.txt line so he can add it.

## Never
- Upload anything to YouTube, or contact anyone.
- Invent facts or numbers.
- Use pictures without a free licence.
- Re-host the skill's files in this repo. It's downloaded fresh from its official page each time.
