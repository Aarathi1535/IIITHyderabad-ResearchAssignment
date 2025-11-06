#!/usr/bin/env bash
set -euo pipefail

# Usage: ./run_all.sh
# Make sure you've activated the correct Python env (Python 3.10 or 3.11 recommended)
# and installed montreal-forced-aligner (mfa) before running.

echo "=== RUNNING FULL MFA PIPELINE ==="

# directories (adjust if needed)
WAV_DIR="wav"
TRANS_DIR="transcripts"
OUTPUT_DIR="output"
G2P_MODEL_DIR="g2p_model"

mkdir -p "$OUTPUT_DIR"

# 1) Prepare data (optional sanity check)
python prepare_data.py --wav_dir "$WAV_DIR" --trans_dir "$TRANS_DIR"

# 2) Train G2P model from transcripts (optional; skip if you will use shipped dict)
echo "Training G2P (this may take a while)..."
mfa train_g2p "$TRANS_DIR" "$G2P_MODEL_DIR"

# 3) Generate a dictionary using the trained G2P
DICT_OUT="$OUTPUT_DIR/dictionary_g2p.txt"
mfa g2p "$G2P_MODEL_DIR" "$TRANS_DIR" "$DICT_OUT"

# 4) Download acoustic/dictionary models (you can change model names)
echo "Downloading models (if not present)..."
mfa model download dictionary english_us_arpa
mfa model download acoustic english_us_arpa

# 5) Run alignment
echo "Running alignment..."
mfa align "$WAV_DIR" "$TRANS_DIR" english_us_arpa english_us_arpa "$OUTPUT_DIR"

# 6) Convert TextGrid files to CSV summary
python parse_textgrids.py --textgrid_dir "$OUTPUT_DIR" --out_csv "$OUTPUT_DIR/textgrid_summary.csv"

echo "=== PIPELINE FINISHED. Outputs in $OUTPUT_DIR ==="
