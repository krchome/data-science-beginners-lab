# Data Science in Practice
Kaushik Roy Chowdhury • Companion lab for the thirteen-chapter course

All observations, model scores for the fraud exercise, costs and outcomes are synthetic. Run the lab on a copy of the files. No account, cloud service or external database is required. Install dependencies with internet access once.

## Quick start on Windows

Use Python 3.12 and open PowerShell in this extracted Lab folder. These commands use a dedicated environment and do not require script activation.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run.py
.\.venv\Scripts\python.exe verify.py
```

With an active Python 3.12 environment on any platform you can instead run the following.

```
python -m pip install -r requirements.txt
python run.py
python verify.py
```

The notebook contains the executed examples and fitted curves. To use it interactively, install JupyterLab in the same environment with `python -m pip install jupyterlab`, then run `python -m jupyter lab Data_Science_Lab.ipynb`. Start in this folder so the relative CSV and SQL paths resolve. In VS Code choose the same environment for the notebook kernel. Run cells in order.

The complete program is in run.py. The video displays abbreviated code excerpts. SQLite is bundled with standard Python distributions. Outputs go into results. Use expected.txt as the reference console output. Your formatting or last decimal place may differ slightly. Running generate.py replaces the supplied CSVs with the original synthetic scenarios using a fixed seed. Preserve your experiments separately.

## Reading the files

| File | Unit of observation | What to check |
| --- | --- | --- |
| payments.csv | One payment event, including 12 exact replays | Distinct payment IDs, period and amount in dollars. Each period represents 14 days. |
| customers.csv | One eligible subscriber | Cohort is an ordered simulation. days_absent is observed at scoring. cancelled is the next 30-day outcome, 1 for cancellation. |
| features.sql | One aggregated row per customer | Prior and recent spending, then percentage change relative to prior spend. Zero denominators yield NULL. |
| trial.csv | One assigned participant in a separate simulated trial | call or usual, and the 30-day outcome. Counts are constructed for instruction. |
| transactions.csv | One card transaction | fraud is 1 for fraud. score is a precomputed toy score. No fraud model is trained. |
| homes.csv | One home sale | area in square metres, price_k in thousands of dollars. The fixed split is deliberately tiny. |
| bakery.csv | One calendar day | Demand includes requests the shop could not fill. The last seven days form the rolling evaluation. |

## Watch and practise

- Chapters 1–4 cover scope, roles, dates, data quality and the danger of multiplying rows. Try join_demo.sql in SQLite. Its three result sets show the incorrect sum, a corrected summary and a check for missing or duplicate identifiers.
- Chapters 5–6 use run.py sections 1–3 and features.sql. The top 100 CSV includes the eventual cancellation label for auditing only. Never pass future labels into model training as input features. The randomised trial is separate from this ranking. The independent two-proportion calculation is an approximate normal interval. The later two-point example illustrates a different hypothetical trial.
- Chapter 7 uses the fraud section. The threshold of 1.1 gives the always-pass comparison for scores bounded by one. The simplified cost covers false positives and missed frauds only.
- Chapter 8 uses the housing section and results/fit.png. The degree-seven curve uses centred and scaled area for numerical stability. A fitted slope is an association. Eight training and four test points do not establish real-world performance.
- Chapter 9 uses results/forecasts.csv. Columns are forecasts made before that day's demand was observed. The three buffer policies use the same test week, so their comparison is exploratory.
- Chapters 10–13 cover experiment design, operational checks, AI assistance and communicating a recommendation. Try the exercises before opening the answer key.

## Six knowledge checks

The answer sequence is B, A, C, B, C, B. See Solutions.md for the explanation and extra practice. All examples illustrate decision making in a classroom setting.
