---
title: "De Scalable-kaart"
description: "De kaart die de portefeuille toont zoals de web-app van Scalable dat doet, en wat er anders is dan in de web-app."
---

![Het overzicht van de Scalable-kaart: de kop van de broker met zijn abonnement, de totale waarde met de verandering van vandaag en een curve ernaast, het kassaldo met wat belegbaar is, en de posities onder Aandelen en ETF's, elk met logo, een kleine curve, verandering en koers - twee ervan met een open order, één met de vonk van Market Insights; daarnaast de watchlist, en een derde kaart op de spaarrekening. Bedragen en de namen van de andere posities zijn vervaagd](../../../assets/docs/scalable-card-overview.png)

De eigen kaart van de integratie: de portefeuille zoals de web-app van Scalable ze toont, met dezelfde tabbladen - **Overzicht, Spaarplannen, Prijsalarmen, Insights, Transacties**. Waar de rekening meer heeft dan de broker, schakelt een keuzelijst onder de titel naar de [spaarrekening, een termijndeposito of het krediet](../card-pages/#spaarrekening-termijndepositos-en-krediet) of een Wealth-portefeuille, zoals de startpagina van de web-app ze aanbiedt. Elk product opent met zijn kop: zijn symbool op een schijf, zijn naam en, bij de broker, het abonnement, afgelezen van de boeking van de maandelijkse kosten.

Ze wordt met de integratie meegeleverd. Er is niets te downloaden, niets naar `www` te kopiëren en niets als dashboardbron te registreren - start Home Assistant na de installatie opnieuw op en de kaart is er, onder **Scalable Capital** in de kaartkiezer - en onder **By entity** (per entiteit) wordt ze voorgesteld voor elke entiteit van de integratie; bij meer dan één Scalable-account ingesteld op het account waar de entiteit bij hoort. Het item dat onder **Instellingen → Dashboards → Resources** (de dashboardbronnen) opduikt, is van de integratie zelf: ze schrijft het, laat het wijzen naar de versie die ze levert, en haalt het weer weg met het laatste item. In YAML is het gewoon:

```yaml
type: custom:scalable-card
```

De kaart **toont alleen**. Ze heeft geen knoppen om te kopen, te verkopen, een order te annuleren of een alarm in te stellen, en de integratie erachter kan dat ook allemaal niet.

Naast de titel staan het tijdstip van de laatste update en een klein symbool dat Scalable meteen opnieuw leest in plaats van op de volgende te wachten. Beide worden rood zolang Scalable op een nieuwe aanmelding wacht, en beide blijven staan wanneer de titel verborgen is - de keuzelijst neemt dan de regel van de titel in.

## Wat er anders is dan in de web-app

Drie dingen, omdat Scalable ze niet afgeeft:

- **De eigen curve van de portefeuille** - naast de totale waarde en onder Insights - wordt getekend uit wat Home Assistant voor de waarde van de portefeuille heeft vastgelegd. Ze reikt daarom terug tot de dag waarop de integratie is ingesteld, niet tot de dag waarop de portefeuille is geopend, en toont een grijs gat waar niets is vastgelegd.
- **Crypto** is één cijfer; losse munten worden niet vermeld.
- **De artikelen achter Market Insights.** Hun koppen worden vermeld; de artikelen zelf openen alleen in de app van Scalable.

**Logo's** geeft Scalable ook niet af. De kaarten halen ze ergens anders - zie [Logo's en afkortingen](../logos/).

En twee dingen die de kaart toevoegt. **3M** en **6M** staan op de schakelaar van het overzicht; de web-app bewaart die voor de eigen pagina van een effect. En de verandering staat in procent, tussen haakjes achter de naam van de periode en achter het **Totaalrendement** onder Insights: Scalable meldt de verandering alleen in euro's, met stortingen en opnames eruit gehaald, dus het percentage is die verandering als aandeel van waarmee de periode begon - de waarde aan het begin plus wat sindsdien is gestort, en dat is de waarde nu min de verandering. Een storting binnen de periode is daarom geen winst, en een periode die terugreikt tot vóór de opening van de rekening telt vanaf nul. **Verandering in procent** onder **Instellingen → Inhoud → Broker** schakelt het uit.

![De kop van het overzicht met de periodeschakelaar van 1D tot Sinds aankoop, met 3M en 6M ertussen, en onder de totale waarde de verandering van vandaag in euro's, gevolgd door Vandaag en de verandering in procent tussen haakjes](../../../assets/docs/scalable-card-percentage-3m-6m.png)
