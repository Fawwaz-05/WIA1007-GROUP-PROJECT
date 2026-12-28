# Ethical Assessment

> **Status: TEMPLATE** — complete each section as your project progresses.
> Be specific to **your** dataset and model; generic statements earn little
> credit in the report.

**Project:** _\<project title\>_
**Course:** WIA1007 – Introduction to Data Science
**Date of assessment:** _\<YYYY-MM-DD\>_
**Completed by:** _\<names of members\>_

---

## 1. Data Privacy

- **What personal or sensitive data does the dataset contain?**
  _\<e.g. names, emails, ages, addresses — or "none, data is fully anonymised"\>_
- **Was consent obtained from data subjects?** _\<Yes / No / Not applicable, explain\>_
- **How is privacy protected?**
  _\<e.g. anonymisation, aggregation, removing direct identifiers in notebook 02\>_
- **Data minimisation:** list any variables you decide **not** to use because
  they are unnecessary or privacy-sensitive, and why.

**Risk level:** _\<Low / Medium / High\>_ — _\<justification\>_

## 2. Data Security

- **How is the dataset stored and shared?**
  _\<e.g. private Google Drive folder restricted to group members and lecturer\>_
- **Access control:** who can access the raw data, and how is this enforced?
- **What must never be committed to GitHub?**
  _\<e.g. raw personal data, credentials, API keys — enforced via `.gitignore`\>_
- **Data retention:** when will the raw data be deleted after submission?

**Risk level:** _\<Low / Medium / High\>_ — _\<justification\>_

## 3. Data Bias

- **Where could bias enter the data?**
  _\<e.g. sampling bias, historical bias, missing groups, label bias\>_
- **Who is under-represented in the data?** _\<describe\>_
- **How will the group detect bias?**
  _\<e.g. check class/demographic distributions in EDA (notebook 03), compare
  model performance across subgroups in notebook 05\>_
- **What mitigations are planned?**
  _\<e.g. stratified splitting, rebalancing, subgroup evaluation, documenting
  limitations\>_

**Risk level:** _\<Low / Medium / High\>_ — _\<justification\>_

## 4. Fairness

- **Could the model's predictions disadvantage any group?**
  _\<e.g. different accuracy for different demographic groups\>_
- **Which fairness criteria will be considered?**
  _\<e.g. equal accuracy, equal false-positive rates across groups\>_
- **What is the intended use of the model, and what uses would be inappropriate
  or harmful?**
- **How will fairness be evaluated in notebook 05?** _\<describe metric(s)\>_

**Risk level:** _\<Low / Medium / High\>_ — _\<justification\>_

## 5. Transparency

- **How will the analysis be reproducible?**
  _\<e.g. numbered notebooks run top-to-bottom, documented preprocessing steps in
  `data/data_dictionary.md` Table 2, fixed random seeds\>_
- **How are model decisions explained?**
  _\<e.g. feature importance, confusion matrix, simple baselines compared with
  complex models\>_
- **How will limitations be reported honestly?**
  _\<e.g. limitations section in the final report, small sample size, dataset age\>_
- **Documentation:** all data sources and cleaning steps are recorded so a
  reader can verify every claim in the report.

**Risk level:** _\<Low / Medium / High\>_ — _\<justification\>_

## 6. Responsible AI

- **What are the potential societal consequences of using this model?**
  _\<positive and negative\>_
- **What decisions should the model NOT make autonomously?**
- **Human oversight:** who should review model outputs before any action is
  taken based on them?
- **Accountability:** the group takes responsibility for the analysis; the
  model is a **decision-support tool**, not a decision-maker.
- **Statements for the report:** _\<draft 2–3 sentences summarising the group's
  responsible-AI commitment to include in the final report\>_

**Risk level:** _\<Low / Medium / High\>_ — _\<justification\>_

---

## 7. Summary Checklist

| Consideration | Assessed? | Risk | Mitigation documented? |
|---------------|-----------|------|------------------------|
| Privacy | ☐ | _\<-\>_ | ☐ |
| Security | ☐ | _\<-\>_ | ☐ |
| Bias | ☐ | _\<-\>_ | ☐ |
| Fairness | ☐ | _\<-\>_ | ☐ |
| Transparency | ☐ | _\<-\>_ | ☐ |
| Responsible AI | ☐ | _\<-\>_ | ☐ |

## 8. Change Log

| Date | Changed by | Change |
|------|------------|--------|
| _\<YYYY-MM-DD\>_ | _\<name\>_ | _\<initial template created\>_ |
