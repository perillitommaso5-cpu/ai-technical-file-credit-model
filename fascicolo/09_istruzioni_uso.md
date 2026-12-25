# 09 · Istruzioni per l'uso

| Fascicolo tecnico | Riferimento | Versione | Data | Stato |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Art. 13 · Allegato IV, punto 1(h) | 0.9.1 | 25 dicembre 2026 | In revisione |

> **Scopo del documento.** Dare alla banca le informazioni per usare il sistema correttamente. È scritto per chi lavora allo sportello o nell'ufficio crediti, non per chi sviluppa.

## 1. Cosa fa il sistema

Stima se un cliente privato ha un reddito annuo superiore a 50.000 dollari e mostra una probabilità. Serve a orientare la scelta di chi contattare per un'offerta di prestito personale. **La decisione è sempre vostra.**

## 2. Quando usarlo e quando no

| Usatelo per | Non usatelo per |
| --- | --- |
| Clienti privati adulti | Imprese o attività professionali |
| Pratiche con tutti i dati essenziali compilati | Rifiutare un cliente in automatico |
| Un primo orientamento, da confermare | Stabilire importo, tasso o garanzie |

## 3. Quanto è affidabile

- Su 100 persone, il sistema ne classifica correttamente circa 86.
- Quando dice "sì", sbaglia circa una volta su 4.
- **Su 10 persone con reddito alto, ne riconosce solo 6.** Un "no" non significa che il cliente non sia idoneo.

**È meno affidabile per alcune persone.** A parità di reddito alto, riconosce meno spesso le donne (54 su 100, contro 61 uomini), le persone nere (54 su 100, contro 60 bianche) e chi ha tra 25 e 34 anni (50 su 100, contro 62 tra 45 e 54). Per i gruppi Amer-Indian-Eskimo e Other non ci sono dati sufficienti per esprimersi.

> [!WARNING]
> Il sistema è stato addestrato con dati statunitensi del 1994. Non è approvato per l'uso con clienti reali.

## 4. Dati da inserire

| Regola | Motivo |
| --- | --- |
| Compilate sempre la professione | Se manca, la stima scende anche se il cliente non è cambiato |
| Controllate età e ore lavorate | Oltre 80 anni o 80 ore a settimana la stima non è attendibile |
| Verificate i redditi da capitale | Questo solo dato può portare la stima al 100% |

## 5. Come leggere il risultato

| Probabilità | Cosa fare |
| --- | --- |
| Sotto 40% | Valutazione ordinaria. Controllate che i dati siano completi |
| Da 40% a 60% | Caso incerto. Serve una valutazione approfondita |
| Sopra 60% | Valutazione ordinaria. Verificate il reddito con i documenti |

## 6. I vostri obblighi

Chi usa un sistema ad alto rischio ha obblighi propri. I principali sono:

- affidare la sorveglianza a persone formate e con l'autorità di intervenire (art. 26(2));
- conservare i log sotto il vostro controllo per almeno sei mesi (art. 26(6));
- informare il cliente che viene usato un sistema ad alto rischio (art. 26(11));
- sospendere l'uso e avvisare fornitore e autorità se emerge un rischio (art. 26(5));
- valutare l'impatto sui diritti fondamentali prima dell'uso (art. 27);
- spiegare il ruolo del sistema al cliente che ritiene di aver subito un danno rilevante e lo chiede (art. 86).

## 7. Problemi e assistenza

Se il sistema dà risposte anomale, sospendetelo e proseguite con la procedura manuale. Segnalate al fornitore il codice della richiesta, cosa vi aspettavate e cosa è successo.

| Voce | Valore |
| --- | --- |
| Contatto | Simulato: `qualita@fornitore.example` |
| Versione descritta | 1.0.0 |
| Manutenzione | Riesame trimestrale, retest completo a ogni nuova versione |

## 8. Prova di comprensione

**Non ancora eseguita.** Prima dell'uso, tre persone che non lavorano nell'informatica leggono questo documento e rispondono a tre domande.

| Domanda | Risposta corretta |
| --- | --- |
| Il sistema dice "no". Il cliente è escluso? | No. La decisione è dell'operatore e il sistema non riconosce 4 persone idonee su 10 |
| Manca la professione. Cosa fate? | Si completa il dato prima di guardare la stima |
| Il sistema dice "sì" al 90%. Il reddito è provato? | No. È una previsione, va verificata con i documenti |

Se una persona sbaglia una risposta, il testo va corretto e la prova ripetuta.

---

[← 08 Sorveglianza umana](08_sorveglianza_umana.md) · [Indice](00_matrice_tracciabilita.md) · [10 Monitoraggio post-market →](10_monitoraggio_post_market.md)
