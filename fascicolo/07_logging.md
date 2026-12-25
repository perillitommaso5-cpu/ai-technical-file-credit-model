# 07 · Logging

| Fascicolo tecnico | Riferimento | Versione | Data | Stato |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Artt. 12 e 19 | 0.9.1 | 25 dicembre 2026 | In revisione |

> **Scopo del documento.** Definire cosa registra il sistema, così che una decisione si possa ricostruire anche mesi dopo. È una specifica: il logging non è ancora realizzato.

## 1. A cosa servono i log

L'art. 12(2) chiede che gli eventi registrati permettano tre cose.

| Finalità | Domanda a cui i log devono rispondere |
| --- | --- |
| Individuare situazioni di rischio | Quante stime sono partite da dati incompleti o anomali? |
| Monitorare dopo il rilascio | Il recall sta calando? Per quale gruppo? |
| Controllare l'uso da parte della banca | Gli operatori valutano davvero, o confermano sempre? |

## 2. Eventi registrati

| ID | Evento | Quando |
| --- | --- | --- |
| L-01 | Stima richiesta e restituita | A ogni valutazione |
| L-02 | Valutazione bloccata | Campo essenziale vuoto o dati incoerenti |
| L-03 | Avviso mostrato | Valore estremo o caso vicino alla soglia |
| L-04 | Decisione dell'operatore | A ogni pratica chiusa, con motivo se diversa dalla stima |
| L-05 | Cambio di versione o di soglia | A ogni rilascio o modifica |
| L-06 | Arresto o errore del sistema | Quando accade |

## 3. Struttura di un record

```json
{
  "event_id": "L-04",
  "timestamp": "2028-03-14T10:22:05Z",
  "request_id": "a81f3c52",
  "customer_ref": "pseudonimo-7f21",
  "model_version": "1.0.0",
  "input_snapshot_ref": "snap-a81f3c52",
  "missing_fields": [],
  "warnings": ["vicino_alla_soglia"],
  "score": 0.46,
  "threshold": 0.50,
  "system_output": "no",
  "operator_id": "op-118",
  "operator_decision": "si",
  "override_reason": "Reddito documentato con busta paga"
}
```

| Campo | Perché serve |
| --- | --- |
| `model_version`, `threshold` | La stessa persona può avere esiti diversi con versioni diverse |
| `input_snapshot_ref` | Ricostruire la stima senza copiare i dati personali nel log |
| `missing_fields`, `warnings` | Verificare R-04 e R-06 sul campo |
| `operator_decision`, `override_reason` | Misurare l'affidamento eccessivo al sistema (R-10) |

## 4. Conservazione e accesso

- **Durata minima.** Almeno sei mesi (art. 19(1)), salvo regole diverse. Le banche conservano i log secondo la normativa finanziaria applicabile (art. 19(2)).
- **Minimizzazione.** Nei log entrano solo pseudonimi. Sesso ed etnia non vengono mai registrati qui.
- **Integrità.** I record si aggiungono e non si modificano. Ogni accesso è a sua volta tracciato.

- **Scelta proposta: 24 mesi**, poi cancellazione automatica. Il periodo copre due cicli annuali di monitoraggio e lascia al cliente il tempo di reclamare. È quattro volte il minimo di legge, senza accumulare dati personali a tempo indefinito.
- **Eccezione.** I log di una pratica con reclamo aperto si conservano fino alla sua chiusura.
- **Da validare.** Prima dell'uso reale la durata va confermata dal responsabile della protezione dei dati della banca, che può essere tenuta a periodi diversi.

## 5. Criteri di accettazione

| ID | Verifica | Risultato atteso |
| --- | --- | --- |
| LT-01 | Eseguire 100 valutazioni | 100 eventi L-01, nessuno perso o duplicato |
| LT-02 | Inviare una richiesta senza professione | Evento L-02, nessuna stima prodotta |
| LT-03 | Ribaltare la stima senza indicare il motivo | Il sistema non chiude la pratica |
| LT-04 | Tentare di modificare un record | Operazione rifiutata e tracciata |
| LT-05 | Ricostruire una decisione a partire dal solo `request_id` | Stessi dati, stessa versione, stesso risultato |

---

[← 06 Accuratezza, robustezza e cybersecurity](06_accuratezza_robustezza_cybersecurity.md) · [Indice](00_matrice_tracciabilita.md) · [08 Sorveglianza umana →](08_sorveglianza_umana.md)
