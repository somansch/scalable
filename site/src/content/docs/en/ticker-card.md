---
title: "The Scalable Ticker card"
description: "The securities as a running ticker, a compact row or a carousel, with a pop-up per security."
---

![The Scalable Ticker card in motion: the running ticker across the top, below it the compact row and the carousel, and beside them the same three formats in other sizes and with the short name in place of the name](/scalable/docs/scalable-ticker-card-overview.gif)

The integration's second card: the securities one after another, for where a whole card is too much - across the top of a dashboard, in a narrow column, beside other cards. It comes with the integration the same way as the [Scalable card](../card/), stands under **Scalable Capital Ticker** in the card picker and is suggested under **By entity** for the sensors of a position or a watchlist entry. In YAML it is just:

```yaml
type: custom:scalable-ticker-card
```

**Format** under **Settings → General** picks one of three:

- **Ticker** - one running line of all securities, without an end. It stops under the pointer.
- **Compact row** - one security at a time: logo, name, change, a small curve and the price. A swipe or a drag moves on.
- **Carousel** - tiles side by side, each with name, price, change, logo and a small curve.

Like the Scalable card, it **only shows**.

## What it goes through

**Shows** under **Settings → Content** says which securities:

- **Portfolio positions** - with a switch per group where groups are set up in Scalable's app, and one for the positions outside every group.
- **Watchlist** - a security that is also a position appears once.
- **Total value** - the portfolio as a whole in front of the rest: its value, its change over the chosen period and the curve of its return.
- **Securities** - a menu of everything the switches above let through, each with a tick. Untick the ones to leave out and apply. What Scalable adds to a list later appears by itself.

**Change over** names the period the change and the small curve cover, from **1D** to **1Y**; **Order** sorts by name, by value or by change. By value the positions come first and the watchlist entries follow by price.

## An entry

**What an entry shows** has a switch for each part: the [logo](../logos/), the Market Insights sparkle in front of the name, the short name - AAPL for Apple - the name, the price, the change, and in the compact row and the carousel the small curve. **Position value** under the price shows what the whole position is worth in place of the price of one share; a security that is only on the watchlist keeps its price.

## The pop-up

A click on a security opens its page in a pop-up, the same page as in the [Scalable card](../card-pages/#a-securitys-page): the price with its change, the two prices of Scalable's **Sell** and **Buy** buttons, Market Insights, the chart over **1D** to **MAX** and **Your position**. **Pop-up** under **Settings → Content** has a switch for the logo, Market Insights, the chart, the two prices and your position. A click on the sparkle opens the page with the Market Insights summary over it, and the clock on a security with several open orders lists them under the page.

Arrows at the top of the pop-up, the arrow keys and a swipe lead to the next security, in the ticker's own order. A click on **Total value** opens the portfolio's [Insights](../card-pages/#insights) curve instead - **Total return** or **Portfolio value**, over **1D** to **MAX**.

![The ticker card's pop-up on Siemens Energy: the arrows and 5 / 6 at the top, the logo and the name, the price with today's change, the sell and the buy price, the Market Insights line, the one-day chart, and Your position with its figures blurred](../../../assets/docs/scalable-ticker-card-pop-up.png)

## How it moves

Under **Settings → Animation**:

- **Seconds per security** - how long one stands before the next, 2 to 120; in the running ticker and with the continuous glide, how long one takes to pass.
- **Endless loop** - after the last security the first comes again, without the run back to the start. On by default.
- **Move on automatically** - off, you go through the securities by hand. It pauses under the pointer and while the pop-up is open.
- **Effect** - for the compact row: slide, cross-fade, roll up, split-flap or zoom fade. For the carousel: slide, continuous glide, focus, staggered fade-in or coverflow. **Duration** sets how long a change takes, 100 to 3000 milliseconds.

![Four compact rows changing from one security to the next, each with another effect: cross-fade, roll up, split-flap and zoom fade](/scalable/docs/scalable-ticker-card-animations-compact-row.gif)

![Four carousels in motion, each with another effect: continuous glide, focus, staggered fade-in and coverflow](/scalable/docs/scalable-ticker-card-animations-carousel.gif)

Where the device asks for less motion, the effects give way to the plain slide, and the running ticker stands still and is moved by hand.

With the keyboard, the running ticker and the compact row are one stop each: Enter opens the security in front, and the pop-up's arrows lead on from there.
