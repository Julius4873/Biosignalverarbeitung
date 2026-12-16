# Abgleich Lab2 – Gruppe B6

Grundlagen: vollständige Lab2-Aufgabenstellung aus dem Gespräch und die
dreiseitige Bewertung `LabB6_Bewertung_aG.pdf` (Lab1). Die Bewertung dient als
Prüfmaßstab; sie ersetzt weder die Lab2-Aufgaben noch den noch nicht vorliegenden
Laborleitfaden. Keine Punkte- oder Notengarantie.

## Übertragbare Kritikpunkte aus Lab1

| Kritik | Korrektur in Lab2 | Nachweis |
|---|---|---|
| Gruppennummer 06 war nicht vergeben | Offizieller Name B6 auf Deckblatt, Notebook und Histogrammen; Bericht/ZIP heißen entsprechend B6 | Bewertung und Klasseneintrag WS26_Jannis_B6 |
| Verzeichnisse falsch paginiert | Deckblatt ohne sichtbare Seitenzahl, Textteil startet bei 1; keine Verzeichnisse im kompakten Bericht | PDF-Sichtprüfung; exakte Vorgaben des Laborleitfadens noch abzugleichen |
| Formelzeichen nicht definiert | N, n, i, t, RR, HR, HRV, fs, Wn, CO, SV, e, E, m, H, A, s und dimensionslose Äquivalente erklärt | Abschnitte 3, 5 und 7 des Berichts |
| Begründungen fehlten (Lab1: warum ±1 g?) | EKG-Physiologie, Filterwirkung, zeitliche Kreislaufreaktion und Grenzen der Energiegleichung begründet | Aufgaben 2, 3, 6, 9–12 |
| Zusätzliche Diagrammüberschriften | Plot-Titel entfernt; Bildunterschrift beschreibt Inhalt und Bedingungen | Sämtliche Berichtsabbildungen |
| Achsenbeschriftung zu klein | Kompaktere Figurenbreite bei größeren Schriftgrößen; Kontrolle in eingebetteter PDF-Größe | Renderprüfung aller PDF-Seiten |
| Tabellen ohne Kennzeichnung | Alle Berichtstabellen haben Nummer, Überschrift und Label | Aufnahmetabelle, Kennwerttabelle und Energietabelle |
| Uneinheitliche Einheiten | Einheit jeweils im Tabellenkopf, keine Einheit in einzelnen Zahlenzellen; RR-HRV in ms getrennt von SD(HR) in bpm | Tabellen und Achsen |
| Unbegründete Nachkommastellen | Kennwerte auf eine Dezimalstelle, Modellenergie angemessen gerundet; volle Rechenpräzision nur in Roh-/Ergebnisdateien | Bericht, sichtbare Notebook-Tabellen, JSON/CSV |
| Abrufdatum bei Onlinequellen fehlt | Datum direkt bei jeder URL im Literaturverzeichnis | Quellenliste |
| Notebook in Aufgabenreihenfolge empfohlen | MainCode2 führt Aufgaben 1–13 der Reihe nach aus | Notebook-Ausführung aus entpackter ZIP |

## Abgleich aller Lab2-Anforderungen

„Auswertbar“ bedeutet, dass die vorhandenen Daten bearbeitet sind. Eine
abweichende Messdurchführung wird dadurch nicht nachträglich protokollkonform.

