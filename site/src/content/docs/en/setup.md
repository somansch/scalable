---
title: "Setup"
description: "Adding the integration: the entry's name and signing in to Scalable."
---

**Settings → Devices & Services → Add Integration → Scalable Capital**

1. **Name.** Suggested as *Scalable*. It becomes the entry's title and the start of every entity id (`sensor.scalable_…`) and device name. A second Scalable account needs a name of its own.
2. Submitting registers this Home Assistant with Scalable - a name and a return address, nothing about you.
3. **Sign in to Scalable.** Open the link, sign in, confirm the second factor and authorise **Home Assistant**. Your browser then lands on a page that **does not load**; its address starts with `http://127.0.0.1:47861`. That is expected: Scalable only lets an application return to the computer the browser runs on. Copy the whole address from the address bar and paste it into the form. It works once and only for a few minutes.

That is done once. The sign-in is renewed in the background from then on; when Scalable ends it, Home Assistant asks you to sign in again - under Settings → Repairs - and the card says so: its update time and its refresh symbol turn red until that is done, and the Insights curves grey the stretch nothing was read for.

An account with more than one portfolio is asked which one; each portfolio is an entry of its own.
