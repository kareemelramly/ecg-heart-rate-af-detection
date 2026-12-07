# ECG Heart Rate & Atrial Fibrillation Detection (CSCE 3611 Project)

Due **Wed Dec 9, midnight**. Evaluation in class Dec 10.

## Who does what (in order)

| # | Owner | File | Deadline | Hands off |
|---|---|---|---|---|
| 1 | Kareem | `src/ecg_pipeline.py` + report §1 | Mon Dec 7 night | `load_ecg`, `process_ecg`, Figure 1 |
| 2 | Hazem | `src/heart_rate.py` + report §2 | Tue Dec 8 midday | `find_autocorr_peaks`, `plot_autocorr`, HR value |
| 3 | Anan | `src/af_measure.py` + report §3–4 | Wed Dec 9 | AF measure, final run, **submits the zip** |

Edit **only your own file**. `src/config.py` and `src/main.py` are shared: change them only after telling the group.

## Integration rules

1. Do not change a function signature someone else depends on (listed at the top of each file).
2. Constants (fs = 512, window = 31, paths) live in `src/config.py` only.
3. Before you hand off, `python -m pytest -q` must pass for your tests. `NotImplementedError` in a later person's tests is expected.
4. Every figure and number in the report comes from `python src/main.py`.

## Setup

```bash
pip install -r requirements.txt
python -m pytest -q        # contract checks
python src/main.py         # all figures -> figures/, numbers -> results.txt
```

## Git workflow

```bash
git pull
git checkout -b <your-name>        # kareem / hazem / anan
# ...work...
python -m pytest -q
git add -A && git commit -m "<what you did>"
git push -u origin <your-name>     # then open a PR into main; next person pulls main
```

## Submission checklist (Anan)

- [ ] Fresh clone, `pip install -r requirements.txt`, `python src/main.py` runs with no errors
- [ ] `python -m pytest -q` all green
- [ ] Figures in report match `figures/`; numbers match `results.txt`
- [ ] Report exported to PDF
- [ ] One .zip: `src/`, `data/`, `figures/`, `report.pdf`, `README.md`
- [ ] Each member has walked the other two through their part (Dec 10 discussion = 5/15)
