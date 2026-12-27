# Reels Studio

An open-source, API-key-free studio setup for creating **Arabic vertical Reels (1080×1920)** with programmatic motion graphics, neural Arabic voiceovers, automated Arabic captions, and FFmpeg video assembly.

## Project Structure

```text
my-first-project/
├── README.md
├── .gitignore
├── package.json              # HyperFrames dependency & npm scripts
├── package-lock.json
├── requirements.txt          # OpenAI Whisper & Edge TTS Python dependencies
├── scripts/
│   ├── tts_ar.py             # Arabic voiceover (+ optional SRT) via Edge TTS
│   └── transcribe_ar.py      # Arabic speech-to-text & SRT/VTT captions via Whisper
├── templates/
│   └── arabic-reel/
│       ├── hyperframes.json  # HyperFrames project config
│       └── index.html        # RTL Arabic 1080×1920 portrait starter scene
└── reels-studio/
    ├── .gitkeep
    ├── raw-videos/           # Input video/audio assets (contents ignored by git)
    │   └── .gitkeep
    ├── export/               # Rendered MP4s & captions (contents ignored by git)
    │   └── .gitkeep
    └── references/           # Visual/audio references & inspiration
        └── .gitkeep
```

## Installed Tools & Verified Versions

All four tools run **without API keys or secrets** on Linux (Ubuntu 24.04, Node.js `v22.23.5`, Python `3.12.16`, CPU-only environment):

| Tool | Role | Verified Version | Status |
| --- | --- | --- | --- |
| **HyperFrames** | HTML/CSS/GSAP animations, motion graphics & MP4 scene generation | `0.10.78` (`hyperframes` npm package) | Verified — rendered 1080×1920 H.264 Arabic RTL MP4 |
| **FFmpeg / FFprobe** | Video editing, merging, audio mixing, Arabic subtitle burning & MP4 rendering | `6.1.1-3ubuntu5` (with `libx264`, `libass`, `libharfbuzz`, `libfribidi`) | Verified — muxed video + audio + burned Arabic SRT |
| **OpenAI Whisper** | Speech recognition & synchronized Arabic captions (`SRT`/`VTT`/`TXT`/`JSON`) | `20250625` (PyTorch `2.16.0+cpu`) | Verified — transcribed Arabic MP3 to SRT (`base` model) |
| **Edge TTS** | Natural neural Arabic voiceovers & timed subtitles | `7.4.3` (`edge-tts` Python package) | Verified — synthesized Arabic MP3 + SRT (`ar-SA-HamedNeural`) |

### Arabic Language Support

- **Fonts (system):** Installed `fonts-noto-core` and `fonts-noto-ui-core` providing `Noto Sans Arabic`, `Noto Sans Arabic UI`, `Noto Kufi Arabic`, and `Noto Naskh Arabic` (Regular & Bold).
- **HyperFrames RTL scenes:** Use `<html lang="ar" dir="rtl" data-resolution="portrait">`, `direction: rtl;`, and `Noto Sans Arabic` (loaded via Google Fonts `<link>` so HyperFrames lint passes with 0 errors and local system fonts act as fallback).
- **FFmpeg Arabic subtitle shaping:** Ubuntu's `ffmpeg` build includes `libass`, `libharfbuzz`, and `libfribidi`, so Arabic letters connect properly right-to-left when burning `.srt`/`.ass` subtitles.
- **Edge TTS Arabic voices:** 32 Arabic neural voices are available (run `.venv/bin/edge-tts --list-voices | grep '^ar-'` to list all), including:
  - **Standard / Gulf:** `ar-SA-HamedNeural` (default), `ar-SA-ZariyahNeural`, `ar-AE-HamdanNeural`, `ar-AE-FatimaNeural`, `ar-QA-MoazNeural`, `ar-QA-AmalNeural`, `ar-KW-FahedNeural`, `ar-KW-NouraNeural`, `ar-OM-AbdullahNeural`, `ar-OM-AyshaNeural`, `ar-BH-AliNeural`, `ar-BH-LailaNeural`
  - **Yemen:** `ar-YE-SalehNeural`, `ar-YE-MaryamNeural`
  - **Egypt & Levant:** `ar-EG-ShakirNeural`, `ar-EG-SalmaNeural`, `ar-JO-TaimNeural`, `ar-JO-SanaNeural`, `ar-LB-RamiNeural`, `ar-LB-LaylaNeural`, `ar-SY-LaithNeural`, `ar-SY-AmanyNeural`, `ar-IQ-BasselNeural`, `ar-IQ-RanaNeural`
  - **Maghreb:** `ar-MA-JamalNeural`, `ar-MA-MounaNeural`, `ar-DZ-IsmaelNeural`, `ar-DZ-AminaNeural`, `ar-TN-HediNeural`, `ar-TN-ReemNeural`, `ar-LY-OmarNeural`, `ar-LY-ImanNeural`
- **Whisper Arabic transcription:** Pass `--language ar`. On CPU, `base` runs quickly for testing; for higher Arabic spelling accuracy in production, use `--model small`, `--model medium`, or `--model turbo`.

## Official Installation Instructions

