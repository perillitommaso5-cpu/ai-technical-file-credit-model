# 04 · Risk management

| Technical file | Reference | Version | Date | Status |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Art. 9 · Annex IV, point 5 | 0.9.1 | 25 December 2026 | Under review |

> **Purpose of this document.** To list the risks to people, rate them with a stated method, assign a measure to each one and say what risk remains.

## 1. Process

```mermaid
flowchart LR
    A["Identify"] --> B["Evaluate"]
    B --> C["Reduce"]
    C --> D["Verify<br/>with a test"]
    D --> E{"Residual risk<br/>acceptable?"}
    E -- "No" --> C
    E -- "Yes" --> F["Monitor<br/>after release"]
    F -- "New data" --> A
    classDef base fill:#E8F0F7,stroke:#1F4E79,color:#12304A
    class A,B,C,D,E,F base
```

The process is continuous: it restarts with every new version, every monitoring alert and every justified complaint.

## 2. Rating method

Level = severity × likelihood.

| Score | Severity for the person | Likelihood |
| :---: | --- | --- |
| 1 | Minor, reversible inconvenience | Unlikely |
| 2 | Lost opportunity, can be remedied | Possible |
| 3 | Discrimination or significant financial harm | Observed in testing, or certain |

| Level | Score | Rule |
| --- | :---: | --- |
| **High** | 9 | Blocks the release |
| **Medium** | 4 to 6 | Requires a measure before release |
| **Low** | 1 to 3 | Acceptable with monitoring |

## 3. Risk register

| ID | Risk | Who is affected | Evidence | S | L | Level |
| --- | --- | --- | --- | :---: | :---: | --- |
| R-01 | Women with high income recognised less often | Women | Recall 54.2% against 60.9% (T-03). Across all data the gap is 8.3 points (E-06) | 3 | 3 | **High** |
| R-02 | Black people with high income recognised less often | Black group | Recall 53.7% against 60.3% White and 62.2% Asian-Pac-Islander (T-04). Across all data: 8.6 and 12.5 points (E-06) | 3 | 3 | **High** |
| R-03 | Possible disadvantage that cannot be measured in small groups | Amer-Indian-Eskimo, Other | Only 21 and 14 positive cases in the test set (T-07) | 3 | 2 | **Medium** |
| R-04 | Empty occupation field read as a negative signal | People who leave the field empty | Probability from 37% to 19%, recall -4.7 points (T-09, T-13). Cause verified (E-05) | 3 | 3 | **High** |
| R-05 | Family role changes the decision | Married people | 11.3% and 12.6% of decisions changed (T-12) | 3 | 3 | **High** |
| R-06 | Extreme or impossible inputs accepted without warning | Anyone, through a data entry error | Aged 17 with a doctorate: 68%, "yes" (T-13) | 2 | 2 | **Medium** |
| R-07 | People with high income excluded | Eligible customers | 1,408 false negatives, 4 out of 10 (T-02) | 2 | 3 | **Medium** |
| R-08 | Offer made to people who may not be able to sustain it | Customers with low income | 715 false positives, 1 "yes" out of 4 | 2 | 3 | **Medium** |
| R-09 | Data not representative of the context of use | All customers | US Census from 1994 | 3 | 3 | **High** |
| R-10 | The operator relies on the system without judgement | All customers | Known risk (Art. 14(4)(b)), not measured | 3 | 2 | **Medium** |
| R-11 | Performance degrading over time (drift) | All customers | Expected, not measured | 2 | 2 | **Medium** |
| R-12 | Manipulation or theft of the model | Customers and bank | With 1,670 dollars declared, a "no" becomes a "yes" (SEC-01) | 3 | 2 | **Medium** |
| R-13 | Input with no meaning for the customer (`fnlwgt`) | All customers | Present among the 12 columns. Small effect: removing it changes 0.67% of decisions (E-06) | 2 | 3 | **Medium** |
| R-14 | Young adults with high income recognised less often | People aged 25 to 34 | Recall 50.1% against 62.3% at ages 45 to 54 (E-06) | 3 | 3 | **High** |

