#!/usr/bin/env python3
"""Transcribe Arabic audio/video and generate synchronized SRT/VTT/TXT captions using OpenAI Whisper."""

from __future__ import annotations

import argparse
from pathlib import Path

import whisper
from whisper.utils import get_writer


def main() -> None:
    parser = argparse.ArgumentParser(description="Arabic transcription & subtitle generator (OpenAI Whisper)")
    parser.add_argument("input", type=Path, help="Input audio or video file")
    parser.add_argument("--output-dir", type=Path, default=Path("reels-studio/export"), help="Output directory")
    parser.add_argument("--model", default="base", help="Whisper model (tiny, base, small, medium, large, turbo)")
    parser.add_argument("--language", default="ar", help="Language code (default: ar)")
    parser.add_argument("--format", default="all", choices=["txt", "vtt", "srt", "tsv", "json", "all"])
    parser.add_argument("--word-timestamps", action="store_true", help="Enable word-level timestamps")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    model = whisper.load_model(args.model)
    result = model.transcribe(
        str(args.input),
        language=args.language,
        fp16=False,  # Safe on CPU-only environments
        word_timestamps=args.word_timestamps,
    )

    writer = get_writer(args.format, str(args.output_dir))
    writer(result, str(args.input))
    print(f"Transcript ({args.language}): {result['text'].strip()}")
    print(f"Saved {args.format} output(s) to: {args.output_dir}")


if __name__ == "__main__":
    main()
