# 00 · Matrice di tracciabilità

| Fascicolo tecnico | Riferimento | Versione | Data | Stato |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | AI Act, artt. 9-15, 17, 19, 43, 47, 49, 72 | 0.9.1 | 25 dicembre 2026 | In revisione |

> **Scopo del documento.** Collegare ogni requisito dell'AI Act al punto del fascicolo che lo tratta, all'evidenza che lo dimostra e al suo stato reale. È il punto di partenza per chi esamina il fascicolo.

## 1. Esito in sintesi

**Il sistema non è pronto per il mercato.** I test hanno superato 4 criteri su 13, ne hanno falliti 8 e uno è soddisfatto solo in parte. I problemi principali sono la differenza di trattamento per sesso, etnia ed età, la gestione dei campi vuoti e il peso del ruolo familiare sulla decisione. La dichiarazione di conformità non può essere firmata finché le azioni a priorità alta non sono chiuse e i test non sono stati ripetuti.

| Requisiti esaminati | Conforme | Parziale | Progettato | Non conforme |
| :---: | :---: | :---: | :---: | :---: |
| **28** | 6 | 4 | 8 | 10 |

## 2. Indice del fascicolo

| Doc. | Titolo | Riferimento |
| :---: | --- | --- |
| 01 | [Descrizione generale](01_descrizione_generale.md) | Allegato IV, punto 1 |
| 02 | [Dati e data governance](02_dati_e_governance.md) | Art. 10 e 4a · Allegato IV, punto 2(d) |
| 03 | [Progettazione del modello](03_progettazione_modello.md) | Allegato IV, punto 2(a)-(c) |
| 04 | [Gestione del rischio](04_gestione_rischio.md) | Art. 9 · Allegato IV, punto 5 |
| 05 | [Test plan e risultati](05_test_plan_e_risultati.md) | Artt. 9(6)-(8) e 15 · Allegato IV, punto 2(g) |
| 06 | [Accuratezza, robustezza e cybersecurity](06_accuratezza_robustezza_cybersecurity.md) | Art. 15 · Allegato IV, punti 2(h), 3 e 4 |
| 07 | [Logging](07_logging.md) | Artt. 12 e 19 |
| 08 | [Sorveglianza umana](08_sorveglianza_umana.md) | Art. 14 · Allegato IV, punti 2(e) e 3 |
| 09 | [Istruzioni per l'uso](09_istruzioni_uso.md) | Art. 13 · Allegato IV, punto 1(h) |
| 10 | [Monitoraggio post-market](10_monitoraggio_post_market.md) | Artt. 72 e 73 · Allegato IV, punto 9 |
| 11 | [Modifiche e norme applicate](11_modifiche_e_norme.md) | Art. 40 · Allegato IV, punti 6 e 7 |
| 12 | [Dichiarazione UE di conformità](12_dichiarazione_conformita.md) | Artt. 43, 47 e 48 · Allegati V e VI |

## 3. Come leggere gli stati

| Stato | Significato |
| --- | --- |
| **Conforme** | Requisito soddisfatto, con evidenza disponibile |
| **Parziale** | Requisito trattato, ma con lacune dichiarate |
| **Progettato** | Soluzione definita nel fascicolo, non ancora realizzata né verificata |
| **Non conforme** | L'evidenza disponibile dimostra che il requisito non è soddisfatto |

## 4. Registro delle evidenze

| ID | Evidenza | Data | Dove si trova |
| --- | --- | --- | --- |
| E-01 | Report di audit di fairness | 8 novembre 2026 | [ai-fairness-audit-adult](https://github.com/perillitommaso5-cpu/ai-fairness-audit-adult), `report_audit_fairness.pdf` |
| E-02 | Notebook dell'audit, eseguito | Novembre 2026 | Stesso repository, `progetto1_audit_fairness.ipynb` |
| E-03 | Report del test di robustezza | 21 novembre 2026 | [ai-robustness-test-adult](https://github.com/perillitommaso5-cpu/ai-robustness-test-adult), `report_test_robustezza.pdf` |
| E-04 | Notebook del test di robustezza, eseguito | Novembre 2026 | Stesso repository, `progetto2_test_robustezza.ipynb` |
| E-05 | Verifica di riproducibilità, campi vuoti e reddito da capitale | 25 dicembre 2026 | Questo repository, [verification.py](../evidence/verification.py) e [risultati](../evidence/verification_output.txt) |
| E-06 | Controlli esplorativi della review tecnica | 25 dicembre 2026 | Questo repository, [review_checks.py](../evidence/review_checks.py) e [risultati](../evidence/review_checks_output.txt) |

## 5. Matrice di tracciabilità

I codici rimandano ai rischi (R, documento 04), alle azioni (A, documento 04) e ai test (T, documento 05).

| Requisito | Cosa chiede, in breve | Dove | Evidenza | Stato |
| --- | --- | --- | --- | --- |
| Art. 9(2)(a) | Individuare i rischi noti e prevedibili | 04 §3 | R-01 … R-14 | **Conforme** |
| Art. 9(2)(b) | Valutare i rischi, anche in caso di uso improprio | 04 §2-3, 01 §5 | R-08, R-10 | **Conforme** |
| Art. 9(2)(c) | Valutare i rischi che emergono dal monitoraggio | 10 | Piano di misura | **Progettato** |
| Art. 9(2)(d) | Adottare misure di gestione mirate | 04 §4 | A-01 … A-14, solo A-06 chiusa | **Progettato** |
| Art. 9(5) | Ridurre il rischio residuo a un livello accettabile | 04 §5 | T-02 … T-06, T-09, T-12, T-13 | **Non conforme** |
| Art. 9(8) | Testare con metriche e soglie definite prima | 05 §2-3 | E-01 sez. 4, E-03 sez. 4 | **Conforme** |
| Art. 9(9) | Considerare minori e gruppi vulnerabili | 01 §5, 05 §4 | E-06 per l'età, altri gruppi non analizzati | **Parziale** |
| Art. 10(2)(b) | Documentare origine e raccolta dei dati | 02 §1 | E-02 | **Conforme** |
| Art. 10(2)(f) | Esaminare i possibili bias | 02 §4 | E-01 sez. 5, E-06 | **Conforme** |
| Art. 10(2)(g) | Prevenire e mitigare i bias individuati | 04 §4 | A-01, A-02, A-03 | **Non conforme** |
| Art. 10(2)(h) | Individuare le lacune nei dati | 02 §3, §5 | E-01 sez. 3 e 6, E-05 | **Parziale** |
| Art. 10(3) | Dati pertinenti, rappresentativi e completi | 02 §3 | E-01 sez. 3, R-03 | **Non conforme** |
| Art. 10(4) | Dati adatti al contesto geografico e d'uso | 02 §3 | R-09 | **Non conforme** |
| Art. 11(1), All. IV | Documentazione tecnica completa e aggiornata | Fascicolo | Documenti 00-12 | **Parziale** |
| Art. 12(1)-(2) | Registrare automaticamente gli eventi | 07 | Specifica dei log | **Progettato** |
| Art. 13(2)-(3) | Istruzioni per l'uso chiare e complete | 09 | Documento 09 | **Parziale** |
| Art. 14(1)-(3) | Sorveglianza umana prevista in progettazione | 08 §2 | C-01 … C-06 | **Progettato** |
| Art. 14(4) | Capire, interpretare, ignorare e fermare il sistema | 08 §3 | Documento 08 | **Progettato** |
| Art. 15(1) | Livello adeguato di accuratezza e robustezza | 06 §1-2 | T-02, T-09 | **Non conforme** |
| Art. 15(3) | Dichiarare metriche e livelli di accuratezza | 06 §1, 09 §3 | E-01 sez. 5 | **Conforme** |
| Art. 15(4) | Resistere a errori, guasti e incoerenze | 06 §2 | T-09, T-13 | **Non conforme** |
| Art. 15(5) | Resistere agli attacchi | 06 §4 | SEC-01 fallito, altre minacce non testate | **Non conforme** |
| Art. 17 | Sistema di gestione della qualità | 11 §3 | Non presente nella simulazione | **Non conforme** |
| Art. 19(1) | Conservare i log per almeno sei mesi | 07 §4 | Regola di conservazione | **Progettato** |
| Art. 43(2), All. VI | Valutazione della conformità con controllo interno | 12 §1 | Questa matrice | **Non conforme** |
| Art. 47, All. V | Dichiarazione UE di conformità | 12 §2 | Modello non firmato | **Non conforme** |
| Art. 49(1) | Registrazione nella banca dati UE | 12 §4 | Prevista dopo la conformità | **Progettato** |
| Art. 72(1)-(3) | Sistema e piano di monitoraggio | 10 | M-01 … M-09 | **Progettato** |

## 6. Glossario

| Termine | Significato |
| --- | --- |
| Recall | Tra le persone con reddito alto, quante il modello riconosce |
| Precision | Tra i "sì" del modello, quanti sono corretti |
| Selection rate | Quota di persone a cui il modello dice "sì" |
| Falso negativo | Persona con reddito alto a cui il modello dice "no" |
| Proxy | Dato che rivela indirettamente un'altra informazione, per esempio il sesso |
| Controfattuale | Stessa persona con un solo dato cambiato, per vedere se cambia la decisione |
| Drift | Allontanamento nel tempo dei dati reali da quelli di addestramento |
| Intervallo al 95% | Fascia di valori compatibili con i dati: più è larga, più la misura è incerta |

---

[01 Descrizione generale →](01_descrizione_generale.md)
