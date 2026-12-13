---
title: "Einrichtung"
description: "Die Integration hinzufügen: der Name des Eintrags und die Anmeldung bei Scalable."
---

**Einstellungen → Geräte & Dienste → Integration hinzufügen → Scalable Capital**

1. **Name.** Vorgeschlagen wird *Scalable*. Er wird der Titel des Eintrags und der Anfang jeder Entity-ID (`sensor.scalable_…`) und jedes Gerätenamens. Ein zweites Scalable-Konto braucht einen eigenen Namen.
2. Mit dem Absenden wird dieses Home Assistant bei Scalable registriert - ein Name und eine Rücksprungadresse, nichts über dich.
3. **Bei Scalable anmelden.** Öffne den Link, melde dich an, bestätige den zweiten Faktor und gib **Home Assistant** frei. Dein Browser landet danach auf einer Seite, die **nicht lädt**; ihre Adresse beginnt mit `http://127.0.0.1:47861`. Das ist so gewollt: Scalable lässt eine Anwendung nur auf den Rechner zurückkehren, auf dem der Browser läuft. Kopiere die ganze Adresse aus der Adressleiste und füge sie in das Formular ein. Sie gilt einmal und nur wenige Minuten.

Das geschieht einmal. Die Anmeldung wird von da an im Hintergrund erneuert; wenn Scalable sie beendet, bittet dich Home Assistant, dich erneut anzumelden - unter Einstellungen → Reparaturen -, und die Karte sagt es: Ihre Aktualisierungszeit und ihr Symbol zum Aktualisieren werden rot, bis das erledigt ist, und die Kurven unter Insights zeichnen die Strecke grau, für die nichts gelesen wurde.

Ein Konto mit mehr als einem Depot wird gefragt, welches; jedes Depot ist ein eigener Eintrag.
