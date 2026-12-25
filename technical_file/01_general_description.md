# 01 · General description

| Technical file | Reference | Version | Date | Status |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Annex IV, point 1 | 0.9.1 | 25 December 2026 | Under review |

> **Purpose of this document.** To state what the system is, what it is for, who uses it and who is affected. Risks, tests and limits all depend on this description.

## 1. Identification

| Item | Description |
| --- | --- |
| Name | Income estimation for loan offers |
| Code | SRP-CREDITO |
| Version | 1.0.0 |
| Type | Decision-support system based on Machine Learning |
| Provider | Simulated provider. Tommaso Perilli acts as its QA Lead |
| Deployer | Hypothetical bank |
| Form of distribution | Planned as a service (API) integrated into the bank's software. Today only the model exists, run in a notebook |

## 2. Intended purpose

> The system estimates whether a private customer has an annual income above 50,000 dollars, to help the bank's operator decide who should receive a personal loan offer. The system does not decide on its own: the final decision rests with the operator.

## 3. People involved

| Role | Who they are | Effect of the system |
| --- | --- | --- |
| Operator | Bank employee who assesses offers | Receives estimate, probability and warnings |
| Customer | Natural person being assessed | May or may not receive an offer |
| Credit manager | Supervises the operators | Receives monitoring data |

## 4. Risk classification

**The system is classified as high-risk** under Art. 6(2) and Annex III, point 5(b), which covers systems intended to evaluate the creditworthiness of natural persons.

- **Why it falls in scope.** The income estimate influences access to a loan. The system does not measure creditworthiness directly, so this is a cautious classification: when in doubt, the stricter regime applies.
- **Why the exceptions do not apply.** Art. 6(3) takes some systems with limited tasks out of the high-risk category, but not those that profile natural persons. This system does.
- **When the obligations apply.** From 2 December 2027 for Annex III systems, following the change made by Regulation (EU) 2026/1744.

## 5. Prohibited uses and foreseeable misuse

| Use | Why it is a problem | Countermeasure |
| --- | --- | --- |
| Automatic rejection without an operator | Removes human oversight (R-10) | C-04, document 08 |
| Use to set the interest rate or amount | The model was not tested for this | Prohibited in the instructions, document 09 |
| Use on minors | The model accepts even a 17-year-old (T-13) | Block under 18 (A-07) |
| Use on companies or on self-employed people as businesses | The data cover natural persons only | Prohibited in the instructions |
| Adjusting the data until the result becomes "yes" | Small changes are enough to flip the outcome (SEC-01) | Every estimate logged (L-01), check on repeated requests |
| Skipping difficult fields to close an application sooner | An empty field lowers the estimate (R-04) | No estimate if an essential field is missing (C-02) |
| Use of the estimate as proof of income | It is a prediction, wrong in about 1 case out of 7 | Notice in the interface (C-01) |

## 6. Technical requirements and interface

| Item | Status |
| --- | --- |
| Hardware | No special requirements: the model is lightweight and needs no GPU |
| Software | Python, pandas, scikit-learn. Versions are in document 03 |
| Input data | 12 fields per person, listed in document 03 |
| Output | Probability from 0% to 100% and a "yes" or "no" indication with a 50% threshold |
| Operator interface | Designed in document 08, not built |

---

[← 00 Traceability matrix](00_traceability_matrix.md) · [02 Data and data governance →](02_data_and_governance.md)
