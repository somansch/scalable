---
title: "Logos und Kürzel"
description: "Woher die Karten das Logo und das Kürzel eines Wertpapiers bekommen, und was dein Home Assistant dafür verlässt."
---

Scalable nennt ein Wertpapier bei seiner ISIN und gibt weder ein Logo noch das Kürzel heraus, unter dem es gehandelt wird. Die Karten holen beides von öffentlichen Diensten, die kein Konto brauchen:

- **Das Logo** vom Logo-Dienst von [Parqet](https://www.parqet.com/).
- **Das Kürzel** - AAPL für Apple - von [OpenFIGI](https://www.openfigi.com/), das jede Börse auflistet, an der ein Wertpapier gehandelt wird. Die Integration wählt eine davon: für eine Aktie eine Notierung an einer der großen US-Börsen - eine deutsche Aktie ausgenommen -, sonst die Börse ihres Heimatlandes, sonst die deutsche; für einen ETF die deutsche.

Was dein Home Assistant dafür verlässt, ist die **ISIN jedes Wertpapiers, das eine Karte zeigt** - nichts über dich, dein Konto oder das, was du davon hältst. Es fragt Home Assistant, nicht der Browser: einmal je Wertpapier, und die Antwort bleibt 30 Tage in Home Assistants eigenem Speicher, sodass die beiden Dienste hin und wieder ein Home Assistant sehen und nicht jedes offene Dashboard. Ein Dienst, der nicht antwortet, wird eine Viertelstunde in Ruhe gelassen.

Die Scalable-Karte fragt nach den Wertpapieren, deren Logo sie zeichnet - den Einträgen ihrer Listen, solange **Symbol** unter **Einstellungen → Liste** eingeschaltet ist, und einem Wertpapier, dessen Seite geöffnet wird. Die Ticker-Karte fragt nach jedem Wertpapier, das sie durchläuft.

Ein Wertpapier ohne Logo behält ein rundes Symbol mit seinem Anfangsbuchstaben, und Scalables eigene ETFs tragen Scalables Zeichen. Die Logos gehören ihren Inhabern.
