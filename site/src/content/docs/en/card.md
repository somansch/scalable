---
title: "The Scalable card"
description: "The card that shows the portfolio the way Scalable's web app does, and what differs from the web app."
---

![The Scalable card's overview: the broker's head with its plan, the total value with today's change and a curve beside it, the cash balance with what can be invested, and the positions under Stocks and ETFs, each with its logo, a small curve, its change and its price - two of them with an open order, one with the Market Insights sparkle; beside it the watchlist, and a third card on the overnight savings account. Amounts and the names of the other positions are blurred](../../../assets/docs/scalable-card-overview.png)

The integration's own card: the portfolio the way Scalable's web app shows it, with the same tabs - **Overview, Savings plans, Price alerts, Insights, Transactions**. Where the account has more than the broker, a dropdown under the title switches to the [overnight savings, a fixed-term deposit or the credit](../card-pages/#overnight-savings-fixed-term-deposits-and-credit) or a Wealth portfolio, the way the web app's start page offers them. Every product opens with its head: its symbol on a disc, its name and, for the broker, the plan, read off its monthly fee booking.

It comes with the integration. There is nothing to download, nothing to copy into `www` and nothing to register as a dashboard resource - restart Home Assistant after installing and the card is there, under **Scalable Capital** in the card picker - and under **By entity** it is suggested for every entity of the integration; with more than one Scalable account, set to the one the entity belongs to. The entry that shows up under **Settings → Dashboards → Resources** is the integration's own: it writes it, keeps it pointing at the version it serves, and takes it out again with the last entry. In YAML it is just:

```yaml
type: custom:scalable-card
```

The card **only shows**. It has no buttons to buy, sell, cancel an order or set an alert, and the integration behind it cannot do any of that either.

Beside the title stand the time of the last update and a small symbol that reads Scalable again right away instead of waiting for the next one. Both turn red while Scalable waits for a new sign-in, and both stay when the title is hidden - the dropdown then takes the title's line.

## What differs from the web app

Three things, because Scalable does not hand them out:

- **The portfolio's own curve** - beside the total value and under Insights - is drawn from what Home Assistant has recorded for the portfolio's value. It therefore reaches back to the day the integration was set up, not to the day the portfolio was opened, and shows a grey gap where nothing was recorded.
- **Crypto** is one figure; single coins are not listed.
- **The articles behind Market Insights.** Their headlines are listed; the articles themselves open only in Scalable's app.

**Logos** Scalable does not hand out either. The cards get them elsewhere - see [Logos and short names](../logos/).

And two things the card adds. **3M** and **6M** stand on the overview's switch, which the web app keeps for a security's own page. And the change stands in percent, in brackets after the period's name and after the **Total return** under Insights: Scalable reports the change in euros only, with deposits and withdrawals taken out, so the percentage is that change as a share of what the period began with - the value at its start plus what was paid in since, which is the value now less the change. A deposit inside the period is therefore no gain, and a period that reaches back before the account was opened counts from nought. **Change in percent** under **Settings → Content → Broker** switches it off.

![The overview's head with the period switch from 1D to Since purchase, 3M and 6M among them, and under the total value today's change in euros followed by Today and the change in percent in brackets](../../../assets/docs/scalable-card-percentage-3m-6m.png)
