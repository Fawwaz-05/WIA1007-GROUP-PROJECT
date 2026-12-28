# WIA1007 Group Project

**Course:** WIA1007 – Introduction to Data Science
**Project deadline:** 4 January 2027, 11:59 PM


---

## 1. Project Overview

<!-- Describe your project here: What problem are you solving? Why is it interesting or important?
     Example structure:
     - The problem / research question
     - The dataset you plan to use
     - What your model will predict or discover
     - Who would benefit from this analysis
-->

**Research question:** _\<Add your research question here\>_

## 2. Project Objectives

<!-- List 3–5 concrete objectives, e.g.:
     1. Collect and clean a dataset related to <topic>.
     2. Perform exploratory data analysis to answer key questions.
     3. Build and evaluate machine learning models.
     4. Communicate findings through a report, poster and presentation.
-->

1. Preprocess and Profile Self-Collected Transit Data: Clean, structure, and document the Route T789 dataset (KL1414 Centrio Pantai Hillpark to Stesen LRT Universiti) while strictly separating scheduled departures, live ETAs, and actual trips, and producing complete data-type and statistical summaries (Tables 1 and 2).
2. Analyze Service Reliability and Commuter Trade-offs: Conduct exploratory data analysis (EDA) to compare weekday vs. Sunday scheduled intervals, identify anomalies in live ETA predictions (such as extreme outliers), and evaluate travel time and fare trade-offs across T789 + walk, 821 + walk, and Walk only options.
3. Evaluate Baseline Machine Learning Models and Ethical Implications: Build and compare interpretable machine learning models using the preprocessed transit data, assess performance with appropriate metrics while documenting small-sample limitations, and address ethical considerations including data privacy, sampling bias, and transparency.

## 3. Project Theme

<!-- State the theme assigned by your lecturer or chosen by the group. -->

**Theme:** _\<Add your project theme here\>_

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
- **Notebooks:** Jupyter Notebook / Google Colab
- **Version control:** Git & GitHub (GitHub Desktop recommended – see
  [`CONTRIBUTING.md`](CONTRIBUTING.md))
- **Collaboration & storage:** Google Drive, Google Colab
- _Add any extra tools your group uses (e.g. XGBoost, Plotly, Streamlit):_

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

| Deliverable | Description | Due |
|-------------|-------------|-----|
| Final report | 8-page written report (in `docs/report/`) | 4 Jan 2027, 11:59 PM |
| Poster | 1-page project poster (in `docs/poster/`) | 4 Jan 2027, 11:59 PM |
| Presentation | 5-minute recorded presentation (in `docs/presentation/`) | 4 Jan 2027, 11:59 PM |
| Analysis notebooks | Completed notebooks 01–06 reproducing your results | 4 Jan 2027, 11:59 PM |

## 12. Contribution Guidelines

All members must follow the team workflow described in
[`CONTRIBUTING.md`](CONTRIBUTING.md) (branches, commits, pull requests).

## 13. License / Academic Integrity

This project is submitted as coursework for WIA1007 – Introduction to Data
Science. All work must comply with the university's academic integrity policy.
Do **not** commit confidential information, API keys or personal data to this
repository.
