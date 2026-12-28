# Contributing Guide — WIA1007 Group Project

This guide explains how our **5-member team** collaborates on GitHub using
**GitHub Desktop**. Read this before making your first change.

---

## 1. Team Roles & Workflow Overview

- Every member works on **their own branch** — never commit directly to `main`.
- Changes reach `main` only through a **Pull Request (PR)** reviewed by
  **at least one other member**.
- Keep changes small and frequent: one feature = one branch = one PR.

Suggested role split (adjust in `README.md`):

| Member | Suggested responsibility |
|--------|--------------------------|
| 1 | Project lead — repo setup, merges, coordination |
| 2 | Data collection & `data_dictionary.md` |
| 3 | Preprocessing notebook + `src/preprocessing.py` |
| 4 | EDA notebook + `src/visualization.py` |
| 5 | Model building/evaluation + report, poster, presentation |

---

## 2. GitHub Desktop Workflow (Beginner-Friendly)

### One-time setup

1. Install [GitHub Desktop](https://desktop.github.com/).
2. `File → Clone Repository → URL` and paste the group repo URL.
   Choose a local folder you can easily find.
3. Sign in with your GitHub account (`File → Options → Accounts`).

### Daily workflow (repeat for every task)

1. **Fetch** — `Repository → Pull` to get everyone's latest changes.
2. **Branch** — click the **Current Branch** dropdown → `New Branch`.
   Name it clearly, e.g. `eda-charts-ahmad` or `add-data-dictionary`.
3. **Work** — edit files/notebooks in Jupyter or your editor.
4. **Commit** — in GitHub Desktop:
   - Review the changed files (left panel).
   - Write a short **summary** (max ~50 characters) and optional description.
   - Click **Commit to `<your-branch>`**.
5. **Push** — click **Publish branch** (first time) or **Push origin**.
6. **Pull Request** — click **Create Pull Request** in GitHub Desktop.
   Describe *what* you changed and *why*, then open the PR on GitHub.
7. **Review & merge** — another member reviews and clicks
   **Merge pull request**. Delete the branch after merging.
8. **Sync again** — `Repository → Pull` to get the merged changes.

---

## 3. Branch Naming Convention

| Task type | Prefix | Example |
|-----------|--------|---------|
| Notebooks | `notebook/` | `notebook/02-preprocessing-wei-jian` |
| Source code | `src/` | `src/visualization-functions` |
| Data docs | `data/` | `data/dictionary-table2` |
| Docs (report/poster/slides) | `docs/` | `docs/report-draft` |
| Fixes | `fix/` | `fix/eda-typos` |

---

## 4. Commit Message Guidelines

Good commits make the project history readable:

- ✅ `Add distribution plots to EDA notebook 03`
- ✅ `Fix missing-value handling in preprocessing.py`
- ✅ `Update data dictionary Table 2 with target variable`
- ❌ `update`, `changes`, `final version 2 (really final)`

Rules of thumb:
- Commit **often** (at least once per working session).
- One logical change per commit.
- Never commit datasets, model files, API keys or personal data —
  `.gitignore` blocks most of these automatically.

---

## 5. Pull Request Rules

1. Every PR needs **at least one approval** from another member.
2. The reviewer checks: notebooks run top-to-bottom? no secrets/datasets added?
   markdown readable? no broken links?
3. Resolve review comments before merging.
4. After merging, **delete the branch** and pull the latest `main`.

---

## 6. Notebook Collaboration Tips

- Use the numbered notebooks (`01`–`06`) and work on the one assigned to you.
- **Restart & Run All** before committing so your notebook is clean and
  reproducible, and outputs shown match your code.
- **Merge conflicts in `.ipynb` files are painful** — only one person should
  edit a given notebook at a time; coordinate in your group chat first.
- Shared raw data lives on **Google Drive**, not in this repo (see
  `README.md` §5 for the Drive link). Document any dataset in
  `data/data_dictionary.md`.

---

## 7. Communication & Etiquette

- Agree on deadlines **well before** the submission date:
  **4 January 2027, 11:59 PM**.
- Record decisions in the group chat and reflect important ones in the README.
- If you are blocked, say so early — don't wait until the deadline.
- Be respectful in PR comments; review the code, not the person.

---

## 8. Quick Reference (GitHub Desktop)

| Action | Where in GitHub Desktop |
|--------|-------------------------|
| Clone repo | `File → Clone Repository` |
| New branch | `Branch` dropdown → `New Branch` |
| Get latest changes | `Fetch origin` → `Pull origin` |
| Commit | Left panel → summary → `Commit to <branch>` |
| Upload branch | `Publish branch` / `Push origin` |
| Create PR | `Branch → Create Pull Request` |
| Merge PR | on GitHub.com, in the PR page |
