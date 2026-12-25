# 00 · Traceability matrix

| Technical file | Reference | Version | Date | Status |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | AI Act, Arts. 9-15, 17, 19, 43, 47, 49, 72 | 0.9.1 | 25 December 2026 | Under review |

> **Purpose of this document.** To link each AI Act requirement to the part of the file that addresses it, the evidence that supports it and its actual status. This is where a reviewer should start.

## 1. Outcome at a glance

**The system is not ready for the market.** Testing met 4 criteria out of 13, failed 8, and met one only in part. The main problems are unequal treatment by sex, ethnicity and age, the handling of empty fields and the weight of family role in the decision. The declaration of conformity cannot be signed until the high-priority actions are closed and the tests have been repeated.

| Requirements examined | Compliant | Partial | Designed | Not compliant |
| :---: | :---: | :---: | :---: | :---: |
| **28** | 6 | 4 | 8 | 10 |

## 2. Contents of the file

| Doc. | Title | Reference |
| :---: | --- | --- |
| 01 | [General description](01_general_description.md) | Annex IV, point 1 |
| 02 | [Data and data governance](02_data_and_governance.md) | Arts. 10 and 4a · Annex IV, point 2(d) |
| 03 | [Model design](03_model_design.md) | Annex IV, point 2(a)-(c) |
| 04 | [Risk management](04_risk_management.md) | Art. 9 · Annex IV, point 5 |
| 05 | [Test plan and results](05_test_plan_and_results.md) | Arts. 9(6)-(8) and 15 · Annex IV, point 2(g) |
| 06 | [Accuracy, robustness and cybersecurity](06_accuracy_robustness_cybersecurity.md) | Art. 15 · Annex IV, points 2(h), 3 and 4 |
| 07 | [Logging](07_logging.md) | Arts. 12 and 19 |
| 08 | [Human oversight](08_human_oversight.md) | Art. 14 · Annex IV, points 2(e) and 3 |
| 09 | [Instructions for use](09_instructions_for_use.md) | Art. 13 · Annex IV, point 1(h) |
| 10 | [Post-market monitoring](10_post_market_monitoring.md) | Arts. 72 and 73 · Annex IV, point 9 |
| 11 | [Changes and standards](11_changes_and_standards.md) | Art. 40 · Annex IV, points 6 and 7 |
| 12 | [EU declaration of conformity](12_declaration_of_conformity.md) | Arts. 43, 47 and 48 · Annexes V and VI |

## 3. How to read the statuses

| Status | Meaning |
| --- | --- |
| **Compliant** | Requirement met, with evidence available |
| **Partial** | Requirement addressed, with declared gaps |
| **Designed** | Solution defined in this file, not yet built or verified |
| **Not compliant** | The available evidence shows that the requirement is not met |

## 4. Evidence register

