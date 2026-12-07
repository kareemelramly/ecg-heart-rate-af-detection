"""
OWNER: Anan  (deadline: Wed Dec 9)

Part 2: a measure computed from A(m) that INCREASES as atrial
fibrillation increases. Must be evaluated on both Data1 and Data2.
Uses Kareem's `process_ecg` and Hazem's `find_autocorr_peaks` / `plot_autocorr`.

Contract (checked by tests/test_integration.py):
    af_measure(A, fs) -> float  (larger = more AF; expected Data2 > Data1)
"""
import numpy as np

from heart_rate import find_autocorr_peaks


def af_measure(A, fs):
    """Return a single number from A that grows with AF irregularity.

    Write the definition and the reasoning in the report, Part 2 section.
    """
    # TODO(Anan)
    raise NotImplementedError
