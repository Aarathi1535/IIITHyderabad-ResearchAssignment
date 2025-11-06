@echo off
REM Usage: run_all.bat
REM Make sure you've activated the correct conda/venv env (python 3.10 recommended)

set WAV_DIR=wav
set TRANS_DIR=transcripts
set OUTPUT_DIR=output
set G2P_MODEL_DIR=g2p_model

if not exist "%OUTPUT_DIR%" mkdir "%OUTPUT_DIR%"

python prepare_data.py --wav_dir %WAV_DIR% --trans_dir %TRANS_DIR%

echo Training G2P...
mfa train_g2p %TRANS_DIR% %G2P_MODEL_DIR%

echo Generating dictionary via G2P...
mfa g2p %G2P_MODEL_DIR% %TRANS_DIR% %OUTPUT_DIR%\dictionary_g2p.txt

echo Downloading models...
mfa model download dictionary english_us_arpa
mfa model download acoustic english_us_arpa

echo Running alignment...
mfa align %WAV_DIR% %TRANS_DIR% english_us_arpa english_us_arpa %OUTPUT_DIR%

python parse_textgrids.py --textgrid_dir %OUTPUT_DIR% --out_csv %OUTPUT_DIR%\textgrid_summary.csv

echo Done. Check %OUTPUT_DIR% for TextGrid files and CSV summary.
pause
