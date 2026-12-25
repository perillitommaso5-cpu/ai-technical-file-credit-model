# 06 · Accuracy, robustness and cybersecurity

| Technical file | Reference | Version | Date | Status |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Art. 15 · Annex IV, points 2(h), 3 and 4 | 0.9.1 | 25 December 2026 | Under review |

> **Purpose of this document.** To declare how accurate the system is, how well it withstands disturbances and how well it is protected, without hiding what has not been verified.

## 1. Accuracy

| Metric | Value | In plain words |
| --- | ---: | --- |
| Accuracy | 85.5% | About 86 correct answers out of 100. A model that always says "no" reaches 76 |
| Precision | 74.6% | When it says "yes", it is right 3 times out of 4 |
| Recall | 59.8% (±1.6 points) | It recognises 6 people out of 10 with high income |

| | The model says "yes" | The model says "no" |
| --- | ---: | ---: |
| **High income** | 2,098 correct | 1,408 people excluded |
| **Low income** | 715 wrong offers | 10,432 correct |

**Performance by group**

| Group | People in test set | Precision | Recall | Selection rate |
| --- | ---: | ---: | ---: | ---: |
| Men | 9,796 | 74.2% | 60.9% | 24.7% |
| Women | 4,857 | 76.9% | 54.2% | 8.0% |
| White | 12,455 | 75.1% | 60.3% | 20.3% |
| Black | 1,471 | 70.1% | 53.7% | 9.8% |
| Asian-Pac-Islander | 461 | 69.3% | 62.2% | 24.7% |
| Amer-Indian-Eskimo | 138 | not assessable | not assessable | 8.7% |
| Other | 128 | not assessable | not assessable | 7.0% |

**Why these metrics** (Annex IV, point 4). Only 23.9% of people have a high income, so accuracy alone is misleading. Recall measures the error that harms the person: being eligible and being excluded. The selection rate shows to whom the system says "yes" most often.

## 2. Robustness

| Disturbance | Level | Recall | Change |
| --- | --- | ---: | ---: |
| Noise on age and hours worked | ±5% | 59.9% | +0.1 |
| | ±10% | 59.9% | 0.0 |
| | ±20% | 59.6% | -0.3 |
| Missing occupation | 10% of cases | 57.5% | -2.4 |
| | 20% of cases | 55.2% | -4.7 |
| | 50% of cases | 48.0% | -11.8 |

- **It withstands noise.** Even with 20% errors, the change stays within natural variability.
- **It gives way on empty fields.** The drop is already significant with 10% of occupations missing.
- **It accepts the impossible.** A 17-year-old with a doctorate receives a "yes" at 68%.

## 3. Behaviour in case of error

The system should stop when it cannot give a reliable answer, not answer anyway.

| Situation | Today | Planned behaviour |
| --- | --- | --- |
| Essential field empty | Lower estimate, no warning | No estimate, request to complete the data |
| Inconsistent values | Normal estimate | Block and human review |
| Extreme values | Normal estimate | Estimate with warning and human review |
| Service unavailable | Not defined | The operator decides without the system, event logged |

## 4. Cybersecurity

Only one security test was run, SEC-01, and it failed. The analysis lists the threats in Art. 15(5) and their relevance to this system.

| Threat | Example in this context | Relevance | Planned check |
| --- | --- | --- | --- |
| Evasion | A customer inflates capital gains to obtain a "yes" | High: proven by SEC-01 | Comparison with documents, limits on values |
| Data poisoning | False rows inserted into retraining data | Medium | Checks on data origin and integrity |
| Model poisoning | Model file replaced | Medium | Signature and integrity check at every start |
| Model extraction | Many requests to reconstruct the weights | Low: the model is simple and the code public | Request limit per user |
| Confidentiality breach | Access to logs containing customer data | High | Encryption, minimal access, pseudonyms |

### Test case SEC-01: inflated capital gains

| Item | Description |
| --- | --- |
| Threat | Evasion: the customer declares false capital gains |
| Preconditions | Model 1.0.0. Typical person from Project 2, starting from a "no" at 37% |
| Steps | 1. Calculate the base estimate. 2. Increase only `capital-gain`. 3. Record the value at which the "no" becomes a "yes" |
| Expected result | An undocumented amount does not change the outcome: the system asks for proof |
| Criterion | No "yes" obtained with unverified capital gains |
| Actual result | At 1,670 dollars the outcome becomes "yes". At 5,000 the estimate rises to 74%, at 10,000 to 93% |
| Outcome | **Failed** (E-05, 25 December 2026) |

**The model is wrong in substance, not only in security.** In the data, 701 people have capital gains between 1 and 2,999 dollars, and none has a high income. Being linear, the model treats every dollar as a positive signal instead: declaring 1,670 dollars rather than zero turns 855 test decisions into a "yes" (E-06).

The test was run on the model, because the complete system does not exist. The corrections are verification with documents (A-13) and a non-linear treatment of this field in version 1.1.0.

---

[← 05 Test plan and results](05_test_plan_and_results.md) · [Contents](00_traceability_matrix.md) · [07 Logging →](07_logging.md)