| Aufgabe | Ergebnis/Nachweis | Stand / verbleibende Grenze |
|---|---|---|
| 1: Messsystem, Komponenten, Busse, Signale | Diagramm mit Elektroden, Analogsignal, Versorgung, RedBoard/ADC, UART 1 MBaud, CH340C/USB 12 Mbit/s und Python/CSV; Kurzbeschreibungen | EKG-Sensormodell und tatsächlicher Anschluss A0/A5 noch offen |
| 2: Akku/Netzteil/Gehäuse | Technische Erklärung mit Quelle, Durchführung ausdrücklich als fehlend bezeichnet | Nicht durchgeführt; keine erfundenen Beobachtungen. Vollständige empirische Antwort nicht möglich |
| 3: Ruhe-EKG, P/QRS/T, Physiologie | 5-s-Ausgangsausschnitt von Jannis mit Markierungen und physiologischem Absatz; Nachaufnahme separat beschriftet | Nur eine Person gemessen; Ausgangsaufnahme sitzend statt wie angeleitet liegend |
| 4: Aufnahmecode erklären | Binärpaket, Zeitstempel, ADC-Pin, Baudrate, Prüfsumme, Synchronisierung und CSV erläutert | Gespeicherter Sketch weicht mit A5/1 MBaud von A0/500 kBaud der Anleitung ab; tatsächlichen Pin bestätigen |
| 5: R-Zacken im 5-s-Plot | Algorithmische Peaks im gefilterten Ausgangs-EKG; Vergleich aller drei vorgegebenen Lab2Functions-Schritte | Erfüllt für vorhandene Ruhemessung; Schwellenprüfung dokumentiert |
| 6: HR/HRV in MainCode2, Tabelle | Mittelwert HR und SD(RR) explizit in Notebook berechnet, SD(HR) zusätzlich getrennt, beschriftete Berichtstabelle | Erfüllt rechnerisch; keine diagnostische Normal-/Extraschlagklassifikation behauptet |
| 7a: zwei Histogramme, Gruppe und Geschlecht | Echte CSV mit aktuellem Jahrgang WS26, getrennte Farben, gleiche Bin-Grenzen, Gruppe B6 in Legende, 4 Sätze Interpretation | Tabellen-Snapshot mit 15 Einträgen; Vollständigkeit/Freigabe durch Laborleitung nicht bestätigt |
| 7b: persönlicher Klassenvergleich | Jannis gegen Klassenmittel/-median und die 14 anderen Einträge verglichen | Erfüllt für den gespeicherten Tabellenstand |
| 7c: Literatur und Ruhebedingungen | Literaturbereich und reale sitzende Vor-/liegende Nachmessung unterschieden | Erfüllt als Diskussion; keine nachträgliche Behauptung standardisierter Morgen-/Liegeruhe |
| 8: gesamte Belastungs-HR | Vorhandene Datei vollständig auf Zeitachse dargestellt, auswertbare HR bis 330 s, fehlender Abschnitt sichtbar | Datei nur 358,3 s; keine vollständige 600-s-Aufnahme |
| 9a: erste 180 s, Beginn markieren | Marker bei bestätigten 120 s | Erfüllt |
| 9b: Anstiegsdynamik | Beobachteter Anstieg, Antizipation, autonome Dynamik und Filterwirkung erläutert | Erfüllt; keine genaue Latenz aus geglätteter Linie behauptet |
| 9c: Cardiac Output | Definition mit Einheiten und rascher, aber nicht sofort stationärer Reaktion | Erfüllt; die pauschale Behauptung keiner direkten Reaktion fachlich eingeordnet |
| 10a: 240–480 s, Stopp markieren | Marker bei bestätigten 300 s, Datenlücke ab 330 s; separate vierminütige Liegeaufnahme zusätzlich gezeigt | Vollständige lückenlose Stopp-/Erholungszeitachse fehlt; Pause vor Nachmessung unbekannt |
| 10b: Rückkehr und Erholungsdauer | Nachmessung ca. 135,7 → 118,7 bpm (erste/letzte 30 s), Ausgangsmittel nicht erreicht | Rückkehr im vorhandenen Nachmessfenster nicht beobachtet; absolute Erholungsdauer nicht bestimmbar |
| 10c: Athletenvergleich | Physiologische Erklärung mit Fachquelle | Erfüllt als allgemeine Diskussion, kein eigener Athletenversuch behauptet |
| 11: Hiilloskorpi-Energiekurve | Körperdaten bestätigt; zwei Originalmodell-Gleichungen sekundär belegt, Auswahl nach bestätigter Phase; Kurve und Interpretation | Abgleich mit Sakai-Originalpaper offen; Gleichungswechsel als Modellartefakt gekennzeichnet |
| 12: Gesamtenergie und Äquivalente | Integration, Joule/cal/kcal, Ritter Sport, Bier, Tagesbedarfsanteil und Referenzen vorhanden | Nur Teilenergie 1–329 s. Keine Gesamtenergie des vollständigen Experiments ohne Datenlücken/Überlappungsfrage |
| 13: funktionsfähige Abgabe | Ausgeführtes MainCode2, lokale Bibliotheken/Daten, eigenständige Berichtsvorlagen, ZIP-Prüfung | Technische Reproduzierbarkeit prüfbar; fehlende empirische Anforderungen bleiben offen |

## Formale Abgabe

- Offizielle Gruppe: **B6**. Der historische Arbeitsordner `Lab 2_Gruppe_06`
  bleibt als Speicherort bestehen; er ist keine erneute Behauptung des Gruppennamens.
- Hauptnotebook: `MainCode2.ipynb`.
- Bericht: `bericht/Bericht_2_Gruppe_B6.pdf`, LaTeX-Quelle daneben.
- ZIP-Arbeitsfassung: `Lab2_Gruppe_B6_Arbeitsstand.zip`. Nach vollständiger
  Klärung muss die finale Abgabe `Lab2_Gruppe_B6.zip` heißen. Der Arbeitsstand
  wird ausdrücklich nicht durch Umbenennung als vollständig ausgegeben.
- Maximal zehn physische PDF-Seiten einschließlich Deckblatt; technische
  Seitennummerierung und tatsächliche PDF-Seitenanzahl werden getrennt geprüft.
- Alle zur Offline-Ausführung erforderlichen Dateien befinden sich in der ZIP.
  Ein Zugriff auf den Lab1-Ordner ist für die Berichtserstellung nicht mehr nötig.

## Was noch von der Gruppe benötigt wird

Sensormodell, Pinbestätigung, Pause vor der Liegeaufnahme und Sakai-Originalpaper.
Außerdem der Laborleitfaden für die noch nicht belegten Formatvorgaben sowie
gegebenenfalls fehlende kontinuierliche EKG-Daten. Der Nutzer reicht Angaben
später nach; bis dahin bleiben diese Punkte offen.
