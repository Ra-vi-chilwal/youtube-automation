#!/usr/bin/env bash
# Sets up the video studio in a fresh cloud machine (run from the repo root): bash setup.sh
# - downloads the free "Complete History Studio" skill from its official page (not re-hosted here)
# - applies our Hindi patches (Devanagari text, Hindi voice, Hindi word timings)
# - installs Python packages, Hindi fonts and the free Kokoro voice
set -e
ROOT="$(cd "$(dirname "$0")" && pwd)"; ST="$ROOT/.studio"; mkdir -p "$ST"
ZIP_URL="https://github.com/MoneyMasteryHub/free-claude-video-skills/raw/main/downloads/All-5-Claude-Video-Skills.zip"
if [ ! -d "$ST/complete-history-studio" ]; then
  echo "▸ downloading the skill"
  curl -sfL -o "$ST/all5.zip" "$ZIP_URL" || { git clone --depth 1 https://github.com/MoneyMasteryHub/free-claude-video-skills "$ST/src" && cp "$ST/src/downloads/All-5-Claude-Video-Skills.zip" "$ST/all5.zip" && rm -rf "$ST/src"; }
  (cd "$ST" && unzip -q -o all5.zip Complete-History-Studio.zip && unzip -q -o Complete-History-Studio.zip && rm -f all5.zip Complete-History-Studio.zip)
  echo "▸ applying Hindi patches"
  (cd "$ST/complete-history-studio" && patch -p1 < "$ROOT/patches/hindi.patch")
fi
echo "▸ python packages"
(cd "$ST/complete-history-studio" && bash setup.sh 2>&1 | tail -3)
python3 -m pip install -q --break-system-packages kokoro-onnx soundfile 2>/dev/null || python3 -m pip install -q kokoro-onnx soundfile
echo "▸ Hindi fonts (OFL, Google Fonts)"
mkdir -p "$HOME/fonts"
for f in tirodevanagarihindi/TiroDevanagariHindi-Regular.ttf tirodevanagarihindi/TiroDevanagariHindi-Italic.ttf rozhaone/RozhaOne-Regular.ttf mukta/Mukta-SemiBold.ttf mukta/Mukta-Bold.ttf; do
  [ -f "$HOME/fonts/$(basename $f)" ] || curl -sfL -o "$HOME/fonts/$(basename $f)" "https://raw.githubusercontent.com/google/fonts/main/ofl/$f"
done
echo "▸ voice test"
printf 'नमस्ते. ये एक टेस्ट है.\n' > /tmp/vt.txt
python3 "$ST/complete-history-studio/scripts/voice.py" /tmp/vt.txt /tmp/vt.wav --voice hm_omega --lang hi --flat | tail -1
python3 "$ROOT/tools/kk_voices.py"            # Kissa-Kothri's own 4 mixed voices (kk1..kk4)
echo "export CHS_ENGINE=$ST/complete-history-studio/engine DEVA_FONTS=$HOME/fonts PYTHONUTF8=1" > "$ROOT/.studio/env.sh"
echo "✓ studio ready. Run: source .studio/env.sh"
