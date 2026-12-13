---
title: "Instellen"
description: "De integratie toevoegen: de naam van het item en inloggen bij Scalable."
---

**Instellingen → Apparaten en diensten → Integratie toevoegen → Scalable Capital**

1. **Naam.** Voorgesteld als *Scalable*. Het wordt de titel van het item en het begin van elke entiteits-ID (`sensor.scalable_…`) en apparaatnaam. Een tweede Scalable-account heeft een eigen naam nodig.
2. Met verzenden wordt deze Home Assistant bij Scalable geregistreerd - een naam en een retouradres, niets over jou.
3. **Inloggen bij Scalable.** Open de link, log in, bevestig de tweede factor en geef **Home Assistant** toestemming. Je browser komt daarna op een pagina die **niet laadt**; het adres begint met `http://127.0.0.1:47861`. Dat is de bedoeling: Scalable laat een toepassing alleen terugkeren naar de computer waarop de browser draait. Kopieer het hele adres uit de adresbalk en plak het in het formulier. Het werkt één keer en maar een paar minuten.

Dat doe je één keer. De aanmelding wordt vanaf dan op de achtergrond vernieuwd; wanneer Scalable ze beëindigt, vraagt Home Assistant je om opnieuw in te loggen - onder Instellingen → Reparaties - en de kaart zegt het ook: het tijdstip van de update en het vernieuwsymbool worden rood tot dat is gebeurd, en de curves van Insights maken het stuk grijs waarvoor niets is gelezen.

Bij een account met meer dan één portefeuille wordt gevraagd welke; elke portefeuille is een eigen item.
