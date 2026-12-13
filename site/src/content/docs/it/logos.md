---
title: "Loghi e sigle"
description: "Da dove le schede prendono il logo e la sigla di un titolo, e che cosa lascia il tuo Home Assistant per questo."
---

Scalable identifica un titolo con il suo ISIN e non fornisce né un logo né la sigla con cui è negoziato. Le schede prendono entrambi da servizi pubblici che non richiedono un account:

- **Il logo** dal servizio loghi di [Parqet](https://www.parqet.com/).
- **La sigla** - AAPL per Apple - da [OpenFIGI](https://www.openfigi.com/), che elenca ogni borsa in cui un titolo è negoziato. L'integrazione ne sceglie una: per un'azione una quotazione su una delle grandi borse statunitensi - tranne che per un'azione tedesca - altrimenti la borsa del suo paese d'origine, altrimenti quella tedesca; per un ETF quella tedesca.

Ciò che lascia il tuo Home Assistant per questo è l'**ISIN di ogni titolo che una scheda mostra** - niente che riguardi te, il tuo conto o quanto ne possiedi. A chiedere è Home Assistant, non il browser: una volta per titolo, e la risposta viene conservata per 30 giorni nell'archivio di Home Assistant, così i due servizi vedono un Home Assistant ogni tanto anziché ogni dashboard aperta. Un servizio che non risponde viene lasciato in pace per un quarto d'ora.

La scheda Scalable chiede i titoli di cui disegna il logo - le voci dei suoi elenchi finché **Simbolo** in **Impostazioni → Elenco** è attivo, e un titolo la cui pagina viene aperta. La scheda ticker chiede ogni titolo che fa scorrere.

Un titolo senza logo mantiene un simbolo rotondo con la sua prima lettera, e gli ETF di Scalable portano il marchio di Scalable. I loghi appartengono ai rispettivi proprietari.
