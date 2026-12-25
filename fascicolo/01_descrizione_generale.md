# 01 · Descrizione generale

| Fascicolo tecnico | Riferimento | Versione | Data | Stato |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Allegato IV, punto 1 | 0.9.1 | 25 dicembre 2026 | In revisione |

> **Scopo del documento.** Dire cos'è il sistema, a cosa serve, chi lo usa e chi ne subisce gli effetti. Rischi, test e limiti dipendono tutti da questa descrizione.

## 1. Identificazione

| Voce | Descrizione |
| --- | --- |
| Nome | Stima del reddito per offerte di prestito |
| Codice | SRP-CREDITO |
| Versione | 1.0.0 |
| Tipo | Sistema di supporto alle decisioni basato su Machine Learning |
| Fornitore (provider) | Fornitore simulato. Tommaso Perilli ne interpreta il QA Lead |
| Utilizzatore (deployer) | Banca ipotetica |
| Forma di distribuzione | Prevista come servizio (API) integrato nel gestionale della banca. Oggi esiste solo il modello, eseguito in un notebook |

## 2. Scopo previsto

> Il sistema stima se un cliente privato ha un reddito annuo superiore a 50.000 dollari, per aiutare l'operatore della banca a decidere a chi proporre un'offerta di prestito personale. Il sistema non decide da solo: la decisione finale spetta all'operatore.

## 3. Persone coinvolte

| Ruolo | Chi è | Effetto del sistema |
| --- | --- | --- |
| Operatore | Dipendente della banca che valuta le offerte | Riceve stima, probabilità e avvisi |
| Cliente | Persona fisica valutata | Può ricevere o non ricevere un'offerta |
| Responsabile del credito | Supervisiona gli operatori | Riceve i dati di monitoraggio |

## 4. Classificazione del rischio

**Il sistema è classificato ad alto rischio** in base all'art. 6(2) e all'Allegato III, punto 5(b), che riguarda i sistemi destinati a valutare l'affidabilità creditizia delle persone fisiche.

- **Perché rientra.** La stima del reddito influenza l'accesso a un prestito. Il sistema non misura direttamente il merito creditizio, quindi l'inquadramento è una scelta prudente: in caso di dubbio si applica il regime più severo.
- **Perché le eccezioni non si applicano.** L'art. 6(3) esclude dall'alto rischio alcuni sistemi con compiti limitati, ma non quelli che effettuano profilazione di persone fisiche. Questo sistema la effettua.
- **Da quando valgono gli obblighi.** Dal 2 dicembre 2027 per i sistemi dell'Allegato III, dopo la modifica introdotta dal Regolamento (UE) 2026/1744.

## 5. Usi non ammessi e usi impropri prevedibili

| Uso | Perché è un problema | Contromisura |
| --- | --- | --- |
| Rifiuto automatico senza operatore | Elimina la sorveglianza umana (R-10) | C-04, documento 08 |
| Uso per fissare il tasso o l'importo | Il modello non è stato testato per questo | Divieto nelle istruzioni, documento 09 |
| Uso su minorenni | Il modello accetta anche un diciassettenne (T-13) | Blocco sotto i 18 anni (A-07) |
| Uso su imprese o liberi professionisti come aziende | I dati riguardano solo persone fisiche | Divieto nelle istruzioni |
| Ritoccare i dati finché il risultato diventa "sì" | Bastano piccoli cambiamenti per ribaltare l'esito (SEC-01) | Ogni stima registrata (L-01), controllo sulle richieste ripetute |
| Saltare i campi difficili per chiudere prima la pratica | Un campo vuoto abbassa la stima (R-04) | Nessuna stima se manca un campo essenziale (C-02) |
| Uso della stima come prova del reddito | È una previsione, sbagliata in circa 1 caso su 7 | Avviso nell'interfaccia (C-01) |

## 6. Requisiti tecnici e interfaccia

| Voce | Stato |
| --- | --- |
| Hardware | Nessun requisito speciale: il modello è leggero e non richiede GPU |
| Software | Python, pandas, scikit-learn. Le versioni sono nel documento 03 |
| Dati in ingresso | 12 campi per persona, elencati nel documento 03 |
| Risultato | Probabilità da 0% a 100% e indicazione "sì" o "no" con soglia al 50% |
| Interfaccia per l'operatore | Progettata nel documento 08, non realizzata |

---

[← 00 Matrice di tracciabilità](00_matrice_tracciabilita.md) · [02 Dati e data governance →](02_dati_e_governance.md)
