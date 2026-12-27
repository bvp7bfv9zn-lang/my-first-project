#!/usr/bin/env python3
"""Generate natural Arabic voiceovers (and optional SRT subtitles) using Edge TTS."""

from __future__ import annotations

import argparse
import asyncio
from pathlib import Path

import edge_tts

DEFAULT_VOICE = "ar-SA-HamedNeural"


async def synthesize(
    text: str,
    output_audio: Path,
    voice: str = DEFAULT_VOICE,
    rate: str = "+0%",
    pitch: str = "+0Hz",
    output_subtitles: Path | None = None,
) -> None:
    output_audio.parent.mkdir(parents=True, exist_ok=True)
    communicate = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)

    submaker = edge_tts.SubMaker() if output_subtitles else None
    with output_audio.open("wb") as audio_file:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_file.write(chunk["data"])
            elif submaker is not None and chunk["type"] in ("WordBoundary", "SentenceBoundary"):
                submaker.feed(chunk)

    if output_subtitles is not None and submaker is not None:
        output_subtitles.parent.mkdir(parents=True, exist_ok=True)
        output_subtitles.write_text(submaker.get_srt(), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Arabic voiceover generator (Edge TTS)")
    parser.add_argument("--text", required=True, help="Arabic text to synthesize")
    parser.add_argument("--output", required=True, type=Path, help="Output MP3 file path")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help=f"Edge TTS voice (default: {DEFAULT_VOICE})")
    parser.add_argument("--rate", default="+0%", help="Speech rate adjustment, e.g. +10%% or -5%%")
    parser.add_argument("--pitch", default="+0Hz", help="Pitch adjustment, e.g. +2Hz or -2Hz")
    parser.add_argument("--subtitles", type=Path, help="Optional output SRT subtitle path")
    args = parser.parse_args()

    asyncio.run(
        synthesize(
            text=args.text,
            output_audio=args.output,
            voice=args.voice,
            rate=args.rate,
            pitch=args.pitch,
            output_subtitles=args.subtitles,
        )
    )
    print(f"Saved voiceover: {args.output}")
    if args.subtitles:
        print(f"Saved subtitles: {args.subtitles}")


if __name__ == "__main__":
    main()
