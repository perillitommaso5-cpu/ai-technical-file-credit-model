# AI Act Technical File – Credit Decision Model

**[English](#english) · [Italiano](#italiano)**

| Project | Focus | Verdict |
| --- | --- | --- |
| 1. [Fairness audit](https://github.com/perillitommaso5-cpu/ai-fairness-audit-adult) | Does the model treat groups equally? | Not approved |
| 2. [Robustness test](https://github.com/perillitommaso5-cpu/ai-robustness-test-adult) | Does it hold up with imperfect data? | Not approved |
| **3. Technical file (this repository)** | Can its conformity be demonstrated? | **Declaration cannot be signed** |

---

## English

### What this project is

A simulated **technical file under the EU AI Act** (art. 11 and Annex IV), written from the point of view of a **QA Engineer**. It turns the results of two earlier test campaigns into traceable evidence for a **high-risk** system: a model that helps a bank decide who receives a loan offer.

**Question:** if this model were about to enter the European market, could its provider sign the declaration of conformity?

**Answer:** no. The file shows which requirements are not met, with what evidence, and what would unblock the signature.

### Highlights

- **Traceability matrix:** 28 AI Act requirements, each linked to its evidence and an honest status.
- **Risk register:** 14 risks, 6 rated high, each linked to a test result or a declared gap, with 14 corrective actions.
- **Test summary:** 13 acceptance criteria defined before testing. 4 passed, 8 failed, 1 partial.
- **A defect found while documenting:** the model uses `fnlwgt`, a census sampling weight that no bank could ever provide.
- **An open hypothesis closed:** the model penalises an empty occupation field because, in its training data, people without one have a high income far less often (9.4% vs 24.8%).
- **A security weakness proven:** declaring 1,670 dollars of unverified capital gains turns a typical "no" into a "yes".
- **A fix that would have backfired:** removing the `relationship` column, the obvious remedy, widens the recall gap between men and women from 6.6 to 15.1 points.
- **A gap both test campaigns missed:** people aged 25 to 34 are recognised far less often than those aged 45 to 54 (50.1% vs 62.3%).
- **Reproducible:** the model was rebuilt in a second environment with an identical confusion matrix ([script](evidence/verification.py), [output](evidence/verification_output.txt)).
- **Human oversight, logging and monitoring** designed around the defects actually found, not around generic templates.

### Contents

Start from the [traceability matrix](technical_file/00_traceability_matrix.md). The whole file is also available as a [PDF](technical_file_en.pdf).

| Document | Topic | Reference |
| --- | --- | --- |
| [00](technical_file/00_traceability_matrix.md) | Traceability matrix | AI Act, Arts. 9-15, 17, 19, 43, 47, 49, 72 |
| [01](technical_file/01_general_description.md) | General description | Annex IV, point 1 |
| [02](technical_file/02_data_and_governance.md) | Data and data governance | Arts. 10 and 4a · Annex IV, point 2(d) |
| [03](technical_file/03_model_design.md) | Model design | Annex IV, point 2(a)-(c) |
| [04](technical_file/04_risk_management.md) | Risk management | Art. 9 · Annex IV, point 5 |
| [05](technical_file/05_test_plan_and_results.md) | Test plan and results | Arts. 9(6)-(8) and 15 · Annex IV, point 2(g) |
| [06](technical_file/06_accuracy_robustness_cybersecurity.md) | Accuracy, robustness and cybersecurity | Art. 15 · Annex IV, points 2(h), 3 and 4 |
| [07](technical_file/07_logging.md) | Logging | Arts. 12 and 19 |
| [08](technical_file/08_human_oversight.md) | Human oversight | Art. 14 · Annex IV, points 2(e) and 3 |
| [09](technical_file/09_instructions_for_use.md) | Instructions for use | Art. 13 · Annex IV, point 1(h) |
| [10](technical_file/10_post_market_monitoring.md) | Post-market monitoring | Arts. 72 and 73 · Annex IV, point 9 |
| [11](technical_file/11_changes_and_standards.md) | Changes and standards | Art. 40 · Annex IV, points 6 and 7 |
| [12](technical_file/12_declaration_of_conformity.md) | EU declaration of conformity | Arts. 43, 47 and 48 · Annexes V and VI |

### Limitations

This is a study project with no legal value. The provider and the bank are fictitious. The data come from the 1994 US Census (UCI Adult Income) and do not represent today's European customers. Logging, human oversight and monitoring are designed, not implemented.

### Use of AI

Texts, translation and checks E-05 and E-06 were prepared with the support of an AI assistant. The author has reviewed and approved them and is responsible for the content.

### Author

**Tommaso Perilli** – Senior Software Quality Engineer, specialised in AI system testing and EU AI Act compliance.

---

## Italiano

### Di cosa si tratta

Un **fascicolo tecnico simulato secondo l'AI Act** (art. 11 e Allegato IV), scritto dal punto di vista di un **QA Engineer**. Trasforma i risultati di due campagne di test in evidenze tracciabili per un sistema **ad alto rischio**: un modello che aiuta una banca a decidere a chi proporre un prestito.

**Domanda:** se questo modello stesse per entrare nel mercato europeo, il fornitore potrebbe firmare la dichiarazione di conformità?

**Risposta:** no. Il fascicolo mostra quali requisiti non sono soddisfatti, con quale evidenza, e cosa sbloccherebbe la firma.

### In evidenza

- **Matrice di tracciabilità:** 28 requisiti dell'AI Act, ognuno collegato alla sua evidenza e a uno stato onesto.
- **Registro dei rischi:** 14 rischi, di cui 6 alti, ognuno collegato al risultato di un test o a una lacuna dichiarata, con 14 azioni correttive.
- **Sintesi dei test:** 13 criteri di accettazione fissati prima dei test. 4 superati, 8 falliti, 1 parziale.
- **Un difetto emerso documentando:** il modello usa `fnlwgt`, un peso statistico del censimento che nessuna banca potrebbe fornire.
- **Un'ipotesi aperta, ora chiusa:** il modello penalizza il campo professione vuoto perché, nei dati, chi non lo compila ha un reddito alto molto più di rado (9,4% contro 24,8%).
- **Un punto debole dimostrato:** dichiarare 1.670 dollari di reddito da capitale non verificato trasforma un tipico "no" in "sì".
- **Un rimedio che avrebbe peggiorato le cose:** togliere la colonna `relationship`, la soluzione più ovvia, porta il divario di recall tra uomini e donne da 6,6 a 15,1 punti.
- **Un divario sfuggito a entrambe le campagne:** chi ha tra 25 e 34 anni è riconosciuto molto meno di chi ne ha tra 45 e 54 (50,1% contro 62,3%).
- **Riproducibile:** il modello è stato ricostruito in un secondo ambiente con una matrice di confusione identica ([script](evidence/verification.py), [risultati](evidence/verification_output.txt)).
- **Sorveglianza umana, log e monitoraggio** progettati a partire dai difetti trovati, non da modelli generici.

### Contenuto

Il punto di partenza è la [matrice di tracciabilità](fascicolo/00_matrice_tracciabilita.md). Il fascicolo completo è disponibile anche in [PDF](fascicolo_tecnico.pdf).

| Documento | Tema | Riferimento |
| --- | --- | --- |
| [00](fascicolo/00_matrice_tracciabilita.md) | Matrice di tracciabilità | AI Act, artt. 9-15, 17, 19, 43, 47, 49, 72 |
| [01](fascicolo/01_descrizione_generale.md) | Descrizione generale | Allegato IV, punto 1 |
| [02](fascicolo/02_dati_e_governance.md) | Dati e data governance | Art. 10 e 4a · Allegato IV, punto 2(d) |
| [03](fascicolo/03_progettazione_modello.md) | Progettazione del modello | Allegato IV, punto 2(a)-(c) |
| [04](fascicolo/04_gestione_rischio.md) | Gestione del rischio | Art. 9 · Allegato IV, punto 5 |
| [05](fascicolo/05_test_plan_e_risultati.md) | Test plan e risultati | Artt. 9(6)-(8) e 15 · Allegato IV, punto 2(g) |
| [06](fascicolo/06_accuratezza_robustezza_cybersecurity.md) | Accuratezza, robustezza e cybersecurity | Art. 15 · Allegato IV, punti 2(h), 3 e 4 |
| [07](fascicolo/07_logging.md) | Logging | Artt. 12 e 19 |
| [08](fascicolo/08_sorveglianza_umana.md) | Sorveglianza umana | Art. 14 · Allegato IV, punti 2(e) e 3 |
| [09](fascicolo/09_istruzioni_uso.md) | Istruzioni per l'uso | Art. 13 · Allegato IV, punto 1(h) |
| [10](fascicolo/10_monitoraggio_post_market.md) | Monitoraggio post-market | Artt. 72 e 73 · Allegato IV, punto 9 |
| [11](fascicolo/11_modifiche_e_norme.md) | Modifiche e norme applicate | Art. 40 · Allegato IV, punti 6 e 7 |
| [12](fascicolo/12_dichiarazione_conformita.md) | Dichiarazione UE di conformità | Artt. 43, 47 e 48 · Allegati V e VI |

### Limiti

È un progetto di studio senza valore legale. Fornitore e banca sono inventati. I dati vengono dal censimento USA del 1994 (UCI Adult Income) e non rappresentano i clienti europei di oggi. Log, sorveglianza umana e monitoraggio sono progettati, non realizzati.

### Uso dell'AI

Testi, traduzione e verifiche E-05 ed E-06 sono stati preparati con il supporto di un assistente AI. L'autore li ha rivisti e approvati e ne è responsabile.

### Autore

**Tommaso Perilli** – Senior Software Quality Engineer, specializzato nel testing di sistemi AI e nella conformità all'AI Act.
