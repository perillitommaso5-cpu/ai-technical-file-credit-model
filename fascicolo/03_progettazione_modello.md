# 03 · Progettazione del modello

| Fascicolo tecnico | Riferimento | Versione | Data | Stato |
| --- | --- | --- | --- | --- |
| SRP-CREDITO 1.0.0 | Allegato IV, punto 2(a)-(c) | 0.9.1 | 25 dicembre 2026 | In revisione |

> **Scopo del documento.** Spiegare com'è fatto il modello, quali scelte sono state prese e perché, così che un'altra persona possa ricostruirlo e ottenere gli stessi risultati.

## 1. Architettura

```mermaid
flowchart LR
    A["Dati del cliente<br/>12 campi"] --> B["Controlli<br/>sugli input"]
    B --> C["Modello<br/>preparazione dati e<br/>regressione logistica"]
    C --> D["Stima<br/>probabilità e<br/>soglia al 50%"]
    D --> E["Decisione<br/>dell'operatore"]
    classDef fatto fill:#E8F0F7,stroke:#1F4E79,color:#12304A
    classDef futuro fill:#FFFFFF,stroke:#8A97A6,color:#44505C,stroke-dasharray:4 3
    class A,C,D fatto
    class B,E futuro
```

I blocchi con bordo tratteggiato fanno parte del sistema previsto, ma oggi non esistono.

## 2. Scelte di progetto

| Scelta | Motivo | Conseguenza accettata |
| --- | --- | --- |
| Regressione logistica | Semplice e spiegabile: ogni caratteristica ha un peso leggibile | Non coglie relazioni non lineari. A 90 anni la probabilità continua a salire |
| Esclusione di `sex` e `race` | Evitare l'uso diretto di attributi protetti | Non basta a garantire equità (T-03, T-04) |
| Soglia di decisione al 50% | Valore predefinito dello strumento | Mai ottimizzata. Incide su chi viene escluso |
| Divisione 70/30 con seme fisso | Risultati ripetibili | Una sola divisione. La variabilità è stata stimata a parte (±1,6 punti) |

## 3. Caratteristiche in ingresso

| Gruppo | Campi | Osservazioni |
| --- | --- | --- |
| Persona | `age`, `marital-status`, `relationship`, `native-country` | Possibili proxy di attributi protetti |
| Istruzione | `education`, `education-num` | Stessa informazione in due forme |
| Lavoro | `workclass`, `occupation`, `hours-per-week` | Campi vuoti in `workclass` e `occupation` |
| Capitale | `capital-gain`, `capital-loss` | Un solo valore estremo porta la probabilità al 100% |
| Tecnico | `fnlwgt` | Da eliminare: non riguarda la persona (R-13) |

L'età è un input diretto e produce uno dei divari più ampi tra quelli misurati (R-14). Nessuna delle due campagne di test l'aveva esaminata.

## 4. Riferimento di confronto

Un modello che risponde sempre "no" avrebbe un'accuratezza di circa il 76%, perché il 76% delle persone non ha un reddito alto. Il modello arriva all'85,5%: il guadagno reale è di circa 10 punti. Senza questo confronto, l'85,5% sembrerebbe un risultato migliore di quello che è.

## 5. Riproducibilità

La ricostruzione del modello nel Progetto 2 ha dato la stessa accuratezza (85,5%) e lo stesso recall (59,8%) del Progetto 1. Codice e risultati sono pubblici (E-02, E-04).

Il 25 dicembre 2026 il modello è stato ricostruito una terza volta, in un ambiente diverso da Colab e con versioni registrate (E-05). La matrice di confusione è identica: 2.098, 715, 1.408 e 10.432.

| Componente | Versione nella verifica E-05 |
| --- | --- |
| Python | 3.13.18 |
| scikit-learn | 1.9.1 |
| pandas | 3.0.5 |
| NumPy | 2.5.3 |

**Limite.** Le versioni usate in Colab a novembre non erano state registrate. Dalla prossima versione del modello vanno salvate insieme ai risultati. La verifica usa una copia pubblica dello stesso dataset, riportata all'ordine originale delle righe.

---

[← 02 Dati e data governance](02_dati_e_governance.md) · [Indice](00_matrice_tracciabilita.md) · [04 Gestione del rischio →](04_gestione_rischio.md)
