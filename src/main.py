"""
Single entry point. Produces every figure and number in the report.

    python src/main.py

Anan runs this from a clean start before submitting. Every figure in the
report must come from this script, not from someone's local notebook.
"""
import matplotlib
matplotlib.use("Agg")

from config import DATA1, DATA2, FS, MA_WINDOW, N_PLOT, FIG_DIR, RESULTS_FILE
from ecg_pipeline import load_ecg, process_ecg, plot_smoothed
from heart_rate import find_autocorr_peaks, estimate_heart_rate, plot_autocorr
from af_measure import af_measure, af_measure_std


def main():
    FIG_DIR.mkdir(exist_ok=True)
    lines = []

    # ---------------- Part 1 (Kareem + Hazem) ----------------
    x1 = load_ecg(DATA1)
    s1, A1 = process_ecg(x1, FS, MA_WINDOW)
    plot_smoothed(s1, N_PLOT, FS, FIG_DIR / "part1_smoothed_first2000.png")      # Kareem
    plot_autocorr(A1, FS, FIG_DIR / "part1_autocorr.png", "Autocorrelation - Data1",
                  peaks=find_autocorr_peaks(A1, FS))                              # Hazem
    hr1 = estimate_heart_rate(A1, FS)                                             # Hazem
    lines.append(f"Part 1 heart rate (Data1): {hr1:.1f} bpm")

    # ---------------- Part 2 (Anan) ----------------
    x2 = load_ecg(DATA2)
    _, A2 = process_ecg(x2, FS, MA_WINDOW)
    plot_autocorr(A2, FS, FIG_DIR / "part2_autocorr.png", "Autocorrelation - Data2 (AF)",
                  peaks=find_autocorr_peaks(A2, FS))
    m1, m2 = af_measure(A1, FS), af_measure(A2, FS)
    lines.append(f"AF measure, Data1 (normal): {m1:.4f}")
    lines.append(f"AF measure, Data2 (AF):     {m2:.4f}")
    s1_std, s2_std = af_measure_std(A1, FS), af_measure_std(A2, FS)
    lines.append(f"Peak-spacing std/mean, Data1 (normal): {s1_std:.4f}")
    lines.append(f"Peak-spacing std/mean, Data2 (AF):     {s2_std:.4f}")

    RESULTS_FILE.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"Figures saved to {FIG_DIR}")


if __name__ == "__main__":
    main()
