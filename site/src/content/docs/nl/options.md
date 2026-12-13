---
title: "Opties"
description: "Het update-interval, verwijderen wat Scalable niet meer toont, opnieuw inloggen en de ID's van de dagelijkse spaarrekeningen."
---

Het tandwiel op de integratiepagina:

- **Instellingen** - het update-interval in minuten, 5 tot 1440, standaard 15; en **Verwijderen wat Scalable niet meer toont**. Ingeschakeld worden een verkochte positie, een item dat van de watchlist is gehaald, een verwijderd prijsalarm en een spaarproduct dat weg is - een afgelopen termijndeposito, een opgeheven spaarrekening of kredietlijn - bij de volgende update uit Home Assistant verwijderd - apparaten, entiteiten, de geschiedenis die ervoor is vastgelegd en hun langetermijnstatistieken. Uit, en dat is de standaard, blijven ze staan en zijn ze *niet beschikbaar*.
- **Opnieuw inloggen bij Scalable** - bijvoorbeeld na het wijzigen van het toegangsniveau bij Scalable.

**ID's van de dagelijkse spaarrekeningen.** Scalable noemde vroeger zijn spaarrekeningen bij naam terwijl het weigerde er een te kiezen. Sinds eind oktober 2026 kiest het zelf de persoonlijke rekening en weigert het de andere - de juniorrekening van een kind bijvoorbeeld - zelfs via hun ID ("not accessible", niet toegankelijk). ID's die je hier intypt, gescheiden door komma's, worden bij elke update opgevraagd zoals de gevonden rekeningen, en hun rekeningen komen vanzelf binnen zodra Scalable ze weer vrijgeeft. Een ID staat in het debuglogboek van de integratie, van een eerdere weigering.
