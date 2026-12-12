# Home Credit Default Risk — Data Science Course Project

A notebook-first, leak-aware binary-classification project using the Home Credit Default Risk application dataset.

## Project contents

- `notebooks/Home_Credit_Default_Risk_Project.ipynb` — six-phase project workflow, from audit and cleaning through model evaluation and explainability.
- `data/cleaned/application_train_cleaned.csv.gz` — cleaned labeled dataset (307,511 rows).
- `data/cleaned/application_test_cleaned.csv.gz` — cleaned inference dataset (48,744 rows; no TARGET column).
- `dashboard/app.py` — Streamlit notebook viewer. Upload the `.ipynb` file to render markdown, source code, saved text outputs, tables and plots.
- `reports/` — audit summary and outputs written by the notebook (leaderboard, odds ratios, fitted models).

## Dataset acquisition

The assignment requires downloading the three original files from Google Classroom (GCR). Put them in `data/raw/` with these exact names:

- `application_train.csv`
- `application_test.csv`
- `HomeCredit_columns_description.csv`

Raw CSVs are intentionally excluded from GitHub. The notebook checks the required shapes before proceeding.

## Run the notebook

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook notebooks/Home_Credit_Default_Risk_Project.ipynb
```

Run all cells from top to bottom. The notebook uses a stratified 70/15/15 train/validation/test split before fitting preprocessing. Imputation, scaling, categorical encoding, winsorization limits and threshold selection are learned from training/validation partitions as appropriate. Five-fold stratified CV is included in the notebook.

## Launch the notebook dashboard

```bash
streamlit run dashboard/app.py
```

Open the local URL printed by Streamlit, upload `Home_Credit_Default_Risk_Project.ipynb`, and expand cells to inspect their content and saved outputs. The viewer does not execute uploaded code; execute the notebook in Jupyter first to populate outputs.

## Important methodological notes

- `TARGET=1` denotes payment difficulties; `TARGET=0` denotes repayment on time.
- The target is imbalanced; ROC-AUC, class-1 precision/recall/F1, log-loss and Brier score are reported rather than accuracy alone.
- `DAYS_EMPLOYED=365243` is flagged and treated as missing; specified day counts are converted to positive values; `CODE_GENDER=XNA` is treated as missing.
- Numerical missingness indicators are retained; numerical medians and categorical missing markers are fitted/handled using the training partition.
- The notebook creates at least five domain features, including credit-to-income, annuity-to-income, credit-to-goods, credit term, income per family member and external-source aggregates.
- MCAR/MAR cannot be conclusively proven from the dataset alone. The notebook reports missingness patterns and asks the analyst to distinguish structural nulls from other missingness using domain context.

## Expected generated outputs

After a successful full notebook run, `reports/` will contain the model leaderboard, logistic odds ratios, missingness audit and serialized fitted models. The notebook's CV/model cells are computationally intensive on a CPU; use the required full dataset for the final submission and viva.
