#!/usr/bin/env python3
"""
prepare_data.py

Checks dataset structure and normalizes transcript files to match MFA expectations.
- Ensures each wav file has a transcript file with the same basename and .txt extension.
- Normalizes text (uppercase, remove leading/trailing whitespace, collapse multiple spaces).
"""
import argparse
from pathlib import Path
import sys

def normalize_text(s: str) -> str:
    return " ".join(s.strip().upper().split())

def main(wav_dir: str, trans_dir: str):
    wav_dir = Path(wav_dir)
    trans_dir = Path(trans_dir)

    if not wav_dir.exists() or not trans_dir.exists():
        print(f"ERROR: {wav_dir} or {trans_dir} does not exist.")
        sys.exit(1)

    wav_files = sorted([p for p in wav_dir.iterdir() if p.suffix.lower() in [".wav", ".flac", ".mp3"]])
    if not wav_files:
        print("No audio files found in", wav_dir)
        sys.exit(1)

    missing = []
    for wav in wav_files:
        txt = trans_dir / (wav.stem + ".txt")
        if not txt.exists():
            missing.append(wav.name)
        else:
            # Normalize transcript in-place
            text = txt.read_text(encoding="utf-8")
            new = normalize_text(text)
            txt.write_text(new, encoding="utf-8")

    if missing:
        print("ERROR: The following audio files have no matching transcript (.txt):")
        for m in missing:
            print("  ", m)
        print("Please add transcripts with the same basename as the wav files.")
        sys.exit(1)

    print("All files OK. Normalized transcripts where present.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Prepare data for MFA")
    parser.add_argument("--wav_dir", default="wav", help="Directory with .wav files")
    parser.add_argument("--trans_dir", default="transcripts", help="Directory with transcript .txt files")
    args = parser.parse_args()
    main(args.wav_dir, args.trans_dir)
