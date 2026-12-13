---
title: "Entità"
description: "Tutti i dispositivi e le entità che l'integrazione crea, con i loro attributi."
---

La pagina dell'integrazione raggruppa i dispositivi:

| Gruppo | Dispositivi |
|---|---|
| **Broker** | *‹Nome› Broker*, *‹Nome› Watchlist*, *‹Nome› Avvisi di prezzo* |
| **Broker · Azioni**, **Broker · ETF**, … | un dispositivo per posizione, sotto il suo tipo di titolo |
| **Conto deposito** | un dispositivo per ogni conto deposito che Scalable fornisce |
| **Depositi vincolati** | un dispositivo per ogni deposito vincolato |
| **Credito** | *‹Nome› Credito* |
| **Wealth** | un dispositivo per ogni portafoglio Wealth |

Un gruppo compare quando serve per la prima volta - un tipo di titolo con la prima posizione di quel tipo, un prodotto quando il conto lo ha. Home Assistant mostra un solo livello di gruppi, ed è per questo che un tipo di titolo sta accanto al gruppo del broker anziché al suo interno. I gruppi si possono rinominare; i gruppi di una versione precedente vengono mantenuti. I nomi dei gruppi e dei dispositivi sono nella lingua impostata per Home Assistant.

Gli ID entità qui sotto presuppongono il nome *Scalable*.

## Broker

| Entità | Che cos'è |
|---|---|
| `sensor.scalable_portfolio_total` | Valore totale, liquidità inclusa |
| `sensor.scalable_portfolio_cash` | Saldo di liquidità; attributi `buying_power`, `pending_buy_orders` |
| `sensor.scalable_portfolio_estimated_taxes` | Le imposte stimate da Scalable, così come la sua interfaccia le fornisce insieme al saldo di liquidità |
| `sensor.scalable_portfolio_securities` | Valore di tutti i titoli |
| `sensor.scalable_portfolio_crypto` | Valore di tutte le cripto |
| `sensor.scalable_portfolio_change_day` / `_week` / `_month` / `_3_months` / `_6_months` / `_ytd` / `_year` / `_since_buy` | La variazione in euro per periodo, come la mostra il selettore della web app |
| `sensor.scalable_portfolio_invested` | Valore d'acquisto di tutte le posizioni |
| `sensor.scalable_portfolio_return` / `_return_pct` | Rendimento non realizzato di tutte le posizioni |
| `sensor.scalable_portfolio_type_stock`, `_type_etf`, … | Valore per tipo di titolo; attributi `positions`, `names`, `share_pct`, `invested`, `return`, `return_pct` |
| `sensor.scalable_last_update` | Quando Scalable è stato letto con successo l'ultima volta (diagnostica) |
| `number.scalable_update_interval` | Minuti tra due letture - l'opzione della voce, impostabile anche qui (configurazione) |
| `button.scalable_refresh` | Rilegge Scalable adesso |

## Una posizione

Con `‹position›` il nome del titolo, ad es. `sensor.scalable_caterpillar_value`:

| Entità | Che cos'è |
|---|---|
| `…_value` | Quanto vale la posizione; attributi `isin`, `type`, `quantity`, `invested` e la variazione per periodo dell'intera posizione |
| `…_price` | Il prezzo attuale; attributi `bid`, `ask`, `price_time`, `outdated` e la variazione per periodo di una quota |
| `…_quantity` | Quote detenute |
| `…_change_day` | La variazione di oggi in percentuale |
| `…_invested` | Valore d'acquisto; attributo `average_price` |
| `…_return` / `…_return_pct` | Rendimento non realizzato dall'acquisto |
| `…_open_orders` | Ordini non ancora eseguiti; attributo `orders` con lato, quantità, limite e stop |

La variazione per periodo arriva come `change_day`, `change_week`, `change_month`, `change_3_months`, `change_6_months`, `change_ytd`, `change_year`, `change_max`, ciascuna anche come `…_pct`.

**Il valore d'acquisto** non è qualcosa che Scalable comunica. Viene ricostruito dalla cronologia delle transazioni - gli acquisti sommati, le vendite sottratte al prezzo medio - e poi confrontato con la quantità della posizione. Dove i due non coincidono, per esempio dopo un trasferimento titoli o un frazionamento, i sensori che ne dipendono risultano *sconosciuti* invece di riportare un numero che sembra giusto e basta.

