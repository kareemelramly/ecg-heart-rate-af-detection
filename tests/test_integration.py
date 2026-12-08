"""
Integration checks. Run before every push:

    python -m pytest -q

A test that fails with NotImplementedError just means that part isn't
written yet. Any OTHER failure means a contract between parts is broken:
fix it before handing off.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from config import DATA1, DATA2, FS, MA_WINDOW, HR_MIN_BPM, HR_MAX_BPM  # noqa: E402
import ecg_pipeline as ep  # noqa: E402


# ---------- Kareem's contract ----------
def test_load_ecg():
    x = ep.load_ecg(DATA1)
    assert isinstance(x, np.ndarray) and x.ndim == 1 and len(x) > 1000


def test_steps_keep_length():
    x = ep.load_ecg(DATA1)
    d = ep.derivative_5pt(x, FS)
    s = ep.square(d)
    m = ep.moving_average(s, MA_WINDOW)
    assert len(d) == len(s) == len(m) == len(x)
    assert np.all(s >= 0)


def test_derivative_of_ramp_is_slope():
    # interior of a ramp x(n) = n*T has derivative exactly 1 with the slide-10 formula
    x = np.arange(100) / FS
    d = ep.derivative_5pt(x, FS)
    assert np.allclose(d[2:-2], 1.0)


def test_moving_average_of_constant():
    m = ep.moving_average(np.ones(200), MA_WINDOW)
    assert np.allclose(m[MA_WINDOW:], 1.0)


def test_autocorrelation_shape_and_peak():
    x = np.random.default_rng(0).random(300)
    A = ep.autocorrelation(x)
    assert len(A) == len(x)
    assert np.isclose(A[0], np.sum(x * x))
    assert A[0] == A.max()


def test_process_ecg_returns_pair():
    smoothed, A = ep.process_ecg(ep.load_ecg(DATA1), FS, MA_WINDOW)
    assert len(A) == len(smoothed)


# ---------- Hazem's contract ----------
def test_heart_rate_in_range():
    from heart_rate import estimate_heart_rate, find_autocorr_peaks
    _, A = ep.process_ecg(ep.load_ecg(DATA1), FS, MA_WINDOW)
    peaks = find_autocorr_peaks(A, FS)
    assert len(peaks) >= 1 and np.all(np.diff(peaks) > 0)
    hr = estimate_heart_rate(A, FS)
    assert HR_MIN_BPM <= hr <= HR_MAX_BPM


def test_heart_rate_uses_strongest_plausible_autocorrelation_peak():
    from heart_rate import estimate_heart_rate, find_autocorr_peaks

    A = np.zeros(1000)
    A[200] = 10
    A[300] = 20
    peaks = find_autocorr_peaks(A, FS)
    assert np.array_equal(peaks, [200, 300])
    assert estimate_heart_rate(A, FS) == 60 * FS / 300


def test_plot_autocorr_saves_figure(tmp_path):
    from heart_rate import find_autocorr_peaks, plot_autocorr

    A = np.zeros(1000)
    A[300] = 1
    out_path = tmp_path / "autocorr.png"
    plot_autocorr(A, FS, out_path, "Autocorrelation", find_autocorr_peaks(A, FS))
    assert out_path.is_file()


# ---------- Anan's contract ----------
def test_af_measure_orders_datasets():
    from af_measure import af_measure
    _, A1 = ep.process_ecg(ep.load_ecg(DATA1), FS, MA_WINDOW)
    _, A2 = ep.process_ecg(ep.load_ecg(DATA2), FS, MA_WINDOW)
    m1, m2 = af_measure(A1, FS), af_measure(A2, FS)
    assert np.isfinite(m1) and np.isfinite(m2)
    assert m2 > m1, "AF measure should be larger for the AF recording"
