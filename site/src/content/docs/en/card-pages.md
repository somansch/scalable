---
title: "The card's pages"
description: "The Scalable card's tabs and pages: overview, a security's page, price alerts, savings plans, transactions, insights and the other products."
---

## Overview

The total value with its change over the chosen period - **1D, 1W, 1M, 3M, 6M, YTD, 1Y, Since purchase** - in euros and, in brackets after the period's name, in percent - and the portfolio's curve beside it; **Opens with** under **Settings → Content → Broker** says which of the eight the switch offers and which it starts on; a click on the curve opens [Insights](#insights). Below, the cash balance - with what can be invested in brackets where that differs, as with a credit line drawn on - the positions under a heading per kind of security - Stocks, ETFs, … - or, with **Scalable's groups** switched on in place of the kinds and groups made in Scalable's app, under those groups, each folded to its name and value until opened, the positions outside every group under **Ungrouped** - the crypto value and the watchlist.

On a weekend or a holiday the one-day view names the trading day it describes - *Friday*, say - in place of *Today*.

Every entry carries the security's [logo](../logos/), its value, its open orders - the clock is a link to them - the amount of its savings plan, a small curve, the change and the price. Where Scalable has [Market Insights](#a-securitys-page) on a security, a sparkle opens them straight from the list. Under *Since purchase* a position shows its return in percent and euros instead. A section folds with a click on its heading.

A security a savings plan saves into stands under **Savings plans**, a heading like the kinds with the value of what stands under it - from the day the plan exists, so before the first run with no value yet. Grouped by kind, every security with a plan stands there, held or not; with Scalable's groups or no grouping, a held one keeps its place. **Savings plans** under **Settings → Content → Broker** switches the heading off.

![The lower part of the overview: the crypto value, and the watchlist with a logo, a curve, the change and the price per entry](../../../assets/docs/scalable-card-watchlist.png)

## A security's page

A click on an entry opens the security's own page:

- the price with its change over the chosen period, and the two prices of Scalable's **Sell** and **Buy** buttons;
- **Market Insights**, while Scalable has them: its AI summary of the news about the security in one line, a click away from the whole text and the headlines it was made from, newest first;
- a chart over **1D** to **MAX** that reads off the moment and the price under the pointer and marks the current price at its end, green above the period's starting price and red below it;
- a bell with the number of its waiting price alerts, which leads to them;
- **Your position** - value, purchase value, quantity, average price and unrealised return;
- the security's own transactions and open orders.

While the security cannot be traded - outside weekdays 06:00 to 23:00 German time, the hours Scalable trades in and the charts run on, or once Scalable marks the price as outdated - a moon stands in front of the price; crypto trades round the clock. Once Scalable marks the price as outdated, the one-day view names the day the price is from instead of *Today*.

![Market Insights on a security's page: the heading with the sparkle, how long ago it was written, and the one-line summary of the news with an arrow to the whole text](../../../assets/docs/scalable-card-market-insights.png)

![A position's page: Siemens Energy with its logo, its price, the month's change, the sell and the buy price, the Market Insights line, a month's price chart with the current price marked at its end, the position's value, quantity and return - blurred - and its open sell order](../../../assets/docs/scalable-card-active-asset.png)

![A watchlist entry's page: the year-to-date chart, green above the starting price and red below it, with no position and no transactions](../../../assets/docs/scalable-card-watchlist-asset.png)

## Price alerts and savings plans

**Price alerts** lists the securities that have alerts. The chosen one shows its price, every alert still waiting with how far it is from the current price, and the ones already triggered with the moment they were reached.

**Savings plans** opens with the monthly savings rate - a plan that runs every two months counts half, a yearly one a twelfth - and lists each plan with a badge for its amount, how often it runs, in how many days it is due and its inflation adjustment where one is set. A search field goes by name and ISIN, and the button beside it sorts by name, savings rate or next run, each either way.

![The Savings plans tab: the monthly savings rate of €125.00 beside the sort button and the search field, and two plans, each with a badge with its amount, how often it runs, when it is due and, where set, its inflation adjustment](../../../assets/docs/scalable-card-saving-plans.png)

![The Price alerts tab: four securities with their number of alerts on the left, and on the right Caterpillar's price with its alert and how far above the current price it is](../../../assets/docs/scalable-card-price-alerts.png)

## Transactions

Open orders first, the rest under their day, with a search and three filters as in the web app. **Date** offers the last 7, 30 and 365 days or a span of your own and names what was chosen; **Type** and **Status** are check lists that show how many are ticked. Deposits and withdrawals carry their own symbol, the amount in green or red - a transfer inside Scalable counts as a withdrawal and stays in plain text. A distribution shows coins and a green amount, fees a receipt, and securities booked in or out a briefcase; a sale's proceeds are green as well.

A click opens the transaction's own page: ordered and executed quantity, limit and stop price with their distance to the current price, validity, trading venue, execution price, amount, the history of the order and the reference Scalable gives it.

![The Transactions tab with a date span, two types and three statuses chosen and the Status menu open with its five check boxes, over the open sell orders with their names blurred](../../../assets/docs/scalable-card-transactions-filters.png)

## Insights

The portfolio's **Total return** or **Portfolio value** as a curve, over **1D** to **MAX**. Both curves run on trading time, the way the web app's do - weekdays from 06:00 to 23:00 German time, whatever clock the browser runs on, with no nights and no weekends in them - and every period opens on the close of the day before its first day, which is where the return stands at nought: **1W** a week ago, **1M** the same day a month ago, **YTD** on 1 January. The clock stands still from the close to the next open, so at midnight the charts are what they were at 23:00. **1D** is the trading day before, in grey, and the present one; a period that reaches back before the first record runs flat from its start. Along the bottom a day names its two days, a week its trading days, a month every seventh day and the longer periods their months. The return is drawn the way the web app draws it: from nought at the period's start, with deposits and withdrawals taken out, so a payment into the account is no gain; the curve ends on Scalable's own figure for the period. Both curves come out of the value Home Assistant has recorded for the portfolio.

The pointer reads off the moment and the figure: the time on a day, date and time on a week or a month, the date from three months up. Where nothing was recorded - Scalable waiting for a new sign-in, Home Assistant switched off - the curve breaks and the stretch is grey.

![The Insights tab: the portfolio's total return over a month as a curve, red below zero and green above](../../../assets/docs/scalable-card-insights.png)

## Overnight savings, fixed-term deposits and credit

**Overnight savings** shows the balance, the interest rate, the next payout and what it is expected to bring, and the account's transactions with a search - under the figures, on a tab of their own, or both.

**A fixed-term deposit** shows its amount, rate and end date, and a ring that runs through the term with the interest run up so far, to nine places: the cents bright, the rest dimmed, as the web app has it.

**Credit** shows what is drawn on the securities credit line, a bar of the line - used against free - and below it what is used, what is left and the line itself.

**Wealth** shows what a managed portfolio is worth and below it what it has made, the simple and the time-weighted return and the day Scalable valued it.

![The overnight savings page: the balance, the interest rate, the next payout date, the expected amount with the interest accrued so far, and the account's transactions](../../../assets/docs/scalable-card-overnight.png)

![A six-month fixed-term deposit: the balance, the interest rate, the amount and the end date with auto-renewal off, and the ring with the interest run up so far](../../../assets/docs/scalable-card-fixed-term.png)

![The credit page: what is used, the usage bar of the credit line, and the used, available and total amounts below](../../../assets/docs/scalable-card-credit.png)
