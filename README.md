<!-- ha-marketplace:exclude-start -->
# <img src="https://raw.githubusercontent.com/somansch/scalable/main/custom_components/scalable/brand/icon.png" width="40" height="40" align="top"> Scalable Capital Integration for Home Assistant - your broker portfolio as sensors and as a card

[![Marketplace (HACS)](https://img.shields.io/badge/Marketplace%20%28HACS%29-Default-41BDF5?style=for-the-badge&logo=homeassistantcommunitystore&logoColor=white)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=scalable&category=Integration)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2026.9%2B-41BDF5?style=for-the-badge&logo=homeassistant&logoColor=white)](https://www.home-assistant.io/)
[![License](https://img.shields.io/github/license/somansch/scalable?style=for-the-badge)](https://github.com/somansch/scalable/blob/main/LICENSE)
[![Downloads](https://img.shields.io/github/downloads/somansch/scalable/total?style=for-the-badge&label=Downloads)](https://github.com/somansch/scalable/releases)
[![Downloads latest](https://img.shields.io/github/downloads/somansch/scalable/latest/total?style=for-the-badge&label=Downloads%20latest)](https://github.com/somansch/scalable/releases/latest)
[![Version](https://img.shields.io/github/v/release/somansch/scalable?style=for-the-badge&label=Version&color=e83ef7)](https://github.com/somansch/scalable/releases/latest) <!-- ha-marketplace:exclude-end -->
[![Website](https://img.shields.io/badge/Website-Docs%20%26%20Live%20Demo-E17000?style=for-the-badge)](https://somansch.github.io/scalable/)
[![Buy me a coffee](https://img.shields.io/badge/-Buy%20me%20a%20%E2%98%95%2F%F0%9F%8D%BA-ff6b6b?style=for-the-badge&logo=buymeacoffee&logoColor=white)](https://buymeacoffee.com/ou4lgpvlju)

**Available languages:** English, Deutsch, Français, Italiano, Español, Nederlands

> **Unofficial.** Not affiliated with, endorsed by or supported by Scalable Capital. "Scalable" and its logo are trademarks of Scalable Capital GmbH.

<img src="https://raw.githubusercontent.com/somansch/scalable/main/docs/scalable-card-overview.png" alt="The Scalable card's overview: the broker's head with its plan, the total value with today's change and a curve beside it, the cash balance with what can be invested, and the positions under Stocks and ETFs, each with its logo, a small curve, its change and its price - two of them with an open order, one with the Market Insights sparkle; beside it the watchlist, and a third card on the overnight savings account. Amounts and the names of the other positions are blurred" width="60%">

<img src="https://raw.githubusercontent.com/somansch/scalable/main/docs/scalable-ticker-card-overview.gif" alt="The Scalable Ticker card in motion: the running ticker across the top, below it the compact row and the carousel, and beside them the same three formats in other sizes and with the short name in place of the name" width="100%">

**[Website and documentation](https://somansch.github.io/scalable/)** - try both cards live in your browser, and read how every part works, in 6 languages.

## Overview

Checking on a portfolio usually means opening the broker's app. This integration brings a Scalable Capital broker portfolio into Home Assistant in addition, laid out the way Scalable's own web app lays it out: the overview with its balance, every position with what it cost and what it has made, the watchlist, the price alerts and the transactions - and beside the broker the overnight savings account, the fixed-term deposits and the securities credit line.

It reads through **Scalable MCP**, the connection Scalable offers to AI assistants - Scalable publishes no other interface for software that is not its own app. Home Assistant already ships what is needed to talk to it, so there is no add-on and no extra program to install.

Typical reasons to use it:

- **See the portfolio on a dashboard.** The [Scalable card](https://somansch.github.io/scalable/docs/card/) comes with the integration and reads like Scalable's web app: the same tabs, the same period switch, a page per security and per order. Nothing to download and no resource to register.
- **Keep an eye on it in one line.** The [Scalable Ticker card](https://somansch.github.io/scalable/docs/ticker-card/) runs through the positions and the watchlist as a running ticker, a compact row or a carousel, and opens a security's page in a pop-up.
- **Know what a position has made.** Value, purchase value, average price and the unrealised return for every position - a figure Scalable does not report on its own and the integration works out from the transactions.
- **See the savings and the credit too.** The overnight account, every fixed-term deposit and the credit line, as sensors and as pages of the card, one dropdown away from the broker. A Scalable Wealth portfolio too.
- **Follow the watchlist and the price alerts** without opening the app: a price and today's change per entry, and how far each alert still is from the current price.
- **Use the figures anywhere.** Every value is a plain sensor, so history graphs, statistics, templates and automations work as with any other sensor.
- **Start the curve before the setup.** Home Assistant knows the portfolio from the day you set the integration up. The [history import](https://somansch.github.io/scalable/docs/history-import/) loads its value from before that, from an export of Scalable's own command line - optional, and done once.
- **Keep it apart by product and kind.** The broker, the overnight account, the fixed-term deposits and the credit line each get a group on the integration page; every kind of security - stocks, ETFs, … - gets one beside the broker's, and a value of its own.
- **Look, nothing more.** It only reads - see [Reading only](https://somansch.github.io/scalable/docs/reading-only/) for what that rests on.

**Questions, feedback, or just want to see what others are doing with it?** Join the discussion on the [Home Assistant Community thread](https://community.home-assistant.io/t/scalable-capital-bring-your-broker-depot-into-home-assistant/1027344).

## Quick start

1. In Scalable's **web** version, switch on **Scalable MCP** ([Before you start](https://somansch.github.io/scalable/docs/scalable-mcp/)).
2. **Install** via [Marketplace (HACS)](#marketplace-hacs) or [manually](#manual).
3. **Settings → Devices & Services → Add Integration**, search for "Scalable Capital", give the entry a name and sign in to Scalable ([Setting up](https://somansch.github.io/scalable/docs/setup/)).
4. Put it on a dashboard: **Add card → Scalable Capital** gives you the [card that comes with the integration](https://somansch.github.io/scalable/docs/card/), **Scalable Capital Ticker** its [ticker](https://somansch.github.io/scalable/docs/ticker-card/). Or use the [sensors](https://somansch.github.io/scalable/docs/entities/) in any card you like.

That is the whole setup. The [documentation](https://somansch.github.io/scalable/docs/) covers the individual parts in more depth.

## Documentation

The documentation lives on the [website](https://somansch.github.io/scalable/docs/):

- [Switch Scalable MCP on](https://somansch.github.io/scalable/docs/scalable-mcp/), [Setup](https://somansch.github.io/scalable/docs/setup/) and [Options](https://somansch.github.io/scalable/docs/options/) - the access level, signing in, the update interval
- [Entities](https://somansch.github.io/scalable/docs/entities/) - every sensor and every attribute, for your own templates
- [Automations](https://somansch.github.io/scalable/docs/automations/) - with the `scalable.refresh` action and its answer
- [Import history](https://somansch.github.io/scalable/docs/history-import/) - the portfolio's course from before the setup, with the `scalable.import_history` action
- [The Scalable card](https://somansch.github.io/scalable/docs/card/), [its pages](https://somansch.github.io/scalable/docs/card-pages/) and its [visual editor](https://somansch.github.io/scalable/docs/card-editor/)
- [The Scalable Ticker card](https://somansch.github.io/scalable/docs/ticker-card/) and its [visual editor](https://somansch.github.io/scalable/docs/ticker-card-editor/)
- [Reading only](https://somansch.github.io/scalable/docs/reading-only/) - what "it only reads" rests on
- [Logos and short names](https://somansch.github.io/scalable/docs/logos/) - the two services Home Assistant asks, and what it sends them
- [Good to know](https://somansch.github.io/scalable/docs/good-to-know/)

## Installation

Needs Home Assistant **2026.9** or newer.

### What you get

Three things, in one download:

- The **integration** itself.
- The **[Scalable card](https://somansch.github.io/scalable/docs/card/)** and the **[Scalable Ticker card](https://somansch.github.io/scalable/docs/ticker-card/)**. Served by the integration and handed to every dashboard, so there is no file to copy into `www` and no resource to register.
  After the first installation, load the dashboard page once - a page that is already open holds nothing of the card yet. From then on an update reaches every open page by itself: after Home Assistant restarts, the card checks which version is served and takes the new one over in place, with no reload and no cache to clear.

### Marketplace (HACS)

The recommended way. Scalable Capital is in the default list of the Marketplace - the store Home Assistant 2026.11 ships, HACS on earlier versions - so there is no repository to add:

[![Open Marketplace repository on My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=scalable&category=Integration)

1. Click the button above, or open Marketplace (HACS) in Home Assistant and search for "Scalable Capital"
2. Click **Download**

### Manual

Download `scalable.zip` from the [latest release](https://github.com/somansch/scalable/releases/latest) and extract it to `config/custom_components/scalable`:

```bash
mkdir -p custom_components/scalable
cd custom_components/scalable
wget https://github.com/somansch/scalable/releases/latest/download/scalable.zip
unzip scalable.zip
rm scalable.zip
```

A manual install needs no separate resource step for the card either: the integration serves it on every start.

## Help and Contribution

If you find a problem, feel free to open an [issue](https://github.com/somansch/scalable/issues) and I will do my best to help. If you have something to contribute, your help is greatly appreciated! If you want to add a new feature, please open an issue first before working on the pull request so we can discuss the details.

## Disclaimer

This custom integration is not officially endorsed or supported by Scalable Capital. Use it at your own risk, and make sure you comply with all relevant terms of service.

It talks to **Scalable MCP**, the interface Scalable offers for AI assistants, with your own sign-in and only through tools Scalable declares read-only. Figures it works out itself - purchase values, returns - can differ from Scalable's own, and what Scalable shows in its app is what counts.

**This is not investment advice.** The integration and its card only show what your own account holds; nothing in them, in this README or in its screenshots is a recommendation to buy, sell or hold anything. The securities that appear in the examples and screenshots - Caterpillar and Siemens Energy among them - are there to show how the card looks, not as a recommendation.

---

[![Buy Me A Coffee](https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png)](https://buymeacoffee.com/ou4lgpvlju)
