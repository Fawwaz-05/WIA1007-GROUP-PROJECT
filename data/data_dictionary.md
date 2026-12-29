# Data Dictionary — Rapid KL T789 Headway Study (Stop KL1414, Centrio @ Pantai Hillpark)

**Theme 5: Data Science in Transportation & Logistics**

> **Status: IN PROGRESS** — fill in every placeholder with the group's actual
> collected data. Do not leave placeholder text in the final submission.

This document describes the arrival-interval dataset collected for the Rapid KL
T789 route at stop **KL1414 – Centrio @ Pantai Hillpark**. It must contain the
two tables required by the report: **Table 1 (Data Properties 1 — Types of
Data & Data Types)** and **Table 2 (Data Properties — Statistics)**.

---

## 1. Data Sources

| # | Dataset name | Source / how collected | Collection period | Licence / usage terms | File in `data/raw/` |
|---|--------------|------------------------|-------------------|------------------------|---------------------|
| 1 | T789 arrival intervals at KL1414 | _\<manual observation at bus stop / historical Rapid KL data if downloadable\>_ | _\<e.g. 19 Oct 2026 – \<end date\>, weekdays + weekends\>_ | Self-collected / educational use | _\<filename.csv\>_ |

**Notes:**

- State clearly whether data was **manually observed** or **downloaded**, and
  any acquisition challenges encountered (access, reliability/consistency,
  messy data) — this maps to the *External Data Sources* and *Data Acquisition
  Challenges* topics in the course.
- **Data quality criteria:** confirm the data is relevant, reliable and
  sufficient (sample size must support the research questions before modeling).
- **Privacy:** no personally identifiable information (commuters' faces,
  driver identities, licence plates) is recorded — see
  `ethics/ethical_assessment.md`.
- Raw files are stored on the group's Google Drive; large files are not
  committed to GitHub.

---

## 2. Variable Descriptions

> One row per variable/column. Add or remove rows as needed.

| Variable | Description | Data type | Unit / scale | Allowed / observed values | Missing values? |
|----------|-------------|-----------|--------------|---------------------------|-----------------|
| `Date` | Observation date | datetime | DD/MM/YYYY | _\<observation period\>_ | _\<count\>_ |
| `Day` | Day of week | categorical (nominal) | — | Mon–Sun | _\<count\>_ |
| `Arrival_Time` | Recorded bus arrival time at KL1414 | time (object → converted) | 24-hour HH:MM | _\<service hours\>_ | _\<count\>_ |
| `Interval_Minutes` | Minutes since the previous bus on the same day (**headway** — the main variable) | numeric | minutes | _\<observed range\>_ | First bus each day has `—`/NaN |
| `Unusual_Gap` | *(engineered target)* Yes if interval exceeds the unusual-gap threshold, else No | categorical (binary) | — | Yes / No | _\<count\>_ |

**Engineered features** (constructed from raw timestamps during preprocessing —
see `data_dictionary.md` Table 1 and notebook 02):

| Feature | Description | Values |
|---------|-------------|--------|
| `Hour_of_Day` | Hour extracted from `Arrival_Time` | 0–23 |
| `Time_Period` | Period bucket | Morning Peak / Midday / Evening Peak / _\<others as defined\>_ |
| `Is_Weekend` | Weekend indicator | 1 / 0 |
| `Day_of_Week` | Numeric day (for modeling) | 1–7 |

**Threshold definition for "unusual gap" (must be quantitative):**

- Rule: _\<e.g. `Interval_Minutes` > Mean + 1.5 × SD, or upper outliers from
  the box plot (Q3 + 1.5 × IQR)\>_ — record the exact rule chosen here.

---

## Table 1 — Data Properties 1: Types of Data & Data Types

> **Required by the report.** One row per variable. Compute values with
> `df.info()`, `df.nunique()`, `df.isna().sum()` etc. in notebook 01.

| Variable | Types of Data (Numeric/Categorical) | Data Types (`int`, `float32`, `String`, …) | Measurement Level (Nominal/Ordinal/Interval/Ratio) | Units | Range | Min Value | Top Value | Unique Values | Null Values | Outliers |
|----------|-------------------------------------|---------------------------------------------|------------------------------------------------------|-------|-------|-----------|-----------|---------------|-------------|----------|
| `Date` | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| `Day` | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| `Arrival_Time` | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| `Interval_Minutes` | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| `Hour_of_Day` | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| `Time_Period` | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| `Is_Weekend` | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| `Unusual_Gap` | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |

---

## Table 2 — Data Properties: Statistics

> **Required by the report.** Frequency/percentiles for all variables; the
> distribution statistics are mainly for numeric variables
> (`Interval_Minutes`, `Hour_of_Day`). Compute with
> `df.describe()`, `df.skew()`, `df.kurtosis()` in notebook 01/02.

| Variable | Frequency | Percentile 25th | Percentile 50th (Median) | Percentile 75th | Data Completeness (%) | Mean | Median | Mode | Standard Deviation | Variance | Skewness | Kurtosis |
|----------|-----------|-----------------|--------------------------|-----------------|------------------------|------|--------|------|--------------------|----------|----------|----------|
| `Interval_Minutes` | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| `Hour_of_Day` | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |
| `Is_Weekend` | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ | _\<-\>_ |

---

## 3. Cleaning & Preprocessing Decisions

> Record every cleaning/transformation action taken in notebook 02 so the
> steps are reproducible and can be written into report section 3.

| Step | Action taken | Reason | Variables affected | Rows/columns affected |
|------|--------------|--------|--------------------|-----------------------|
| 1 | _\<e.g. Handle incomplete rows: first bus each day has no interval (—/NaN)\>_ | _\<e.g. dropped (Ignore Tuple) / kept for time-series only — justify\>_ | `Interval_Minutes` | _\<n rows\>_ |
| 2 | _\<e.g. Fix noisy times: typos, impossible/negative intervals\>_ | _\<data validity\>_ | `Arrival_Time`, `Interval_Minutes` | _\<n rows\>_ |
| 3 | _\<e.g. Standardize inconsistent formats: `19/10/2026` vs `19 October 2026`; 12-hour vs 24-hour times\>_ | _\<consistency for parsing\>_ | `Date`, `Arrival_Time` | _\<n cells\>_ |
| 4 | _\<e.g. Feature construction: Hour_of_Day, Time_Period, Is_Weekend\>_ | _\<give models learnable inputs\>_ | new columns | _\<—\>_ |
| 5 | _\<e.g. Normalization: Min-Max / Z-Score before distance-based models (KNN) and MLP\>_ | _\<required for distance/gradient-based models\>_ | numeric features | _\<—\>_ |

---

## 4. Change Log

| Date | Changed by | Change |
|------|------------|--------|
| _\<YYYY-MM-DD\>_ | _\<name\>_ | _\<e.g. Filled Table 1 with initial observations\>_ |