### 1. System Dependencies (FFmpeg & Arabic Fonts)

```bash
sudo apt-get update
sudo apt-get install -y ffmpeg fonts-noto-core fonts-noto-ui-core
fc-cache -f
ffmpeg -version
fc-list :lang=ar | grep -i noto
```

### 2. Node.js & HyperFrames

Requires Node.js 22+ (already installed). From the repository root:

```bash
npm install
npx hyperframes doctor
```

> On the first `hyperframes render`, HyperFrames automatically downloads `chrome-headless-shell` into its cache for headless frame capture.

Official documentation: https://github.com/heygen-com/hyperframes

### 3. Python Virtual Environment (OpenAI Whisper & Edge TTS)

On CPU-only Linux machines, install the CPU-only PyTorch wheel first to avoid downloading large CUDA packages:

```bash
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
.venv/bin/pip install -r requirements.txt
```

Official documentation:
- OpenAI Whisper: https://github.com/openai/whisper
- Edge TTS: https://github.com/rany2/edge-tts

## Usage Examples

### 1. Generate an Arabic Voiceover + Subtitles (Edge TTS)

```bash
.venv/bin/python scripts/tts_ar.py \
  --text "مرحباً بكم في استوديو ريلز. نصنع محتوى عربي احترافي بسهولة." \
  --voice ar-SA-HamedNeural \
  --output reels-studio/raw-videos/voiceover.mp3 \
  --subtitles reels-studio/raw-videos/tts.srt
```

For a Yemeni Arabic voice:

```bash
.venv/bin/python scripts/tts_ar.py \
  --text "أهلاً بكم في استوديو ريلز." \
  --voice ar-YE-SalehNeural \
  --output reels-studio/raw-videos/voiceover_ye.mp3
```

### 2. Transcribe Arabic Audio/Video to Synchronized Captions (OpenAI Whisper)

```bash
.venv/bin/python scripts/transcribe_ar.py \
  reels-studio/raw-videos/voiceover.mp3 \
  --model base \
  --language ar \
  --format srt \
  --output-dir reels-studio/export
```

Supported formats: `txt`, `vtt`, `srt`, `tsv`, `json`, or `all`. Add `--word-timestamps` for word-level timing metadata.

### 3. Render an Arabic Motion-Graphics Scene (HyperFrames)

Check diagnostics and lint the starter template:

```bash
npm run doctor
npm run lint:template
```

Render the 1080×1920 Arabic RTL starter scene to MP4:

```bash
npm run render:template
```

To create a new HyperFrames scene project:

```bash
npx hyperframes init my-scene --example=blank --resolution=portrait --non-interactive --skip-skills
```

### 4. Merge Video, Voiceover & Burned-In Arabic Subtitles (FFmpeg)

```bash
ffmpeg -y \
  -i reels-studio/export/sample-arabic-reel.mp4 \
  -i reels-studio/raw-videos/voiceover.mp3 \
  -vf "tpad=stop_mode=clone:stop_duration=3,subtitles=reels-studio/raw-videos/tts.srt:force_style='FontName=Noto Sans Arabic,FontSize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,Outline=2,Alignment=2,MarginV=48'" \
  -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest \
  reels-studio/export/final-reel.mp4
```

> **Tip for RTL punctuation in burned SRT subtitles:** If trailing punctuation (such as `.`) ever renders on the wrong side in `libass`, prepend the Unicode Right-to-Left Mark (`U+200F`) to Arabic subtitle lines.

## End-to-End Verification Notes

- Tested end-to-end on this environment with:
  - `hyperframes lint templates/arabic-reel` → `0 error(s), 1 warning(s)` (minor advisory about nesting elements inside one `<section class="clip">` vs sub-compositions; keeps vertical layout clean and renders strictly).
  - `hyperframes render templates/arabic-reel --fps 24 --no-browser-gpu --strict` → `1080×1920` H.264 MP4 (`5.0s`, `443.6 KB`).
  - `scripts/tts_ar.py` (`ar-SA-HamedNeural`) → `24000 Hz` mono MP3 (`7.008s`, `42 KB`) + synchronized Arabic SRT.
  - `scripts/transcribe_ar.py` (`--model base --language ar`) → downloaded `base` model (`139 MB`) and exported Arabic SRT.
  - `ffmpeg` → merged scene + voiceover + burned `Noto Sans Arabic` subtitles into `1080×1920` H.264/AAC MP4 (`7.008s`, `229 KB`) and visually verified the rendered Arabic RTL frame.
- `.gitignore` excludes `node_modules/`, `.venv/`, caches, and media inside `reels-studio/raw-videos/` and `reels-studio/export/` while keeping `.gitkeep` files tracked.
- Note: **Whisper** runs on CPU in this environment (`cuda: False`). For longer videos or higher Arabic accuracy, `faster-whisper` (CTranslate2 INT8 quantization) or `whisper.cpp` are strong faster CPU alternatives.
- Note: **Edge TTS** requires an active internet connection because it streams Microsoft Edge's online neural voices. If you ever need an offline Arabic TTS alternative, consider **Piper TTS** or **Coqui XTTS-v2**.