I sensori di una posizione venduta diventano *non disponibili*; il suo dispositivo può allora essere eliminato - oppure viene eliminato per te, vedi **Rimuovi ciò che Scalable non elenca più** nelle [Opzioni](../options/).

## Conto deposito, depositi vincolati e credito

I prodotti accanto al broker, ciascuno un dispositivo a sé: ogni conto deposito che Scalable fornisce, ogni deposito vincolato e la linea di credito su titoli. I tassi sono in percentuale annua. Il primo conto deposito mantiene gli ID qui sotto; uno ulteriore si distingue per il nome e l'inizio del suo ID, come avviene per un deposito vincolato: `sensor.scalable_overnight_<name>_<id>_balance`.

| Entità | Che cosa contiene |
|---|---|
| `sensor.scalable_overnight_balance` | Quanto c'è sul conto deposito; attributi `account_name`, `owner_kind` (`personal` o `junior`), `active`, `interest_bearing`, `lifetime_interest` |
| `sensor.scalable_overnight_interest_rate` | Il tasso d'interesse del conto |
| `sensor.scalable_overnight_accrued` | Interessi maturati dall'ultimo accredito; attributo `lifetime_interest` |
| `sensor.scalable_overnight_next_payout` | Quanto dovrebbe portare il prossimo accredito; attributo `next_payout_date` |
| `sensor.scalable_<name>_<id>_amount` | Quanto è stato versato nel deposito vincolato; attributi `state`, `months`, `start`, `maturity`, `auto_renewal`, `estimated_payout` |
| `…_interest_rate` | Il tasso nominale; attributo `effective_rate` |
| `…_accrued` | Interessi lordi maturati finora; attributo `estimated_payout` |
| `…_maturity` | Quando termina la durata; attributi `start`, `months`, `auto_renewal` |
| `sensor.scalable_credit_used` / `_line` / `_available` | La linea di credito su titoli - quanto ne è utilizzato, la linea, quanto resta; ciascuno con i tre valori come attributi. Solo dove una linea è stata attivata. L'interfaccia di Scalable non fornisce il tasso né la prossima data degli interessi |

Un conto che Scalable non elenca più risulta non disponibile. L'interfaccia di Scalable nomina da sola il conto deposito personale. Il conto junior di un figlio al momento lo rifiuta, anche tramite il suo ID; l'integrazione conserva ogni ID di conto che ha visto e lo interroga a ogni aggiornamento, così un conto del genere torna da solo non appena Scalable lo fornisce di nuovo. L'interfaccia di Scalable non offre depositi vincolati junior.

## Wealth

Un portafoglio Scalable Wealth - un portafoglio gestito - è un dispositivo a sé. L'integrazione legge quanto vale e quanto ha reso, e la scheda Scalable lo mostra in una pagina a sé.

| Entità | Che cosa contiene |
|---|---|
| `sensor.scalable_wealth_<name>_<id>_value` | Quanto vale il portafoglio; attributi `portfolio_name`, `type`, `invested`, `valuation_time` |
| `…_return` | Quanto ha reso, in euro |
| `…_return_pct` | Il tasso di rendimento semplice, in percentuale |
| `…_time_weighted_return` | Il rendimento ponderato per il tempo, in percentuale - la performance propria del portafoglio, senza l'effetto di versamenti e prelievi |

Un portafoglio disdetto viene tralasciato, e uno per cui Scalable non ha una valutazione risulta *sconosciuto*.

## Watchlist

Per ogni voce `sensor.scalable_watchlist_‹name›_price` e `…_change_day`, il prezzo con gli stessi attributi di quello di una posizione.

## Avvisi di prezzo

`sensor.scalable_alerts_active` conta gli avvisi ancora in attesa (attributo `triggered`). Ogni avviso è un sensore, ad es. `sensor.scalable_alert_caterpillar_785_84`, il cui stato è il prezzo che attende; attributi `direction`, `active`, `triggered`, `triggered_time`, e - dove il titolo è una posizione o è nella watchlist - `current_price` e `distance_pct`.
