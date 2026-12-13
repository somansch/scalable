---
title: "Overzicht"
description: "Wat de Scalable Capital-integratie voor Home Assistant doet, voor wie ze bedoeld is, en de snelle start."
---

Een portefeuille bekijken betekent meestal de app van de broker openen. Deze integratie haalt een brokerportefeuille van Scalable Capital daarnaast ook naar Home Assistant, ingedeeld zoals de web-app van Scalable zelf dat doet: het overzicht met het saldo, elke positie met wat ze heeft gekost en wat ze heeft opgeleverd, de watchlist, de prijsalarmen en de transacties - en naast de broker de spaarrekening, de termijndeposito's en de effectenkredietlijn.

Ze leest via **Scalable MCP**, de verbinding die Scalable aan AI-assistenten biedt - Scalable publiceert geen andere interface voor software die niet zijn eigen app is. Home Assistant levert al mee wat nodig is om ermee te praten, dus er is geen add-on en geen extra programma om te installeren.

Typische redenen om ze te gebruiken:

- **De portefeuille op een dashboard zien.** De [Scalable-kaart](card/) wordt met de integratie meegeleverd en leest als de web-app van Scalable: dezelfde tabbladen, dezelfde periodeschakelaar, een pagina per effect en per order. Niets om te downloaden en geen bron om te registreren.
- **Er in één regel een oog op houden.** De [Scalable Ticker-kaart](ticker-card/) loopt door de posities en de watchlist als lopende ticker, compacte regel of carrousel, en opent de pagina van een effect in een pop-up.
- **Weten wat een positie heeft opgeleverd.** Waarde, aankoopwaarde, gemiddelde koers en het ongerealiseerde rendement voor elke positie - een cijfer dat Scalable zelf niet meldt en dat de integratie uit de transacties berekent.
- **Ook het spaargeld en het krediet zien.** De spaarrekening, elk termijndeposito en de kredietlijn, als sensoren en als pagina's van de kaart, één keuzelijst verwijderd van de broker. Een Scalable Wealth-portefeuille ook.
- **De watchlist en de prijsalarmen volgen** zonder de app te openen: een koers en de verandering van vandaag per item, en hoe ver elk alarm nog van de huidige koers af ligt.
- **De cijfers overal gebruiken.** Elke waarde is een gewone sensor, dus geschiedenisgrafieken, statistieken, templates en automatiseringen werken zoals bij elke andere sensor.
- **Het uit elkaar houden per product en soort.** De broker, de spaarrekening, de termijndeposito's en de kredietlijn krijgen elk een groep op de integratiepagina; elke soort effect - aandelen, ETF's, … - krijgt er een naast die van de broker, en een eigen waarde.
- **Kijken, meer niet.** Ze leest alleen - zie [Alleen lezen](reading-only/) voor waar dat op berust.

**Vragen, feedback, of gewoon benieuwd wat anderen ermee doen?** Praat mee in de [thread van de Home Assistant Community](https://community.home-assistant.io/t/scalable-capital-bring-your-broker-depot-into-home-assistant/1027344).

## Snelle start

1. Schakel in de **web**versie van Scalable **Scalable MCP** in ([Voordat je begint](scalable-mcp/)).
2. **Installeer** via de [Marketplace (HACS)](installation/#marketplace-hacs) of [handmatig](installation/#handmatig), en start Home Assistant daarna opnieuw op.
3. **Instellingen → Apparaten en diensten → Integratie toevoegen**, zoek naar "Scalable Capital", geef het item een naam en log in bij Scalable ([Instellen](setup/)).
4. Zet het op een dashboard: **Kaart toevoegen → Scalable Capital** geeft je de [kaart die met de integratie wordt meegeleverd](card/), **Scalable Capital Ticker** de bijbehorende [ticker](ticker-card/). Of gebruik de [sensoren](entities/) in elke kaart die je wilt.

Dat is de hele installatie. De andere pagina's gaan dieper in op de afzonderlijke onderdelen.
