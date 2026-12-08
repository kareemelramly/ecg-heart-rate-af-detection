# Analyzing ECG Signals using Autocorrelation and Identifying Atrial Fibrillation

CSCE 3611 Digital Signal Processing, Fall 2026
Kareem · Hazem · Anan

---

## 1. Description of the Approach  *(Kareem)*

### 1.1 Overview

The heart rate is found from the autocorrelation of a processed ECG signal. The raw ECG is
first passed through three steps: a derivative, squaring, and a moving average. These steps
turn every heartbeat into a single smooth pulse. The autocorrelation of the resulting signal
is then computed. Since the pulses repeat once per beat, the autocorrelation is large at lags
equal to the time between beats. The same processing is applied to both files, Data1 (normal
ECG) and Data2 (atrial fibrillation). Both signals are sampled at a rate of 512 Hz, so the
time between two samples is T = 1/512 s. Data1 contains 4170 samples, which is about
8.1 seconds of recording.

### 1.2 The ECG Signal

Each heartbeat in an ECG produces a P wave, a QRS complex, and a T wave. The P wave
corresponds to the depolarization of the atria, the QRS complex to the depolarization of the
ventricles, and the T wave to the repolarization of the ventricles. The QRS complex has the
largest slopes in the signal, and detecting it is usually the first step in finding the heart
rate. A simple threshold on the raw signal is not reliable, because baseline drift can cause
false detections. The processing steps below are used instead, so that each beat appears as
one clear pulse.

### 1.3 Step 1: Derivative

The derivative of the signal is found using the following 5-point difference equation:

$$y(nT) = \frac{1}{8T}\left[-x(nT-2T) - 2x(nT-T) + 2x(nT+T) + x(nT+2T)\right]$$

The output at each sample depends on the two samples before it and the two samples after it.
Since we are looking for large slopes in the signal, differentiating the ECG overcomes the
baseline drift and keeps the steep parts of the QRS complex. The equation cannot be applied
to the first two and the last two samples, since their neighbours lie outside the signal.
These four output samples are set to zero.

### 1.4 Step 2: Squaring

The derivative is then squared sample by sample:

$$y(nT) = \left[x(nT)\right]^2$$

Squaring makes all data points positive. It also does nonlinear amplification of the output
of the derivative, which emphasizes the higher frequencies, that is, predominantly the ECG
frequencies.

### 1.5 Step 3: Moving Average

The squared signal is smoothed using a moving average window:

$$y(nT) = \frac{1}{N}\left[x(nT-(N-1)T) + x(nT-(N-2)T) + \cdots + x(nT)\right]$$

where N is the number of samples in the width of the window. Each output sample is the
average of the current sample and the N − 1 samples before it. N should be set approximately
the same as the widest possible QRS complex. The window size used is N = 31 samples, which
at 512 Hz is about 60.5 ms. For the first 30 output samples, the samples before the start of
the signal are taken as zero.

This is a causal moving average, since it only uses the current and past samples. Writing
N = 2L + 1 gives L = 15. The causal moving average is the symmetric moving average, which
averages L samples on each side, shifted by L samples. That means the output is delayed by
15 samples, or about 29 ms. This delay is the same for every beat, so it does not change
the distance between pulses.

### 1.6 Step 4: Autocorrelation

The autocorrelation of the smoothed signal is computed using the following expression:

$$A(m) = \sum_{i=1}^{n} x(i)\,x(i-m)$$

where n is the number of samples and m is the lag. For each lag, every sample is multiplied
by the sample m positions before it, and the products are summed. Terms where i − m falls
outside the signal are taken as zero, so only n − m products contribute. The autocorrelation
is computed for all lags from 0 to n − 1.

At lag zero, every sample is multiplied by itself, so A(0) is the sum of the squared samples.
When m equals the distance between two pulses, the pulses of the shifted signal fall on top
of the pulses of the original, so the products are large and A(m) has a peak. For Data1,
A(0) is the largest value, and peaks appear at one, two, and three times the distance between
pulses. The peaks become smaller as m grows, since fewer products are added. The values are
not normalised, so the peaks can be compared with A(0) directly.

### 1.7 Implementation

All four steps are implemented in Python in the file `src/ecg_pipeline.py`. Steps 1 to 3 are
written as loops that follow the equations above term by term. For Step 4, the sum for each
lag is computed using a dot product between the shifted and unshifted signal. The function
`process_ecg` applies the four steps in order and returns both the smoothed signal and the
autocorrelation. Both parts of the project use this same function, with N = 31 in both
cases. The results were checked against the built-in NumPy convolution and correlation
functions, and they match.

### 1.8 Result of Steps 1 to 3

Figure 1 shows the first 2000 samples of Data1 after the moving average. Each heartbeat
appears as one tall pulse, with peaks at samples 469, 924, 1355, and 1802. The distance
between consecutive pulses is between 431 and 455 samples, which is the time between beats
that Part 1 measures using the autocorrelation. The small bumps that follow each pulse come
from the T waves. They remain visible but are much smaller than the QRS pulses. The first
pulse, at sample 32, is about half the height of the others. This is because the recording
starts in the middle of a beat, so only part of that QRS complex is included.

![Figure 1](fig1_smoothed_first2000.png)

**Figure 1.** First 2000 samples of Data1 after the derivative, squaring, and moving average (N = 31).

## 2. Part 1: Heart Rate from Autocorrelation  *(Hazem)*

The autocorrelation is searched for local maxima only in the lag range that
corresponds to plausible heart rates of 40–200 bpm. Lag zero is excluded
because it is the signal energy, not a beat period. The peak finder returns
the local maxima in this range in ascending lag order. The beat period is
selected as the peak with the largest autocorrelation value; the rate is then
calculated as

$$\text{HR} = \frac{60 f_s}{m_{\mathrm{peak}}}\ \text{bpm}$$

where \(f_s = 512\) Hz and \(m_{\mathrm{peak}}\) is the selected lag in samples.
Restricting the search avoids interpreting the large zero-lag value or
unphysiologically short/long periods as heartbeats.

![Figure 2](../figures/part1_autocorr.png)

**Figure 2.** Data1 autocorrelation \(A(m)\) within the 40–200 bpm lag range.
The red markers show local maxima considered by the peak finder.

The strongest peak in Data1 occurs at \(m_{\mathrm{peak}} = 456\) samples.
Therefore,

$$\text{HR} = \frac{60 \times 512}{456} = 67.4\ \text{bpm}$$

As a sanity check, the four prominent smoothed pulses in Figure 1 occur at
samples 469, 924, 1355, and 1802. Their three intervals average
\((455 + 431 + 447)/3 = 444.3\) samples, corresponding to approximately
69.1 bpm. This manual estimate is close to the autocorrelation estimate; the
small difference is expected because the autocorrelation selects one
representative period from an 8.1-second recording with slightly varying
intervals.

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
