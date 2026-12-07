"""
OWNER: Kareem  (deadline: Mon Dec 7, night)

Core processing chain used by BOTH parts. Hazem and Anan only call
`load_ecg` and `process_ecg`; keep those two signatures unchanged.

Contract (checked by tests/test_integration.py):
    load_ecg(path)              -> 1-D float np.ndarray
    derivative_5pt(x, fs)       -> 1-D np.ndarray, same length as x
    square(x)                   -> 1-D np.ndarray, same length as x
    moving_average(x, N)        -> 1-D np.ndarray, same length as x
    autocorrelation(x)          -> 1-D np.ndarray A, A[m] for m = 0..len(x)-1
    process_ecg(x, fs, N)       -> (smoothed, A)
"""
import numpy as np


def load_ecg(path):
    """Read a one-column text file of ECG samples into a 1-D float array."""
    # TODO(Kareem)
    raise NotImplementedError


def derivative_5pt(x, fs):
    """Slide 10: y(n) = (1/8T)[-x(n-2) - 2x(n-1) + 2x(n+1) + x(n+2)], T = 1/fs.

    Output must be the same length as x. Document how you handle the
    first and last 2 samples (e.g. zero-padding) in the report.
    """
    # TODO(Kareem)
    raise NotImplementedError


def square(x):
    """Slide 11: y(n) = x(n)^2."""
    # TODO(Kareem)
    raise NotImplementedError


def moving_average(x, N):
    """Slide 12: y(n) = (1/N) * sum_{k=0}^{N-1} x(n-k)  (causal window).

    Output must be the same length as x.
    """
    # TODO(Kareem)
    raise NotImplementedError


def autocorrelation(x):
    """A(m) = sum_{i} x(i) * x(i-m), for lags m = 0 .. len(x)-1.

    Returns A with A[0] = energy (the maximum). Do NOT normalise here;
    Hazem/Anan normalise by A[0] themselves if they need to.
    """
    # TODO(Kareem)
    raise NotImplementedError


def process_ecg(x, fs, N):
    """Run steps 1-4. Returns (smoothed_signal, A)."""
    d = derivative_5pt(x, fs)
    s = square(d)
    smoothed = moving_average(s, N)
    A = autocorrelation(smoothed)
    return smoothed, A


def plot_smoothed(smoothed, n_plot, fs, out_path):
    """Deliverable: first n_plot samples of the signal after step 3. Save to out_path."""
    # TODO(Kareem)  use matplotlib; label axes (sample index or time in s)
    raise NotImplementedError
