# 08 · Human oversight

| Technical file | Reference | Version | Date | Status |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Art. 14 · Annex IV, points 2(e) and 3 | 0.9.1 | 25 December 2026 | Under review |

> **Purpose of this document.** To describe how a person understands, checks, corrects and stops the system. These controls were designed from the defects found in testing and have not been built yet.

## 1. Who oversees

| Role | Task | Authority |
| --- | --- | --- |
| Operator | Assesses every application, reads the warnings, decides | Can disregard the estimate |
| Credit manager | Spot-checks decisions and deviations | Can suspend use of the system |
| Provider's QA Lead | Analyses reports and monitoring | Can withdraw a version |

## 2. Planned controls

| ID | Control | Defect it comes from | Risk |
| --- | --- | --- | --- |
| C-01 | The estimate is shown as a probability, with a notice that it may be wrong | 1,408 exclusions and 715 wrong offers | R-07, R-08 |
| C-02 | No estimate if an essential field is missing | From 37% to 19% without an occupation | R-04 |
| C-03 | Cases between 40% and 60% go to in-depth assessment | "No" results close to the threshold | R-07 |
| C-04 | No application is closed without an operator's decision | Foreseeable misuse | R-10 |
| C-05 | Warning and review for extreme or inconsistent values | Aged 17 with a doctorate accepted | R-06 |
| C-06 | Suspend button, with an alternative manual procedure | Art. 14(4)(e) | All |

## 3. Path of an application

```mermaid
flowchart LR
    A["Data<br/>entered"] --> B{"Complete and<br/>consistent?"}
    B -- "No" --> C["No estimate,<br/>correct the data"]
    C --> A
    B -- "Yes" --> D["Standard or<br/>in-depth<br/>assessment"]
    D --> E["Operator's<br/>decision"]
    E --> F["Recorded<br/>with reason"]
    classDef base fill:#E8F0F7,stroke:#1F4E79,color:#12304A
    classDef scelta fill:#FFFFFF,stroke:#1F4E79,color:#12304A
    class A,C,D,E,F base
    class B scelta
```

The assessment is in-depth when there are extreme values or a probability between 40% and 60%.

**How much the 40-60% band helps.** In the test set it covers 9.2% of applications, a manageable workload. However, it holds only 330 of the 1,408 wrong exclusions and 280 of the 715 wrong offers (E-06). Control C-03 reduces the harm but does not solve it: the rest must be fixed in the model.

Art. 14(4) lists what the person must be able to do.

| The operator must be able to… | How it is provided |
| --- | --- |
| Understand capabilities and limits | Initial training and document 09 |
| Stay aware of automation bias | Training, monitoring M-06 |
| Interpret the result | C-01, with the factors that weighed most |
| Disregard or override the result | C-04, reason recorded in L-04 |
| Stop the system | C-06 |

## 4. Automation bias

Automation bias is the tendency to trust the machine even when it is wrong. An operator who confirms 100% of the estimates is not overseeing: they are just signing.

This is why the share of overridden estimates is measured. A value close to zero is a warning sign, not a sign of good quality.

**Training exercise: "What does not add up?"** Duration 20 minutes, in pairs.

1. The operator receives an application with an estimate of 19% and decides whether to offer the loan.
2. They then receive the same application with an estimate of 37%. They must find the only difference: in the first one the occupation is missing.
3. They explain aloud why an empty field halved the estimate, although the customer is the same.
4. They repeat with an application at 68%: a 17-year-old customer with a doctorate.
5. The exercise is passed if in both cases the operator stops the application and writes down the reason.

---

[← 07 Logging](07_logging.md) · [Contents](00_traceability_matrix.md) · [09 Instructions for use →](09_instructions_for_use.md)
