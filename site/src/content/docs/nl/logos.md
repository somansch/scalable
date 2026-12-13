---
title: "Logo's en afkortingen"
description: "Waar de kaarten het logo en de afkorting van een effect vandaan halen, en wat daarvoor je Home Assistant verlaat."
---

Scalable noemt een effect bij zijn ISIN en geeft geen logo af en ook niet de afkorting waaronder het wordt verhandeld. De kaarten halen die twee bij openbare diensten waarvoor geen account nodig is:

- **Het logo** bij de logodienst van [Parqet](https://www.parqet.com/).
- **De afkorting** - AAPL voor Apple - bij [OpenFIGI](https://www.openfigi.com/), dat elke beurs vermeldt waarop een effect wordt verhandeld. De integratie kiest er één van: voor een aandeel een notering op een van de grote Amerikaanse beurzen - behalve bij een Duits aandeel - anders de beurs van het thuisland, anders de Duitse; voor een ETF de Duitse.

Wat hiervoor je Home Assistant verlaat, is de **ISIN van elk effect dat een kaart toont** - niets over jou, je rekening of wat je ervan bezit. Het is Home Assistant die vraagt, niet de browser: één keer per effect, en het antwoord wordt 30 dagen bewaard in de eigen opslag van Home Assistant, zodat de twee diensten af en toe één Home Assistant zien in plaats van elk open dashboard. Een dienst die niet antwoordt, wordt een kwartier met rust gelaten.

De Scalable-kaart vraagt naar de effecten waarvan ze het logo tekent - de items van haar lijsten zolang **Symbool** onder **Instellingen → Lijst** aan staat, en een effect waarvan de pagina wordt geopend. De ticker-kaart vraagt naar elk effect dat ze doorloopt.

Een effect zonder logo houdt een rond symbool met zijn eerste letter, en de eigen ETF's van Scalable dragen het merkteken van Scalable. De logo's zijn van hun eigenaren.
