---
title: "Entiteiten"
description: "Elk apparaat en elke entiteit die de integratie aanmaakt, met de attributen."
---

De integratiepagina groepeert de apparaten:

| Groep | Apparaten |
|---|---|
| **Broker** | *‹Naam› Broker*, *‹Naam› Watchlist*, *‹Naam› Prijsalarmen* |
| **Broker · Aandelen**, **Broker · ETF's**, … | één apparaat per positie, onder zijn soort effect |
| **Spaarrekening** | één apparaat per spaarrekening die Scalable vrijgeeft |
| **Termijndeposito's** | één apparaat per termijnrekening |
| **Krediet** | *‹Naam› Krediet* |
| **Wealth** | één apparaat per Wealth-portefeuille |

Een groep verschijnt wanneer ze voor het eerst nodig is - een soort effect met de eerste positie van die soort, een product wanneer de rekening het heeft. Home Assistant toont één niveau van groepen; daarom staat een soort effect naast de groep van de broker in plaats van erin. Groepen kun je hernoemen; de groepen van een eerdere versie worden overgenomen. Groeps- en apparaatnamen staan in de taal waarop Home Assistant is ingesteld.

De entiteits-ID's hieronder gaan uit van de naam *Scalable*.

## Broker

| Entiteit | Wat het is |
|---|---|
| `sensor.scalable_portfolio_total` | Totale waarde, inclusief saldo |
| `sensor.scalable_portfolio_cash` | Kassaldo; attributen `buying_power`, `pending_buy_orders` |
| `sensor.scalable_portfolio_estimated_taxes` | De belasting die Scalable schat, zoals de interface die samen met het kassaldo geeft |
| `sensor.scalable_portfolio_securities` | Waarde van alle effecten |
| `sensor.scalable_portfolio_crypto` | Waarde van alle crypto |
| `sensor.scalable_portfolio_change_day` / `_week` / `_month` / `_3_months` / `_6_months` / `_ytd` / `_year` / `_since_buy` | De verandering in euro's per periode, zoals de schakelaar van de web-app ze toont |
| `sensor.scalable_portfolio_invested` | Aankoopwaarde van alle posities |
| `sensor.scalable_portfolio_return` / `_return_pct` | Ongerealiseerd rendement van alle posities |
| `sensor.scalable_portfolio_type_stock`, `_type_etf`, … | Waarde per soort effect; attributen `positions`, `names`, `share_pct`, `invested`, `return`, `return_pct` |
| `sensor.scalable_last_update` | Wanneer Scalable voor het laatst met succes is gelezen (diagnostisch) |
| `number.scalable_update_interval` | Minuten tussen twee keer lezen - de optie van het item, ook hier in te stellen (configuratie) |
| `button.scalable_refresh` | Leest Scalable nu opnieuw |

## Een positie

Met `‹position›` de naam van het effect, bijv. `sensor.scalable_caterpillar_value`:

| Entiteit | Wat het is |
|---|---|
| `…_value` | Wat de positie waard is; attributen `isin`, `type`, `quantity`, `invested` en de verandering per periode voor de hele positie |
| `…_price` | De huidige koers; attributen `bid`, `ask`, `price_time`, `outdated` en de verandering per periode voor één stuk |
| `…_quantity` | Aantal stuks in bezit |
| `…_change_day` | De verandering van vandaag in procent |
| `…_invested` | Aankoopwaarde; attribuut `average_price` |
| `…_return` / `…_return_pct` | Ongerealiseerd rendement sinds aankoop |
| `…_open_orders` | Orders die nog niet zijn uitgevoerd; attribuut `orders` met richting, aantal, limiet en stop |

De verandering per periode komt als `change_day`, `change_week`, `change_month`, `change_3_months`, `change_6_months`, `change_ytd`, `change_year`, `change_max`, elk ook als `…_pct`.

**De aankoopwaarde** is niet iets wat Scalable meldt. Ze wordt opnieuw opgebouwd uit de transactiegeschiedenis - aankopen erbij, verkopen eraf tegen de gemiddelde koers - en dan naast het aantal van de positie gelegd. Waar die twee niet overeenkomen, bijvoorbeeld na een effectenoverdracht of een split, staan de sensoren die ervan afhangen op *onbekend* in plaats van op een getal dat alleen maar juist lijkt.

