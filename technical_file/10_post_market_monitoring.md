# 10 · Post-market monitoring

| Technical file | Reference | Version | Date | Status |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Arts. 72 and 73 · Annex IV, point 9 | 0.9.1 | 25 December 2026 | Under review |

> **Purpose of this document.** To establish what is measured after release, how often, against which threshold and who steps in. The plan is part of the technical documentation (Art. 72(3)).

## 1. The problem to solve first

After release, nobody knows the true income of people who receive a "no". Without that information recall cannot be calculated, and the most serious defect would stay invisible.

**Planned solution.** Every month, the income of a random sample of applications is verified with documents, **including the "no" results**. The sample feeds measures M-01 and M-02.

**How large it must be.** With 1,600 applications a month, about 380 people with high income are found, and recall has a margin of about ±5 points. A monthly threshold of 1.6 points would therefore trigger constant false alarms. This is why alerts use the uncertainty interval, and comparisons between groups cover 12 months.

## 2. Measurement plan

| ID | What is measured | Frequency | Alert | Risk |
| --- | --- | --- | --- | --- |
| M-01 | Overall recall, on the verified sample | Monthly | 95% interval entirely below 60% | R-07 |
| M-02 | Recall gap by sex, ethnicity and age | Monthly, over the last 12 months | More than 5 points | R-01, R-02, R-14 |
| M-03 | Selection rate ratio between groups | Monthly | Below 0.80 | R-01, R-02 |
| M-04 | Share of applications with empty fields | Monthly | Increase compared with the training data | R-04 |
| M-05 | Share of extreme or inconsistent values | Monthly | Every inconsistent case is examined | R-06 |
| M-06 | Share of estimates overridden by operators | Monthly | Close to zero, or rising sharply | R-10 |
| M-07 | Distribution of input data | Quarterly | Significant shift (drift) | R-11 |
| M-08 | Complaints and requests for explanation | Continuous | Every discrimination complaint | All |
| M-09 | Full retest from T-01 to T-13 | At every retraining | One failed criterion blocks the release | All |

M-02 and M-03 need sex and ethnicity. The former can be collected under ordinary data protection rules, the latter only under the conditions of Art. 4a (document 02 §6).

## 3. What happens when an alert is triggered

```mermaid
flowchart LR
    A["Alert"] --> B["Analysis by<br/>the QA Lead"]
    B --> C{"Harm to<br/>people?"}
    C -- "No" --> D["Planned<br/>correction"]
    C -- "Yes" --> E["Suspension, notice<br/>to bank and, if<br/>required, authority"]
    D --> F["Correction, full<br/>retest and file<br/>updated"]
    E --> F
    classDef base fill:#E8F0F7,stroke:#1F4E79,color:#12304A
    classDef scelta fill:#FFFFFF,stroke:#1F4E79,color:#12304A
    class A,B,D,E,F base
    class C scelta
```

A serious incident must be reported to the market surveillance authority as soon as its link with the system is established, and in any case within 15 days of becoming aware of it (Art. 73). An infringement of obligations protecting fundamental rights, such as discrimination, may fall under this definition.

**Response times**

| Situation | Analysis | Decision | Who decides |
| --- | --- | --- | --- |
| Possible harm to people, for example discrimination | Within 1 working day | Suspension within the same time, even if in doubt | QA Lead or credit manager |
| Threshold exceeded with no evident harm | Within 5 working days | Correction planned within 10 | QA Lead |
| Isolated anomaly | At the monthly check of measures | None, or a defect is opened | QA Lead |

If the QA Lead is absent, the credit manager decides, and can always suspend the system without authorisation. Restarting it, however, requires the QA Lead, after a full retest.

## 4. Review

Every quarter the QA Lead reviews measures, alerts, complaints and the risk register. The outcome updates documents 04 and 11.

The Commission must adopt guidance and a template for this plan by 2 September 2027. Once available, this document will need to be aligned with them.

---

[← 09 Instructions for use](09_instructions_for_use.md) · [Contents](00_traceability_matrix.md) · [11 Changes and standards →](11_changes_and_standards.md)
