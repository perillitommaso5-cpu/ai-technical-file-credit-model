# 07 · Logging

| Technical file | Reference | Version | Date | Status |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Arts. 12 and 19 | 0.9.1 | 25 December 2026 | Under review |

> **Purpose of this document.** To define what the system records, so that a decision can be reconstructed even months later. This is a specification: logging has not been built yet.

## 1. What the logs are for

Art. 12(2) asks that the recorded events make three things possible.

| Aim | Question the logs must answer |
| --- | --- |
| Identify risk situations | How many estimates started from incomplete or abnormal data? |
| Monitor after release | Is recall falling? For which group? |
| Check how the bank uses the system | Do operators really assess, or do they always confirm? |

## 2. Recorded events

| ID | Event | When |
| --- | --- | --- |
| L-01 | Estimate requested and returned | At every assessment |
| L-02 | Assessment blocked | Essential field empty or inconsistent data |
| L-03 | Warning shown | Extreme value or case close to the threshold |
| L-04 | Operator's decision | Whenever an application is closed, with the reason if it differs from the estimate |
| L-05 | Change of version or threshold | At every release or change |
| L-06 | System stop or error | When it happens |

## 3. Structure of a record

```json
{
  "event_id": "L-04",
  "timestamp": "2028-03-14T10:22:05Z",
  "request_id": "a81f3c52",
  "customer_ref": "pseudonym-7f21",
  "model_version": "1.0.0",
  "input_snapshot_ref": "snap-a81f3c52",
  "missing_fields": [],
  "warnings": ["close_to_threshold"],
  "score": 0.46,
  "threshold": 0.50,
  "system_output": "no",
  "operator_id": "op-118",
  "operator_decision": "yes",
  "override_reason": "Income documented with payslip"
}
```

| Field | Why it is needed |
| --- | --- |
| `model_version`, `threshold` | The same person can get different results with different versions |
| `input_snapshot_ref` | Reconstruct the estimate without copying personal data into the log |
| `missing_fields`, `warnings` | Check R-04 and R-06 in real use |
| `operator_decision`, `override_reason` | Measure over-reliance on the system (R-10) |

## 4. Retention and access

- **Minimum period.** At least six months (Art. 19(1)), unless other rules apply. Banks keep logs under the applicable financial services law (Art. 19(2)).
- **Minimisation.** Logs contain pseudonyms only. Sex and ethnicity are never recorded here.
- **Integrity.** Records are added, never changed. Every access is itself logged.

- **Proposed choice: 24 months**, then automatic deletion. The period covers two annual monitoring cycles and gives the customer time to complain. It is four times the legal minimum, without storing personal data indefinitely.
- **Exception.** Logs of an application with an open complaint are kept until it is closed.
- **To be validated.** Before real use, the period must be confirmed by the bank's data protection officer, as the bank may be bound to different periods.

## 5. Acceptance criteria

| ID | Check | Expected result |
| --- | --- | --- |
| LT-01 | Run 100 assessments | 100 L-01 events, none lost or duplicated |
| LT-02 | Send a request without an occupation | L-02 event, no estimate produced |
| LT-03 | Override the estimate without giving a reason | The system does not close the application |
| LT-04 | Try to change a record | Operation refused and logged |
| LT-05 | Reconstruct a decision from the `request_id` alone | Same data, same version, same result |

---

[← 06 Accuracy, robustness and cybersecurity](06_accuracy_robustness_cybersecurity.md) · [Contents](00_traceability_matrix.md) · [08 Human oversight →](08_human_oversight.md)
