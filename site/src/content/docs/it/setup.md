---
title: "Configurazione"
description: "Aggiungere l'integrazione: il nome della voce e l'accesso a Scalable."
---

**Impostazioni → Dispositivi e servizi → Aggiungi integrazione → Scalable Capital**

1. **Nome.** Viene proposto *Scalable*. Diventa il titolo della voce e l'inizio di ogni ID entità (`sensor.scalable_…`) e di ogni nome di dispositivo. Un secondo account Scalable ha bisogno di un nome proprio.
2. Inviando, questo Home Assistant viene registrato presso Scalable - un nome e un indirizzo di ritorno, niente che riguardi te.
3. **Accedi a Scalable.** Apri il link, accedi, conferma il secondo fattore e autorizza **Home Assistant**. Il browser arriva poi su una pagina che **non si carica**; il suo indirizzo inizia con `http://127.0.0.1:47861`. È previsto: Scalable lascia tornare un'applicazione solo al computer su cui gira il browser. Copia l'intero indirizzo dalla barra degli indirizzi e incollalo nel modulo. Funziona una sola volta e solo per pochi minuti.

Questo si fa una volta sola. Da lì in poi l'accesso viene rinnovato in background; quando Scalable lo termina, Home Assistant ti chiede di accedere di nuovo - in Impostazioni → Riparazioni - e la scheda lo segnala: l'ora dell'aggiornamento e il simbolo di aggiornamento diventano rossi finché non l'hai fatto, e le curve di Insights mostrano in grigio il tratto in cui non è stato letto nulla.

A un account con più di un portafoglio viene chiesto quale; ogni portafoglio è una voce a sé.
