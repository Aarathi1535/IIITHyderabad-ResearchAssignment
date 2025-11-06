#!/usr/bin/env python3
"""
train_g2p.py
Wrapper that calls `mfa train_g2p transcripts_dir out_dir`.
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
        print("Command failed with exit code", res.returncode)
        sys.exit(res.returncode)

def main(trans_dir: str, out_dir: str):
    trans_dir = Path(trans_dir)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    run(["mfa", "train_g2p", str(trans_dir), str(out_dir)])

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("transcripts")
    p.add_argument("out")
    args = p.parse_args()
    main(args.transcripts, args.out)
