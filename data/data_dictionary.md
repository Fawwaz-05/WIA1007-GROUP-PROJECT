# Data Dictionary

> **Status: TEMPLATE** — fill in every placeholder with your group's actual
> dataset information. Do not leave placeholder text in the final submission.

This document describes every dataset used in the project: where it came from,
what each variable means, and summary tables required by the report.

---

## 1. Data Sources

| # | Dataset name | Source / URL | Downloaded on | Licence / usage terms | File in `data/raw/` |
|---|--------------|--------------|---------------|------------------------|---------------------|
| 1 | _\<e.g. Customer Churn Dataset\>_ | _\<e.g. Kaggle / government open data / API\>_ | _\<YYYY-MM-DD\>_ | _\<licence or "for educational use"\>_ | _\<filename.csv\>_ |

**Notes:**

- Describe how the data was collected (download, API call, web scraping, survey).
- If a dataset requires attribution or a licence notice, record it here.
- Large files are stored on the group's Google Drive (link in `README.md`),
  not committed to GitHub.

---

## 2. Variable Descriptions

> One row per variable/column in your dataset. Add or remove rows as needed.

| Variable | Description | Data type | Unit / scale | Allowed / observed values | Missing values? |
|----------|-------------|-----------|--------------|---------------------------|-----------------|
| _\<var_name\>_ | _\<what it measures\>_ | _\<int / float / object / datetime / bool\>_ | _\<e.g. RM, %, 1–5, categorical\>_ | _\<e.g. Yes/No, 0–100, free text\>_ | _\<count or %\>_ |

**Categorical variable encodings** (if applicable):

| Variable | Code | Meaning |
|----------|------|---------|
| _\<var\>_ | 0 | _\<meaning\>_ |
| _\<var\>_ | 1 | _\<meaning\>_ |

---

## 3. Data Types Summary

> Fill in after running an initial inspection (e.g. `df.info()` in notebook 01).

| Data type | Number of columns | Column names |
|-----------|-------------------|--------------|
| Numeric (int/float) | _\<n\>_ | _\<... \>_ |
| Categorical (object) | _\<n\>_ | _\<... \>_ |
| Datetime | _\<n\>_ | _\<... \>_ |
| Boolean | _\<n\>_ | _\<... \>_ |

**Target variable** (for machine learning):

- Name: _\<target_column\>_
- Type: _\<continuous (regression) / categorical (classification)\>_
- Classes / range: _\<fill in\>_

---

## Table 1 — Dataset Overview

> Required in the report. Fill in the real numbers from your dataset.

| Item | Value |
|------|-------|
| Number of observations (rows) | _\<n\>_ |
| Number of variables (columns) | _\<n\>_ |
| Number of missing cells | _\<n\>_ |
| Percentage of duplicated rows | _\<n%\>_ |
| Time period covered | _\<e.g. Jan 2020 – Dec 2025\>_ |
| File size | _\<e.g. 4.2 MB\>_ |

---

## Table 2 — Data Preprocessing Summary

> Required in the report. Record every cleaning/transformation action taken
> in notebook 02 so the steps are reproducible.

| Step | Action taken | Reason | Variables affected | Rows/columns affected |
|------|--------------|--------|--------------------|-----------------------|
| 1 | _\<e.g. Remove duplicates\>_ | _\<avoid double counting\>_ | _\<all\>_ | _\<n rows removed\>_ |
| 2 | _\<e.g. Impute missing values with median\>_ | _\<keep sample size; robust to outliers\>_ | _\<var_name\>_ | _\<n cells\>_ |
| 3 | _\<e.g. Standardize numeric features (z-score)\>_ | _\<required for distance-based models\>_ | _\<var names\>_ | _\<—\>_ |
| 4 | _\<e.g. Encode categorical variables (one-hot)\>_ | _\<models need numeric input\>_ | _\<var names\>_ | _\<—\>_ |

---

## 4. Change Log

| Date | Changed by | Change |
|------|------------|--------|
| _\<YYYY-MM-DD\>_ | _\<name\>_ | _\<e.g. Added Table 1 values\>_ |
