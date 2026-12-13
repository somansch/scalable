---
title: "La scheda Scalable Ticker"
description: "I titoli come nastro scorrevole, riga compatta o carosello, con una finestra per ogni titolo."
---

![La scheda Scalable Ticker in movimento: il nastro scorrevole in alto, sotto la riga compatta e il carosello, e accanto gli stessi tre formati in altre dimensioni e con la sigla al posto del nome](/scalable/docs/scalable-ticker-card-overview.gif)

La seconda scheda dell'integrazione: i titoli uno dopo l'altro, per dove una scheda intera è troppo - in cima a una dashboard, in una colonna stretta, accanto ad altre schede. Arriva con l'integrazione allo stesso modo della [scheda Scalable](../card/), sta sotto **Scalable Capital Ticker** nel selettore delle schede e viene suggerita sotto **By entity** (la scelta della scheda per entità) per i sensori di una posizione o di una voce della watchlist. In YAML è semplicemente:

```yaml
type: custom:scalable-ticker-card
```

**Formato** in **Impostazioni → Generale** ne sceglie uno fra tre:

- **Nastro scorrevole** - un'unica riga scorrevole con tutti i titoli, senza fine. Si ferma sotto il puntatore.
- **Riga compatta** - un titolo alla volta: logo, nome, variazione, una piccola curva e il prezzo. Uno scorrimento con il dito o un trascinamento porta al successivo.
- **Carosello** - riquadri affiancati, ciascuno con nome, prezzo, variazione, logo e una piccola curva.

Come la scheda Scalable, **mostra soltanto**.

## Cosa fa scorrere

**Mostra** in **Impostazioni → Contenuto** stabilisce quali titoli:

- **Posizioni del portafoglio** - con un interruttore per gruppo dove nell'app di Scalable sono stati creati gruppi, e uno per le posizioni fuori da ogni gruppo.
- **Watchlist** - un titolo che è anche una posizione compare una sola volta.
- **Valore totale** - il portafoglio nel suo insieme davanti al resto: il suo valore, la sua variazione nel periodo scelto e la curva del suo rendimento.
- **Titoli** - un menu di tutto ciò che gli interruttori qui sopra lasciano passare, ciascuno con un segno di spunta. Togli la spunta a quelli da escludere e applica. Ciò che Scalable aggiunge in seguito a un elenco compare da solo.

**Variazione su** indica il periodo coperto dalla variazione e dalla piccola curva, da **1G** a **1A**; **Ordine** ordina per nome, per valore o per variazione. Per valore vengono prima le posizioni e poi le voci della watchlist in base al prezzo.

## Una voce

**Cosa mostra una voce** ha un interruttore per ogni parte: il [logo](../logos/), la scintilla di Market Insights davanti al nome, la sigla - AAPL per Apple - il nome, il prezzo, la variazione, e nella riga compatta e nel carosello la piccola curva. **Valore della posizione** sotto il prezzo mostra quanto vale l'intera posizione al posto del prezzo di una quota; un titolo presente solo nella watchlist mantiene il suo prezzo.

## La finestra

Un clic su un titolo apre la sua pagina in una finestra, la stessa pagina della [scheda Scalable](../card-pages/#la-pagina-di-un-titolo): il prezzo con la sua variazione, i due prezzi dei pulsanti **Vendi** e **Compra** di Scalable, Market Insights, il grafico da **1G** a **MAX** e **La tua posizione**. **Finestra** in **Impostazioni → Contenuto** ha un interruttore per il logo, Market Insights, il grafico, i due prezzi e la tua posizione. Un clic sulla scintilla apre la pagina con sopra la sintesi di Market Insights, e l'orologio su un titolo con più ordini aperti li elenca sotto la pagina.

Le frecce in cima alla finestra, i tasti freccia e uno scorrimento con il dito portano al titolo successivo, nell'ordine del ticker. Un clic su **Valore totale** apre invece la curva [Insights](../card-pages/#insights) del portafoglio - **Rendimento totale** o **Valore del portafoglio**, da **1G** a **MAX**.

![La finestra della scheda ticker su Siemens Energy: le frecce e 5 / 6 in alto, il logo e il nome, il prezzo con la variazione di oggi, il prezzo di vendita e quello di acquisto, la riga di Market Insights, il grafico a un giorno, e La tua posizione con le cifre sfocate](../../../assets/docs/scalable-ticker-card-pop-up.png)

## Come si muove

In **Impostazioni → Animazione**:

- **Secondi per titolo** - quanto resta un titolo prima del successivo, da 2 a 120; nel nastro scorrevole e con lo scorrimento continuo, quanto impiega a passare.
- **Ciclo continuo** - dopo l'ultimo titolo torna il primo, senza la corsa all'indietro fino all'inizio. Attivo per impostazione predefinita.
- **Avanza automaticamente** - se disattivato, scorri i titoli a mano. Si mette in pausa sotto il puntatore e finché la finestra è aperta.
- **Effetto** - per la riga compatta: scorrimento, dissolvenza incrociata, scorrimento verso l'alto, tabellone a palette o dissolvenza con zoom. Per il carosello: scorrimento, scorrimento continuo, focus, comparsa scaglionata o coverflow. **Durata** imposta quanto dura un passaggio, da 100 a 3000 millisecondi.

![Quattro righe compatte che passano da un titolo al successivo, ciascuna con un effetto diverso: dissolvenza incrociata, scorrimento verso l'alto, tabellone a palette e dissolvenza con zoom](/scalable/docs/scalable-ticker-card-animations-compact-row.gif)

![Quattro caroselli in movimento, ciascuno con un effetto diverso: scorrimento continuo, focus, comparsa scaglionata e coverflow](/scalable/docs/scalable-ticker-card-animations-carousel.gif)

Dove il dispositivo chiede meno movimento, gli effetti lasciano il posto al semplice scorrimento, e il nastro scorrevole resta fermo e si muove a mano.

Con la tastiera, il nastro scorrevole e la riga compatta sono ciascuno un'unica tappa: Invio apre il titolo in primo piano, e da lì le frecce della finestra portano avanti.
