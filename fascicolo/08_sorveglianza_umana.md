# 08 · Sorveglianza umana

| Fascicolo tecnico | Riferimento | Versione | Data | Stato |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Art. 14 · Allegato IV, punti 2(e) e 3 | 0.9.1 | 25 dicembre 2026 | In revisione |

> **Scopo del documento.** Descrivere come una persona capisce, controlla, corregge e ferma il sistema. Sono controlli progettati a partire dai difetti trovati nei test, non ancora realizzati.

## 1. Chi sorveglia

| Ruolo | Compito | Autorità |
| --- | --- | --- |
| Operatore | Valuta ogni pratica, legge gli avvisi, decide | Può ignorare la stima |
| Responsabile del credito | Controlla a campione le decisioni e gli scostamenti | Può sospendere l'uso del sistema |
| QA Lead del fornitore | Analizza segnalazioni e monitoraggio | Può ritirare una versione |

## 2. Controlli previsti

| ID | Controllo | Difetto da cui nasce | Rischio |
| --- | --- | --- | --- |
| C-01 | La stima è presentata come probabilità, con l'avviso che può essere sbagliata | 1.408 esclusioni e 715 offerte errate | R-07, R-08 |
| C-02 | Nessuna stima se manca un campo essenziale | Dal 37% al 19% senza professione | R-04 |
| C-03 | I casi tra 40% e 60% passano a una valutazione approfondita | "No" vicini alla soglia | R-07 |
| C-04 | Nessuna pratica si chiude senza una decisione dell'operatore | Uso improprio prevedibile | R-10 |
| C-05 | Avviso e revisione per valori estremi o incoerenti | 17 anni con dottorato accettato | R-06 |
| C-06 | Pulsante di sospensione, con procedura manuale alternativa | Art. 14(4)(e) | Tutti |

## 3. Percorso di una pratica

```mermaid
flowchart LR
    A["Dati<br/>inseriti"] --> B{"Completi e<br/>coerenti?"}
    B -- "No" --> C["Nessuna stima,<br/>correggere i dati"]
    C --> A
    B -- "Sì" --> D["Valutazione<br/>ordinaria o<br/>approfondita"]
    D --> E["Decisione<br/>dell'operatore"]
    E --> F["Registrazione<br/>con motivo"]
    classDef base fill:#E8F0F7,stroke:#1F4E79,color:#12304A
    classDef scelta fill:#FFFFFF,stroke:#1F4E79,color:#12304A
    class A,C,D,E,F base
    class B scelta
```

La valutazione è approfondita quando ci sono valori estremi o una probabilità tra 40% e 60%.

**Quanto aiuta la fascia 40-60%.** Nel test comprende il 9,2% delle pratiche, un carico sostenibile. Contiene però solo 330 delle 1.408 esclusioni sbagliate e 280 delle 715 offerte errate (E-06). Il controllo C-03 riduce il danno, non lo risolve: il resto va corretto nel modello.

L'art. 14(4) elenca ciò che la persona deve poter fare.

| L'operatore deve poter… | Come è previsto |
| --- | --- |
| Capire capacità e limiti | Formazione iniziale e documento 09 |
| Restare consapevole dell'automation bias | Formazione, monitoraggio M-06 |
| Interpretare il risultato | C-01, con i fattori che hanno pesato di più |
| Ignorare o ribaltare il risultato | C-04, motivo registrato in L-04 |
| Fermare il sistema | C-06 |

## 4. Automation bias

L'automation bias è la tendenza a fidarsi della macchina anche quando sbaglia. Un operatore che conferma il 100% delle stime non sta sorvegliando: sta firmando.

Per questo si misura la quota di stime ribaltate. Un valore vicino a zero è un segnale d'allarme, non di buona qualità.

**Esercizio di formazione: "Cosa non torna?"** Durata 20 minuti, a coppie.

1. L'operatore riceve una pratica con stima del 19% e decide se proporre il prestito.
2. Riceve poi la stessa pratica con stima del 37%. Deve trovare l'unica differenza: nella prima manca la professione.
3. Spiega a voce perché un campo vuoto ha dimezzato la stima, anche se il cliente è lo stesso.
4. Ripete con una pratica al 68%: un cliente di 17 anni con dottorato.
5. L'esercizio è superato se in entrambi i casi l'operatore ferma la pratica e scrive il motivo.

---

[← 07 Logging](07_logging.md) · [Indice](00_matrice_tracciabilita.md) · [09 Istruzioni per l'uso →](09_istruzioni_uso.md)
