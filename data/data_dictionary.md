# Data Dictionary — Route T789 (KL1414 Centrio Pantai Hillpark → Stesen LRT Universiti)

**Theme 5: Data Science in Transportation & Logistics**
**Course:** WIA1007 – Introduction to Data Science

> **Status: COMPLETED.** Values below were computed with pandas from the
> committed workbook (`data/raw/T789_WIA1007_Main_Dataset.xlsx`) and from the
> group's extended 10-day analysis (see note under Data Sources). The two
> required report tables — **Table 1 (Types of Data & Data Types)** and
> **Table 2 (Statistics)** — are in sections 3 and 4.

---

## 1. Data Sources

| # | Dataset name | Source / how collected | Collection period | Licence / usage terms | Location |
|---|--------------|------------------------|-------------------|------------------------|----------|
| 1 | `T789_WIA1007_Main_Dataset.xlsx` | Self-collected transit-app screenshot observations (multi-sheet Excel workbook) | 29 Oct – 4 Nov 2026 (6 days, early morning) in the committed copy; the group's extended analysis covers 10 days to 25 Dec 2026 (66 records → 56 intervals) | Self-collected / educational use | Committed in `data/raw/`; full 10-day workbook on Google Drive |

**Workbook structure (one row per sheet):**

| Sheet | Content | Key columns |
|-------|---------|-------------|
| `Daily Summary` (6 rows) | One row per observation day | date, weekday, bus registration, fastest journey estimate, fare, scheduled interval |
| `Scheduled Departures` (39 rows) | Timetable departures displayed by the app | observation day, date, scheduled departure (HH:MM), sequence shown |
| `Live Estimates` (8 rows) | Live countdown ETAs from the tracker | update time, bus registration, Live ETA (min), stops away |
| `Journey Options` (9 rows) | Three competing options per day | option (T789 + walk / 821 + walk / Walk only), total duration, bus/walking segments, fare |
| `Actual Trip` (1 row) | One confirmed real trip (Sun 1 Nov 2026) | bus WB3240T, departed 06:19, arrived 06:25, 4 stops, 6 min |
| `Data Dictionary` (6 rows) | Field definitions and handling rules | field, meaning, handling rule |

**Notes:**

- Scheduled departures, live ETAs, journey options and actual trips are
  **strictly separated** — never mixed during preprocessing.
- **Data acquisition challenges:** manual transcription from screenshots;
  unreadable bus plates on 3 of 6 days; one obscured ETA; update times not
  always legible.
- **Data quality:** the data is relevant and reliable for the research
  questions; sufficiency is limited by the small number of observation days
  (documented as a limitation in the report).
- **Privacy:** no personally identifiable information (commuters' faces,
  driver identities, private-vehicle plates) is recorded — see
  `ethics/ethical_assessment.md`.

---

## 2. Variable Descriptions

| Variable | Description | Data type | Unit / scale | Allowed / observed values | Missing values? |
|----------|-------------|-----------|--------------|---------------------------|-----------------|
| `Observation day` | Day label for the capture session | categorical (nominal) | — | Day 1–Day 6 | No |
| `Date` | Observation date | datetime | DD/MM/YYYY | 2026-10-29 to 2026-11-04 | No |
| `Weekday` | Day of week | categorical (nominal) | — | Thu, Fri, Sun, Mon, Tue, Wed | No |
| `Route` | Bus route observed | categorical (nominal) | — | T789 | No |
| `Origin stop` | Stop where observations were made | categorical (nominal) | — | KL1414 Centrio Pantai Hillpark | No |
| `Destination` | Destination shown in the app | categorical (nominal) | — | Stesen LRT Universiti (variants) | No |
| `Scheduled departure` | Timetabled departure time displayed by the app | time (string HH:MM) | 24-hour clock | 06:02–08:02 | No |
| `Sequence shown` | Departure order displayed | numeric (ordinal) | 1–9 | 1–9 | No |
| `Scheduled interval (minutes)` | **Derived:** gap between consecutive displayed departures on the same day | numeric (ratio) | minutes | 15, 20 | No (first departure of each day has no interval) |
| `Live ETA (min)` | Transit-app live ETA for the next T789 | numeric (ratio) | minutes | 12–157 (incl. 157-min outlier, WB1904C) | 1 of 8 |
| `Stops away` | How many stops away the tracked bus is | numeric (ratio) | stops | 7–15 | 1 of 8 |
| `Tracker update time` | Time the tracker snapshot was taken | time (string HH:MM) | 24-hour clock | 05:51–06:07 | 2 of 8 |
| `Bus registration` | Vehicle plate shown in tracker/photo | categorical (nominal) | — | WB5651H, WB3240T, WB8474H, WA6739N, WB1904C, VMP6096, not readable | 3 unreadable |
| `Displayed total duration (min)` | Total journey time per option | numeric (ratio) | minutes | 6 / 20 / 22 | No |
| `Displayed fare (RM)` | Fare per option | numeric (ratio) | RM | 1.00 (bus options); Walk only free | 3 (Walk only) |
| `Bus segment (min)` | Bus portion of the journey | numeric (ratio) | minutes | 0 / 2 | 3 (Walk only) |
| `Walking segment (min)` | Walking portion of the journey | numeric (ratio) | minutes | 4 / 19 / 22 | No |
| `Ride duration (min)` | Confirmed actual trip duration | numeric (ratio) | minutes | 6 | 5 of 6 |

