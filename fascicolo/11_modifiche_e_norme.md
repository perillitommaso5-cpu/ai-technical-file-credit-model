# 11 · Modifiche e norme applicate

| Fascicolo tecnico | Riferimento | Versione | Data | Stato |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Art. 40 · Allegato IV, punti 6 e 7 | 1.0 | 25 dicembre 2026 | Approvato |

> **Scopo del documento.** Tenere traccia di ciò che cambia e indicare gli standard seguiti, con il loro reale valore legale.

## 1. Versioni del sistema

| Versione | Data | Cosa contiene | Esito |
| --- | --- | --- | --- |
| 1.0.0 | Novembre 2026 | Regressione logistica, 12 campi in ingresso, soglia 50% | Non approvata |
| 1.1.0 | Da pianificare | Azioni A-02, A-03, A-04, A-05, A-07 e A-11 | Da testare |

## 2. Versioni del fascicolo

| Versione | Data | Modifica | Autore |
| --- | --- | --- | --- |
| 0.1 | 25 dicembre 2026 | Prima stesura | Tommaso Perilli |
| 0.9 | 25 dicembre 2026 | Verifica E-05, test SEC-01, chiusura di A-06, completamento di tutte le sezioni | Tommaso Perilli |
| 0.9.1 | 25 dicembre 2026 | Review tecnica: controlli E-06, nuovo rischio R-14, azioni A-02, A-09 e A-11 corrette, soglie di monitoraggio riviste, dichiarazione sull'uso dell'AI | Tommaso Perilli |
| 1.0 | 25 dicembre 2026 | Approvazione dell'autore | Tommaso Perilli |

**Quando una modifica è sostanziale.** Se cambia lo scopo previsto, o se incide sulla conformità e non era stata prevista in origine, serve una nuova valutazione (art. 43(4)). Per questo sistema sarebbero sostanziali, per esempio, un nuovo tipo di modello o l'uso per fissare i tassi.

## 3. Norme e standard

Solo una norma armonizzata con riferimento pubblicato nella Gazzetta ufficiale dà presunzione di conformità (art. 40). Situazione verificata al 25 dicembre 2026.

| Norma | Tema | Situazione | Uso in questo fascicolo |
| --- | --- | --- | --- |
| EN 18286:2026 | Sistema di gestione della qualità | Pubblicata in Gazzetta il 14 ottobre 2026, Decisione (UE) 2026/2274 | Non applicata: riguarda l'art. 17, fuori ambito |
| prEN 18228 | Gestione del rischio | In approvazione | Da seguire per il documento 04 |
| prEN 18229, parti 1-5 | Log, trasparenza, sorveglianza, accuratezza, robustezza | In lavorazione, con stati diversi | Da seguire per i documenti 06-09 |
| prEN 18283 | Gestione dei bias | In approvazione | Da seguire per i documenti 02 e 04 |
| prEN 18284 | Qualità dei dataset | In inchiesta pubblica | Da seguire per il documento 02 |

Riferimenti consultabili ma privi di presunzione di conformità: ISO/IEC 42001 (gestione dell'AI), ISO/IEC 23894 (rischio), ISO/IEC TR 24027 (bias), ISO/IEC TR 29119-11 (test di sistemi AI).

## 4. Soluzioni adottate

In assenza di norme armonizzate per i requisiti tecnici, l'Allegato IV, punto 7, chiede di descrivere le soluzioni scelte.

| Requisito | Soluzione adottata |
| --- | --- |
| Rischio | Registro con gravità × probabilità, ogni rischio collegato a un'evidenza |
| Dati | Analisi di rappresentatività e soglia minima di affidabilità per gruppo |
| Accuratezza | Confronto con il modello che dice sempre "no" e variabilità su cinque divisioni |
| Equità | Recall e selection rate per gruppo, con soglie fissate prima dei test e intervalli di incertezza |
| Robustezza | Curve di degrado, test metamorfici, casi limite |

---

[← 10 Monitoraggio post-market](10_monitoraggio_post_market.md) · [Indice](00_matrice_tracciabilita.md) · [12 Dichiarazione UE di conformità →](12_dichiarazione_conformita.md)