De sensoren van een verkochte positie worden *niet beschikbaar*; het apparaat kun je dan verwijderen - of het wordt voor je verwijderd, zie **Verwijderen wat Scalable niet meer toont** onder [Opties](../options/).

## Spaarrekening, termijndeposito en krediet

De producten naast de broker, elk een eigen apparaat: elke spaarrekening die Scalable vrijgeeft, elke termijnrekening en de effectenkredietlijn. Rentes staan in procent per jaar. De eerste spaarrekening houdt de ID's hieronder; een volgende is te herkennen aan haar naam en het begin van haar ID, zoals bij een termijnrekening: `sensor.scalable_overnight_<name>_<id>_balance`.

| Entiteit | Wat ze bevat |
|---|---|
| `sensor.scalable_overnight_balance` | Wat er op de spaarrekening staat; attributen `account_name`, `owner_kind` (`personal` of `junior`), `active`, `interest_bearing`, `lifetime_interest` |
| `sensor.scalable_overnight_interest_rate` | De rente van de rekening |
| `sensor.scalable_overnight_accrued` | Rente die sinds de laatste uitkering is opgebouwd; attribuut `lifetime_interest` |
| `sensor.scalable_overnight_next_payout` | Wat de volgende uitkering naar verwachting oplevert; attribuut `next_payout_date` |
| `sensor.scalable_<name>_<id>_amount` | Wat er in de termijnrekening is gestort; attributen `state`, `months`, `start`, `maturity`, `auto_renewal`, `estimated_payout` |
| `…_interest_rate` | De nominale rente; attribuut `effective_rate` |
| `…_accrued` | Brutorente die tot nu toe is opgebouwd; attribuut `estimated_payout` |
| `…_maturity` | Wanneer de looptijd eindigt; attributen `start`, `months`, `auto_renewal` |
| `sensor.scalable_credit_used` / `_line` / `_available` | De effectenkredietlijn - wat ervan is opgenomen, de lijn, wat er over is; elk met de drie als attributen. Alleen waar een lijn is ingesteld. De interface van Scalable geeft de rente en de volgende rentedatum niet |

Een rekening die Scalable niet meer toont, is niet beschikbaar. De interface van Scalable noemt de persoonlijke spaarrekening vanzelf. De juniorrekening van een kind weigert ze op dit moment, zelfs via haar ID; de integratie bewaart elke rekening-ID die ze heeft gezien en vraagt die bij elke update op, zodat zo'n rekening vanzelf terugkomt zodra Scalable ze weer vrijgeeft. Juniortermijnrekeningen biedt de interface van Scalable niet aan.

## Wealth

Een Scalable Wealth-portefeuille - een beheerde - is een eigen apparaat. De integratie leest wat ze waard is en wat ze heeft opgebracht, en de Scalable-kaart toont haar op een eigen pagina.

| Entiteit | Wat ze bevat |
|---|---|
| `sensor.scalable_wealth_<name>_<id>_value` | Wat de portefeuille waard is; attributen `portfolio_name`, `type`, `invested`, `valuation_time` |
| `…_return` | Wat ze heeft opgebracht, in euro |
| `…_return_pct` | Het enkelvoudige rendement, in procent |
| `…_time_weighted_return` | Het tijdgewogen rendement in procent - de prestatie van de portefeuille zelf, zonder het effect van stortingen en opnames |

Een opgezegde portefeuille wordt weggelaten, en een waarvoor Scalable geen waardering heeft, is *onbekend*.

## Watchlist

Per item `sensor.scalable_watchlist_‹name›_price` en `…_change_day`, de koers met dezelfde attributen als die van een positie.

## Prijsalarmen

`sensor.scalable_alerts_active` telt de alarmen die nog wachten (attribuut `triggered`). Elk alarm is een sensor, bijv. `sensor.scalable_alert_caterpillar_785_84`, waarvan de status de koers is waarop het wacht; attributen `direction`, `active`, `triggered`, `triggered_time`, en - waar het effect een positie is of op de watchlist staat - `current_price` en `distance_pct`.
