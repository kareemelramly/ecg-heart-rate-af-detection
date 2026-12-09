"""
OWNER: Anan  (deadline: Wed Dec 9)

Part 2: a measure computed from A(m) that INCREASES as atrial
fibrillation increases. Must be evaluated on both Data1 and Data2.
Uses Kareem's `process_ecg` and Hazem's `find_autocorr_peaks` / `plot_autocorr`.

Contract (checked by tests/test_integration.py):
    af_measure(A, fs) -> float  (larger = more AF; expected Data2 > Data1)
"""
import numpy as np
from scipy.signal import find_peaks

from heart_rate import find_autocorr_peaks


def af_measure_ratio(A, fs):
    """1 - A(m_peak)/A(0), where m_peak is the tallest A(m) peak in the 40-200 bpm lag range.

    Regular rhythm -> strong repetition peak -> small value.
    AF (irregular beats) -> weak repetition peak -> large value.
    """
    A = np.asarray(A)
    peaks = find_autocorr_peaks(A, fs)
    if len(peaks) == 0:
        raise ValueError("no autocorrelation peak found in the heart-rate range")
    m_peak = peaks[np.argmax(A[peaks])]
    return float(1 - A[m_peak] / A[0])


def af_measure_std(A, fs, percentage=0.05):
    """Std/mean of the gaps between beat peaks of A(m).

    A peak counts only if its prominence is at least `percentage` * A(0),
    which skips the small T-wave side peaks. Evenly spaced peaks (regular
    rhythm) give a small value; unevenly spaced peaks (AF) give a large one.
    """
    A = np.asarray(A)
    peaks, _ = find_peaks(A, prominence=percentage * A[0])
    peaks = np.concatenate(([0], peaks))
    gaps = np.diff(peaks)
    if len(gaps) < 2:
        raise ValueError("not enough peaks to measure standard deviation")
    return float(np.std(gaps) / np.mean(gaps))


af_measure = af_measure_ratio 
