# 🎯 Assignment 1 — Forced Alignment using Montreal Forced Aligner (MFA)

## 🧠 Objective
This repository implements **Forced Alignment** using the **Montreal Forced Aligner (MFA)** as part of the **IIIT Hyderabad Research Assignment**.  
The objective is to understand and execute a complete forced alignment pipeline between **speech audio** and **phonetic transcriptions**, and to analyze the alignment accuracy.

---

## 🗣️ What is Forced Alignment?
**Forced Alignment** is the process of automatically aligning an audio recording with its text transcription at the **word** and **phoneme** level.

It determines when each word or sound begins and ends in the speech signal.  
In simpler terms:
> If you know *what* was said (the transcript), forced alignment helps you determine *when* it was said in the audio.

### Example:
**Audio:**  
A speaker says — “Hello world”

**Transcript:**
HELLO WORLD


**Pronunciation Dictionary:**


HELLO HH AH L OW
WORLD W ER L D


**Output (TextGrid):**


Words:
0.00 – 0.45 HELLO
0.45 – 0.90 WORLD

Phones:
0.00 – 0.10 HH
0.10 – 0.25 AH
0.25 – 0.40 L
0.40 – 0.45 OW
0.45 – 0.55 W
0.55 – 0.70 ER
0.70 – 0.85 L
0.85 – 0.90 D


---

## 📂 Repository Structure


IIITHyderabad-ResearchAssignment/
├── data/
│ ├── wav/ # Contains audio (.wav) files
│ ├── transcripts/ # Contains text transcripts for each audio file
│
├── output/
│ ├── TextGrid/ # Generated alignment files (.TextGrid)
│ └── logs/ # Log files and intermediate outputs
│
├── scripts/
│ ├── setup_mfa.sh # Environment setup script
│ ├── align_audio.py # Script for performing forced alignment
│ ├── train_g2p.py # Optional: Train custom G2P dictionary
│
├── requirements.txt # Python dependencies
├── report.pdf # Assignment report (summary, visualizations, observations)
└── README.md # Documentation (this file)


---

## ⚙️ Installation & Setup

### Step 1 — Clone the Repository
```bash
git clone https://github.com/Aarathi1535/IIITHyderabad-ResearchAssignment.git
cd IIITHyderabad-ResearchAssignment
```

Step 2 — Install Montreal Forced Aligner

Refer to the official documentation
.

Or install via pip:
```bash
pip install montreal-forced-aligner
```

Verify installation:
```bash
mfa version
```
Step 3 — Install Python Dependencies

If the project uses additional scripts:
```bash
pip install -r requirements.txt
```
🧰 Data Preparation

Ensure your dataset is organized as follows:
```bash
data/
 ├── wav/
 │   ├── sample1.wav
 │   ├── sample2.wav
 │   └── ...
 └── transcripts/
     ├── sample1.txt
     ├── sample2.txt
     └── ...
```

Each .txt file should contain the exact transcript for its corresponding .wav file.

📖 Using Pretrained or Custom Dictionaries
Option 1 — Use an existing MFA dictionary
```bash
mfa model download dictionary english_us_arpa
```
Option 2 — Train your own G2P dictionary
```bash
mfa train_g2p data/transcripts/ custom_dict
```
🚀 Run Forced Alignment

To perform alignment using the provided data and dictionary:
```bash
mfa align data/ english_us_arpa output/
```

If using a custom dictionary:
```bash
mfa align data/ custom_dict output/
```

This will generate .TextGrid files for each audio file in the output folder.

🔍 Inspect and Analyze the Output

After alignment, you can find the generated files in:
```bash
output/TextGrid/
```

Example:
```bash
output/TextGrid/sample1.TextGrid
output/TextGrid/sample2.TextGrid
```

Open these files in Praat to visualize:

Word boundaries

Phoneme segmentation

Timing offsets or mismatches

📊 Observations and Analysis

When analyzing .TextGrid outputs:

Check how accurately word and phoneme boundaries align.

Note any skipped phonemes or time mismatches.

Observe how accent and pronunciation differences affect alignment.

📦 Deliverables

The following items are included/submitted in this repository:
```bash
Scripts for setup and alignment (scripts/ folder)

Dataset folders (wav/, transcripts/)

Output .TextGrid files (output/TextGrid/)

A short report summarizing:

Dictionary/model used
```
Sample alignment visualization from Praat

Key findings and observations
