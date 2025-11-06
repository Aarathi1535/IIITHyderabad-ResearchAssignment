#!/usr/bin/env python3
"""
align.py
Simple wrapper to run MFA align and report errors nicely.

Usage:
    python align.py wav_dir transcripts_dir dict_name acoustic_model out_dir
"""
import argparse
import subprocess
import sys
from pathlib import Path

def run(cmd):
    print("Running:", " ".join(cmd))
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    print(res.stdout)
    if res.returncode != 0:
        print("Alignment command failed. See output above.")
        sys.exit(res.returncode)

def main(wav_dir, trans_dir, dict_name, acoustic_model, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    run(["mfa", "align", wav_dir, trans_dir, dict_name, acoustic_model, out_dir])
    print("Alignment finished. TextGrid files available in:", out_dir)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("wav_dir")
    parser.add_argument("trans_dir")
    parser.add_argument("dict")
    parser.add_argument("acoustic_model")
    parser.add_argument("out_dir")
    args = parser.parse_args()
    main(args.wav_dir, args.trans_dir, args.dict, args.acoustic_model, args.out_dir)
