# Analyzing ECG Signals using Autocorrelation and Identifying Atrial Fibrillation

CSCE 3611 Digital Signal Processing, Fall 2026
Kareem · Hazem · Anan

---

## 1. Description of the Approach  *(Kareem)*

- Signal and sampling rate (512 Hz, Data1 / Data2)
- Step 1: 5-point derivative (equation, why: removes baseline drift, highlights QRS slopes)
- Step 2: squaring (why)
- Step 3: moving average, N = 31 (why 31 at 512 Hz ≈ 60 ms ≈ QRS width)
- Step 4: autocorrelation A(m) (equation, lag range computed)
- Edge handling choices

**Figure 1.** First 2000 samples after step 3 → `figures/part1_smoothed_first2000.png`

## 2. Part 1: Heart Rate from Autocorrelation  *(Hazem)*

**Figure 2.** A(m) for Data1 → `figures/part1_autocorr.png`

- Proposed method (peak search window, HR = 60·fs / lag)
- Result: ___ bpm (from `results.txt`)
- Sanity check against manual R-R count

## 3. Part 2: Detecting Atrial Fibrillation  *(Anan)*

**Figure 3.** A(m) for Data2 → `figures/part2_autocorr.png`

- Observation: Data2 vs Data1 autocorrelation
- Proposed measure: definition and why it increases with AF
- Results table:

| Dataset | AF measure |
|---|---|
| Data1 (normal) | ___ |
| Data2 (AF) | ___ |

## 4. Conclusion  *(Anan, when assembling)*
