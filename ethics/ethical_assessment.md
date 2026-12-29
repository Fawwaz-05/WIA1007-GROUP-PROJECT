# Ethical Assessment

> **Status: TEMPLATE** — complete each section as your project progresses.
> Be specific to **your** dataset and model; generic statements earn little
> credit in the report.

**Project:** Route T789 (KL1414 Centrio Pantai Hillpark → Stesen LRT
Universiti) reliability and live-ETA study — Theme 5: Transportation &
Logistics
**Course:** WIA1007 – Introduction to Data Science
**Date of assessment:** _\<YYYY-MM-DD\>_
**Completed by:** _\<names of members\>_

---

## 1. Data Privacy

- **What personal or sensitive data does the dataset contain?**
  Observations are taken at a public bus stop (KL1414). The group must ensure
  **no personally identifiable information** is recorded or shared:
  commuters' faces, driver identities, or licence plates. If photos or logs
  are taken at the stop, they must contain bus/timestamp information only.
- **Was consent obtained from data subjects?** Not applicable — no personal
  data on individuals is collected; only bus arrival times are recorded.
- **How is privacy protected?**
  - Only timestamps and bus/route information are recorded (no images of
    people, no driver identification, no plate numbers).
  - Any accidental capture of identifying detail is deleted immediately.
- **Data minimisation:** record only `Date`, `Day`, `Arrival_Time` (and
  derived features). Nothing about individuals is stored.

**Risk level:** _\<Low / Medium / High\>_ — _\<justification\>_

## 2. Data Security

- **How is the dataset stored and shared?**
  _\<e.g. private Google Drive folder restricted to group members and lecturer\>_
- **Access control:** who can access the raw data, and how is this enforced?
- **What must never be committed to GitHub?**
  Raw observation logs containing any personal detail, credentials, API keys —
  enforced via `.gitignore`. Only anonymised, project-relevant data files.
- **Data retention:** when will the raw data be deleted after submission?

**Risk level:** _\<Low / Medium / High\>_ — _\<justification\>_

## 3. Data Bias

- **Where could bias enter the data?**
  - **Coverage bias:** data covers only 6 early-morning days
    (2026-10-29 to 2026-11-04); the model misrepresents reliability for
    **night-shift commuters** and ignores evening service, weather events and
    breakdowns.
  - **Observation bias:** manual timing/ETA readings by students may have
    recording delays or missed buses.
  - **Small sample:** rare events are almost certainly not captured, and the
    model may overfit day-specific patterns.
- **Who is under-represented in the data?**
  _\<e.g. early-morning/late-evening arrivals, weekends, rainy days — list what
  your collection schedule actually covers\>_
- **How will the group detect bias?**
  - Check the distribution of observations across `Hour_of_Day`, `Day`, and
    `Is_Weekend` in EDA (notebook 03).
  - Compare model performance across subgroups in notebook 05.
- **What mitigations are planned?**
  _\<e.g. collect across peak AND off-peak AND at least one weekend; state
  coverage limits honestly in the report; stratified splitting\>_

**Risk level:** _\<Low / Medium / High\>_ — _\<justification\>_

## 4. Fairness

- **Could the model's predictions disadvantage any group?**
  Yes — commuter groups whose waiting patterns are under-collected (e.g.
  weekend or late-evening commuters) could receive misleading gap predictions.
- **Which fairness criteria will be considered?**
  _\<e.g. similar accuracy/recall for peak vs off-peak periods, weekday vs
  weekend\>_
- **What is the intended use, and what uses would be inappropriate?**
  Intended: **decision support** for commuters and evidence for scheduling
  discussion. Inappropriate: using a small, manually-collected sample to make
  definitive claims about Rapid KL's overall service quality or to assign
  blame to specific drivers or operations staff.
- **How will fairness be evaluated in notebook 05?**
  _\<describe subgroup metrics\>_

**Risk level:** _\<Low / Medium / High\>_ — _\<justification\>_

## 5. Transparency

- **How will the analysis be reproducible?**
  Numbered notebooks run top-to-bottom; every cleaning step documented in
  `data/data_dictionary.md`; fixed random seeds.
- **How are model decisions explained?**
  Feature importance, confusion matrix, and simple baselines compared with
  complex models.
- **Limitations must be stated clearly** (transparency & accountability):
  - Data was **manually collected** by students — timing precision and
    observation gaps are inherent limitations.
  - The **sample size is small**; findings describe the observation period
    only, not Rapid KL's service in general.
  - Findings must **not unfairly blame bus drivers or Rapid KL operations**
    without full operational context (traffic, breakdowns, driver changes).
  - These limitations appear in report section 8 (Conclusion) and the poster.

**Risk level:** _\<Low / Medium / High\>_ — _\<justification\>_

## 6. Responsible AI

- **What are the potential consequences of using this model?**
  _Positive:_ commuters can better plan when to wait at KL1414; evidence for
  scheduling discussions. _Negative:_ predictions from a small sample could
  mislead commuters or be used to unfairly criticise service staff.
- **What decisions should the model NOT make autonomously?**
  Any operational or disciplinary decision about Rapid KL staff; public
  claims about service quality beyond the observation period.
- **Human oversight:** findings are reviewed by all group members and framed
  as decision support, not authoritative service audits.
- **Statements for the report:** _\<draft 2–3 sentences summarising the group's
  responsible-AI commitment for report section 7 (Ethical Considerations)\>_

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
