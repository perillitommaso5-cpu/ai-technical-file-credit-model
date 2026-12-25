# 10 · Monitoraggio post-market

| Fascicolo tecnico | Riferimento | Versione | Data | Stato |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Artt. 72 e 73 · Allegato IV, punto 9 | 0.9.1 | 25 dicembre 2026 | In revisione |

> **Scopo del documento.** Stabilire cosa si misura dopo il rilascio, ogni quanto, con quale soglia e chi interviene. Il piano fa parte della documentazione tecnica (art. 72(3)).

## 1. Il problema da risolvere per primo

Dopo il rilascio non si conosce il reddito vero di chi riceve un "no". Senza quel dato il recall non si può calcolare, e il difetto più grave resterebbe invisibile.

**Soluzione prevista.** Ogni mese si verifica con documenti il reddito di un campione casuale di pratiche, **compresi i "no"**. Il campione alimenta le misure M-01 e M-02.

**Quanto deve essere grande.** Con 1.600 pratiche al mese si trovano circa 380 persone con reddito alto, e il recall ha un margine di circa ±5 punti. Una soglia di 1,6 punti su base mensile darebbe quindi continui falsi allarmi. Per questo gli allarmi usano l'intervallo di incertezza, e i confronti tra gruppi si fanno su 12 mesi.

## 2. Piano di misura

| ID | Cosa si misura | Frequenza | Allarme | Rischio |
| --- | --- | --- | --- | --- |
| M-01 | Recall complessivo, sul campione verificato | Mensile | Intervallo al 95% tutto sotto il 60% | R-07 |
| M-02 | Differenza di recall per sesso, etnia ed età | Mensile, sugli ultimi 12 mesi | Oltre 5 punti | R-01, R-02, R-14 |
| M-03 | Rapporto di selection rate tra gruppi | Mensile | Sotto 0,80 | R-01, R-02 |
| M-04 | Quota di pratiche con campi vuoti | Mensile | Aumento rispetto ai dati di addestramento | R-04 |
| M-05 | Quota di valori estremi o incoerenti | Mensile | Ogni caso incoerente viene esaminato | R-06 |
| M-06 | Quota di stime ribaltate dagli operatori | Mensile | Vicina a zero, o in forte crescita | R-10 |
| M-07 | Distribuzione dei dati in ingresso | Trimestrale | Scostamento significativo (drift) | R-11 |
| M-08 | Reclami e richieste di spiegazione | Continua | Ogni reclamo per discriminazione | Tutti |
| M-09 | Retest completo da T-01 a T-13 | A ogni riaddestramento | Un criterio fallito blocca il rilascio | Tutti |

Per M-02 e M-03 servono sesso ed etnia. Il primo si può raccogliere con le regole ordinarie sulla protezione dei dati, la seconda solo alle condizioni dell'art. 4a (documento 02 §6).

## 3. Cosa succede quando scatta un allarme

```mermaid
flowchart LR
    A["Allarme"] --> B["Analisi<br/>del QA Lead"]
    B --> C{"Danno alle<br/>persone?"}
    C -- "No" --> D["Correzione<br/>pianificata"]
    C -- "Sì" --> E["Sospensione,<br/>avviso a banca e<br/>autorità se dovuto"]
    D --> F["Correzione, retest<br/>completo e fascicolo<br/>aggiornato"]
    E --> F
    classDef base fill:#E8F0F7,stroke:#1F4E79,color:#12304A
    classDef scelta fill:#FFFFFF,stroke:#1F4E79,color:#12304A
    class A,B,D,E,F base
    class C scelta
```

Un incidente grave va segnalato all'autorità di vigilanza subito dopo averne accertato il legame con il sistema, e comunque entro 15 giorni da quando se ne è venuti a conoscenza (art. 73). Una violazione degli obblighi a tutela dei diritti fondamentali, come una discriminazione, può rientrare in questa definizione.

**Tempi di intervento**

| Situazione | Analisi | Decisione | Chi decide |
| --- | --- | --- | --- |
| Possibile danno alle persone, per esempio discriminazione | Entro 1 giorno lavorativo | Sospensione entro lo stesso termine, anche in caso di dubbio | QA Lead o responsabile del credito |
| Soglia superata senza danno evidente | Entro 5 giorni lavorativi | Correzione pianificata entro 10 | QA Lead |
| Anomalia isolata | Al controllo mensile delle misure | Nessuna, oppure apertura di un difetto | QA Lead |

Se il QA Lead è assente decide il responsabile del credito, che può sempre sospendere il sistema senza autorizzazione. Per riattivarlo serve invece il QA Lead, dopo un retest completo.

## 4. Riesame

Il QA Lead riesamina ogni trimestre misure, allarmi, reclami e registro dei rischi. Il risultato aggiorna i documenti 04 e 11.

La Commissione deve adottare linee guida e un modello per questo piano entro il 2 settembre 2027. Quando saranno disponibili, il documento andrà allineato.

---

[← 09 Istruzioni per l'uso](09_istruzioni_uso.md) · [Indice](00_matrice_tracciabilita.md) · [11 Modifiche e norme applicate →](11_modifiche_e_norme.md)
