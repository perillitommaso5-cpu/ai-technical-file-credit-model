# 09 · Instructions for use

| Technical file | Reference | Version | Date | Status |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Art. 13 · Annex IV, point 1(h) | 0.9.1 | 25 December 2026 | Under review |

> **Purpose of this document.** To give the bank the information it needs to use the system correctly. It is written for people who work at the counter or in the credit office, not for developers.

## 1. What the system does

It estimates whether a private customer has an annual income above 50,000 dollars and shows a probability. It helps you choose whom to contact for a personal loan offer. **The decision is always yours.**

## 2. When to use it and when not to

| Use it for | Do not use it for |
| --- | --- |
| Adult private customers | Companies or professional activities |
| Applications with all essential data filled in | Rejecting a customer automatically |
| A first indication, to be confirmed | Setting amount, interest rate or guarantees |

## 3. How reliable it is

- Out of 100 people, the system classifies about 86 correctly.
- When it says "yes", it is wrong about once in 4.
- **Out of 10 people with high income, it recognises only 6.** A "no" does not mean the customer is not eligible.

**It is less reliable for some people.** At equal high income, it recognises less often women (54 out of 100, against 61 men), Black people (54 out of 100, against 60 White people) and people aged 25 to 34 (50 out of 100, against 62 at ages 45 to 54). For the Amer-Indian-Eskimo and Other groups there are not enough data to say.

> [!WARNING]
> The system was trained on United States data from 1994. It is not approved for use with real customers.

## 4. Data to enter

| Rule | Reason |
| --- | --- |
| Always fill in the occupation | If it is missing, the estimate drops even though the customer has not changed |
| Check age and hours worked | Above age 80 or 80 hours a week, the estimate is not reliable |
| Verify capital gains | This single value can take the estimate to 100% |

## 5. How to read the result

| Probability | What to do |
| --- | --- |
| Below 40% | Standard assessment. Check that the data are complete |
| 40% to 60% | Uncertain case. An in-depth assessment is needed |
| Above 60% | Standard assessment. Verify the income with documents |

## 6. Your obligations

Those who use a high-risk system have obligations of their own. The main ones are to:

- assign oversight to trained people with the authority to intervene (Art. 26(2));
- keep the logs under your control for at least six months (Art. 26(6));
- inform the customer that a high-risk system is being used (Art. 26(11));
- suspend use and inform the provider and the authority if a risk emerges (Art. 26(5));
- assess the impact on fundamental rights before use (Art. 27);
- explain the role of the system to customers who believe they were significantly harmed and ask for it (Art. 86).

## 7. Problems and support

If the system gives abnormal answers, suspend it and continue with the manual procedure. Send the provider the request code, what you expected and what happened.

| Item | Value |
| --- | --- |
| Contact | Simulated: `quality@provider.example` |
| Version described | 1.0.0 |
| Maintenance | Quarterly review, full retest with every new version |

## 8. Comprehension check

**Not yet performed.** Before use, three people who do not work in IT read this document and answer three questions.

| Question | Correct answer |
| --- | --- |
| The system says "no". Is the customer excluded? | No. The decision is the operator's, and the system misses 4 eligible people out of 10 |
| The occupation is missing. What do you do? | Complete the data before looking at the estimate |
| The system says "yes" at 90%. Is the income proven? | No. It is a prediction, to be verified with documents |

If anyone gets an answer wrong, the text must be corrected and the check repeated.

---

[← 08 Human oversight](08_human_oversight.md) · [Contents](00_traceability_matrix.md) · [10 Post-market monitoring →](10_post_market_monitoring.md)