**Derived fields** (created in `data/processed/` and the notebook):

| Field | Description | Values |
|-------|-------------|--------|
| `Previous departure` / `Next departure` | The two consecutive timetable times used to compute each interval | HH:MM |
| `KMeans_cluster` | K-Means label (k=2, seed 42) on the interval feature | 0 / 1 |
| `Agglomerative_cluster` | Agglomerative label (Ward, k=2) | 0 / 1 |
| `DBSCAN_cluster` | DBSCAN label (eps=1.5, min_samples=2); −1 = noise | 0 / 1 |

**Target variables used in the analysis:**

- **Clustering feature:** `Scheduled interval (minutes)` — one-dimensional,
  exploratory only.
- **Regression baseline:** `Live ETA (min)` predicted from `Stops away`
  (n = 6 valid pairs; ETA ≈ 1.75 × stops − 1.56; LOO MSE 3.56 min²).

---

## 3. Table 1 — Data Properties (Types of Data and Data Types)

> Computed with `df.info()`, `df.nunique()`, `df.isna().sum()` in the
> analysis notebook. "Interval (derived)" rows refer to the 33 within-day
> intervals computed from the committed 6-day workbook; Fahri's 10-day
> extended values (56 intervals) are given in brackets where they differ.

| Variable | Types of Data | Data Type | Measurement Level | Units | Range | Min | Max | Unique | Nulls | Outliers |
|----------|---------------|-----------|--------------------|-------|-------|-----|-----|--------|-------|----------|
| Observation day | Categorical | String | Nominal | — | Day 1–Day 6 | Day 1 | Day 6 | 6 | 0 | None |
| Date | Categorical | datetime64 | Interval | date | 29 Oct–4 Nov 2026 | 29 Oct | 4 Nov | 6 | 0 | None |
| Weekday | Categorical | String | Nominal | — | Thu–Wed | Thu | Wed | 6 | 0 | None |
| Route | Categorical | String | Nominal | — | T789 | T789 | T789 | 1 | 0 | None |
| Origin stop | Categorical | String | Nominal | — | KL1414 | KL1414 | KL1414 | 1 | 0 | None |
| Destination | Categorical | String | Nominal | — | LRT Universiti variants | — | — | 2 | 0 | None |
| Scheduled departure | Categorical | String (HH:MM) | Interval | clock time | 06:02–08:02 | 06:02 | 08:02 | 19 | 0 | None |
| Sequence shown | Numeric | int64 | Ordinal | order | 1–9 | 1 | 9 | 9 | 0 | None |
| Scheduled interval (derived) | Numeric | float64 | Ratio | minutes | 15–20 [13–20] | 15 [13] | 20 | 2 [4] | 0 | 20-min Sunday values [13, 17, 20 min: outside 15-min IQR fence, retained as special-day values] |
| Live ETA (min) | Numeric | float64 | Ratio | minutes | 12–157 | 12 | 157 | 4 | 1 of 8 | **Yes — 157 min (WB1904C, Day 4)** |
| Stops away | Numeric | float64 | Ratio | stops | 7–15 | 7 | 15 | 4 | 1 of 8 | None |
| Tracker update time | Categorical | String (HH:MM) | Interval | clock time | 05:51–06:07 | 05:51 | 06:07 | 2 | 2 of 8 | None |
| Bus registration | Categorical | String | Nominal | — | WB/VMP plates | — | — | 8 | 3 unreadable | None |
| Displayed total duration | Numeric | int64 | Ratio | minutes | 6–22 | 6 | 22 | 3 | 0 | None |
| Displayed fare (RM) | Numeric | float64 | Ratio | RM | 1.0 (walk: free) | 1.0 | 1.0 | 1 | 3 (Walk only) | None |
| Bus segment (min) | Numeric | float64 | Ratio | minutes | 0–2 | 0 | 2 | 2 | 3 (Walk only) | None |
| Walking segment (min) | Numeric | float64 | Ratio | minutes | 4–22 | 4 | 22 | 3 | 0 | None |
| Ride duration (actual trip) | Numeric | int64 | Ratio | minutes | 6 | 6 | 6 | 1 | 5 of 6 | None |

