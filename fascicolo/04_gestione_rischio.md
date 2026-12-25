# 04 · Gestione del rischio

| Fascicolo tecnico | Riferimento | Versione | Data | Stato |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Art. 9 · Allegato IV, punto 5 | 0.9.1 | 25 dicembre 2026 | In revisione |

> **Scopo del documento.** Elencare i rischi per le persone, valutarli con un metodo dichiarato, assegnare una misura a ciascuno e dire quale rischio resta.

## 1. Processo

```mermaid
flowchart LR
    A["Individuare"] --> B["Valutare"]
    B --> C["Ridurre"]
    C --> D["Verificare<br/>con un test"]
    D --> E{"Rischio residuo<br/>accettabile?"}
    E -- "No" --> C
    E -- "Sì" --> F["Monitorare<br/>dopo il rilascio"]
    F -- "Nuovi dati" --> A
    classDef base fill:#E8F0F7,stroke:#1F4E79,color:#12304A
    class A,B,C,D,E,F base
```

Il processo è continuo: riparte a ogni nuova versione, a ogni allarme del monitoraggio e a ogni reclamo fondato.

## 2. Metodo di valutazione

Livello = gravità × probabilità.

| Punteggio | Gravità per la persona | Probabilità |
| :---: | --- | --- |
| 1 | Disagio lieve e reversibile | Improbabile |
| 2 | Perdita di un'opportunità, rimediabile | Possibile |
| 3 | Discriminazione o danno economico rilevante | Osservata nei test o certa |

| Livello | Punteggio | Regola |
| --- | :---: | --- |
| **Alto** | 9 | Blocca il rilascio |
| **Medio** | da 4 a 6 | Richiede una misura prima del rilascio |
| **Basso** | da 1 a 3 | Accettabile con monitoraggio |

## 3. Registro dei rischi

| ID | Rischio | Chi colpisce | Evidenza | G | P | Livello |
| --- | --- | --- | --- | :---: | :---: | --- |
| R-01 | Donne con reddito alto riconosciute meno spesso | Donne | Recall 54,2% contro 60,9% (T-03). Su tutti i dati il divario è di 8,3 punti (E-06) | 3 | 3 | **Alto** |
| R-02 | Persone nere con reddito alto riconosciute meno spesso | Gruppo Black | Recall 53,7% contro 60,3% White e 62,2% Asian-Pac-Islander (T-04). Su tutti i dati: 8,6 e 12,5 punti (E-06) | 3 | 3 | **Alto** |
| R-03 | Possibile svantaggio non misurabile in gruppi piccoli | Amer-Indian-Eskimo, Other | Solo 21 e 14 casi positivi nel test (T-07) | 3 | 2 | **Medio** |
| R-04 | Campo professione vuoto letto come segnale negativo | Chi non compila il campo | Probabilità dal 37% al 19%, recall -4,7 punti (T-09, T-13). Causa verificata (E-05) | 3 | 3 | **Alto** |
| R-05 | Il ruolo familiare cambia la decisione | Persone sposate | 11,3% e 12,6% di decisioni cambiate (T-12) | 3 | 3 | **Alto** |
| R-06 | Input estremi o impossibili accettati senza avviso | Chiunque, per un errore di inserimento | 17 anni con dottorato: 68%, "sì" (T-13) | 2 | 2 | **Medio** |
| R-07 | Persone con reddito alto escluse | Clienti idonei | 1.408 falsi negativi, 4 su 10 (T-02) | 2 | 3 | **Medio** |
| R-08 | Offerta a chi potrebbe non sostenerla | Clienti con reddito basso | 715 falsi positivi, 1 "sì" su 4 | 2 | 3 | **Medio** |
| R-09 | Dati non rappresentativi del contesto d'uso | Tutti i clienti | Censimento USA del 1994 | 3 | 3 | **Alto** |
| R-10 | L'operatore si affida al sistema senza valutare | Tutti i clienti | Rischio noto (art. 14(4)(b)), non misurato | 3 | 2 | **Medio** |
| R-11 | Prestazioni che peggiorano nel tempo (drift) | Tutti i clienti | Atteso, non misurato | 2 | 2 | **Medio** |
| R-12 | Manipolazione o furto del modello | Clienti e banca | Con 1.670 dollari dichiarati un "no" diventa "sì" (SEC-01) | 3 | 2 | **Medio** |
| R-13 | Input senza significato per il cliente (`fnlwgt`) | Tutti i clienti | Presente tra le 12 colonne. Effetto piccolo: toglierlo cambia lo 0,67% delle decisioni (E-06) | 2 | 3 | **Medio** |
| R-14 | Giovani adulti con reddito alto riconosciuti meno spesso | Persone tra 25 e 34 anni | Recall 50,1% contro 62,3% tra 45 e 54 anni (E-06) | 3 | 3 | **Alto** |

