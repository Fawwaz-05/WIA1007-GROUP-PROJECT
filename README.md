# WIA1007 Group Project

**Course:** WIA1007 – Introduction to Data Science
**Project deadline:** 4 January 2027, 11:59 PM


---

## 1. Project Overview

## Project Description

- **The problem / research question:** Commuters traveling from `KL1414 Centrio Pantai Hillpark` to `Stesen LRT Universiti` rely on transit app schedules and live ETA trackers that do not always reflect real-world waiting times or anomalies. This project investigates: *How reliable and time-efficient is Route T789 compared to alternative commuting options, and to what extent can live ETA predictions be modeled using the collected observation data?*
- **The dataset we use:** A self-collected Excel dataset (`T789_WIA1007_Main_Dataset.xlsx`, committed in `data/raw/`) covering the timetable-screenshot observation period 29 October – 25 December 2026 (10 observation days, 66 scheduled-departure records → 56 within-day intervals; 47 ordinary-weekday intervals). The full multi-sheet workbook (scheduled departures, live ETA estimates, journey option comparisons `T789 + walk` / `821 + walk` / `Walk only`, daily summaries, one confirmed actual trip, and a data-dictionary sheet) is on Google Drive; the committed copy holds the scheduling analysis.
- **What our model will predict or discover:** The exploratory analysis compares weekday vs. Sunday scheduled intervals (15 min vs. 20 min), highlights extreme live ETA outliers (such as a 157-minute estimate), and evaluates time and fare trade-offs across commuting options. The machine learning models test baseline regression/prediction of `Live ETA (min)` using `Stops away` and observation metadata while transparently documenting small-sample limitations.
- **Who would benefit from this analysis:** Daily commuters and university students traveling along the Pantai Hillpark–LRT Universiti corridor who want realistic expectations of travel time and reliability, as well as local transit planners and data science students examining the gap between scheduled timetables, app-estimated ETAs, and actual bus operations.

**Research question:** How reliable and time-efficient is Route T789 (KL1414 Centrio Pantai Hillpark to Stesen LRT Universiti) compared to alternative commuting options, and to what extent can live ETA predictions be modeled using the collected observation data?

> Note: research questions will be refined using the **SMART framework**
> (Specific, Measurable, Achievable, Relevant, Time-bound) in notebook 03.

## 2. Project Objectives

1. Preprocess and Profile Self-Collected Transit Data: Clean, structure, and document the Route T789 dataset (KL1414 Centrio Pantai Hillpark to Stesen LRT Universiti) while strictly separating scheduled departures, live ETAs, and actual trips, and producing complete data-type and statistical summaries (Tables 1 and 2).
2. Analyze Service Reliability and Commuter Trade-offs: Conduct exploratory data analysis (EDA) to compare weekday vs. Sunday scheduled intervals, identify anomalies in live ETA predictions (such as extreme outliers), and evaluate travel time and fare trade-offs across T789 + walk, 821 + walk, and Walk only options.
3. Evaluate Baseline Machine Learning Models and Ethical Implications: Build and compare interpretable machine learning models using the preprocessed transit data, assess performance with appropriate metrics while documenting small-sample limitations, and address ethical considerations including data privacy, sampling bias, and transparency.

## 3. Project Theme

**Theme 5: Data Science in Transportation & Logistics**

## 4. Group Members

| No. | Name | Student ID | Role | Email |
|-----|------|------------|------|-------|
| 1 | Osamah Rashad Abdullah | 25121524 | _\<role\>_ | _\<email\>_ |
| 2 | Fahri Affandi | 26065699 | Scheduled-interval analysis & clustering notebook | _\<email\>_ |
| 3 | Muhammad Fakhri Khoiruddin | 26070563 | _\<role\>_ | _\<email\>_ |
| 4 | Fawwaz Bin Ikhwan Murni | 25001257 | Repo setup, live-ETA analysis, report merge | _\<email\>_ |
| 5 | _\<Member 5 Name\>_ | _\<ID\>_ | _\<role\>_ | _\<email\>_ |

## 5. Shared Links

- **Google Drive (shared folder):** _\<paste Google Drive link\>_
- **Google Colab (shared notebooks):** _\<paste Google Colab link\>_

> Note: Large datasets should **not** be committed to GitHub. Keep them in the
> shared Google Drive folder and document them in
> [`data/data_dictionary.md`](data/data_dictionary.md).

## 6. Project Workflow

The project follows a standard data science pipeline. Each stage maps to a
notebook in the [`notebooks/`](notebooks/) folder:

```text
┌─────────────────┐   ┌────────────────────┐   ┌─────────────────────────┐
│ Data Collection │ → │   Preprocessing    │ → │  EDA / Asking Questions │
│    (01)         │   │       (02)         │   │          (03)           │
└─────────────────┘   └────────────────────┘   └─────────────────────────┘
        ↓
┌─────────────────────┐   ┌───────────────────────────┐   ┌──────────────────┐
│ Model Selection &   │ → │  Model Evaluation &       │ → │   Conclusions    │
│ Training (04)       │   │  Tuning (05)              │   │      (06)        │
└─────────────────────┘   └───────────────────────────┘   └──────────────────┘
```

