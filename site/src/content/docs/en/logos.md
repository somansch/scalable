---
title: "Logos and short names"
description: "Where the cards get a security's logo and short name, and what leaves your Home Assistant for it."
---

Scalable names a security by its ISIN and hands out neither a logo nor the short name it trades under. The cards get the two from public services that need no account:

- **The logo** from [Parqet](https://www.parqet.com/)'s logo service.
- **The short name** - AAPL for Apple - from [OpenFIGI](https://www.openfigi.com/), which lists every exchange a security trades on. The integration picks one of them: for a stock a listing on one of the large US exchanges - a German stock excepted - else the exchange of its home country, else the German one; for an ETF the German one.

What leaves your Home Assistant for this is the **ISIN of each security a card shows** - nothing about you, your account or what you hold of it. It is Home Assistant that asks, not the browser: once per security, and the answer is kept for 30 days in Home Assistant's own storage, so the two services see one Home Assistant now and then rather than every open dashboard. A service that does not answer is left alone for a quarter of an hour.

The Scalable card asks for the securities whose logo it draws - the entries of its lists while **Symbol** under **Settings → List** is on, and a security whose page is opened. The ticker card asks for every security it goes through.

A security without a logo keeps a round symbol with its first letter, and Scalable's own ETFs carry Scalable's mark. The logos belong to their owners.
