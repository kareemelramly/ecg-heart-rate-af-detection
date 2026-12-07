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

Steps 1-3 follow slides 10-12 of "ECG Processing.pdf".
"""
import numpy as np
import matplotlib.pyplot as plt


def load_ecg(path):
    """Read a one-column text file of ECG samples into a 1-D float array."""
    return np.loadtxt(path).flatten()


def derivative_5pt(x, fs):
    """Step 1 (slide 10):
        y(nT) = (1/8T) [ -x(nT-2T) - 2x(nT-T) + 2x(nT+T) + x(nT+2T) ],  T = 1/fs

    The formula needs 2 samples before and 2 after n, so the first 2 and
    last 2 outputs cannot be computed; they are left as 0 (zero edges).
    """
    T = 1 / fs
    n_samples = len(x)
    y = np.zeros(n_samples)
    for n in range(2, n_samples - 2):
        y[n] = (1 / (8 * T)) * (-x[n - 2] - 2 * x[n - 1] + 2 * x[n + 1] + x[n + 2])
    return y


def square(x):
    """Step 2 (slide 11):  y(nT) = [x(nT)]^2"""
    n_samples = len(x)
    y = np.zeros(n_samples)
    for n in range(n_samples):
        y[n] = x[n] ** 2
    return y


def moving_average(x, N):
    """Step 3 (slide 12):
        y(nT) = (1/N) [ x(nT-(N-1)T) + x(nT-(N-2)T) + ... + x(nT) ]

    Causal window: the current sample and the N-1 samples before it.
    For the first N-1 outputs, samples before the start are treated as 0.
    """
    n_samples = len(x)
    y = np.zeros(n_samples)
    for n in range(n_samples):
        total = 0.0
        for k in range(N):              # k = 0 .. N-1  ->  x(n), x(n-1), ..., x(n-N+1)
            if n - k >= 0:
                total += x[n - k]
        y[n] = total / N
    return y


def autocorrelation(x):
    """Step 4:  A(m) = sum_{i=1}^{n} x(i) x(i-m),  for lags m = 0 .. n-1

    Terms with i-m outside the signal are 0, so for lag m only the
    n-m overlapping samples contribute. A[0] = energy = maximum.
    Not normalised (Hazem/Anan divide by A[0] if they need to).
    """
    n_samples = len(x)
    A = np.zeros(n_samples)
    for m in range(n_samples):
        # sum over i of x(i) * x(i-m) for i = m .. n-1
        # np.dot does that sum in one line (a pure double loop is ~25M
        # Python operations here and takes too long)
        A[m] = np.dot(x[m:], x[:n_samples - m])
    return A


def process_ecg(x, fs, N):
    """Run steps 1-4. Returns (smoothed_signal, A)."""
    d = derivative_5pt(x, fs)
    s = square(d)
    smoothed = moving_average(s, N)
    A = autocorrelation(smoothed)
    return smoothed, A


def plot_smoothed(smoothed, n_plot, fs, out_path):
    """Deliverable: first n_plot samples of the signal after step 3. Save to out_path."""
    samples = np.arange(n_plot)
    plt.figure(figsize=(10, 4))
    plt.plot(samples, smoothed[:n_plot])
    plt.xlabel("Sample index n  (fs = %d Hz, %.2f s shown)" % (fs, n_plot / fs))
    plt.ylabel("Amplitude")
    plt.title("Data1 after derivative, squaring and moving average (first %d samples)" % n_plot)
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
