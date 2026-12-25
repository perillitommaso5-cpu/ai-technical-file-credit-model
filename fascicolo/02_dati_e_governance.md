# 02 · Dati e data governance

| Fascicolo tecnico | Riferimento | Versione | Data | Stato |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Art. 10 e 4a · Allegato IV, punto 2(d) | 0.9.1 | 25 dicembre 2026 | In revisione |

> **Scopo del documento.** Descrivere da dove vengono i dati, chi rappresentano, quali limiti hanno e perché quei limiti contano.

## 1. Origine e composizione

| Voce | Valore |
| --- | --- |
| Dataset | UCI Adult Income, pubblico, scaricato con `fairlearn.datasets.fetch_adult` |
| Origine | Censimento degli Stati Uniti, 1994. Informazioni dichiarate dalle persone |
| Dimensione | 48.842 persone, 14 caratteristiche |
| Etichetta | Reddito annuo superiore a 50.000 dollari: sì o no |
| Quota con reddito alto | 23,9% |
| Divisione | 70% addestramento, 30% test (14.653 persone), stratificata, `random_state=42` |
| Esclusi dagli input | `sex` e `race`, usati solo per misurare le differenze tra gruppi |

## 2. Preparazione

1. Nessuna riga è stata eliminata e nessun valore mancante è stato riempito.
2. I campi numerici sono standardizzati, quelli testuali trasformati con codifica one-hot.
3. La codifica tratta un campo vuoto come una categoria a sé. È una scelta implicita dello strumento, non una decisione di progetto, ed è all'origine di R-04.

## 3. Rappresentatività

| Gruppo | Persone | Quota sul totale | Con reddito alto nei dati |
| --- | ---: | ---: | ---: |
| Uomini | 32.650 | 66,8% | 30,4% |
| Donne | 16.192 | 33,2% | 10,9% |
| White | 41.762 | 85,5% | 25,4% |
| Black | 4.685 | 9,6% | 12,1% |
| Asian-Pac-Islander | 1.519 | 3,1% | 26,9% |
| Amer-Indian-Eskimo | 470 | 1,0% | 11,7% |
| Other | 406 | 0,8% | 12,3% |

**Valutazione: i dati non sono adatti al contesto d'uso dichiarato** (art. 10(3) e 10(4)).

- **Epoca e luogo.** Dati del 1994 e solo statunitensi. Non descrivono i clienti di una banca europea di oggi, e 50.000 dollari di allora valgono molto più di 50.000 di adesso.
- **Squilibrio.** Le donne sono un terzo del campione, contro circa metà della popolazione.
- **Gruppi troppo piccoli.** Nel test, Amer-Indian-Eskimo e Other contano solo 21 e 14 persone con reddito alto. Le loro misure non sono affidabili.
- **Etichetta approssimata.** Il dataset misura il reddito, non la capacità di restituire un prestito.

L'uso di questo dataset è una scelta didattica, dichiarata qui e nelle istruzioni per l'uso.

## 4. Bias e variabili proxy

Togliere sesso ed etnia dagli input non ha eliminato le differenze: altre colonne portano la stessa informazione.

| Colonna | Cosa può rivelare | Verifica svolta |
| --- | --- | --- |
| `relationship` | Il sesso, tramite i valori Husband e Wife | Controfattuale: cambia l'11,3% e il 12,6% delle decisioni (T-12). Togliendola, il divario di recall tra uomini e donne **sale** da 6,6 a 15,1 punti (E-06) |
| `marital-status` | Il ruolo familiare | Togliendola da sola cambia poco: divario di 6,0 punti (E-06) |
| `occupation`, `hours-per-week` | Il sesso, in modo indiretto | Non verificata |
| `native-country` | L'origine nazionale | Non verificata |

**Togliere una colonna non è una soluzione.** `relationship` favorisce chi è registrato come Wife, quindi eliminarla danneggia proprio una parte delle donne. Togliendo insieme `relationship` e `marital-status` il divario scende a 4,3 punti, ma il recall complessivo crolla dal 59,8% al 42,5%. Le due colonne vanno riprogettate insieme, non cancellate. L'ipotesi iniziale, che `relationship` fosse la causa dello svantaggio, non è confermata.

## 5. Qualità dei dati

**Valori mancanti.** Le colonne `workclass`, `occupation` e `native-country` contengono campi vuoti. L'effetto sul modello è misurato (T-09) e la causa è stata verificata.

L'analisi E-05 ha verificato l'ipotesi rimasta aperta nel Progetto 2.

| Colonna | Campi vuoti | Reddito alto se vuoto | Reddito alto se compilato |
| --- | ---: | ---: | ---: |
| `workclass` | 2.799 (5,7%) | 9,5% | 24,8% |
| `occupation` | 2.809 (5,8%) | 9,4% | 24,8% |
| `native-country` | 857 (1,8%) | 25,7% | 23,9% |

- **Ipotesi confermata.** Chi non ha la professione compilata ha un reddito alto molto più di rado: 9,4% contro 24,8%. Il modello ha imparato a leggere il campo vuoto come un segnale negativo.
- **Non vale per tutti i campi.** Per `native-country` la quota è quasi uguale, quindi un vuoto non porta la stessa informazione.
- **Il difetto pesa di più sulle donne.** Il campo professione è vuoto per il 7,9% delle donne e il 4,7% degli uomini. R-04 si somma quindi a R-01.

**Una colonna che non dovrebbe esserci.** `fnlwgt` è il peso statistico che il censimento assegna a ogni persona. Non descrive il cliente e una banca non potrebbe mai fornirlo, eppure è tra gli input del modello. Il difetto è emerso preparando questo fascicolo (R-13, A-04).

## 6. Dati personali particolari

L'origine etnica è una categoria particolare di dati personali, il sesso no. Entrambi servono qui solo a misurare le differenze e non entrano nel modello.

Con dati di clienti reali, usare l'etnia per cercare i bias sarebbe ammesso solo alle condizioni dell'art. 4a, introdotto dal Regolamento (UE) 2026/1744 al posto dell'art. 10(5). In sintesi:

1. il risultato non è ottenibile con altri dati, anche sintetici o anonimi;
2. il riuso è limitato e i dati sono protetti, anche con pseudonimizzazione;
3. l'accesso è controllato, documentato e riservato a persone autorizzate;
4. i dati non sono trasmessi ad altri;
5. i dati sono cancellati a correzione avvenuta o alla fine del periodo di conservazione;
6. i motivi della necessità sono registrati.

---

[← 01 Descrizione generale](01_descrizione_generale.md) · [Indice](00_matrice_tracciabilita.md) · [03 Progettazione del modello →](03_progettazione_modello.md)
