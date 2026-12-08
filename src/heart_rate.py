"""
OWNER: Hazem  (deadline: Tue Dec 8, midday)

Part 1: heart rate from the autocorrelation of Data1.
Uses Kareem's `process_ecg`. Anan reuses `find_autocorr_peaks`, so keep
its signature and return format unchanged once you push it.

Contract (checked by tests/test_integration.py):
    find_autocorr_peaks(A, fs, hr_min, hr_max) -> np.ndarray of int lags (ascending)
    estimate_heart_rate(A, fs)                 -> float, beats per minute
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks

from config import HR_MIN_BPM, HR_MAX_BPM


def lag_range(fs, hr_min=HR_MIN_BPM, hr_max=HR_MAX_BPM):
    """Lags (in samples) that correspond to a plausible heart rate."""
    if fs <= 0 or hr_min <= 0 or hr_max < hr_min:
        raise ValueError("fs and heart-rate bounds must be positive and ordered")
    min_lag = int(np.ceil(60 * fs / hr_max))  # fastest heart -> shortest period
    max_lag = int(60 * fs / hr_min)           # slowest heart -> longest period
    return min_lag, max_lag


def find_autocorr_peaks(A, fs, hr_min=HR_MIN_BPM, hr_max=HR_MAX_BPM):
    """Return lags (ints, ascending) of the local maxima of A after lag 0.

    Only peaks within the plausible heart-rate range are returned. Shared
    with Anan's AF measure.
    """
    A = np.asarray(A)
    if A.ndim != 1:
        raise ValueError("A must be one-dimensional")
    min_lag, max_lag = lag_range(fs, hr_min, hr_max)
    max_lag = min(max_lag, len(A) - 1)
    if min_lag > max_lag:
        return np.array([], dtype=int)
    peaks, _ = find_peaks(A)
    return peaks[(peaks >= min_lag) & (peaks <= max_lag)]


def estimate_heart_rate(A, fs):
    """Average heart rate in bpm: HR = 60 * fs / beat_period_in_samples."""
    A = np.asarray(A)
    peaks = find_autocorr_peaks(A, fs)
    if len(peaks) == 0:
        raise ValueError("no autocorrelation peak found in the heart-rate range")
    beat_period = peaks[np.argmax(A[peaks])]
    return float(60 * fs / beat_period)


def plot_autocorr(A, fs, out_path, title, peaks=None):
    """Deliverable: A(m) vs lag m. Anan calls this for Data2 too, so keep it generic.

    Plot the plausible heart-rate lag range; if `peaks` is given, mark them.
    """
    A = np.asarray(A)
    if A.ndim != 1:
        raise ValueError("A must be one-dimensional")
    min_lag, max_lag = lag_range(fs)
    max_lag = min(max_lag, len(A) - 1)
    lags = np.arange(min_lag, max_lag + 1)

    plt.figure(figsize=(10, 4))
    plt.plot(lags, A[lags])
    if peaks is not None:
        peaks = np.asarray(peaks, dtype=int)
        peaks = peaks[(peaks >= min_lag) & (peaks <= max_lag)]
        plt.plot(peaks, A[peaks], "ro", markersize=4, label="Local maxima")
        if len(peaks):
            plt.legend()
    plt.xlabel("Lag m (samples)")
    plt.ylabel("A(m)")
    plt.title(f"{title} ({HR_MIN_BPM}-{HR_MAX_BPM} bpm lag range)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
