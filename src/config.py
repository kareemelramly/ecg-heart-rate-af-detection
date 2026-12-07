"""Shared constants. Everyone imports from here; nobody hard-codes these elsewhere."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "figures"
RESULTS_FILE = ROOT / "results.txt"

DATA1 = DATA_DIR / "Data1.txt"   # normal ECG (Part 1)
DATA2 = DATA_DIR / "Data2.txt"   # atrial fibrillation ECG (Part 2)

FS = 512            # sampling rate in Hz (both files)
MA_WINDOW = 31      # moving-average window in samples (both parts)
N_PLOT = 2000       # samples shown in the Part 1 smoothed-signal figure

# Physiological heart-rate range used to restrict peak search in A(m)
HR_MIN_BPM = 40
HR_MAX_BPM = 200
