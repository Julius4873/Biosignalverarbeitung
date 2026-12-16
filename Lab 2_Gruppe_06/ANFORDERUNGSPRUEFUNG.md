# Abgleich Lab2 – Gruppe 6

Grundlagen: vollständige Lab2-Aufgabenstellung aus dem Gespräch und die
dreiseitige Bewertung `LabB6_Bewertung_aG.pdf` (Lab1). Die Bewertung dient als
Prüfmaßstab; sie ersetzt nicht die Lab2-Aufgaben. Die nachgereichte LaTeX-/Word-Vorlage
wurde zusätzlich geprüft, siehe `VORLAGENABGLEICH.md`. Keine Punkte- oder Notengarantie.

## Übertragbare Kritikpunkte aus Lab1

| Kritik | Korrektur in Lab2 | Nachweis |
|---|---|---|
| Gruppennummer 06 war beanstandet | Nach ausdrücklicher Nutzerkorrektur Gruppe 6 ohne führende Null; gleiche Schreibweise in Deckblatt, Notebook, Histogrammen und Dateinamen | Nutzerrückmeldung; B6 bleibt nur Bestandteil des bestehenden Klassen-/Quellennamens |
| Verzeichnisse falsch paginiert | Deckblatt ohne sichtbare Seitenzahl; Verzeichnisse römisch, Textteil arabisch ab 1 | Verzeichnisse gemäß nachgereichter Vorlage ergänzt; römische Zählung als Konvention gewählt, kein zusätzlich vorliegender Leitfaden behauptet |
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
| 2: Akku/Netzteil/Gehäuse | Ergänzte Gruppenbeobachtung: Netzrauschen mit Netzteil, beim Gehäusekontakt keine eindeutig sichtbare Änderung; mögliche Verbesserung nur als Theorie | Genaue Beobachtung ohne Ladekabel noch offen; keine Amplitudenmessung oder Signifikanzprüfung behauptet |
| 3: Ruhe-EKG, P/QRS/T, Physiologie | 5-s-Ausgangsausschnitt von Jannis mit Markierungen und physiologischem Absatz; Nachaufnahme separat beschriftet | Eine Versuchsperson ist im Aufgabensatz ausdrücklich vorgesehen; Ausgangsaufnahme sitzend statt wie angeleitet liegend |
| 4: Aufnahmecode erklären | Binärpaket, Zeitstempel, ADC-Pin, Baudrate, Prüfsumme, Synchronisierung und CSV erläutert | Gespeicherter Sketch weicht mit A5/1 MBaud von A0/500 kBaud der Anleitung ab; tatsächlichen Pin bestätigen |
| 5: R-Zacken im 5-s-Plot | Algorithmische Peaks im gefilterten Ausgangs-EKG; Vergleich aller drei vorgegebenen Lab2Functions-Schritte | Erfüllt für vorhandene Ruhemessung; Schwellenprüfung dokumentiert |
| 6: HR/HRV in MainCode2, Tabelle | Mittelwert HR und SD(RR) explizit in Notebook berechnet, SD(HR) zusätzlich getrennt, beschriftete Berichtstabelle | Erfüllt rechnerisch; keine diagnostische Normal-/Extraschlagklassifikation behauptet |
| 7a: zwei Histogramme, Gruppe und Geschlecht | Gesamte echte CSV ohne Semesterfilter, getrennte Farben, gleiche Bin-Grenzen, Gruppe 6 in Legende, 4 Sätze Interpretation und Übersichtstabelle | Zwischenstand vom 16.12.2026 mit 46 Datensätzen (47 Zeilen mit Kopfzeile); keine behauptete endgültige Vollständigkeit |
| 7b: persönlicher Klassenvergleich | Jannis gegen Tabellenmittel/-median und die 45 anderen Einträge verglichen | Erfüllt für den gespeicherten Gesamtbestand |
| 7c: Literatur und Ruhebedingungen | AHA-Referenzbereich und geschlechtsspezifische NHANES-Mittelwerte mit der Klasse verglichen; reale sitzende Vor-/liegende Nachmessung unterschieden | Erfüllt als Diskussion; keine Gleichsetzung mit repräsentativer Population oder standardisierter Morgen-/Liegeruhe |
| 8: gesamte Belastungs-HR | Ergometerdatei und zeitlich zugeordnete Liegeaufnahme als getrennte Kurven, Ergometer-HR bis 330 s | Keine durchgehende 600-s-Datei; Zuordnung der Nachaufnahme ab ca. 310 s nur ungefähr |
| 9a: erste 180 s, Beginn markieren | Marker bei bestätigten 120 s | Erfüllt |
| 9b: Anstiegsdynamik | Beobachteter Anstieg, Antizipation, autonome Dynamik und Filterwirkung erläutert | Erfüllt; keine genaue Latenz aus geglätteter Linie behauptet |
| 9c: Cardiac Output | Definition mit Einheiten und rascher, aber nicht sofort stationärer Reaktion | Erfüllt; die pauschale Behauptung keiner direkten Reaktion fachlich eingeordnet |
| 10a: 240–480 s, Stopp markieren | Stoppmarker 300 s, Liegeaufnahme laut ungefährer Gruppenangabe nach 10 s, auf Belastungszeit ca. ab 310 s; getrennte Kurven | Keine exakt synchronisierten Geräteuhren; nicht deckungsgleiche Überlappung bleibt sichtbar, keine künstliche Verbindung |
| 10b: Rückkehr und Erholungsdauer | Nachmessung ca. 135,7 → 118,7 bpm; Vergleich mit Ergometer 89,3 bpm und Vormessung 76,1 bpm | Kein Ausgangswert bis ca. 309 s nach Stopp erreicht; Zeitbezug um geschätzte Pause verschoben |
| 10c: Athletenvergleich | Physiologische Erklärung mit Fachquelle | Erfüllt als allgemeine Diskussion, kein eigener Athletenversuch behauptet |
| 11: Hiilloskorpi-Energiekurve | Körperdaten bestätigt; zwei Originalmodell-Gleichungen sekundär belegt, Auswahl nach bestätigter Phase; Kurve und Interpretation | Abgleich mit Sakai-Originalpaper offen; Gleichungswechsel als Modellartefakt gekennzeichnet |
| 12: Gesamtenergie und Äquivalente | Ca. 96 kcal für beide auswertbaren Segmente; Liegeaufnahme ab ca. 310 s bevorzugt, ohne Doppelzählung; Einheiten, Lebensmittel und Tagesbedarfsanteil vorhanden | Ungefähre Zeitzuordnung, kleine Randlücken; alternativer Quellenvorrang ca. 98 kcal als Empfindlichkeitsprüfung, kein statistisches Intervall. Keine lückenlose synchronisierte Messung behauptet |
| 13: funktionsfähige Abgabe | Ausgeführtes MainCode2, lokale Bibliotheken/Daten, eigenständige Berichtsvorlagen, ZIP-Prüfung | Technische Reproduzierbarkeit prüfbar; fehlende empirische Anforderungen bleiben offen |

