---
title: "Panoramica"
description: "Che cosa fa l'integrazione Scalable Capital per Home Assistant, a chi serve, e l'avvio rapido."
---

Dare un'occhiata al portafoglio di solito significa aprire l'app del broker. Questa integrazione porta un portafoglio broker di Scalable Capital anche in Home Assistant, disposto come lo dispone la web app di Scalable: la panoramica con il suo saldo, ogni posizione con quanto è costata e quanto ha reso, la watchlist, gli avvisi di prezzo e le transazioni - e accanto al broker il conto deposito, i depositi vincolati e la linea di credito su titoli.

Legge tramite **Scalable MCP**, la connessione che Scalable offre agli assistenti IA - Scalable non pubblica altre interfacce per software che non sia la sua app. Home Assistant ha già a bordo ciò che serve per parlarle, quindi non c'è nessun add-on e nessun programma in più da installare.

Motivi tipici per usarla:

- **Vedere il portafoglio su una dashboard.** La [scheda Scalable](card/) arriva con l'integrazione e si legge come la web app di Scalable: le stesse sezioni, lo stesso selettore del periodo, una pagina per ogni titolo e per ogni ordine. Niente da scaricare e nessuna risorsa da registrare.
- **Tenerlo d'occhio in una riga.** La [scheda Scalable Ticker](ticker-card/) fa scorrere le posizioni e la watchlist come nastro scorrevole, riga compatta o carosello, e apre la pagina di un titolo in una finestra.
- **Sapere quanto ha reso una posizione.** Valore, valore d'acquisto, prezzo medio e rendimento non realizzato per ogni posizione - una cifra che Scalable da sola non comunica e che l'integrazione calcola dalle transazioni.
- **Vedere anche i risparmi e il credito.** Il conto deposito, ogni deposito vincolato e la linea di credito, come sensori e come pagine della scheda, a un menu a tendina di distanza dal broker. Anche un portafoglio Scalable Wealth.
- **Seguire la watchlist e gli avvisi di prezzo** senza aprire l'app: un prezzo e la variazione di oggi per ogni voce, e quanto manca ancora a ciascun avviso rispetto al prezzo attuale.
- **Usare le cifre ovunque.** Ogni valore è un normale sensore, quindi grafici della cronologia, statistiche, template e automazioni funzionano come con qualsiasi altro sensore.
- **Tenere tutto distinto per prodotto e per tipo.** Il broker, il conto deposito, i depositi vincolati e la linea di credito hanno ciascuno un gruppo nella pagina dell'integrazione; ogni tipo di titolo - azioni, ETF, … - ne ha uno accanto a quello del broker, e un valore tutto suo.
- **Guardare, niente di più.** Legge soltanto - vedi [Sola lettura](reading-only/) per sapere su che cosa si basa.

**Domande, commenti, o semplice curiosità di vedere che cosa ne fanno gli altri?** Partecipa alla discussione nel [thread della Home Assistant Community](https://community.home-assistant.io/t/scalable-capital-bring-your-broker-depot-into-home-assistant/1027344).

## Avvio rapido

1. Nella versione **web** di Scalable, attiva **Scalable MCP** ([Prima di iniziare](scalable-mcp/)).
2. **Installa** tramite [Marketplace (HACS)](installation/#marketplace-hacs) o [manualmente](installation/#manuale), poi riavvia Home Assistant.
3. **Impostazioni → Dispositivi e servizi → Aggiungi integrazione**, cerca "Scalable Capital", dai un nome alla voce e accedi a Scalable ([Configurazione](setup/)).
4. Mettila su una dashboard: **Aggiungi scheda → Scalable Capital** ti dà la [scheda che arriva con l'integrazione](card/), **Scalable Capital Ticker** il suo [ticker](ticker-card/). Oppure usa i [sensori](entities/) in qualsiasi scheda tu voglia.

La configurazione è tutta qui. Le altre pagine approfondiscono le singole parti.
