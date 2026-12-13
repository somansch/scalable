---
title: "Optionen"
description: "Das Abfrageintervall, das Entfernen dessen, was Scalable nicht mehr auflistet, die erneute Anmeldung und die IDs der Tagesgeldkonten."
---

Das Zahnrad auf der Integrationsseite:

- **Einstellungen** - das Abfrageintervall in Minuten, 5 bis 1440, standardmäßig 15; und **Entfernen, was Scalable nicht mehr auflistet**. Eingeschaltet werden eine verkaufte Position, ein von der Watchlist genommener Eintrag, ein gelöschter Preisalarm und ein weggefallenes Sparprodukt - ein ausgelaufenes Festgeld, ein aufgelöstes Tagesgeldkonto oder eine aufgelöste Kreditlinie - mit der nächsten Aktualisierung aus Home Assistant entfernt - Geräte, Entitäten, der dazu aufgezeichnete Verlauf und ihre Langzeitstatistik. Aus, und das ist der Standard, bleiben sie stehen und zeigen *nicht verfügbar*.
- **Erneut bei Scalable anmelden** - zum Beispiel nach einer Änderung der Zugriffsstufe bei Scalable.

**IDs der Tagesgeldkonten.** Früher nannte Scalable seine Tagesgeldkonten und weigerte sich zugleich, eines auszuwählen. Seit Ende Oktober 2026 wählt es das persönliche Konto von selbst und verweigert die anderen - etwa das Junior-Konto eines Kindes - sogar über ihre ID („not accessible“). Hier eingetragene IDs, durch Kommas getrennt, werden bei jeder Aktualisierung wie die gefundenen abgefragt, und ihre Konten kommen von selbst dazu, sobald Scalable sie wieder herausgibt. Eine ID steht im Debug-Log der Integration, aus einer früheren Verweigerung.