Throughout the workflow, ethical considerations are documented in
[`ethics/ethical_assessment.md`](ethics/ethical_assessment.md).

## 7. Installation

### Option A – Google Colab (recommended, no setup needed)

1. Open the notebook in Google Colab using the shared link above.
2. Install dependencies inside a notebook cell:

   ```bash
   !pip install -r requirements.txt
   ```

   or upload `requirements.txt` and run:

   ```python
   from google.colab import files
   files.upload()  # select requirements.txt
   ```

3. Mount Google Drive to access shared data:

   ```python
   from google.colab import drive
   drive.mount('/content/drive')
   ```

### Option B – Local Jupyter Notebook

1. Install [Python 3.9+](https://www.python.org/downloads/).
2. Clone or download this repository.
3. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

4. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## 8. Running the Notebooks

1. Start Jupyter:

   ```bash
   jupyter notebook
   ```

   (or use **JupyterLab**: `jupyter lab`)

2. Run the notebooks **in numerical order**:

   | Order | Notebook | Purpose |
   |-------|----------|---------|
   | 1 | `01_data_collection_and_overview.ipynb` | Load raw data and give an initial overview |
   | 2 | `02_data_preprocessing.ipynb` | Clean, transform and prepare the data |
   | 3 | `03_eda_asking_questions.ipynb` | Explore the data and answer questions with charts |
   | 4 | `04_model_selection_training.ipynb` | Choose and train candidate models |
   | 5 | `05_model_evaluation_and_tuning.ipynb` | Evaluate, tune and compare models |
   | 6 | `06_final_conclusions.ipynb` | Summarise findings and recommendations |

3. Notebooks share reusable code from `src/preprocessing.py` and
   `src/visualization.py`. To import them in Colab, add:

   ```python
   import sys, os
   sys.path.append(os.path.abspath('src'))
   import preprocessing, visualization
   ```

## 9. Tools and Technologies

- **Language:** Python 3.9+
- **Core libraries:** Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn
- **Models (Weeks 10–12 syllabus):** Logistic Regression, Decision Tree
  (with pruning), Random Forest, K-Nearest Neighbours, MLP neural network,
  Linear Regression (MSE evaluation), and optional K-Means clustering
- **Notebooks:** Jupyter Notebook / Google Colab
- **Version control:** Git & GitHub (GitHub Desktop recommended – see
  [`CONTRIBUTING.md`](CONTRIBUTING.md))
- **Collaboration & storage:** Google Drive, Google Colab
- **Data collection:** manual observation logs at stop KL1414 (and/or
  historical bus data if downloadable)

## 10. Repository Structure

```text
wia1007-group-project/
├── README.md                  # This file
├── .gitignore                 # Files/folders Git should ignore
├── requirements.txt           # Python dependencies
├── CONTRIBUTING.md            # Team workflow & GitHub guidelines
├── data/
│   ├── raw/                   # Original, unmodified data (NOT committed if large)
│   ├── processed/             # Cleaned data produced by notebook 02
│   └── data_dictionary.md     # Variable descriptions, data sources, Table 1 & 2
├── notebooks/                 # Numbered analysis notebooks (01–06)
├── src/
│   ├── preprocessing.py       # Reusable data-cleaning functions
│   └── visualization.py       # Reusable plotting functions
├── outputs/
│   ├── tables/                # Exported result tables
│   ├── figures/               # Charts and plots used in the report
│   ├── metrics/               # Model evaluation metrics
│   └── models/                # Trained/saved model checkpoints
├── docs/
│   ├── report/                # 8-page final report
│   ├── poster/                # 1-page poster
│   └── presentation/          # 5-minute recorded presentation script/slides
└── ethics/
    └── ethical_assessment.md  # Privacy, bias, fairness, responsible AI
```

## 11. Expected Deliverables

All deliverables are submitted via a **Google Drive link with view access
enabled** (see §5 above).

| Deliverable | Description | Details |
|-------------|-------------|---------|
| Final report | Word document, **max 8 pages**, 8 sections: (1) Introduction, (2) Background of the Problem, (3) Data Preprocessing with **Table 1 & Table 2**, (4) EDA (Asking Questions), (5) ML Models, Algorithms, Tools & Technologies, (6) Results & Model Evaluation, (7) Ethical Considerations, (8) Conclusion | `docs/report/` |
| Colab notebook link | Python code (pandas, NumPy, visualisations, scikit-learn models) | Google Colab |
| Poster | One page: The Problem, The Dataset, The Insights (Asking Questions), ML Models & Methods, Results & Conclusion, Ethical Considerations | `docs/poster/` |
| Presentation | **5-minute recorded presentation** (Weeks 13–14); every member presents ~1 minute | `docs/presentation/` |
| Analysis notebooks | Completed notebooks 01–06 reproducing your results | `notebooks/` |

**Due: 4 January 2027, 11:59 PM**

## 12. Contribution Guidelines

All members must follow the team workflow described in
[`CONTRIBUTING.md`](CONTRIBUTING.md) (branches, commits, pull requests).

## 13. License / Academic Integrity

This project is submitted as coursework for WIA1007 – Introduction to Data
Science. All work must comply with the university's academic integrity policy.
Do **not** commit confidential information, API keys or personal data to this
repository.
