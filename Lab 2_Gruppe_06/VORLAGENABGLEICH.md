# Abgleich der nachgereichten Berichtsvorlagen

Prüfdatum: 16.12.2026. Geprüft wurden `LaTeXvorlage Laborberichte(1).zip`
mit `laborbericht.tex`, `definitions.tex` und `deckblatt.tex` sowie die
Word-Vorlage `Vorlage Laborbericht(2).docx` aus dem Downloads-Ordner.
Die daneben bereitgestellten BST-/BBL-Dateien betreffen den Literaturstil;
BLG und LOG sind Erstellungsprotokolle, keine zusätzlichen Abgaberegeln.

## Ergebnis und umgesetzte Anpassungen

- **Aufbau:** Deckblatt, Verzeichnisse, Haupttext und Literatur. Die drei
  Verzeichnisse der Vorlage werden nun auch in Lab2 ausgegeben.
- **Reihenfolge im Haupttext:** Ziel/Messstrategie und Messsystem zuerst,
  anschließend EKG/Aufnahme, Signalverarbeitung, Klassenvergleich, Belastung,
  Erholung und Energie. Aufgaben 1–13 bleiben in ihrer Reihenfolge.
  Die allgemeinen Beispielüberschriften der Vorlage wurden sinngemäß
  auf die konkreten Lab2-Aufgaben übertragen.
- **Einleitung:** Ziel und Messstrategie sind zu Beginn explizit beschrieben.
  Tatsächlich nicht belegte Vorbereitungsarbeiten werden nicht erfunden.
- **Deckblatt und Seitenformat:** gleiche Grundgestaltung, A4, 10 pt,
  Ränder oben/unten 1 Zoll und links/rechts 1,25 Zoll; Gruppe 6 und reale Autoren.
- **Seitenzählung:** Deckblatt ohne sichtbare Zahl, Verzeichnisse römisch,
  Haupttext arabisch ab 1. Die römische Zählung ist eine nachvollziehbare
  Konvention als Reaktion auf die Lab1-Kritik; die alte Vorlage selbst
  legt sie nicht ausdrücklich fest. Es wird keine unbekannte Zusatzregel behauptet.
- **Grafiken:** Jede eingebettete Grafik wird im Text über ihre Nummer referenziert.
  Achsen tragen Größen und Einheiten, Hintergründe bleiben weiß.
  Unterschiede zwischen Kurven sind zusätzlich durch Linienarten und bei
  Histogrammen durch Schraffuren erkennbar. Beschriftung und Legende bleiben erhalten.
- **Tabellen und Formeln:** Nummern, Beschriftungen, konsistente Einheiten
  und erklärte Symbole; keine unbegründeten Nachkommastellen.
- **Literatur:** nummerierte Quellenverweise und Abrufdaten an Onlinequellen.
  Das Literaturverzeichnis wird im Generator direkt erzeugt; es verwendet
  keinen zusätzlich notwendigen BibTeX-Lauf. Die alte Bibliografie mit
  Beispielquellen wird nicht als eigene Literatur übernommen.
- **Technik:** PDF-kompatible Pakete anstelle des alten dvips/PSTricks-Aufbaus.
  Veraltete Beispieldaten, Lehrveranstaltungsnamen und Autoren der Vorlage
  werden nicht übernommen. Quellcode wird gemäß Lab2-Aufgabenstellung
  im Notebook/ZIP mitgeliefert, statt die Zehn-Seiten-Grenze durch einen
  vollständigen Codeanhang zu überschreiten.

Die Vorlagen tragen ältere Versions-/Beispieldaten und verweisen teilweise
auf einen zusätzlichen Grafikleitfaden. Daraus wird keine Aussage über
unbekannte neuere Vorschriften abgeleitet. Die bereitgestellten Vorlagen
sind geprüft; sie müssen nicht noch einmal angefordert werden.

Offen sind die sachlichen Fragen in `FRAGEN_AN_DIE_GRUPPE.md`, insbesondere
Hardware, Akkuvergleich, Messzuordnung und das Hiilloskorpi-Originalpaper.