**The most debatable score is R-07.** Being left out of an offer is serious for the individual but can be remedied: they can still apply for the loan or go elsewhere. This is why severity is 2 and not 3. When exclusion hits one group harder it becomes discrimination, which is rated separately with severity 3 in R-01 and R-02.

**For R-12 the likelihood stays at 2.** The weakness is proven (SEC-01), but there are no data on how many customers would try to exploit it.

## 4. Action plan

| ID | Action | Risks | Where | Priority | Closed when |
| --- | --- | --- | --- | --- | --- |
| A-01 | Collect recent European data, with better represented groups, and retrain | R-01, R-02, R-03, R-09 | Model | High | Every group has at least 100 people and 30 positive cases in the test set |
| A-02 | Redesign `relationship` and `marital-status` together. Removing them is not enough | R-01, R-05 | Model | High | T-02, T-03 and T-12 passed together |
| A-03 | Apply bias mitigation techniques | R-01, R-02 | Model | High | T-03, T-04, T-05 and T-06 passed |
| A-04 | Remove `fnlwgt` from the inputs and repeat all tests | R-13 | Model | High | Column removed, tests rerun |
| A-05 | Block the assessment if an essential field is missing | R-04 | System | High | T-09 passed and no estimate with an empty occupation |
| A-06 | Verify the cause of the empty-field effect | R-04 | Model | High | **Closed on 25 December 2026**: cause confirmed (E-05) |
| A-07 | Check the consistency of inputs and block minors | R-06 | System | High | T-13 passed |
| A-08 | Flag extreme values and send them to human review | R-06 | System | Medium | Warning shown above age 80 or 80 hours |
| A-09 | Review the decision threshold, only after A-02 and A-03 | R-07, R-08 | Model | Medium | T-02 passed without worsening T-03 |
| A-10 | Human review of "no" results close to the threshold | R-07, R-10 | System | Medium | Control C-03 active |
| A-11 | Set a criterion for age, then mitigate the gap and analyse combinations of groups | R-01, R-02, R-14 | Model | High | Criterion set before the retest, and passed |
| A-12 | Build logging and monitoring | R-10, R-11 | System | High | Documents 07 and 10 implemented and tested |
| A-13 | Verify capital gains with documents and perform the other security tests | R-12 | System | Medium | SEC-01 passed, other results in document 06 |
| A-14 | Train the operators | R-10 | Organisation | Medium | Training delivered and recorded |

**The actions are not independent.** Checks E-06 show two conflicts to manage:

- **Lowering the threshold helps recall but worsens fairness.** At 40%, recall rises to 69.3%, but the gap between men and women goes from 6.6 to 9.4 points.
- **Removing `relationship` fixes the counterfactual but worsens fairness.** The gap rises to 15.1 points.

This is why an action is closed only by the full retest, never by the single test it was meant to fix.

## 5. Residual risk

**Overall assessment: not acceptable.** Six risks are rated high and no measure that reduces them has been implemented yet: the only closed action, A-06, clarified a cause. Today, therefore, the residual risk equals the initial risk.

Even after the actions, some risk will remain:

- no model recognises every eligible person;
- differences between groups can fall below the threshold, not disappear;
- an operator can always trust the system too much.

**Conditions for accepting the residual risk.** All four are necessary:

1. no high risks, and every medium risk with a measure implemented and verified;
2. tests T-01 to T-13 passed on recent European data, with every group assessable;
3. controls C-01 to C-06 tried out with real operators;
4. written approval from the provider's management, proposed by the QA Lead and with the opinion of those responsible for compliance and data protection.

The QA Lead proposes but does not decide alone: whoever tests the system must not also be the only person to accept its risks.

---

[← 03 Model design](03_model_design.md) · [Contents](00_traceability_matrix.md) · [05 Test plan and results →](05_test_plan_and_results.md)
