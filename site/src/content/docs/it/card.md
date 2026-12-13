---
title: "La scheda Scalable"
description: "La scheda che mostra il portafoglio come fa la web app di Scalable, e che cosa cambia rispetto alla web app."
---

![La panoramica della scheda Scalable: l'intestazione del broker con il suo piano, il valore totale con la variazione di oggi e una curva accanto, il saldo di liquidità con quanto è investibile, e le posizioni sotto Azioni ed ETF, ciascuna con il suo logo, una piccola curva, la variazione e il prezzo - Siemens Energy con un ordine aperto e la scintilla di Market Insights; accanto la watchlist, e una terza scheda sul conto deposito. Gli importi e i nomi delle altre posizioni sono sfocati](../../../assets/docs/scalable-card-overview.png)

La scheda dell'integrazione: il portafoglio come lo mostra la web app di Scalable, con le stesse sezioni - **Panoramica, Piani di accumulo, Avvisi di prezzo, Insights, Transazioni**. Dove il conto ha più del solo broker, un menu a tendina sotto il titolo passa al [conto deposito, a un deposito vincolato o al credito](../card-pages/#conto-deposito-depositi-vincolati-e-credito) o a un portafoglio Wealth, come li offre la pagina iniziale della web app. Ogni prodotto si apre con la sua intestazione: il suo simbolo su un disco, il suo nome e, per il broker, il piano, ricavato dall'addebito della sua commissione mensile.

Arriva con l'integrazione. Non c'è nulla da scaricare, nulla da copiare in `www` e nulla da registrare come risorsa della dashboard - riavvia Home Assistant dopo l'installazione e la scheda è lì, sotto **Scalable Capital** nel selettore delle schede - e sotto **By entity** (la scelta della scheda per entità) viene suggerita per ogni entità dell'integrazione; con più di un account Scalable, già impostata su quello a cui l'entità appartiene. La voce che compare in **Settings → Dashboards → Resources** (le risorse delle dashboard, nelle impostazioni) è dell'integrazione stessa: la scrive lei, la tiene puntata sulla versione che serve e la toglie di nuovo insieme all'ultima voce. In YAML è semplicemente:

```yaml
type: custom:scalable-card
```

La scheda **mostra soltanto**. Non ha pulsanti per comprare, vendere, annullare un ordine o impostare un avviso, e nemmeno l'integrazione che le sta dietro può fare nulla di tutto ciò.

Accanto al titolo stanno l'ora dell'ultimo aggiornamento e un piccolo simbolo che rilegge subito Scalable invece di attendere il prossimo. Entrambi diventano rossi finché Scalable attende un nuovo accesso, ed entrambi restano quando il titolo è nascosto - il menu a tendina prende allora la riga del titolo.

## Cosa cambia rispetto alla web app

Tre cose, perché Scalable non le fornisce:

- **La curva del portafoglio** - accanto al valore totale e sotto Insights - viene tracciata da ciò che Home Assistant ha registrato per il valore del portafoglio. Risale quindi al giorno in cui l'integrazione è stata configurata, non al giorno in cui il portafoglio è stato aperto, e mostra un vuoto grigio dove non è stato registrato nulla.
- **Le cripto** sono un'unica cifra; le singole monete non sono elencate.
- **Gli articoli dietro Market Insights.** I loro titoli sono elencati; gli articoli veri e propri si aprono solo nell'app di Scalable.

Nemmeno i **loghi** vengono forniti da Scalable. Le schede li prendono altrove - vedi [Loghi e sigle](../logos/).

E due cose che la scheda aggiunge. **3M** e **6M** stanno nel selettore della panoramica, mentre la web app li riserva alla pagina di un titolo. E la variazione compare in percentuale, tra parentesi dopo il nome del periodo e dopo il **Rendimento totale** sotto Insights: Scalable comunica la variazione solo in euro, al netto di versamenti e prelievi, quindi la percentuale è quella variazione come quota di ciò con cui il periodo è iniziato - il valore al suo inizio più quanto è stato versato da allora, cioè il valore attuale meno la variazione. Un versamento all'interno del periodo non è quindi un guadagno, e un periodo che risale a prima dell'apertura del conto conta da zero. **Variazione in percentuale** in **Impostazioni → Contenuto → Broker** la disattiva.

![L'intestazione della panoramica con il selettore del periodo da 1G a Dall'acquisto, 3M e 6M compresi, e sotto il valore totale la variazione di oggi in euro seguita da Oggi e dalla variazione in percentuale tra parentesi](../../../assets/docs/scalable-card-percentage-3m-6m.png)
