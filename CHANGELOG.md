# Changelog

All notable changes to this integration are documented here.

## v3.2.3

### Fixed
- **An exchange holiday is no longer drawn as a trading day.** On a weekday without trading - Christmas Eve, Good Friday - the one-day curves took the holiday for the present day: a flat line, with the last trading day in grey before it. Such a day now counts like a Sunday, so the curves stand on the last trading day and the day before it, as in Scalable's own app. The longer periods leave the holiday out as well. The days come from the `holidays` library, which Home Assistant brings along, in its calendar for Xetra.

## v3.2.2

### Fixed
- **A corrected trade no longer hides the purchase value.** When Scalable cancels a settled trade and books it again, the history holds the trade, its cancellation and the correction. The trade was counted twice, so the quantity did not match the position and the purchase value and the return read unknown. The cancelled trade is now left out.

## v3.2.1

### Changed
- **The refresh button is a pill.** It carries the symbol and, beside it, how long ago the figures were read - "4 min ago". Its block under **Layout** is called **Refresh button** now, in the place of **Last updated**, and sets its symbol and the symbol's size, its colour, its background with a colour of its own, and the font. What you had set for the text's colour and font still applies.
- **Transactions read like in Scalable's own list.** A distribution has the coins as its symbol and its amount in the gain colour. Fees have a receipt and are called **Fees**. The bookings of a subscription - an IPO, for one - are named **Subscription**, **Booked in** and **Booked out**, with a briefcase for the two bookings. Money moved from the broker to another Scalable product is a **Withdrawal** with its amount in the plain text colour.

### Fixed
- **The small curves had one colour in the iOS app.** In Home Assistant's app on an iPhone the coloured part of a curve was drawn in the loss colour throughout, also where it ran above its starting line. It is drawn in the gain colour above and in the loss colour below again, as in a browser.

## v3.2.0

### Added
- **The portfolio's course from before the integration was set up.** Home Assistant knows the portfolio from the day of the setup, so the card's curve started there. The new action `scalable.import_history` fills in the time before, from exports of Scalable's own command line, the Scalable CLI: one command on your computer writes them into a file, and you paste its content into the action. It writes the portfolio's value into the statistics of the sensor **Total value** - one value per day for the long run, finer steps for the last month and the last week - and the return since the first purchase into those of **Change since purchase**. Only the time before Home Assistant's own first figure is filled; nothing recorded is changed. The steps are in the [documentation](https://somansch.github.io/scalable/docs/history-import/).

### Changed
- **A curve whose record is finer in one part than in another keeps an even time axis.** The chart sets its values side by side, so a month imported in steps of two hours with its last week in hours showed that week twice as wide. Such a curve is thinned to the spacing its period starts with. A curve Home Assistant recorded itself is not affected.

### Removed
- **The note under the portfolio's curve**, "Recorded by Home Assistant since the integration was set up", and its switch under **Layout → Chart**. With an imported history it no longer says where the curve comes from.

## v3.1.0

