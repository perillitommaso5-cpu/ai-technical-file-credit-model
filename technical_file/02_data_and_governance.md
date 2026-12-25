# 02 · Data and data governance

| Technical file | Reference | Version | Date | Status |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Arts. 10 and 4a · Annex IV, point 2(d) | 0.9.1 | 25 December 2026 | Under review |

> **Purpose of this document.** To describe where the data come from, whom they represent, what limits they have and why those limits matter.

## 1. Origin and composition

| Item | Value |
| --- | --- |
| Dataset | UCI Adult Income, public, downloaded with `fairlearn.datasets.fetch_adult` |
| Origin | United States Census, 1994. Self-reported information |
| Size | 48,842 people, 14 features |
| Label | Annual income above 50,000 dollars: yes or no |
| Share with high income | 23.9% |
| Split | 70% training, 30% test (14,653 people), stratified, `random_state=42` |
| Excluded from inputs | `sex` and `race`, used only to measure differences between groups |

## 2. Preparation

1. No rows were removed and no missing values were filled in.
2. Numeric fields are standardised; text fields are one-hot encoded.
3. The encoding treats an empty field as a category of its own. This is an implicit choice of the tool, not a design decision, and it is the origin of R-04.

## 3. Representativeness

| Group | People | Share of total | With high income in the data |
| --- | ---: | ---: | ---: |
| Men | 32,650 | 66.8% | 30.4% |
| Women | 16,192 | 33.2% | 10.9% |
| White | 41,762 | 85.5% | 25.4% |
| Black | 4,685 | 9.6% | 12.1% |
| Asian-Pac-Islander | 1,519 | 3.1% | 26.9% |
| Amer-Indian-Eskimo | 470 | 1.0% | 11.7% |
| Other | 406 | 0.8% | 12.3% |

**Assessment: the data are not suited to the declared context of use** (Art. 10(3) and 10(4)).

- **Time and place.** The data date from 1994 and cover the United States only. They do not describe the customers of a European bank today, and 50,000 dollars then were worth far more than 50,000 now.
- **Imbalance.** Women make up a third of the sample, against about half of the population.
- **Groups too small.** In the test set, Amer-Indian-Eskimo and Other include only 21 and 14 people with high income. Their measurements are not reliable.
- **Approximate label.** The dataset measures income, not the ability to repay a loan.

Using this dataset is a choice made for study purposes, declared here and in the instructions for use.

## 4. Bias and proxy variables

Removing sex and ethnicity from the inputs did not remove the differences: other columns carry the same information.

| Column | What it can reveal | Check performed |
| --- | --- | --- |
| `relationship` | Sex, through the values Husband and Wife | Counterfactual: it changes 11.3% and 12.6% of decisions (T-12). Without it, the recall gap between men and women **rises** from 6.6 to 15.1 points (E-06) |
| `marital-status` | Family role | Removing it alone changes little: 6.0-point gap (E-06) |
| `occupation`, `hours-per-week` | Sex, indirectly | Not verified |
| `native-country` | National origin | Not verified |

**Removing a column is not a solution.** `relationship` favours people recorded as Wife, so dropping it harms some of the very women it seemed to penalise. Removing both `relationship` and `marital-status` brings the gap down to 4.3 points, but overall recall collapses from 59.8% to 42.5%. The two columns must be redesigned together, not deleted. The initial hypothesis, that `relationship` caused the disadvantage, is not confirmed.

## 5. Data quality

**Missing values.** The columns `workclass`, `occupation` and `native-country` contain empty fields. The effect on the model has been measured (T-09) and its cause verified.

Analysis E-05 tested the hypothesis left open in Project 2.

| Column | Empty fields | High income if empty | High income if filled |
| --- | ---: | ---: | ---: |
| `workclass` | 2,799 (5.7%) | 9.5% | 24.8% |
| `occupation` | 2,809 (5.8%) | 9.4% | 24.8% |
| `native-country` | 857 (1.8%) | 25.7% | 23.9% |

- **Hypothesis confirmed.** People with no occupation recorded have a high income far less often: 9.4% against 24.8%. The model has learned to read the empty field as a negative signal.
- **It does not apply to every field.** For `native-country` the share is almost the same, so an empty value does not carry the same information.
- **The defect weighs more on women.** The occupation field is empty for 7.9% of women and 4.7% of men. R-04 therefore adds to R-01.

**A column that should not be there.** `fnlwgt` is the statistical weight the census assigns to each person. It does not describe the customer and a bank could never provide it, yet it is one of the model's inputs. The defect emerged while preparing this file (R-13, A-04).

## 6. Special categories of personal data

Ethnic origin is a special category of personal data; sex is not. Both are used here only to measure differences and do not enter the model.

With real customer data, using ethnicity to look for bias would be allowed only under the conditions of Art. 4a, introduced by Regulation (EU) 2026/1744 in place of Art. 10(5). In short:

1. the result cannot be achieved with other data, including synthetic or anonymous data;
2. re-use is limited and the data are protected, including by pseudonymisation;
3. access is controlled, documented and restricted to authorised people;
4. the data are not passed on to others;
5. the data are deleted once the bias is corrected or the retention period ends;
6. the reasons why it was necessary are recorded.

---

[← 01 General description](01_general_description.md) · [Contents](00_traceability_matrix.md) · [03 Model design →](03_model_design.md)