**Il punteggio più discutibile è quello di R-07.** Essere esclusi da un'offerta è grave per la singola persona, ma rimediabile: può chiedere il prestito comunque o rivolgersi altrove. Per questo la gravità è 2 e non 3. Quando l'esclusione colpisce di più un gruppo diventa discriminazione, ed è valutata a parte con gravità 3 in R-01 e R-02.

**Per R-12 la probabilità resta 2.** Il punto debole è dimostrato (SEC-01), ma non ci sono dati su quanti clienti proverebbero a sfruttarlo.

## 4. Piano di azione

| ID | Azione | Rischi | Dove si interviene | Priorità | Si chiude quando |
| --- | --- | --- | --- | --- | --- |
| A-01 | Raccogliere dati recenti ed europei, con gruppi meglio rappresentati, e riaddestrare | R-01, R-02, R-03, R-09 | Modello | Alta | Ogni gruppo ha almeno 100 persone e 30 casi positivi nel test |
| A-02 | Riprogettare insieme `relationship` e `marital-status`. Non basta rimuoverle | R-01, R-05 | Modello | Alta | T-02, T-03 e T-12 superati insieme |
| A-03 | Applicare tecniche di mitigazione dei bias | R-01, R-02 | Modello | Alta | T-03, T-04, T-05 e T-06 superati |
| A-04 | Eliminare `fnlwgt` dagli input e ripetere tutti i test | R-13 | Modello | Alta | Colonna assente, test rieseguiti |
| A-05 | Bloccare la valutazione se manca un campo essenziale | R-04 | Sistema | Alta | T-09 superato e nessuna stima con professione vuota |
| A-06 | Verificare la causa dell'effetto dei campi vuoti | R-04 | Modello | Alta | **Chiusa il 25 dicembre 2026**: causa confermata (E-05) |
| A-07 | Controllare la coerenza degli input e bloccare i minorenni | R-06 | Sistema | Alta | T-13 superato |
| A-08 | Segnalare i valori estremi e mandarli a revisione umana | R-06 | Sistema | Media | Avviso visibile oltre 80 anni o 80 ore |
| A-09 | Rivedere la soglia di decisione, solo dopo A-02 e A-03 | R-07, R-08 | Modello | Media | T-02 superato senza peggiorare T-03 |
| A-10 | Revisione umana dei "no" vicini alla soglia | R-07, R-10 | Sistema | Media | Controllo C-03 attivo |
| A-11 | Definire un criterio per l'età, poi mitigare il divario e analizzare le combinazioni di gruppi | R-01, R-02, R-14 | Modello | Alta | Criterio fissato prima del retest e superato |
| A-12 | Realizzare log e monitoraggio | R-10, R-11 | Sistema | Alta | Documenti 07 e 10 realizzati e testati |
| A-13 | Verificare con documenti i redditi da capitale ed eseguire gli altri test di sicurezza | R-12 | Sistema | Media | SEC-01 superato, altri esiti nel documento 06 |
| A-14 | Formare gli operatori | R-10 | Organizzazione | Media | Formazione svolta e registrata |

**Le azioni non sono indipendenti.** I controlli E-06 mostrano due conflitti da gestire:

- **Abbassare la soglia aiuta il recall ma peggiora l'equità.** Al 40% il recall sale al 69,3%, ma il divario tra uomini e donne passa da 6,6 a 9,4 punti.
- **Togliere `relationship` risolve il controfattuale ma peggiora l'equità.** Il divario sale a 15,1 punti.

Per questo ogni azione si chiude solo con il retest completo, mai con il singolo test che voleva correggere.

## 5. Rischio residuo

**Valutazione complessiva: non accettabile.** Sei rischi sono di livello alto e nessuna misura che li riduca è stata ancora realizzata: l'unica azione chiusa, A-06, ha chiarito una causa. Oggi il rischio residuo coincide quindi con quello iniziale.

Anche dopo le azioni una parte del rischio resterà:

- nessun modello riconosce tutte le persone idonee;
- le differenze tra gruppi possono scendere sotto la soglia, non sparire;
- un operatore può sempre fidarsi troppo del sistema.

**Condizioni per accettare il rischio residuo.** Tutte e quattro sono necessarie:

1. nessun rischio di livello alto e ogni rischio medio con una misura realizzata e verificata;
2. test da T-01 a T-13 superati su dati recenti ed europei, con tutti i gruppi valutabili;
3. controlli da C-01 a C-06 provati con operatori reali;
4. approvazione scritta della direzione del fornitore, su proposta del QA Lead e con il parere di chi si occupa di conformità e protezione dei dati.

Il QA Lead propone, ma non decide da solo: chi testa il sistema non deve essere anche l'unico ad accettarne i rischi.

---

[← 03 Progettazione del modello](03_progettazione_modello.md) · [Indice](00_matrice_tracciabilita.md) · [05 Test plan e risultati →](05_test_plan_e_risultati.md)
