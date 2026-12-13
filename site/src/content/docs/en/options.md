---
title: "Options"
description: "The update interval, removing what Scalable no longer lists, signing in again and the overnight account ids."
---

The gear on the integration page:

- **Settings** - the update interval in minutes, 5 to 1440, 15 by default; and **Remove what Scalable no longer lists**. Switched on, a sold position, an entry taken off the watchlist, a deleted price alert and a savings product that is gone - a matured fixed-term deposit, a closed overnight account or credit line - are removed from Home Assistant with the next update - devices, entities, the history recorded for them and their long-term statistics. Off, which is the default, they stay and read *unavailable*.
- **Sign in to Scalable again** - for instance after changing the access level in Scalable.

**Overnight account ids.** Scalable used to name its overnight accounts while it refused to pick one. Since the end of October 2026 it picks the personal account by itself and refuses the others - a child's junior account, say - even by their id ("not accessible"). Ids typed here, comma-separated, are asked for on every update like the ones found, and their accounts come in by themselves once Scalable gives them out again. An id is in the integration's debug log from an earlier refusal.