## Formale Abgabe

- Gruppenbezeichnung nach Nutzerkorrektur: **6**, ohne führende Null.
  Der historische Arbeitsordner `Lab 2_Gruppe_06` bleibt als Speicherort bestehen.
  Der Klassenbezeichner `WS26_Jannis_B6` wird als unveränderter Quellenname zitiert.
- Hauptnotebook: `MainCode2.ipynb`.
- Bericht: `bericht/Bericht_2_Gruppe_6.pdf`, LaTeX-Quelle daneben.
- ZIP-Arbeitsfassung: `Lab2_Gruppe_6_Arbeitsstand.zip`. Nach vollständiger
  Klärung muss die finale Abgabe `Lab2_Gruppe_6.zip` heißen. Der Arbeitsstand
  wird ausdrücklich nicht durch Umbenennung als vollständig ausgegeben.
- Maximal zehn physische PDF-Seiten einschließlich Deckblatt; technische
  Seitennummerierung und tatsächliche PDF-Seitenanzahl werden getrennt geprüft.
- Alle zur Offline-Ausführung erforderlichen Dateien befinden sich in der ZIP.
  Ein Zugriff auf den Lab1-Ordner ist für die Berichtserstellung nicht mehr nötig.

## Was noch von der Gruppe benötigt wird

Die vollständige, priorisierte Liste mit Fragen, Messabweichungen und
Abgabeschritten steht in `OFFENE_PUNKTE_VOR_ABGABE.md`.
Bestätigte Angaben (gesamter Tabellenbestand, ca. 10 s Pause, Gruppe 6) sind nicht
erneut als fehlend zu behandeln. Die Unsicherheit der Zeitzuordnung bleibt bestehen.