| ID | Evidence | Date | Where to find it |
| --- | --- | --- | --- |
| E-01 | Fairness audit report | 8 November 2026 | [ai-fairness-audit-adult](https://github.com/perillitommaso5-cpu/ai-fairness-audit-adult), `report_audit_fairness_en.pdf` |
| E-02 | Fairness audit notebook, executed | November 2026 | Same repository, `progetto1_audit_fairness.ipynb` |
| E-03 | Robustness test report | 21 November 2026 | [ai-robustness-test-adult](https://github.com/perillitommaso5-cpu/ai-robustness-test-adult), `report_test_robustezza_en.pdf` |
| E-04 | Robustness test notebook, executed | November 2026 | Same repository, `progetto2_test_robustezza.ipynb` |
| E-05 | Check of reproducibility, empty fields and capital gains | 25 December 2026 | This repository, [verification.py](../evidence/verification.py) and [results](../evidence/verification_output.txt) |
| E-06 | Exploratory checks from the technical review | 25 December 2026 | This repository, [review_checks.py](../evidence/review_checks.py) and [results](../evidence/review_checks_output.txt) |

## 5. Traceability matrix

Codes refer to risks (R, document 04), actions (A, document 04) and tests (T, document 05).

| Requirement | What it asks, in short | Where | Evidence | Status |
| --- | --- | --- | --- | --- |
| Art. 9(2)(a) | Identify known and foreseeable risks | 04 §3 | R-01 … R-14 | **Compliant** |
| Art. 9(2)(b) | Evaluate risks, including under misuse | 04 §2-3, 01 §5 | R-08, R-10 | **Compliant** |
| Art. 9(2)(c) | Evaluate risks emerging from monitoring | 10 | Measurement plan | **Designed** |
| Art. 9(2)(d) | Adopt targeted risk management measures | 04 §4 | A-01 … A-14, only A-06 closed | **Designed** |
| Art. 9(5) | Reduce residual risk to an acceptable level | 04 §5 | T-02 … T-06, T-09, T-12, T-13 | **Not compliant** |
| Art. 9(8) | Test against metrics and thresholds defined beforehand | 05 §2-3 | E-01 sec. 4, E-03 sec. 4 | **Compliant** |
| Art. 9(9) | Consider minors and vulnerable groups | 01 §5, 05 §4 | E-06 for age, other groups not analysed | **Partial** |
| Art. 10(2)(b) | Document the origin and collection of data | 02 §1 | E-02 | **Compliant** |
| Art. 10(2)(f) | Examine possible biases | 02 §4 | E-01 sec. 5, E-06 | **Compliant** |
| Art. 10(2)(g) | Prevent and mitigate the biases found | 04 §4 | A-01, A-02, A-03 | **Not compliant** |
| Art. 10(2)(h) | Identify data gaps | 02 §3, §5 | E-01 sec. 3 and 6, E-05 | **Partial** |
| Art. 10(3) | Relevant, representative and complete data | 02 §3 | E-01 sec. 3, R-03 | **Not compliant** |
| Art. 10(4) | Data suited to the geographical and use context | 02 §3 | R-09 | **Not compliant** |
| Art. 11(1), Annex IV | Complete, up-to-date technical documentation | Whole file | Documents 00-12 | **Partial** |
| Art. 12(1)-(2) | Record events automatically | 07 | Log specification | **Designed** |
| Art. 13(2)-(3) | Clear and complete instructions for use | 09 | Document 09 | **Partial** |
| Art. 14(1)-(3) | Human oversight built in by design | 08 §2 | C-01 … C-06 | **Designed** |
| Art. 14(4) | Understand, interpret, override and stop the system | 08 §3 | Document 08 | **Designed** |
| Art. 15(1) | Appropriate accuracy and robustness | 06 §1-2 | T-02, T-09 | **Not compliant** |
| Art. 15(3) | Declare accuracy metrics and levels | 06 §1, 09 §3 | E-01 sec. 5 | **Compliant** |
| Art. 15(4) | Withstand errors, faults and inconsistencies | 06 §2 | T-09, T-13 | **Not compliant** |
| Art. 15(5) | Withstand attacks | 06 §4 | SEC-01 failed, other threats not tested | **Not compliant** |
| Art. 17 | Quality management system | 11 §3 | Not present in the simulation | **Not compliant** |
| Art. 19(1) | Keep logs for at least six months | 07 §4 | Retention rule | **Designed** |
| Art. 43(2), Annex VI | Conformity assessment by internal control | 12 §1 | This matrix | **Not compliant** |
| Art. 47, Annex V | EU declaration of conformity | 12 §2 | Unsigned template | **Not compliant** |
| Art. 49(1) | Registration in the EU database | 12 §4 | Planned once conformity is reached | **Designed** |
| Art. 72(1)-(3) | Monitoring system and plan | 10 | M-01 … M-09 | **Designed** |

## 6. Glossary

| Term | Meaning |
| --- | --- |
| Recall | Among people with high income, how many the model recognises |
| Precision | Among the model's "yes" answers, how many are correct |
| Selection rate | Share of people to whom the model says "yes" |
| False negative | Person with high income to whom the model says "no" |
| Proxy | Data that indirectly reveal something else, for example sex |
| Counterfactual | The same person with a single value changed, to see whether the decision changes |
| Drift | Real data moving away from the training data over time |
| 95% interval | Range of values compatible with the data: the wider it is, the less certain the measurement |

---

[01 General description →](01_general_description.md)
