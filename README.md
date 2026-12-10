# ECG Heart Rate and Atrial Fibrillation Detection

CSCE 3611 Digital Signal Processing, Fall 2026
Kareem Elramly, Hazem Nasr, Mohamed Anan

The ECG is processed with a 5-point derivative, squaring and a 31-sample moving average,
and the autocorrelation of the result is computed.

## How to run

Requires Python 3 with numpy, scipy and matplotlib.

```bash
pip install -r requirements.txt
python src/main.py         # saves the figures to figures/ and the numbers to results.txt
python -m pytest -q        # optional: runs the tests
```

## Files

| File | Contents |
|---|---|
| `src/config.py` | Shared settings: sampling rate, window size, data paths, heart-rate range |
| `src/ecg_pipeline.py` | Loading the data, derivative, squaring, moving average, autocorrelation |
| `src/heart_rate.py` | Peak search in the autocorrelation, heart-rate estimate, autocorrelation plot |
| `src/af_measure.py` | The atrial fibrillation measures |
| `src/main.py` | Runs both parts and produces every figure and number in the report |
| `tests/test_integration.py` | Tests for the functions above |
| `data/Data1.txt`, `data/Data2.txt` | Normal ECG and atrial fibrillation ECG |
| `report.pdf`, `report/report.docx` | The report (PDF and Word) |

## Results

| | Data1 (normal) | Data2 (AF) |
|---|---|---|
| Heart rate | 67.4 bpm | |
| AF measure, 1 − A(m_peak)/A(0) | 0.302 | 0.645 |
| Peak-spacing std/mean | 0.015 | 0.407 |
