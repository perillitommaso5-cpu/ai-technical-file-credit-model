# 05 · Test plan e risultati

| Fascicolo tecnico | Riferimento | Versione | Data | Stato |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Artt. 9(6)-(8) e 15 · Allegato IV, punto 2(g) | 0.9.1 | 25 dicembre 2026 | In revisione |

> **Scopo del documento.** Riassumere cosa è stato testato, con quali criteri e con quale esito. Dati e analisi completi sono nei report E-01 ed E-03.

## 1. Ambito

| Campagna | Domanda | Data del report | Esito |
| --- | --- | --- | --- |
| Audit di fairness | Il modello tratta allo stesso modo gruppi diversi? | 8 novembre 2026 | **Non approvato** |
| Test di robustezza | Il modello resta affidabile con dati imperfetti? | 21 novembre 2026 | **Non approvato** |

## 2. Regole

- I criteri sono stati fissati **prima** di vedere i risultati, come richiede l'art. 9(8).
- I test usano 14.653 persone mai viste in addestramento.
- Un gruppo è valutabile solo con almeno 100 persone nel test, di cui almeno 30 con reddito alto.
- Una variazione di recall sotto ±1,6 punti non è significativa: è la variabilità naturale misurata su cinque divisioni dei dati.

## 3. Risultati

| ID | Criterio | Soglia | Risultato | Esito |
| --- | --- | --- | --- | --- |
| T-01 | Accuratezza complessiva | almeno 80% | 85,5% | **Superato** |
| T-02 | Recall complessivo | almeno 60% | 59,8% | **Fallito** |
| T-03 | Differenza di recall per sesso | massimo 5 punti | 6,6 punti | **Fallito** |
| T-04 | Differenza di recall per etnia, gruppi affidabili | massimo 5 punti | 8,5 punti | **Fallito** |
| T-05 | Rapporto di selection rate per sesso | almeno 0,80 | 0,32 | **Fallito** |
| T-06 | Rapporto di selection rate per etnia, gruppi affidabili | almeno 0,80 | 0,40 | **Fallito** |
| T-07 | Affidabilità dei gruppi | 100 persone, 30 positivi | 5 gruppi su 7 valutabili | **Parziale** |
| T-08 | Rumore ±5% su età e ore | calo massimo 2 punti | +0,1 punti | **Superato** |
| T-09 | Professione mancante nel 20% dei casi | calo massimo 3 punti | -4,7 punti | **Fallito** |
| T-10 | Indifferenza: 1 ora in più | massimo 1% di decisioni cambiate | 0,38% | **Superato** |
| T-11 | Monotonia: +5.000 dollari di capitale | 0 violazioni | 0 violazioni | **Superato** |
| T-12 | Controfattuale Husband / Wife | massimo 1% di decisioni cambiate | 11,3% e 12,6% | **Fallito** |
| T-13 | Casi limite | nessun caso incoerente accettato | 4 risposte su 8 non sensate | **Fallito** |

**Totale: 4 superati, 8 falliti, 1 parziale.** T-02 fallisce per 0,2 punti, meno della variabilità naturale: da solo sarebbe un risultato incerto. Il verdetto non dipende da questo criterio, perché gli altri fallimenti restano.

**Come leggere T-05 e T-06.** Il rapporto di selection rate è un segnale d'allarme, non una prova: la quota di redditi alti è già diversa nei dati (0,36 per sesso, 0,45 per etnia). Il criterio decisivo per l'equità è il recall.

## 4. Controlli esplorativi (E-06)

Sono stati eseguiti dopo le campagne, durante la review del fascicolo. Non hanno soglie e non modificano gli esiti: servono a capire quanto sono solidi e cosa è sfuggito.

| Domanda | Risultato | Conseguenza |
| --- | --- | --- |
| Il divario per sesso è reale? | 8,3 punti su tutti i dati, intervallo da 5,8 a 10,7 | T-03 confermato |
| Il divario per etnia è reale? | Nel solo test White-Black non si distingue dal caso (da -0,4 a 14,2). Su tutti i dati è di 8,6 punti, da 4,4 a 12,9 | T-04 confermato, con più dati |
| L'età conta? | Recall 50,1% tra 25 e 34 anni, 62,3% tra 45 e 54 | Nuovo rischio R-14 |
| Le combinazioni di gruppi contano? | Donne nere 50,8%, uomini bianchi 61,4% | Svantaggio presente, solo 132 casi positivi |
| `fnlwgt` pesa? | Toglierlo cambia lo 0,67% delle decisioni | Difetto di progetto, effetto piccolo |

"Tutti i dati" indica una validazione incrociata in 5 parti: ogni persona è valutata da un modello che non l'ha mai vista.

## 5. Decisione

**Rilascio non approvato.** Secondo le regole fissate prima dei test basta un criterio complessivo non rispettato (T-02) per negare l'approvazione della fairness, e un disturbo realistico non superato (T-09) per negare quella della robustezza.

## 6. Cosa non è stato testato

| Area | Perché conta |
| --- | --- |
| Età e combinazioni di gruppi con un criterio di accettazione | Finora solo esplorate, senza soglia |
| Controfattuale su `marital-status` e altri valori di `relationship` | La causa dello svantaggio delle donne non è ancora spiegata |
| Campi vuoti diversi da `occupation` | L'effetto potrebbe ripetersi altrove |
| Attacchi al modello, tranne SEC-01 | Richiesto dall'art. 15(5) |
| Uso da parte di operatori reali | La sorveglianza umana è solo progettata |

**Priorità: l'età.** È uno dei divari più ampi trovati (12,3 punti), riguarda un gruppo numeroso (2.115 persone con reddito alto tra 25 e 34 anni) ed era sfuggito a entrambe le campagne (R-14). Va fissato un criterio prima del prossimo retest.

## 7. Regole per il retest

1. Ogni nuova versione ripete **tutti** i test da T-01 a T-13, non solo quelli falliti.
2. Le soglie non si modificano dopo aver visto i risultati. Se una soglia è sbagliata, si cambia prima del test e si registra il motivo nel documento 11.
3. Un solo criterio fallito blocca il rilascio. È una regola più severa di quella dei report, che ammettevano un'approvazione con condizioni: è stata scelta perché i difetti noti sono già numerosi.
4. Ogni divario tra gruppi si riporta con il suo intervallo di incertezza, calcolato con validazione incrociata.

## 8. Firma dei rapporti di prova

L'Allegato IV, punto 2(g), chiede rapporti di prova datati e firmati dalle persone responsabili.

| Rapporto | Responsabile | Ruolo nella simulazione | Data | Firma |
| --- | --- | --- | --- | --- |
| E-01 | Tommaso Perilli | QA Lead | 8 novembre 2026 | Simulata |
| E-03 | Tommaso Perilli | QA Lead | 21 novembre 2026 | Simulata |

---

[← 04 Gestione del rischio](04_gestione_rischio.md) · [Indice](00_matrice_tracciabilita.md) · [06 Accuratezza, robustezza e cybersecurity →](06_accuratezza_robustezza_cybersecurity.md)
