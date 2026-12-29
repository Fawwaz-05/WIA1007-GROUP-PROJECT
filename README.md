# WIA1007 Group Project

**Course:** WIA1007 – Introduction to Data Science
**Project deadline:** 4 January 2027, 11:59 PM

> ⚠️ This repository is a **template**. Update all placeholders below with your group's actual project information before submitting.

---

## 1. Project Overview

This project analyses the **headway (waiting interval) reliability of the Rapid
KL T789 bus route at stop KL1414 – Centrio @ Pantai Hillpark**. Commuters on
this local route experience unpredictable waiting times between buses; long or
irregular gaps make trip planning difficult.

- **Problem:** Are bus arrival intervals on route T789 at KL1414 consistent,
  and can unusually long gaps be predicted from time-of-day and day-of-week?
- **Dataset:** Arrival-time observations collected by the group at KL1414
  (manually and/or from historical bus data — see `data/data_dictionary.md`).
  This is a **unique, locally collected dataset**, not a downloadable Kaggle
  dataset.
- **Models:** Machine learning models (classification and/or regression) to
  predict or flag unusual waiting gaps.
- **Beneficiaries:** Commuters deciding when to wait at KL1414, and evidence
  for service-scheduling recommendations.

**Research question:** _How do bus arrival intervals on Rapid KL T789 at
KL1414 vary by time of day and day of week, and can unusually long gaps be
predicted from these features?_

> Note: research questions will be refined using the **SMART framework**
> (Specific, Measurable, Achievable, Relevant, Time-bound) in notebook 03.

## 2. Project Objectives

1. Collect a sufficient, reliable sample of arrival intervals for Rapid KL
   T789 at KL1414 over the observation period.
2. Clean the data and engineer features such as `Hour_of_Day`, `Time_Period`
   and `Is_Weekend`.
3. Perform exploratory data analysis to answer SMART research questions about
   interval consistency and unusually long gaps.
4. Train, optimise and **compare multiple machine learning models** that
   predict unusual gaps (classification) and/or the interval itself
   (regression).
5. Communicate findings, limitations and ethical considerations through the
   report, poster and presentation.

## 3. Project Theme

**Theme 5: Data Science in Transportation & Logistics**

## 4. Group Members

| No. | Name | Student ID | Role | Email |
|-----|------|------------|------|-------|
| 1 | _\<Member 1 Name\>_ | _\<ID\>_ | _\<e.g. Project Lead / Data Collection\>_ | _\<email\>_ |
| 2 | _\<Member 2 Name\>_ | _\<ID\>_ | _\<e.g. Preprocessing\>_ | _\<email\>_ |
| 3 | _\<Member 3 Name\>_ | _\<ID\>_ | _\<e.g. EDA & Visualization\>_ | _\<email\>_ |
| 4 | _\<Member 4 Name\>_ | _\<ID\>_ | _\<e.g. Model Building\>_ | _\<email\>_ |
| 5 | _\<Member 5 Name\>_ | _\<ID\>_ | _\<e.g. Report / Poster / Presentation\>_ | _\<email\>_ |

## 5. Shared Links

<!-- Replace with your group's real links. Make sure shared files are accessible
     to the lecturer/marker (e.g. "Anyone with the link – Viewer"). -->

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