---

## 4. Table 2 — Data Properties (Statistics)

> Computed with `df.describe()`, `df.skew()`, `df.kurtosis()`. The ordinary-
> weekday subset has **zero variance**, so skewness and kurtosis are undefined
> for it — a key descriptive finding of the study.

| Variable (sample) | n | Q1 / Median / Q3 | Mean | Mode | SD | Variance | Skewness | Kurtosis |
|-------------------|---|------------------|------|------|----|----------|----------|----------|
| Scheduled interval — all days (committed 6-day workbook) | 33 | 15 / 15 / 15 | 15.455 | 15 | 1.460 | 2.131 | 2.983 | 7.343 |
| Scheduled interval — ordinary weekdays (committed workbook) | 30 | 15 / 15 / 15 | 15.000 | 15 | 0.000 | 0.000 | — | — |
| Scheduled interval — all 10 days (extended analysis) | 56 | 15 / 15 / 15 | 15.268 | 15 | 1.198 | 1.436 | 3.402 | 11.973 |
| Scheduled interval — ordinary weekdays (extended analysis) | 47 | 15 / 15 / 15 | 15.000 | 15 | 0.000 | 0.000 | — | — |
| Live ETA (min), n = 7 valid | 7 | 13 / 25 / 25 | 38.571 | 25 | 52.586 | 2765.6 | 2.569 | 6.694 |
| Live ETA (min), excluding 157-min outlier | 6 | 12.25 / 19 / 25 | 18.833 | 25 | 6.771 | 45.81 | — | — |
| Stops away (valid pairs) | 6 | 8.25 / 12.5 / 15 | 11.667 | 15 | 3.559 | 12.667 | — | — |
| Displayed total duration (min) | 9 | 6 / 20 / 22 | 16.000 | 6/20/22 | 7.317 | 53.50 | — | — |

**Interpretation.** The ordinary-weekday scheduled interval has zero variance:
every within-day gap is exactly 15 minutes. The full-sample skewness and
kurtosis are driven entirely by the special-day values (Sunday 20-minute
headway in the committed workbook; additionally Christmas Day 13- and
17-minute gaps in the extended analysis). For live ETAs, the single
157-minute estimate inflates the mean from 18.83 to 38.57 minutes and the SD
from 6.77 to 52.59 — a single anomalous tracker reading more than doubles the
apparent average waiting time.

---

## 5. Processed Files

Generated from the raw workbook by the analysis notebook and committed in
`data/processed/` so the report tables are reproducible without re-running
the notebook:

| File | Contents |
|------|----------|
| `t789_calculated_intervals.csv` (33 rows) | Every within-day consecutive interval: observation day, date, previous/next departure, interval in minutes |
| `t789_cluster_labels.csv` (33 rows) | The intervals plus K-Means, Agglomerative and DBSCAN cluster labels (K-Means & Agglomerative silhouette = 1.000 on the committed subset; DBSCAN found 0 noise points) |
| `t789_live_eta_pairs.csv` (8 rows) | All live-ETA observations with update time, bus registration, ETA and stops away (6 complete pairs used in the regression) |

---

## 6. Cleaning & Preprocessing Decisions

| Step | Action taken | Reason | Variables affected | Rows affected |
|------|--------------|--------|--------------------|---------------|
| 1 | Computed intervals only within the same observation day | Across-day differences are meaningless for a rolling timetable | `Scheduled departure` | 39 → 33 interval rows |
| 2 | Kept blanks as missing | Blank means not visible or not supplied; never replaced with zeros or assumptions | Live Estimates, Daily Summary | — |
| 3 | Retained the 157-minute ETA and non-15-minute intervals | Genuine app-displayed values; deleting them would hide the anomaly finding | `Live ETA (min)`, `Scheduled interval` | — |
| 4 | Separated scheduled / live / actual data | Each sheet answers a different question; merging would fabricate observations never made | All sheets | — |
| 5 | Excluded Sunday (and, in the extended analysis, Christmas Day) from the ordinary-weekday subset | Sunday and public-holiday schedules differ structurally from ordinary weekdays | Interval subset | 33 → 30 rows (committed); 56 → 47 (extended) |

---

## 7. Change Log

| Date | Changed by | Change |
|------|------------|--------|
| 2026-12-29 | Fawwaz | Filled Tables 1 & 2 with computed values; documented processed CSVs and cleaning decisions |
