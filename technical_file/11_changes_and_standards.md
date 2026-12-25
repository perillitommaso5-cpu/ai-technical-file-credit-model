# 11 · Changes and standards

| Technical file | Reference | Version | Date | Status |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Art. 40 · Annex IV, points 6 and 7 | 1.0 | 25 December 2026 | Approved |

> **Purpose of this document.** To keep track of what changes and to list the standards followed, with their actual legal value.

## 1. System versions

| Version | Date | Contents | Outcome |
| --- | --- | --- | --- |
| 1.0.0 | November 2026 | Logistic regression, 12 input fields, 50% threshold | Not approved |
| 1.1.0 | To be planned | Actions A-02, A-03, A-04, A-05, A-07 and A-11 | To be tested |

## 2. File versions

| Version | Date | Change | Author |
| --- | --- | --- | --- |
| 0.1 | 25 December 2026 | First draft | Tommaso Perilli |
| 0.9 | 25 December 2026 | Check E-05, test SEC-01, closure of A-06, all sections completed | Tommaso Perilli |
| 0.9.1 | 25 December 2026 | Technical review: checks E-06, new risk R-14, actions A-02, A-09 and A-11 corrected, monitoring thresholds revised, statement on the use of AI | Tommaso Perilli |
| 1.0 | 25 December 2026 | Approval by the author | Tommaso Perilli |

**When a change is substantial.** If the intended purpose changes, or if a change affects compliance and was not foreseen at the outset, a new assessment is needed (Art. 43(4)). For this system, examples of substantial changes would be a new type of model or its use to set interest rates.

## 3. Standards

Only a harmonised standard whose reference is published in the Official Journal gives a presumption of conformity (Art. 40). Situation checked on 25 December 2026.

| Standard | Topic | Situation | Use in this file |
| --- | --- | --- | --- |
| EN 18286:2026 | Quality management system | Published in the Official Journal on 14 October 2026, Decision (EU) 2026/2274 | Not applied: it concerns Art. 17, out of scope |
| prEN 18228 | Risk management | Under approval | To follow for document 04 |
| prEN 18229, parts 1-5 | Logging, transparency, oversight, accuracy, robustness | In progress, at different stages | To follow for documents 06-09 |
| prEN 18283 | Bias management | Under approval | To follow for documents 02 and 04 |
| prEN 18284 | Dataset quality | Public enquiry | To follow for document 02 |

Useful references that give no presumption of conformity: ISO/IEC 42001 (AI management), ISO/IEC 23894 (risk), ISO/IEC TR 24027 (bias), ISO/IEC TR 29119-11 (testing of AI systems).

## 4. Solutions adopted

In the absence of harmonised standards for the technical requirements, Annex IV, point 7, asks for a description of the solutions chosen.

| Requirement | Solution adopted |
| --- | --- |
| Risk | Register with severity × likelihood, each risk linked to evidence |
| Data | Representativeness analysis and minimum reliability threshold per group |
| Accuracy | Comparison with a model that always says "no", and variability over five splits |
| Fairness | Recall and selection rate by group, with thresholds set before testing and uncertainty intervals |
| Robustness | Degradation curves, metamorphic tests, edge cases |

---

[← 10 Post-market monitoring](10_post_market_monitoring.md) · [Contents](00_traceability_matrix.md) · [12 EU declaration of conformity →](12_declaration_of_conformity.md)
