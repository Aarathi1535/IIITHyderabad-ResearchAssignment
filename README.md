# Assignment 1 — Forced Alignment using Montreal Forced Aligner (MFA)

## Overview
This repository runs a forced-alignment pipeline using Montreal Forced Aligner (MFA).  
Input: `wav/` (audio files) and `transcripts/` (matching `.txt` files, same basename).  
Output: MFA-generated `.TextGrid` files in `output/` and a CSV summary.

## Requirements
- Python 3.10 or 3.11 (MFA & kalpy require <= 3.11)
- `montreal-forced-aligner` installed (pip or conda)
  - pip: `pip install montreal-forced-aligner`
  - or conda (recommended on Windows): `conda install -c conda-forge montreal-forced-aligner`

Optional:
- `praatio` if you want programmatic TextGrid handling: `pip install praatio`

## Files
- `prepare_data.py` — validates and normalizes transcripts
- `train_g2p.py` — wrapper for `mfa train_g2p`
- `align.py` — wrapper for `mfa align`
- `parse_textgrids.py` — converts TextGrids to CSV summary
- `run_all.sh` / `run_all.bat` — one-command pipeline runner (edit models if desired)

## Quick start
1. Ensure Python 3.10 or 3.11 environment:
   - On Windows, use conda: `conda create -n mfa python=3.10`
2. Activate env and install MFA:
   - `pip install montreal-forced-aligner`
3. Place audio files into `wav/` and their transcripts into `transcripts/` (same basename; `.txt`).
4. Run:
   - Unix: `./run_all.sh`
   - Windows: `run_all.bat`

## Notes and troubleshooting
- If you see `_kalpy` import errors, you are likely using an unsupported Python version. Recreate the env with Python 3.10.
- On Windows, prefer `conda install -c conda-forge montreal-forced-aligner` to avoid build errors.
- If you want to use an existing dictionary (no G2P), download and use `english_us_arpa` or another dictionary:
mfa model download dictionary english_us_arpa
mfa model download acoustic english_us_arpa
mfa align wav/ transcripts/ english_us_arpa english_us_arpa output/

## Deliverables
- `output/*.TextGrid` — alignment outputs
- `output/textgrid_summary.csv` — parsed boundaries
- Add a short PDF report (sample template in repository root) describing models used, examples of alignments, and observations.

