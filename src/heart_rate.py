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

from config import HR_MIN_BPM, HR_MAX_BPM


def lag_range(fs, hr_min=HR_MIN_BPM, hr_max=HR_MAX_BPM):
    """Lags (in samples) that correspond to a plausible heart rate."""
    min_lag = int(60 * fs / hr_max)   # fastest heart -> shortest period
    max_lag = int(60 * fs / hr_min)   # slowest heart -> longest period
    return min_lag, max_lag


def find_autocorr_peaks(A, fs, hr_min=HR_MIN_BPM, hr_max=HR_MAX_BPM):
    """Return lags (ints, ascending) of the local maxima of A after lag 0.

    The first returned lag should be the dominant beat period. Shared
    with Anan's AF measure.
    """
    # TODO(Hazem)  e.g. scipy.signal.find_peaks on A, keep peaks >= min_lag
    raise NotImplementedError


def estimate_heart_rate(A, fs):
    """Average heart rate in bpm: HR = 60 * fs / beat_period_in_samples."""
    # TODO(Hazem)
    raise NotImplementedError


def plot_autocorr(A, fs, out_path, title, peaks=None):
    """Deliverable: A(m) vs lag m. Anan calls this for Data2 too, so keep it generic.

    If `peaks` is given, mark them on the plot.
    """
    # TODO(Hazem)
    raise NotImplementedError
