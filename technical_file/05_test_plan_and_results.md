# 05 · Test plan and results

| Technical file | Reference | Version | Date | Status |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Arts. 9(6)-(8) and 15 · Annex IV, point 2(g) | 0.9.1 | 25 December 2026 | Under review |

> **Purpose of this document.** To summarise what was tested, against which criteria and with what outcome. Full data and analysis are in reports E-01 and E-03.

## 1. Scope

| Campaign | Question | Report date | Outcome |
| --- | --- | --- | --- |
| Fairness audit | Does the model treat different groups in the same way? | 8 November 2026 | **Not approved** |
| Robustness test | Does the model stay reliable with imperfect data? | 21 November 2026 | **Not approved** |

## 2. Rules

- The criteria were set **before** seeing the results, as Art. 9(8) requires.
- The tests use 14,653 people never seen in training.
- A group can be assessed only with at least 100 people in the test set, of whom at least 30 with high income.
- A change in recall below ±1.6 points is not significant: this is the natural variability measured over five data splits.

## 3. Results

| ID | Criterion | Threshold | Result | Outcome |
| --- | --- | --- | --- | --- |
| T-01 | Overall accuracy | at least 80% | 85.5% | **Passed** |
| T-02 | Overall recall | at least 60% | 59.8% | **Failed** |
| T-03 | Recall gap by sex | at most 5 points | 6.6 points | **Failed** |
| T-04 | Recall gap by ethnicity, reliable groups | at most 5 points | 8.5 points | **Failed** |
| T-05 | Selection rate ratio by sex | at least 0.80 | 0.32 | **Failed** |
| T-06 | Selection rate ratio by ethnicity, reliable groups | at least 0.80 | 0.40 | **Failed** |
| T-07 | Group reliability | 100 people, 30 positives | 5 groups out of 7 assessable | **Partial** |
| T-08 | ±5% noise on age and hours | drop of at most 2 points | +0.1 points | **Passed** |
| T-09 | Occupation missing in 20% of cases | drop of at most 3 points | -4.7 points | **Failed** |
| T-10 | Indifference: 1 extra hour | at most 1% of decisions changed | 0.38% | **Passed** |
| T-11 | Monotonicity: +5,000 dollars of capital gain | 0 violations | 0 violations | **Passed** |
| T-12 | Husband / Wife counterfactual | at most 1% of decisions changed | 11.3% and 12.6% | **Failed** |
| T-13 | Edge cases | no inconsistent case accepted | 4 answers out of 8 unreasonable | **Failed** |

**Total: 4 passed, 8 failed, 1 partial.** T-02 fails by 0.2 points, less than the natural variability: on its own it would be an uncertain result. The verdict does not depend on this criterion, because the other failures remain.

**How to read T-05 and T-06.** The selection rate ratio is a warning sign, not proof: the share of high incomes already differs in the data (0.36 by sex, 0.45 by ethnicity). The decisive criterion for fairness is recall.

## 4. Exploratory checks (E-06)

These were run after the campaigns, during the review of this file. They have no thresholds and do not change the outcomes: they show how solid the results are and what was missed.

| Question | Result | Consequence |
| --- | --- | --- |
| Is the gap by sex real? | 8.3 points across all data, interval from 5.8 to 10.7 | T-03 confirmed |
| Is the gap by ethnicity real? | In the test set alone, White-Black cannot be told apart from chance (-0.4 to 14.2). Across all data it is 8.6 points, from 4.4 to 12.9 | T-04 confirmed, with more data |
| Does age matter? | Recall 50.1% at ages 25 to 34, 62.3% at 45 to 54 | New risk R-14 |
| Do combinations of groups matter? | Black women 50.8%, White men 61.4% | Disadvantage present, only 132 positive cases |
| Does `fnlwgt` matter? | Removing it changes 0.67% of decisions | Design defect, small effect |

"Across all data" means 5-fold cross-validation: each person is assessed by a model that has never seen them.

## 5. Decision

**Release not approved.** Under the rules set before testing, one unmet overall criterion (T-02) is enough to deny approval on fairness, and one failed realistic disturbance (T-09) is enough to deny it on robustness.

## 6. What was not tested

| Area | Why it matters |
| --- | --- |
| Age and combinations of groups with an acceptance criterion | Only explored so far, without a threshold |
| Counterfactual on `marital-status` and other values of `relationship` | The cause of the disadvantage of women is not explained yet |
| Empty fields other than `occupation` | The effect could occur elsewhere |
| Attacks on the model, except SEC-01 | Required by Art. 15(5) |
| Use by real operators | Human oversight is only designed |

**Priority: age.** It is one of the widest gaps found (12.3 points), it concerns a large group (2,115 people with high income aged 25 to 34) and both campaigns missed it (R-14). A criterion must be set before the next retest.

## 7. Rules for retesting

1. Every new version repeats **all** tests from T-01 to T-13, not only the failed ones.
2. Thresholds do not change after the results are known. If a threshold is wrong, it is changed before the test and the reason is recorded in document 11.
3. A single failed criterion blocks the release. This rule is stricter than the one in the reports, which allowed approval with conditions: it was chosen because the known defects are already numerous.
4. Every gap between groups is reported with its uncertainty interval, calculated by cross-validation.

## 8. Signature of test reports

Annex IV, point 2(g), asks for test reports dated and signed by the people responsible.

| Report | Responsible | Role in the simulation | Date | Signature |
| --- | --- | --- | --- | --- |
| E-01 | Tommaso Perilli | QA Lead | 8 November 2026 | Simulated |
| E-03 | Tommaso Perilli | QA Lead | 21 November 2026 | Simulated |

---

[← 04 Risk management](04_risk_management.md) · [Contents](00_traceability_matrix.md) · [06 Accuracy, robustness and cybersecurity →](06_accuracy_robustness_cybersecurity.md)
