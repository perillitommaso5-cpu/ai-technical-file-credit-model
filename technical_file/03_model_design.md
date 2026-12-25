# 03 · Model design

| Technical file | Reference | Version | Date | Status |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Annex IV, point 2(a)-(c) | 0.9.1 | 25 December 2026 | Under review |

> **Purpose of this document.** To explain how the model is built, which choices were made and why, so that another person can rebuild it and obtain the same results.

## 1. Architecture

```mermaid
flowchart LR
    A["Customer data<br/>12 fields"] --> B["Input<br/>checks"]
    B --> C["Model<br/>data preparation and<br/>logistic regression"]
    C --> D["Estimate<br/>probability and<br/>50% threshold"]
    D --> E["Operator's<br/>decision"]
    classDef fatto fill:#E8F0F7,stroke:#1F4E79,color:#12304A
    classDef futuro fill:#FFFFFF,stroke:#8A97A6,color:#44505C,stroke-dasharray:4 3
    class A,C,D fatto
    class B,E futuro
```

Blocks with a dashed border are part of the planned system but do not exist today.

## 2. Design choices

| Choice | Reason | Accepted consequence |
| --- | --- | --- |
| Logistic regression | Simple and explainable: every feature has a readable weight | Misses non-linear relationships. At age 90 the probability keeps rising |
| Exclusion of `sex` and `race` | Avoid direct use of protected attributes | Not enough to ensure fairness (T-03, T-04) |
| Decision threshold at 50% | Default value of the tool | Never optimised. It affects who is excluded |
| 70/30 split with a fixed seed | Repeatable results | A single split. Variability was estimated separately (±1.6 points) |

## 3. Input features

| Group | Fields | Notes |
| --- | --- | --- |
| Person | `age`, `marital-status`, `relationship`, `native-country` | Possible proxies for protected attributes |
| Education | `education`, `education-num` | The same information in two forms |
| Work | `workclass`, `occupation`, `hours-per-week` | Empty fields in `workclass` and `occupation` |
| Capital | `capital-gain`, `capital-loss` | A single extreme value takes the probability to 100% |
| Technical | `fnlwgt` | To be removed: it does not concern the person (R-13) |

Age is a direct input and produces one of the widest gaps measured (R-14). Neither test campaign had examined it.

## 4. Baseline for comparison

A model that always answers "no" would reach an accuracy of about 76%, because 76% of people do not have a high income. This model reaches 85.5%: the real gain is about 10 points. Without this comparison, 85.5% would look like a better result than it is.

## 5. Reproducibility

Rebuilding the model in Project 2 gave the same accuracy (85.5%) and the same recall (59.8%) as in Project 1. Code and results are public (E-02, E-04).

On 25 December 2026 the model was rebuilt a third time, in an environment other than Colab and with recorded versions (E-05). The confusion matrix is identical: 2,098, 715, 1,408 and 10,432.

| Component | Version in check E-05 |
| --- | --- |
| Python | 3.13.18 |
| scikit-learn | 1.9.1 |
| pandas | 3.0.5 |
| NumPy | 2.5.3 |

**Limitation.** The versions used in Colab in November were not recorded. From the next version of the model, they must be saved with the results. The check uses a public copy of the same dataset, restored to the original row order.

---

[← 02 Data and data governance](02_data_and_governance.md) · [Contents](00_traceability_matrix.md) · [04 Risk management →](04_risk_management.md)
