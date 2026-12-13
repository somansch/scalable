---
title: "De Scalable Ticker-kaart"
description: "De effecten als lopende ticker, compacte regel of carrousel, met een pop-up per effect."
---

![De Scalable Ticker-kaart in beweging: bovenaan de lopende ticker, daaronder de compacte regel en de carrousel, en daarnaast dezelfde drie formaten in andere groottes en met de afkorting in plaats van de naam](/scalable/docs/scalable-ticker-card-overview.gif)

De tweede kaart van de integratie: de effecten één voor één, voor waar een hele kaart te veel is - boven aan een dashboard, in een smalle kolom, naast andere kaarten. Ze wordt op dezelfde manier met de integratie meegeleverd als de [Scalable-kaart](../card/), staat onder **Scalable Capital Ticker** in de kaartkiezer en wordt onder **By entity** (per entiteit) voorgesteld voor de sensoren van een positie of een watchlist-item. In YAML is het gewoon:

```yaml
type: custom:scalable-ticker-card
```

**Formaat** onder **Instellingen → Algemeen** kiest een van de drie:

- **Ticker** - één lopende regel met alle effecten, zonder einde. Hij stopt onder de aanwijzer.
- **Compacte regel** - één effect tegelijk: logo, naam, verandering, een kleine curve en de koers. Met vegen of slepen ga je verder.
- **Carrousel** - tegels naast elkaar, elk met naam, koers, verandering, logo en een kleine curve.

Net als de Scalable-kaart **toont ze alleen**.

## Wat ze doorloopt

**Toont** onder **Instellingen → Inhoud** bepaalt welke effecten:

- **Posities in de portefeuille** - met een schakelaar per groep waar in de app van Scalable groepen zijn ingesteld, en een voor de posities buiten elke groep.
- **Watchlist** - een effect dat ook een positie is, verschijnt één keer.
- **Totale waarde** - de portefeuille als geheel vóór de rest: haar waarde, haar verandering over de gekozen periode en de curve van haar rendement.
- **Effecten** - een menu met alles wat de schakelaars hierboven doorlaten, elk met een vinkje. Vink uit wat je wilt weglaten en pas toe. Wat Scalable later aan een lijst toevoegt, verschijnt vanzelf.

**Verandering over** noemt de periode van de verandering en de kleine curve, van **1D** tot **1J**; **Volgorde** sorteert op naam, op waarde of op verandering. Op waarde komen eerst de posities en volgen de watchlist-items op koers.

## Een item

**Wat een item toont** heeft een schakelaar voor elk onderdeel: het [logo](../logos/), de vonk van Market Insights voor de naam, de afkorting - AAPL voor Apple - de naam, de koers, de verandering, en in de compacte regel en de carrousel de kleine curve. **Positiewaarde** onder de koers toont wat de hele positie waard is in plaats van de koers van één stuk; een effect dat alleen op de watchlist staat, houdt zijn koers.

## De pop-up

Een klik op een effect opent zijn pagina in een pop-up, dezelfde pagina als in de [Scalable-kaart](../card-pages/#de-pagina-van-een-effect): de koers met de verandering, de twee koersen van Scalables knoppen **Verkopen** en **Kopen**, Market Insights, de grafiek over **1D** tot **MAX** en **Jouw positie**. **Pop-up** onder **Instellingen → Inhoud** heeft een schakelaar voor het logo, Market Insights, de grafiek, de twee koersen en je positie. Een klik op de vonk opent de pagina met de samenvatting van Market Insights eroverheen, en de klok bij een effect met meerdere open orders vermeldt ze onder de pagina.

Pijlen boven in de pop-up, de pijltoetsen en een veegbeweging leiden naar het volgende effect, in de eigen volgorde van de ticker. Een klik op **Totale waarde** opent in plaats daarvan de [Insights](../card-pages/#insights)-curve van de portefeuille - **Totaalrendement** of **Portefeuillewaarde**, over **1D** tot **MAX**.

![De pop-up van de ticker-kaart op Siemens Energy: bovenaan de pijlen en 5 / 6, het logo en de naam, de koers met de verandering van vandaag, de verkoop- en de koopkoers, de regel van Market Insights, de daggrafiek, en Jouw positie met vervaagde cijfers](../../../assets/docs/scalable-ticker-card-pop-up.png)

## Hoe ze beweegt

Onder **Instellingen → Animatie**:

- **Seconden per effect** - hoe lang een effect blijft staan voor het volgende komt, 2 tot 120; in de lopende ticker en bij doorlopend glijden, hoe lang het erover doet om voorbij te komen.
- **Eindeloze lus** - na het laatste effect komt weer het eerste, zonder terug te lopen naar het begin. Standaard aan.
- **Automatisch verdergaan** - uit blader je met de hand door de effecten. Het pauzeert onder de aanwijzer en zolang de pop-up open is.
- **Overgang** - voor de compacte regel: schuiven, overvloeien, omhoog rollen, split-flap of zoomen en vervagen. Voor de carrousel: schuiven, doorlopend glijden, focus, getrapt infaden of coverflow. **Duur** bepaalt hoe lang een wissel duurt, 100 tot 3000 milliseconden.

![Vier compacte regels die van het ene effect naar het volgende wisselen, elk met een andere overgang: overvloeien, omhoog rollen, split-flap en zoomen en vervagen](/scalable/docs/scalable-ticker-card-animations-compact-row.gif)

![Vier carrousels in beweging, elk met een andere overgang: doorlopend glijden, focus, getrapt infaden en coverflow](/scalable/docs/scalable-ticker-card-animations-carousel.gif)

Waar het apparaat om minder beweging vraagt, wijken de overgangen voor het gewone schuiven, en staat de lopende ticker stil en verplaats je hem met de hand.

Met het toetsenbord zijn de lopende ticker en de compacte regel elk één stop: Enter opent het voorste effect, en de pijlen van de pop-up leiden van daaruit verder.
