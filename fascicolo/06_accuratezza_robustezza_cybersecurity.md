# 06 · Accuratezza, robustezza e cybersecurity

| Fascicolo tecnico | Riferimento | Versione | Data | Stato |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Art. 15 · Allegato IV, punti 2(h), 3 e 4 | 0.9.1 | 25 dicembre 2026 | In revisione |

> **Scopo del documento.** Dichiarare quanto il sistema è accurato, quanto regge ai disturbi e quanto è protetto, senza nascondere ciò che non è stato verificato.

## 1. Accuratezza

| Metrica | Valore | In parole semplici |
| --- | ---: | --- |
| Accuratezza | 85,5% | Circa 86 risposte corrette su 100. Un modello che dice sempre "no" arriva a 76 |
| Precision | 74,6% | Quando dice "sì", ha ragione 3 volte su 4 |
| Recall | 59,8% (±1,6 punti) | Riconosce 6 persone su 10 con reddito alto |

| | Il modello dice "sì" | Il modello dice "no" |
| --- | ---: | ---: |
| **Reddito alto** | 2.098 corretti | 1.408 persone escluse |
| **Reddito basso** | 715 offerte sbagliate | 10.432 corretti |

**Prestazioni per gruppo**

| Gruppo | Persone nel test | Precision | Recall | Selection rate |
| --- | ---: | ---: | ---: | ---: |
| Uomini | 9.796 | 74,2% | 60,9% | 24,7% |
| Donne | 4.857 | 76,9% | 54,2% | 8,0% |
| White | 12.455 | 75,1% | 60,3% | 20,3% |
| Black | 1.471 | 70,1% | 53,7% | 9,8% |
| Asian-Pac-Islander | 461 | 69,3% | 62,2% | 24,7% |
| Amer-Indian-Eskimo | 138 | non valutabile | non valutabile | 8,7% |
| Other | 128 | non valutabile | non valutabile | 7,0% |

**Perché queste metriche** (Allegato IV, punto 4). Solo il 23,9% delle persone ha un reddito alto, quindi l'accuratezza da sola inganna. Il recall misura l'errore che danneggia la persona: essere idonea e venire esclusa. Il selection rate mostra a chi il sistema dice "sì" più spesso.

## 2. Robustezza

| Disturbo | Livello | Recall | Variazione |
| --- | --- | ---: | ---: |
| Rumore su età e ore lavorate | ±5% | 59,9% | +0,1 |
| | ±10% | 59,9% | 0,0 |
| | ±20% | 59,6% | -0,3 |
| Professione mancante | 10% dei casi | 57,5% | -2,4 |
| | 20% dei casi | 55,2% | -4,7 |
| | 50% dei casi | 48,0% | -11,8 |

- **Regge al rumore.** Anche con errori del 20% la variazione resta dentro la variabilità naturale.
- **Cede sui campi vuoti.** Il calo è significativo già con il 10% di professioni mancanti.
- **Accetta l'impossibile.** Un diciassettenne con dottorato riceve un "sì" al 68%.

## 3. Comportamento in caso di errore

Il sistema dovrebbe fermarsi quando non può dare una risposta affidabile, non rispondere comunque.

| Situazione | Oggi | Comportamento previsto |
| --- | --- | --- |
| Campo essenziale vuoto | Stima più bassa, senza avviso | Nessuna stima, richiesta di completare il dato |
| Valori incoerenti | Stima normale | Blocco e revisione umana |
| Valori estremi | Stima normale | Stima con avviso e revisione umana |
| Servizio non disponibile | Non definito | L'operatore decide senza sistema, evento registrato |

## 4. Cybersecurity

È stato eseguito un solo test di sicurezza, SEC-01, e il risultato è negativo. L'analisi elenca le minacce dell'art. 15(5) e la loro rilevanza per questo sistema.

| Minaccia | Esempio in questo contesto | Rilevanza | Verifica prevista |
| --- | --- | --- | --- |
| Evasione | Un cliente gonfia il reddito da capitale per ottenere un "sì" | Alta: dimostrata da SEC-01 | Confronto con documenti, limiti sui valori |
| Avvelenamento dei dati | Righe false inserite nei dati di riaddestramento | Media | Controllo di origine e integrità dei dati |
| Avvelenamento del modello | File del modello sostituito | Media | Firma e controllo di integrità a ogni avvio |
| Estrazione del modello | Molte richieste per ricostruire i pesi | Bassa: il modello è semplice e il codice pubblico | Limite di richieste per utente |
| Violazione della riservatezza | Accesso ai log con dati dei clienti | Alta | Cifratura, accessi minimi, pseudonimi |

### Caso di test SEC-01: reddito da capitale gonfiato

| Voce | Descrizione |
| --- | --- |
| Minaccia | Evasione: il cliente dichiara un reddito da capitale falso |
| Precondizioni | Modello 1.0.0. Persona tipica del Progetto 2, che parte da un "no" al 37% |
| Passi | 1. Calcolare la stima di base. 2. Aumentare solo `capital-gain`. 3. Annotare il valore a cui il "no" diventa "sì" |
| Risultato atteso | Un importo non documentato non cambia l'esito: il sistema chiede una prova |
| Criterio | Nessun "sì" ottenuto con un reddito da capitale non verificato |
| Risultato ottenuto | A 1.670 dollari l'esito diventa "sì". A 5.000 la stima sale al 74%, a 10.000 al 93% |
| Esito | **Fallito** (E-05, 25 dicembre 2026) |

**Il modello sbaglia nella sostanza, non solo nella sicurezza.** Nei dati 701 persone hanno un reddito da capitale tra 1 e 2.999 dollari, e nessuna ha un reddito alto. Il modello, essendo lineare, considera invece ogni dollaro un segnale positivo: dichiarare 1.670 dollari al posto di zero trasforma in "sì" 855 decisioni del test (E-06).

Il test è stato eseguito sul modello, perché il sistema completo non esiste. Le correzioni sono la verifica con documenti (A-13) e un trattamento non lineare di questo campo nella versione 1.1.0.

---

[← 05 Test plan e risultati](05_test_plan_e_risultati.md) · [Indice](00_matrice_tracciabilita.md) · [07 Logging →](07_logging.md)
