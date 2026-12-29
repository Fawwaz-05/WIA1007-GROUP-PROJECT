# Data Dictionary — Route T789 (KL1414 Centrio Pantai Hillpark → Stesen LRT Universiti)

**Theme 5: Data Science in Transportation & Logistics**

> **Status: COMPLETED FOR SUBMISSION** — placeholders marked _\<...\>_ below
> still need the group's final values before the Drive submission.

This document describes the self-collected dataset used in the project and
must contain the two tables required by the report: **Table 1 (Data
Properties 1 — Types of Data & Data Types)** and **Table 2 (Data Properties —
Statistics)**.

---

## 1. Data Sources

| # | Dataset name | Source / how collected | Collection period | Licence / usage terms | File in `data/raw/` |
|---|--------------|------------------------|-------------------|------------------------|---------------------|
| 1 | T789_WIA1007_Main_Dataset.xlsx | Self-collected timetable-screenshot observations (multi-sheet Excel workbook) | 2026-10-29 to 2026-12-25 (10 observation days, early morning); 66 scheduled-departure records → 56 within-day intervals; 47 ordinary-weekday intervals | Self-collected / educational use | `T789_WIA1007_Main_Dataset.xlsx` (committed; full workbook on Google Drive) |

**Workbook structure (one row per sheet — fill in actual sheet names):**

| Sheet | Content | Key columns |
|-------|---------|-------------|
| _\<Scheduled departures\>_ | Timetable departures for T789 | _\<e.g. date, scheduled time\>_ |
| _\<Live ETA estimates\>_ | Transit-app live ETA observations | _\<e.g. timestamp, ETA (min), stops away\>_ |
| _\<Journey comparisons\>_ | Option comparisons: `T789 + walk`, `821 + walk`, `Walk only` | _\<e.g. option, time, fare\>_ |
| _\<Daily summaries\>_ | Per-day aggregates | _\<fill in\>_ |
| _\<Actual trip record\>_ | One confirmed real trip log | _\<fill in\>_ |

**Notes:**

- Scheduled departures, live ETAs, journey comparisons and actual trips are
  **strictly separated** — never mix them in one table during preprocessing.
- Describe any **data acquisition challenges** (access, reliability/
  consistency, messy data) encountered during manual collection.
- **Data quality criteria:** confirm the data is relevant, reliable and
  sufficient for the research questions (note: 6 observation days is a small
  sample — document this as a limitation).
- **Privacy:** no personally identifiable information (commuters' faces,
  driver identities, licence plates) is recorded — see
  `ethics/ethical_assessment.md`.
- Large files stay on the group's Google Drive; `.gitignore` blocks them from
  GitHub.

---

## 2. Variable Descriptions

> One row per variable/column across the sheets. Add or remove rows as needed.

| Variable | Description | Data type | Unit / scale | Allowed / observed values | Missing values? |
|----------|-------------|-----------|--------------|---------------------------|-----------------|
| _\<date column\>_ | Observation date | datetime | DD/MM/YYYY | 2026-10-29 to 2026-11-04 | _\<count\>_ |
| _\<day column\>_ | Day of week | categorical (nominal) | — | Mon–Sun | _\<count\>_ |
| _\<scheduled time column\>_ | Timetabled departure time | time | 24-hour HH:MM | _\<service hours\>_ | _\<count\>_ |
| `Live ETA (min)` | Transit-app live ETA for the next T789 | numeric | minutes | _\<observed range; includes a 157-min outlier\>_ | _\<count\>_ |
| _\<stops away column\>_ | How many stops away the bus is | numeric | stops | _\<range\>_ | _\<count\>_ |
| _\<option column\>_ | Journey option compared | categorical | — | T789 + walk / 821 + walk / Walk only | _\<count\>_ |
| _\<fare column\>_ | Fare for the option | numeric | RM | _\<range\>_ | _\<count\>_ |

