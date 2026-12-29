# Ethical Assessment

**Project:** Route T789 (KL1414 Centrio Pantai Hillpark → Stesen LRT Universiti) reliability and live-ETA study — Theme 5: Transportation & Logistics
**Course:** WIA1007 – Introduction to Data Science
**Completed by:** Osamah Rashad Abdullah, Fahri Affandi, Muhammad Fakhri Khoiruddin, Fawwaz Bin Ikhwan Murni

This assessment discusses the three ethical issues most relevant to the project, as required by the report (Section 7). The full text appears in the final report; this document is the working record behind it.

---

## 1. Bias and Fairness

**Where bias enters the data.** All observations were collected during early-morning hours (approximately 06:00–08:00) on ten observation days spanning 29 October – 25 December 2026. The models therefore describe the T789 service exclusively as it appears in that window.

- Commuters who depend on the route at other times — evening workers, night-shift commuters, weekend-afternoon travellers — are completely unrepresented, and any generalisation of the findings to their experience would be unfair to them and potentially misleading.
- The Sunday schedule change (20-minute headway) is evidenced by only one observation day, and the Christmas Day gaps (13- and 17-minute intervals) by one day; both rest on thin evidence.

**Mitigation.** The report states explicitly that all findings are limited to the observation period and time window, rather than presenting them as properties of Route T789 in general. The clustering and regression results are framed as descriptive of the timetable and the app's ETA logic, not as service-quality audits.

**Risk level:** Medium — coverage is narrow but honestly documented.

## 2. Transparency and Accountability

**Limitations of manual collection.** The dataset consists of transit-app screenshots transcribed by students, not official Rapid KL operational records. Live ETAs are vendor-generated estimates whose calculation the group cannot inspect: the 157-minute reading for bus WB1904C may reflect a tracker fault, a vehicle reaching the end of its duty, or an app error — none of which can be verified from a screenshot.

**How transparency is maintained.**

- The anomaly is reported as an anomaly, without attributing it to driver behaviour or Rapid KL operations, so no bus driver or operations staff is unfairly blamed without full operational context (traffic, breakdowns, duty scheduling).
- Every preprocessing decision — keeping the outlier, never filling blanks, keeping scheduled/live/actual data strictly separated — is documented in `data/data_dictionary.md`, so a reader can reproduce and challenge every number in the report.
- The clustering results are explicitly qualified: the high silhouette scores reflect a one-dimensional dataset dominated by one value (15 minutes), not meaningful pattern discovery, and the models do not predict actual arrival times.

**Risk level:** Low — limitations are stated in the report itself.

## 3. Data Privacy and Protection

**What was and was not collected.** Data collection took place at a public bus stop, which raises privacy obligations toward third parties. The group ensured that no personally identifiable information was recorded:

- No photographs of commuters' faces.
- No driver identities.
- No licence plates of private vehicles.

Bus registration numbers (e.g. WB3240T, WB1904C) are commercial vehicle identifiers displayed publicly by the tracking app itself and were necessary to distinguish buses; they identify vehicles, not individuals.

**Storage and access.** Screenshots were stored in the group's private Google Drive folder, shared only among the four members and, at submission, with the lecturer through a view-access link. No personal data of any member beyond names and matriculation numbers required for assessment appears in the report, and the committed dataset (`data/raw/T789_WIA1007_Main_Dataset.xlsx`) contains no personal information.

**Risk level:** Low — only public vehicle/service information was recorded and stored privately.

---

## Summary Checklist

| Consideration | Assessed | Risk | Mitigation documented |
|---------------|----------|------|------------------------|
| Bias and fairness | ✅ | Medium | ✅ (report §7.1) |
| Transparency & accountability | ✅ | Low | ✅ (report §7.2) |
| Data privacy & protection | ✅ | Low | ✅ (report §7.3) |

## Change Log

| Date | Changed by | Change |
|------|------------|--------|
| 2026-12-29 | Fawwaz | Replaced template with project-specific assessment |