### Added
- **Scalable Wealth.** A Wealth portfolio - one Scalable manages - becomes a device of its own in a new group **Wealth**, with four sensors: its value, its return in euros, the simple rate of return and the time-weighted return in percent. The Scalable card offers each one in its product dropdown, with a page of its own: the value, what it has made, both rates of return and the day Scalable valued it. **Wealth** under **Settings → General** takes it off the card, and **Layout → General** has its symbol, its name and its figure. A cancelled portfolio gets no device.
- **Estimated taxes.** A sensor on the broker's device with the taxes Scalable estimates - a figure that comes with the cash balance.
- **The refresh action answers with both.** `scalable.refresh` returns `estimated_taxes` with the portfolio and a list `wealth`.
- **A website with the documentation and a live demo.** [somansch.github.io/scalable](https://somansch.github.io/scalable/) has both cards to try in the browser, on a made-up account and with their real editors, and the documentation in six languages. The README is short now and points there.

### Changed
- **Group and device names follow Home Assistant's language.** The groups on the integration page - **Overnight savings**, **Broker · Stocks** and the others - and the devices of the watchlist, the price alerts and the credit line are named in the language Home Assistant is set to: German, French, Italian, Spanish or Dutch, and English otherwise. A group that still carries its starting title is retitled when the integration loads; one you renamed is left alone.
- **Two more of Scalable's tools are read.** The list of tools the integration may call grows from eighteen to twenty, by the two for Wealth. Like the others they are checked at every start to be declared read-only by Scalable - see [Reading only](https://somansch.github.io/scalable/docs/reading-only/).

### Fixed
- **Dutch: the editor's second part is called Opmaak.** It was headed *Layout* while its tooltips pointed to *Opmaak*.

## v3.0.1

### Fixed
- **No more deprecation warning under Home Assistant 2026.12.** Home Assistant 2026.12 changed what a device's description is in its code, and reports the old way of handing it on as deprecated - one warning per start, for the portfolio's device. The integration now registers that device the way that works in both the new and the older versions. Nothing changes for the devices or their entities.

## v3.0.0

**From this version on, Home Assistant asks two public services about the securities the cards show** - Parqet for a logo and OpenFIGI for the short name - and sends each the security's ISIN, nothing else. See **Logos and short names** below and in the README.

### Added
- **A second card: the Scalable Capital Ticker.** `custom:scalable-ticker-card` runs through the securities of a portfolio in one of three formats - a **running ticker**, a **compact row** that shows one security at a time, or a **carousel** of tiles - and opens a security's page in a pop-up on a click: the price with its change, the sell and the buy price, Market Insights, the chart over 1D to MAX and your position. Arrows in the pop-up, the arrow keys and a swipe lead on to the next security. It comes with the integration like the first card and stands under **Scalable Capital Ticker** in the card picker.
- **What the ticker goes through.** The portfolio's positions - with a switch per group where groups are set up in Scalable - the watchlist, or both; a security on both appears once. **Securities** opens a menu of them all with a tick each, to take single ones out. **Total value** puts the portfolio as a whole in front: its value, its change over the chosen period and the curve of its return, and a click opens the Insights curve in the pop-up.
- **What an entry shows.** The logo, the Market Insights sparkle, the short name, the name, the price - or, with **Position value**, what the position is worth - the change over a period of your choice from 1D to 1Y, and in the compact row and the carousel a small curve. The order is by name, by value or by change.
- **How it moves.** Seconds per security, an endless loop, and a switch for moving on by itself, which pauses under the pointer and while the pop-up is open. The compact row changes by sliding, cross-fading, rolling up, as a split-flap board or with a zoom; the carousel slides, glides without a stop, brings the front tile into focus, fades a page in tile by tile or turns as a coverflow. Where the device asks for less motion, the effects give way to the plain slide and the running ticker stands still, to be moved by hand.
- **A Layout of its own.** The card background, a background for the carousel's tiles, the colours for gain and loss, colour and font of every part of an entry, and under **Pop-up** the name, the price, the Market Insights texts, the chart and the heading over your position.
- **Logos and short names.** An entry carries the security's logo in both cards, and the ticker card can show its short name - AAPL for Apple. Scalable hands out neither: the logo comes from Parqet's logo service and the short name from OpenFIGI, each asked with the security's ISIN. Home Assistant asks, not the browser - once per security, and the answer is kept for 30 days - so the two services see one Home Assistant now and then rather than every open dashboard. A security without a logo keeps the round symbol with its first letter; Scalable's own ETFs carry Scalable's mark.
- **Both cards are offered for an entity.** Under **Add card → By entity**, the Scalable card is suggested for every entity of the integration and the ticker card for the sensors of a position or a watchlist entry - for a watchlist entry already set to the watchlist.

### Changed
- **The symbol in front of an entry is the security's logo** where there is one - in the Scalable card's lists and at the top of a security's page. **Symbol** under **Settings → List** still switches it off in the lists.

### Fixed
- **A deposit over the weekend is no gain in the one-day curve.** Scalable dates a deposit to midnight. One booked between Friday's close and Monday's first value lay outside the stretch in which the return curve looks for the jump it made, and stayed in the curve as a rise. It is now taken out at the first value after it, however long the gap.
- **The one-day return starts from the close Scalable reckons with.** The last value Home Assistant recorded the day before can be minutes short of the close, and the whole day's curve stood off by the difference. The day now starts from the close worked back from Scalable's own figure for the day, and ends on that figure.
- **The suggested card names the right account.** With more than one Scalable account the suggestion under **By entity** was meant to carry the account of the picked entity and did not; it does now.

## v2.4.0

### Added
- **Market Insights.** Scalable's AI summary of the news about a security, as on its page in the app: one line on the security's page between the price and the chart, a click away from the whole text, the note Scalable puts under it and the headlines it was made from, newest first. Where Scalable has a summary, a sparkle after the value on an entry of the portfolio or the watchlist opens the same pop-up from the list. Scalable hands out the headlines without a link, so the articles themselves stay in its app. **Market Insights** under **Settings → Content → Broker** and under **Settings → List** switches each off; **Layout** has the sparkle, the heading, the line and the pop-up's three texts.
- **Savings plans in the overview.** A security a plan saves into stands in the portfolio under a heading of its own with its value, as the kinds do - from the day the plan exists, before the first run has bought anything. Grouped by kind, every security with a plan stands there, held or not; with Scalable's groups or no grouping, a held one keeps its place. **Savings plans** under **Settings → Content → Broker** switches the heading off. Every entry with a plan carries a badge with its amount; **Settings → List** and **Layout → List** have its switch, symbol and colours.
- **Filters on the Transactions tab as in the web app.** **Date** offers the last 7, 30 and 365 days or a span of your own and names what was chosen; **Type** and **Status** are check lists that show how many are ticked. Expired and rejected orders can be told apart now - they used to count as executed.
- **Search and sort on the Savings plans tab.** The search goes by name and ISIN; the sort button opens the web app's menu - name, savings rate or next run, each either way - and shows the order in force.
- **A symbol of your own** for the open orders' badge and for the sparkle, under **Layout → List**.

### Changed
- **The Savings plans tab reads like the web app's.** The monthly savings rate over the plans - a plan that runs every two months counts half, a yearly one a twelfth - and per plan a badge with its amount, how often it runs and in how many days it is due. All five rhythms have their names, and an inflation adjustment is shown where one is set.
- **The one-day view names its day.** On a weekend or a holiday the overview says which trading day the figures and the curve describe - Friday, say - in place of *Today*, and a date once that day is a week or more back.
- **Layout shows what is drawn.** The big figures, the section headings, a position's value and the price are drawn bold, and the **Bold** switch now stands on for them and can take it away.

### Fixed
- **The columns of a list line up.** On a narrow card the change and the price drifted apart from entry to entry; every list now shares its columns across all its entries, right-aligned.
- **The value beside a kind's heading follows its own switches.** It used to inherit the heading's bold.

## v2.3.0

### Added
- **3 months and 6 months on the overview's period switch.** The web app keeps the two for a security's own page; the card now offers them for the whole portfolio too - the change in the head, every position's change and the portfolio curve follow the switch as for the other periods. **Opens with** under **Settings → Content → Broker** says which the overview starts on - any of the eight - and, beside it, which the switch offers: a switch per period, the way the Annuals card's calendar navigation has it.
- **The change in percent, in brackets after the period's name - and after the Total return under Insights.** Scalable only reports the change in euros; the percentage is the change as a share of what the period began with - the value at its start plus what was paid in since, which is the value now less the change, so a deposit inside the period does not read as a gain. **Change in percent** under **Settings → Content → Broker** switches it off.
- **Change 3 months** and **Change 6 months** as sensors on the Broker device, beside the other periods.

### Fixed
- **A tooltip in a tab's last row stays whole.** The editor's panels clip what runs past their rounded corners, and a tooltip opening below the last row of a tab - the only way when that row is scrolled to the top of the dialog - ran into that edge and lost its last lines on a narrow screen, where a tooltip is tall. The tooltips are placed in the window now, the way the TomTom and Annuals editors place theirs, so no panel edge cuts them.

## v2.2.1

### Fixed
- **Loads on Home Assistant 2026.11.** The November release ships version 2 of the MCP library this integration reads Scalable with, and that version renamed the error class, moved the transport from httpx to httpx2, pages the tool list by a params object, yields two streams instead of three and spells its result fields snake_case - so v2.2.0 failed to load there with "cannot import name 'McpError'". The client now reads whichever version is installed and works with both, on 2026.9 and 2026.10 as before. Version 2 also checks every tool answer against its schema with jsonschema, which reads its schema files from disk when first imported - in the event loop, which Home Assistant flags; the import now happens when the integration loads, off the loop.
- **The colour menus in the card editor stay in view.** The menu beside every colour field opens towards the side with more room and is capped to it. Which room that was, the card measured against the first scrolling box above the editor - and in some dialogs that is not the box that actually clips the menu. Opened upwards near the top of a block, the menu then ran off the top of the dialog, with its first entries out of reach. It now measures against every box that really clips it, and keeps at least room for about three entries.

## v2.2.0

### Added
- **Refresh as an action and as a button.** `scalable.refresh` reads Scalable again now and waits for it; called with a response, it answers with the portfolio value, the cash, the balances of the overnight and fixed-term accounts, the credit line and the moment of the read - so an automation with a long update interval can ask for fresh figures and act on them. The entry is named only when more than one is set up. The **Refresh** button on the Broker device does the same from a dashboard without the card ([#3](https://github.com/somansch/scalable/issues/3)).
- **Last update** as a diagnostic sensor on the Broker device: when Scalable was last read successfully, the moment the card has shown all along.
- **Update interval** as a configuration entity on the Broker device: the same option the options dialog sets, in minutes, taken over at once.
- **An updated card reaches every open page by itself.** A dashboard that is open while Home Assistant restarts is not served again, and the dashboards' resources are read once per page - so a new version of the card used to show up only after a reload, and only after a hard one where a service worker kept the old file. The card's loader, which stays in the page, now asks the integration after every reconnect which version it serves and fetches a newer one into the page; the new file takes over the registered elements and redraws every card and editor on the page, the editor's open panel and tabs included. No reload, no message. The first installation is the one page that cannot do this - it holds nothing of the card yet - and still needs the page loaded once.

### Changed
- **A hole in the record is bridged, not banded.** Hours in which nothing could be read used to show as a grey band with the curve lifted on either side - on a day's chart a thin grey bar. The curve now runs across the hole as a grey straight line from the last figure read to the first read after, and the hover still says nothing was read there.
- **The overnight accounts: every one Scalable gives out, named like the app** ([#1](https://github.com/somansch/scalable/issues/1)). Scalable answers for several overnight accounts only by id. The integration now reads the account list from Scalable's refusal in either of its shapes - a structured error or the JSON document as text, no longer cut off at 300 characters - keeps every account id it has seen per entry, asks for each of them on every update, and takes further ids typed under **Settings → Overnight account ids**. Each account reads what the app calls it: "Tagesgeld junior" for a child's account, "Tagesgeld" with the owner's first name for a personal one, without the entry's name in front; two that still read alike are numbered. Since the end of October 2026 Scalable's interface picks the personal account by itself and refuses a junior account even by its id ("not accessible"), so junior accounts are missing for now: the refusal is logged once, the id is kept, and the account comes back by itself once Scalable gives it out again.
- **The log says what an update found, and what is missing.** With debug logging on, every update ends with one line of counts - positions, watched securities, alerts, transactions, savings plans, overnight and fixed-term accounts, groups. A product Scalable will not answer for is said once at info level, with Scalable's code, instead of only at debug ([#1](https://github.com/somansch/scalable/issues/1)).

### Fixed
- **The card editor's tooltips open the right way inside a Bubble Card pop-up editor.** Opened from the pencil in Bubble Card's pop-up editor, the page under the dialogs ends up scrolled away; the card then took the page's body, an overflow-hidden box far above the window, for something that clips the dialog, so a tooltip in a top row stayed above its icon, cut off, instead of opening below it. A fixed dialog is not clipped by the page it floats over, and the tooltips now know that.

## v2.1.0

### Added
- **Every overnight account.** Scalable names the overnight account by itself only while there is one; with several - a personal and a junior account, say - it refused, and the integration showed none ([#1](https://github.com/somansch/scalable/issues/1)). It now reads the accounts Scalable names in that answer, one by one: a device per account under **Overnight savings**, and an entry per account in the card's product dropdown. An installation that had one account keeps its entity ids and their history. Should Scalable change the wording of that answer, the log says so.
- **Scalable's portfolio groups on the card.** Groups made in Scalable's app - "My stocks", "My ETFs" - arrange the overview's positions the way the app does: each group folded to its name and value, its return since purchase beside it, a click opens it; what lies outside every group stands under **Ungrouped**. **Scalable's groups** under **Settings → Content → Portfolio** switches it on in place of **Group by kind** - one arrangement or the other, or neither; a card from before keeps its kinds.

## v2.0.0

### Added
- **Overnight savings and fixed-term deposits.** The savings products beside the broker - "Tagesgeld" and "Festgeld" - are read with every update. The overnight account becomes a device with its balance, interest rate, accrued interest and next payout; every fixed-term account one with its amount, rate, accrued interest and end date. On the card the overnight page shows the balance, the rate, the next payout with what it is expected to bring, and the account's transactions with a search - under the figures, on a Transactions tab of their own, or both. A fixed-term page shows the amount, rate and end date, and a ring that runs through the term with the interest run up so far, to nine places: the cents bright and the rest dimmed, as the web app has it.
- **Credit.** The securities credit line is read off the cash breakdown: a **Credit** device with what is drawn on the line, the line and what is left, and a page on the card - "Used" over the figure, the web app's bar of the line, and the three figures under it. The bar's colour and thickness are a Layout element. Scalable's interface does not give the rate or the next interest date, so the page goes without them.
- **A dropdown switches between the products.** Under the title, as wide as its longest entry: the **Broker**, the **Overnight savings**, each **Fixed-term deposit** and the **Credit**, the way the web app's start page offers them. It is only there when two or more products are offered and the account has them; without a title it takes the title's line. Under **General** the editor says which products the card offers and which it starts on - **Start with** offers only the ones switched on; switched off, the dropdown pins the card to that one.
- **A head for every product.** Above the tabs, the product's symbol on a disc, its name and a line under it. For the broker that line is the plan, read off its monthly fee booking ("Entgelt PRIME+ Broker"), since Scalable's interface names it nowhere else; a plan without a fee leaves the line empty. The head and the symbol each have a switch, and the symbol, the disc's colour, the name and the line can be changed under Layout.
- **What can be invested.** The overview's Cash section carries it in brackets behind the balance, the way the web app does - whenever the two differ: with a credit line drawn on, with orders still open.
- **The card says when Scalable waits for a new sign-in.** Its update time and its refresh symbol turn red, and both name the repair under Settings → Repairs, until the sign-in has been renewed; the figures stay the last ones read. The Insights curves - the return and the value - grey the stretch nothing was read for instead of drawing a line across it, and the hover says "Nothing read" there; the small curve beside the total value does the same.

### Fixed
- **The open tab and the chosen period keep Scalable's own colour.** With a gain colour of one's own set, the open tab, the line under it and the chosen period took that colour too; the web app draws them in Scalable's own, whatever the gains are coloured in. They do so now unless given a colour of their own under Layout.

### Changed
- **The editor is grouped by product.** Under Settings and Layout alike, everything that belongs to one product stands in its group - **Broker**, **Overnight savings**, **Fixed-term deposit**, **Credit** - opening with the product's head, and a product that is not offered takes its settings with it. The tabs are a product's matter now: the broker's tab line, its tabs and the tab and period it opens on moved from General to its group under Content, and the overnight account has the same there - its tab line, the Transactions tab beneath it and the tab it opens on. The tab line and the big figure have their looks per product.
- **The update time and the refresh symbol stay when the title is hidden.** Hiding the title used to take the whole line with it; the two now keep it, beside the product dropdown where there is one.
- **The integration page is sorted by product.** The broker, the watchlist and the price alerts sit under **Broker**, a kind of security beside it as **Broker · Stocks**, **Broker · ETFs**, ... - Home Assistant shows one level of groups - and the overnight account, the fixed-term deposits and the credit line under a group each. The groups of 1.0.x are carried over: General becomes Broker, a kind's group is retitled, a title of your own is left alone.
- **Remove what Scalable no longer lists covers the savings products.** A matured fixed-term deposit, a closed overnight account or credit line goes the way a sold position does, and the option's description says so.
- **The return curve is drawn the way the web app draws it.** Beside the total value and under Insights, the return used to be the history of the `return` sensor - one basis for every period, from the day the integration was set up, so a month's curve and a day's showed the same line. Now each period's curve starts at nought: the portfolio's value, less what it was worth when the period began, less what was paid in and plus what was taken out since - a deposit is no gain. It is built from the value's history, which Home Assistant records, and ends on Scalable's own figure for the period. Insights shows that figure above the curve.
- **The curves run on trading time.** Weekdays from 06:00 to 23:00 German time, whatever clock the browser runs on, as the web app's charts do: a weekend is no longer a flat line across a week's chart, and a night is no longer a flat stretch across a day's. Every period opens on the close of the day before its first day - a week ago, the same day a month ago, 1 January - which is the first point, where the return stands at nought; one that reaches back before the first record runs flat from its start. The clock stands still from the close to the next open, so at midnight the charts are what they were at 23:00. **1D** shows the trading day before, in grey, and the present one, named *Yesterday* and *Today* - or by date - along the bottom with the time in the middle of each; **1W** names each trading day there, **1M** every seventh day, the longer periods their months. This holds for the value's curve too.
- **The hover on a chart reads like the web app's.** The moment on the first line, in the period's own form - "Yesterday, 08:09" on a day, date and time on a week and a month, the date alone from three months up - and the figure under it, in the gain colour above the reference line and the loss colour below.
- **Round figures along the chart's side.** The labels on the right stand at round steps - 100, 200, 400, 2,000 - the way the web app has them, instead of at four evenly spread figures like 82.00 and -33.87; the chart's edges move out to the round figure on either side of the curve.
- **The moon comes with the closing bell.** It stood in front of a security's price only once Scalable had marked the price as outdated, which it does some time after trading closes. It now stands there whenever the security cannot be traded: outside weekdays 06:00 to 23:00 German time, the hours Scalable trades in and the charts run on - crypto excepted, which trades round the clock - and, as before, once Scalable says so. The sell and the buy price carry their word centred above the figure, as the web app's buttons do, so they fit beside the price with the moon in front of it.
- **The editor's help texts, read through.** Shorter where they had grown long, and true to what the card does now.
- **In HACS's default list.** Scalable Capital is found by searching HACS; adding the repository by hand is no longer needed.

## v1.0.2

### Fixed
- **Remove what Scalable no longer lists takes the recorder's data with it.** The switch promised to remove "the history recorded" for a sold position, a watchlist entry taken off or a deleted price alert, and removed the devices and entities only; what the recorder had kept stayed - the states until the usual purge, the long-term statistics for good, as orphans under *Developer tools → Statistics*. Both go now, through the recorder itself: the states purged, the statistics cleared.

## v1.0.1

### Added
- **The open-orders clock is a link.** The small clock with a count on a position - in the overview and on the security's page - opens the order it stands for: with one open order, that order's page, with Back leading to the security; with several, the Transactions tab filtered down to the open orders of that security, or the security's page where that tab is switched off. Keyboard too: Tab to it, Enter or Space.

### Fixed
- **The overview curve under Since purchase is coloured by its course.** It was green whenever the return since purchase was positive, even while it fell - measured against the return's zero line, which lies far below a curve that only begins at install. Like every other period it is now green above the point it starts from and in the loss colour below, so a falling curve reads as falling; the figure beside it is still the return since purchase.

### Changed
- **A sale's proceeds read in the gain colour.** In the transactions list - the Transactions tab and a security's own transactions - the amount of a sell order is written in the gain colour, the way the web app writes it; a purchase stays in plain text, as before, since a purchase is not a loss. Deposits and withdrawals already had their colours.

## v1.0.0

### Added
- **A dashboard card that reads like Scalable's web app.** It ships with the integration - nothing to copy, no resource to add: **Add card → Scalable Capital**. Its tabs are the web app's: **Overview** with the total value, its change over 1D, 1W, 1M, YTD, 1Y or since purchase, the cash balance, the positions and the watchlist, each entry with its value, open orders, a small curve, the change and the price; **Savings plans**; **Price alerts** with each alert's distance to the current price; **Insights** with the portfolio's return or value as a curve; and **Transactions** with a search and two filters.
- **A page per security**, opened with a click on an entry: the price and its change, the sell and the buy price, a bell that leads to the security's price alerts, a moon while trading is closed, a chart from one day to the maximum that reads off the price under the pointer and marks the current price at its end, **Your position** - value, quantity, purchase value, average price, unrealised return - and the security's own transactions.
- **A page per transaction**: ordered quantity, limit and stop price with their distance to the current price, validity, trading venue, execution price, amount, and the history of the order.
- **A card editor** in two panels, the way the Annuals and Blitzer.de cards have it: **Settings** - which account, title, tabs, the tab and period the card opens on, what the overview and a security's page show, grouping by kind of security, order, what a list entry is made of - and **Layout** - card background, the colours for gain and loss, colour and font of every text, chart height, line width, fill, reference line and axis labels. Only what is changed is written to the dashboard.
- **French, Italian, Spanish and Dutch.** The setup, the Configure dialog, every entity name and the card with its editor are translated; Home Assistant picks the language it is set to, and falls back to English for any other.
- **Refresh now**: a small symbol beside the card's title reads Scalable again right away.
- **Remove what Scalable no longer lists**, a switch under **Configure → Settings**. On, a sold position, an entry taken off the watchlist and a deleted price alert are removed from Home Assistant with the next update - their devices, their entities and the history recorded for them. Off by default: they stay and read unavailable, as before.

### Changed
- **Three more of Scalable's tools are read, eleven in all**: a security's price chart, a transaction's details and the savings plans - what the card shows. All three are checked like the others: Scalable itself has to declare them read-only, or they are not called.
- **The transaction history is read on every update**, not only when a position's quantity changed: the card lists it. The open orders and the purchase values come out of the same answer.

### Good to know
- The card only shows. It cannot buy, sell, cancel an order or set an alert.
- Scalable does not hand out logos or the portfolio's history. An entry gets a round symbol with its first letter, and the portfolio's own curve is drawn from what Home Assistant has recorded - it starts on the day the integration was set up.

## v0.1.0

The first version.

### Added
- **Your Scalable Capital broker portfolio as sensors**, laid out the way Scalable's web app lays it out. Read through Scalable MCP, the connection Scalable offers to AI assistants - Scalable publishes no other interface. No add-on and no extra program: Home Assistant already ships what is needed.
- **The overview**, on the broker's device: total value, cash balance, securities, crypto, the change for today, one week, one month, the year to date, one year and since purchase, and - added up from the positions - the purchase value and the unrealised return in euros and percent.
- **Every position** as a device of its own: value, price, quantity, today's change, purchase value with the average price, unrealised return in euros and percent, and the open orders beside it. The changes over one week up to the maximum are attributes of the price and the value.
- **What a position cost**, which Scalable does not report: rebuilt from the transaction history, purchases added and sales taken off at the average price, then held against the position's quantity. Where the two do not agree - a securities transfer, a split - the sensor reads unknown rather than a number that only looks right.
- **A value per kind of security** - stocks, ETFs, and any other kind the portfolio holds - with the number of positions, the share of the portfolio and the return as attributes.
- **The watchlist**: a price and today's change per entry.
- **Price alerts**: the price each alert waits for, whether it is active or has triggered, and how far the current price still is; plus the number of active alerts.
- **Groups on the integration page.** The broker, the watchlist and the price alerts sit under **General**; every position under its kind of security - **Stocks**, **ETFs**, ... - in a group that appears with the first position of that kind.
- **A name per entry**, suggested as *Scalable*. It is the entry's title, the start of every entity id and of the device names, so a second Scalable account can be set up beside the first.
- **Configure** (the gear): the update interval, 5 minutes to 24 hours, 15 by default; and signing in to Scalable again without waiting to be asked.
- **Reading only, on both sides.** The integration names eight of Scalable's tools, all of them reading, and checks at every start and once a day that Scalable itself still declares each of them read-only; one that loses that declaration is not called. Scalable's own access level for MCP - *Read only* is enough - is what enforces it on their side.
- **Sign-in by pasting an address.** Scalable only lets an application return to the computer the browser runs on, so the sign-in ends on a page that does not load, and that page's address is pasted into the setup. Once - the token is renewed in the background from then on - and again only when Scalable ends the sign-in, which Home Assistant then asks for.
- English and German.
