---
title: "Opzioni"
description: "L'intervallo di aggiornamento, la rimozione di ciò che Scalable non elenca più, il nuovo accesso e gli ID dei conti deposito overnight."
---

L'ingranaggio nella pagina dell'integrazione:

- **Impostazioni** - l'intervallo di aggiornamento in minuti, da 5 a 1440, 15 per impostazione predefinita; e **Rimuovi ciò che Scalable non elenca più**. Se attivato, una posizione venduta, una voce tolta dalla watchlist, un avviso di prezzo eliminato e un prodotto di risparmio che non c'è più - un deposito vincolato giunto a scadenza, un conto deposito o una linea di credito chiusi - vengono rimossi da Home Assistant al prossimo aggiornamento - dispositivi, entità, la cronologia registrata per loro e le loro statistiche a lungo termine. Se disattivato, che è l'impostazione predefinita, restano e risultano *non disponibili*.
- **Accedi di nuovo a Scalable** - per esempio dopo aver cambiato il livello di accesso in Scalable.

**ID dei conti deposito overnight.** Un tempo Scalable elencava i nomi dei suoi conti overnight ma si rifiutava di sceglierne uno. Dalla fine di ottobre 2026 sceglie da sola il conto personale e rifiuta gli altri - il conto junior di un figlio, per esempio - anche tramite il loro ID ("not accessible"). Gli ID scritti qui, separati da virgole, vengono interrogati a ogni aggiornamento come quelli trovati, e i loro conti arrivano da soli non appena Scalable li fornisce di nuovo. Un ID si trova nel log di debug dell'integrazione, da un rifiuto precedente.