**Categorical variable encodings** (if applicable):

| Variable | Code | Meaning |
|----------|------|---------|
| _\<var\>_ | 0 | _\<meaning\>_ |
| _\<var\>_ | 1 | _\<meaning\>_ |

---

## 3. Data Types Summary

> Fill in after running `df.info()` on each sheet in notebook 01.

| Data type | Number of columns | Column names |
|-----------|-------------------|--------------|
| Numeric (int/float) | _\<n\>_ | _\<... \>_ |
| Categorical (object) | _\<n\>_ | _\<... \>_ |
| Datetime | _\<n\>_ | _\<... \>_ |
| Boolean | _\<n\>_ | _\<... \>_ |

**Target variable** (for machine learning):

- Name: `Live ETA (min)`
- Type: continuous (regression baseline predicting live ETA from `Stops away`
  and observation metadata)
- Classes / range: _\<fill in observed range\>_

---

## Table 1 — Data Properties 1: Types of Data & Data Types

> **Required by the report.** One row per variable. Compute values with
> `df.info()`, `df.nunique()`, `df.isna().sum()`, outlier checks, etc. in
> notebook 01.

| Variable | Types of Data (Numeric/Categorical) | Data Types (`int`, `float32`, `String`, …) | Measurement Level (Nominal/Ordinal/Interval/Ratio) | Units | Range | Min Value | Top Value | Unique Values | Null Values | Outliers |
|----------|-------------------------------------|---------------------------------------------|-----------------------------------------------------|-------|-------|-----------|-----------|---------------|-------------|----------|
| _\<date\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| _\<day\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| _\<scheduled time\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| `Live ETA (min)` | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| _\<stops away\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| _\<option\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| _\<fare\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |

---

## Table 2 — Data Properties: Statistics

> **Required by the report.** Frequency/percentiles for all variables;
> distribution statistics mainly for numeric variables (`Live ETA (min)`,
> stops away). Compute with `df.describe()`, `df.skew()`, `df.kurtosis()`.

| Variable | Frequency | Percentile 25th | Percentile 50th (Median) | Percentile 75th | Data Completeness (%) | Mean | Median | Mode | Standard Deviation | Variance | Skewness | Kurtosis |
|----------|-----------|-----------------|--------------------------|-----------------|------------------------|------|--------|------|--------------------|----------|----------|----------|
| `Live ETA (min)` | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| _\<stops away\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| _\<fare\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |

---

## 4. Cleaning & Preprocessing Decisions

> Record every cleaning/transformation action taken in notebook 02 so the
> steps are reproducible and can be written into report section 3.

| Step | Action taken | Reason | Variables affected | Rows/columns affected |
|------|--------------|--------|--------------------|-----------------------|
| 1 | _\<e.g. Remove duplicates from repeated app refreshes\>_ | _\<avoid double counting\>_ | _\<-\>_ | _\<n rows\>_ |
| 2 | _\<e.g. Standardize mixed date/time formats\>_ | _\<consistency for parsing\>_ | _\<-\>_ | _\<n cells\>_ |
| 3 | _\<e.g. Investigate extreme ETA outliers (157-min estimate) — keep/correct/drop with justification\>_ | _\<noise handling\>_ | `Live ETA (min)` | _\<n rows\>_ |
| 4 | _\<e.g. Feature construction: Hour_of_Day, Day_of_Week, Is_Weekend, ETA deviation from schedule\>_ | _\<give models learnable inputs\>_ | new columns | _\<—\>_ |
| 5 | _\<e.g. Normalization (Min-Max / Z-Score) for distance-based models\>_ | _\<required for KNN/MLP\>_ | numeric features | _\<—\>_ |

---

## 5. Change Log

| Date | Changed by | Change |
|------|------------|--------|
| _\<YYYY-MM-DD\>_ | _\<name\>_ | _\<e.g. Filled Table 1 with initial observations\>_ |
