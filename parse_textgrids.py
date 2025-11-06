#!/usr/bin/env python3
"""
parse_textgrids.py

Parses .TextGrid files in a directory and creates a CSV summary with:
filename, tier (words/phones), start, end, label

Usage:
    python parse_textgrids.py --textgrid_dir output --out_csv output/textgrid_summary.csv
"""
import argparse
from pathlib import Path
import csv
import re
import sys

def parse_textgrid(path: Path):
    """
    Very small TextGrid parser:
    Returns a list of tuples: (tier_name, xmin, xmax, label)
    """
    text = path.read_text(encoding="utf-8")
    # normalize line endings
    lines = [l.rstrip() for l in text.splitlines()]
    items = []
    tier = None
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i].strip()
        # Find tier name lines like: "name = "words""
        if line.startswith("name"):
            m = re.match(r'name\s*=\s*"(.*)"', line)
            if m:
                tier = m.group(1)
                # Traverse within tier looking for intervals
                i += 1
                # find 'intervals [' block
                while i < n:
                    l = lines[i].strip()
                    if l.startswith("intervals ["):
                        # parse interval blocks
                        while i < n and not lines[i].strip().startswith("item"):
                            # skip until xmin line
                            if lines[i].strip().startswith("xmin"):
                                xmin = float(re.split(r'\s*=\s*', lines[i].strip())[1])
                                xmax_line = lines[i+1].strip()
                                text_line = lines[i+2].strip()
                                if xmax_line.startswith("xmax"):
                                    xmax = float(re.split(r'\s*=\s*', xmax_line)[1])
                                else:
                                    xmax = None
                                label = ""
                                if text_line.startswith("text") or text_line.startswith("mark") or text_line.startswith("label"):
                                    # text = "..."
                                    label = re.split(r'\s*=\s*', text_line, maxsplit=1)[1].strip()
                                    if label.startswith('"') and label.endswith('"'):
                                        label = label[1:-1]
                                items.append((tier, xmin, xmax, label))
                                i += 3
                                continue
                            i += 1
                        break
                    i += 1
        else:
            i += 1
    return items

def main(textgrid_dir: str, out_csv: str):
    tgdir = Path(textgrid_dir)
    if not tgdir.exists():
        print("TextGrid directory not found:", tgdir)
        sys.exit(1)
    tg_files = sorted([p for p in tgdir.iterdir() if p.suffix.lower() in [".textgrid", ".TextGrid"]])
    if not tg_files:
        print("No TextGrid files found in", tgdir)
        sys.exit(1)

    rows = []
    for tg in tg_files:
        try:
            entries = parse_textgrid(tg)
            for tier, xmin, xmax, label in entries:
                rows.append({
                    "file": tg.name,
                    "tier": tier,
                    "start": xmin,
                    "end": xmax,
                    "label": label
                })
        except Exception as e:
            print("Could not parse", tg, ":", e)

    # write CSV
    outp = Path(out_csv)
    outp.parent.mkdir(parents=True, exist_ok=True)
    with outp.open("w", newline='', encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["file","tier","start","end","label"])
        writer.writeheader()
        for r in rows:
            writer.writerow(r)
    print("Wrote", outp, "with", len(rows), "rows")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--textgrid_dir", default="output", help="Directory with TextGrid files")
    parser.add_argument("--out_csv", default="output/textgrid_summary.csv", help="Output CSV")
    args = parser.parse_args()
    main(args.textgrid_dir, args.out_csv)
