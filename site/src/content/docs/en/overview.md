---
title: "Overview"
description: "What the Scalable Capital integration for Home Assistant does, who it is for, and the quick start."
---

Checking on a portfolio usually means opening the broker's app. This integration brings a Scalable Capital broker portfolio into Home Assistant in addition, laid out the way Scalable's own web app lays it out: the overview with its balance, every position with what it cost and what it has made, the watchlist, the price alerts and the transactions - and beside the broker the overnight savings account, the fixed-term deposits and the securities credit line.

It reads through **Scalable MCP**, the connection Scalable offers to AI assistants - Scalable publishes no other interface for software that is not its own app. Home Assistant already ships what is needed to talk to it, so there is no add-on and no extra program to install.

Typical reasons to use it:

- **See the portfolio on a dashboard.** The [Scalable card](card/) comes with the integration and reads like Scalable's web app: the same tabs, the same period switch, a page per security and per order. Nothing to download and no resource to register.
- **Keep an eye on it in one line.** The [Scalable Ticker card](ticker-card/) runs through the positions and the watchlist as a running ticker, a compact row or a carousel, and opens a security's page in a pop-up.
- **Know what a position has made.** Value, purchase value, average price and the unrealised return for every position - a figure Scalable does not report on its own and the integration works out from the transactions.
- **See the savings and the credit too.** The overnight account, every fixed-term deposit and the credit line, as sensors and as pages of the card, one dropdown away from the broker. A Scalable Wealth portfolio too.
- **Follow the watchlist and the price alerts** without opening the app: a price and today's change per entry, and how far each alert still is from the current price.
- **Use the figures anywhere.** Every value is a plain sensor, so history graphs, statistics, templates and automations work as with any other sensor.
- **Keep it apart by product and kind.** The broker, the overnight account, the fixed-term deposits and the credit line each get a group on the integration page; every kind of security - stocks, ETFs, … - gets one beside the broker's, and a value of its own.
- **Look, nothing more.** It only reads - see [Reading only](reading-only/) for what that rests on.

**Questions, feedback, or just want to see what others are doing with it?** Join the discussion on the [Home Assistant Community thread](https://community.home-assistant.io/t/scalable-capital-bring-your-broker-depot-into-home-assistant/1027344).

## Quick start

1. In Scalable's **web** version, switch on **Scalable MCP** ([Before you start](scalable-mcp/)).
2. **Install** via [Marketplace (HACS)](installation/#marketplace-hacs) or [manually](installation/#manual), then restart Home Assistant.
3. **Settings → Devices & Services → Add Integration**, search for "Scalable Capital", give the entry a name and sign in to Scalable ([Setting up](setup/)).
4. Put it on a dashboard: **Add card → Scalable Capital** gives you the [card that comes with the integration](card/), **Scalable Capital Ticker** its [ticker](ticker-card/). Or use the [sensors](entities/) in any card you like.

That is the whole setup. The other pages cover the individual parts in more depth.
