# Vor der Abgabe zu klären – Labor 2, Gruppe 6

Prüfstand: 16.12.2026. Abgleich mit den hochgeladenen Aufgaben 1–13,
Messanleitungen und sämtlichen Kommentaren des dreiseitigen Lab1-Bewertungsblatts.
Die Anforderungen in diesen Dokumenten dienen als Prüfmaßstab; sie sind keine
zusätzliche Nutzerfreigabe für erfundene Beobachtungen oder Versuchsangaben.

## Noch benötigte Angaben und Unterlagen

| Priorität | Punkt / Aufgaben | Konkrete Frage und Auswirkung |
|---|---|---|
| Hoch | EKG-Sensor, 1 | Welches Sensormodell wurde verwendet? Modellbezeichnung und technische Beschreibung können ohne Bestätigung nur allgemein bleiben. RedBoard Qwiic ist bereits bestätigt. |
| Hoch | Analogpin, 1 und 4 | War VOUT tatsächlich an A5 oder A0? Der gespeicherte Sketch liest A5; die Anleitung nennt A0. Falls physisch A0 verwendet wurde, muss geklärt werden, ob ein anderer Sketch auf dem Board lief. Den gespeicherten Code nicht rückwirkend als tatsächlich verwendeten Code ausgeben. |
| Hoch | Akkubetrieb, 2 | Was war ohne Ladekabel im seriellen Plotter zu sehen: weniger Störung, unverändert oder nicht beobachtet? Bestätigt sind Netzrauschen mit Netzteil und keine eindeutig erkennbare Änderung beim Gehäusekontakt. Der fehlende Akkuvergleich darf nicht aus der Theorie erfunden werden. |
| Hoch | Originalpaper, 11 und 12 | Das auf Sakai bereitgestellte Hiilloskorpi-Paper bereitstellen bzw. lokalen Pfad nennen. Danach Gleichungskoeffizienten, Einheiten, Wahl niedriger/hoher Intensität und Anwendbarkeit in der Erholung am Original prüfen. Aktuell sind die Koeffizienten sekundär belegt; der online zugängliche Originalabstract ersetzt diesen Abgleich nicht. |
| Hoch | Aufnahmezuordnung, 8, 10–12 | Gehört `5min_ruhe.csv` unmittelbar zu genau dem Versuch aus `belastung.csv`, oder gab es einen weiteren Versuch/Neustart? Die Angabe ca. 10 s Pause ist bestätigt. Bei dieser Zuordnung überlappen sich die verwertbaren Kurven ca. 20 s und zeigen unterschiedliche HR-Werte. Die Daten beweisen keine genaue Synchronisation. |
| Mittel | Tagesbedarf, 12 | Wie sieht Jannis' Alltag außerhalb des Trainings aus: überwiegend sitzend, viel Gehen/Stehen oder körperliche Arbeit? Die Aufgaben verlangen Referenzwert und Quelle für den persönlichen Tagesbedarf. Aktuell werden 2500–3000 kcal/Tag ausdrücklich als Eigenangabe verwendet; die separat berechneten ca. 1860 kcal/Tag sind nur Ruheenergie. Für eine durchgehend formelbasierte Tagesbedarfsreferenz fehlen ein begründeter Aktivitätsansatz und dessen Quelle. |

Die Fragen zu Hardware, Akkubetrieb, Alltag und Aufnahmezuordnung wurden
der Gruppe gestellt. Das Originalpaper kann später als Datei oder mit seinem
lokalen Pfad nachgereicht werden. Die Berichtsvorlagen wurden inzwischen
bereitgestellt und abgeglichen; dazu besteht keine erneute Dokumentenanfrage.

## Messabweichungen, die im Bericht stehen bleiben müssen

- **Ruheposition:** Die zehnminütige Ausgangsaufnahme war sitzend. Die
  Messanleitung verlangt liegend. Das lässt sich nicht durch Umformulieren ändern.
- **Belastungsprotokoll:** Bestätigt sind 120 s ohne Treten und danach 180 s
  konstante Drehzahl. Gefordert ist konstante Leistung. Konstante Drehzahl
  beweist keine konstante Wattzahl; eine Leistungseinstellung ist nicht dokumentiert.
- **Aufnahmedauer und Qualität:** Die Ergometerdatei dauert 358,3 s statt
  durchgehend 600 s; nur bis ca. 330 s sind HR-Werte verwertbar. Die nachfolgende
  Liegeaufnahme dauert 298,6 s und wird ungefähr ab Protokollsekunde 310 zugeordnet.
  Das ersetzt keine nachweislich lückenlose und synchronisierte 10-min-Aufnahme.
- **Haltungswechsel und Erholung:** Die Nachaufnahme erfolgte liegend, der
  Ergometer-Ausgangswert sitzend. Der Ausgangspuls wird im erfassten Zeitraum
  nicht erreicht; eine vollständige Erholungsdauer darf nicht angegeben werden.
- **Energie:** Die derzeitigen ca. 96 kcal sind eine Modellschätzung der
  zugeordneten auswertbaren Segmente, keine gemessene Gesamtenergie. In der
  Überlappung wird die Liegeaufnahme bevorzugt und nichts doppelt integriert.
  Mit Ergometer-Vorrang ergeben sich ca. 98 kcal. Diese Differenz beschreibt
  nur die Quellenwahl, weder die gesamte Modellunsicherheit noch ein Konfidenzintervall.

Falls die Laborleitung eine protokollgetreue Wiederholungsmessung verlangt,
muss diese nachgereicht werden. Aus der Aufgabenstellung lässt sich keine
Genehmigung unserer Abweichungen ableiten. Vorhandene Rohdaten bleiben unverändert.

## Bereits geklärt – keine erneuten Rückfragen nötig

- Gruppe **6**, ohne führende Null; drei Autoren wie in Lab1.
- LaTeX- und Word-Vorlage sind vorhanden. Details und verbleibende Grenzen
  des Vorlagenabgleichs stehen in `VORLAGENABGLEICH.md`.
- Alle drei Aufnahmen stammen von Jannis, männlich, 22 Jahre, 182 cm, 82,5 kg.
- Zwei Minuten nicht treten, drei Minuten konstante Drehzahl; danach ca. 10 s
  bis zur separaten Liegeaufnahme. Die Pause bleibt als ungefähr bezeichnet.
- Für Aufgabe 7 werden nach aktueller Nutzerentscheidung **alle 46 Datensätze
  aus WS25 und WS26** verwendet (47 Zeilen einschließlich Kopfzeile), Stand
  16.12.2026; freigegebener Zwischenstand ohne behauptete Endvollständigkeit.
  Die Aufgabenstellung selbst schreibt keine bestimmte Semesterkennung vor.
- HRV ist SD der RR-Abstände in **ms**, nicht SD der Herzfrequenz in bpm.
  Ausgangswerte: HR 76,14 bpm und HRV 107,24 ms.
- Aufgabe 3 nennt ausdrücklich eine Versuchsperson. Eine weitere Person wird
  deshalb nicht als pauschal fehlende Messung verlangt. Die Formulierung
  „Darstellung mit allen Teilnehmern“ wird nicht als Nachweis weiterer Messungen ausgegeben.

## Technische und formale Kontrolle

- Hauptnotebook heißt `MainCode2.ipynb`, bearbeitet 1–13 der Reihe nach und
  lief aus der entpackten ZIP mit 14 Codezellen ohne Ausführungsfehler.
- Rohdaten-Prüfsummen, HR/HRV-Werte und getrennte Energieintegration wurden
  geprüft; die ursprünglichen CSV-Dateien wurden nicht verändert.
- Ein zusätzlicher Filtertest ohne den ungültigen Ergometer-Endabschnitt
  ergab dieselbe Zahl von 752 R-Zacken; kein Anlass zu einer Änderung der
  Ausgangs-Ruhewerte aus diesem Test.
- Bericht als LaTeX/PDF: höchstens zehn physische Seiten einschließlich Deckblatt,
  Verzeichnisse mit römischer, Textseiten mit arabischer Zählung ab 1,
  drei nummerierte Tabellen, ausdrückliche Grafikverweise im Text,
  keine LaTeX-Überläufe; gerenderte Seiten visuell geprüft.
- Lab1-Kommentare abgearbeitet: Gruppennummer, Formeldefinitionen,
  physiologische Begründungen, Bildunterschriften statt zusätzlicher Titel,
  lesbare Achsen, einheitliche Tabelleneinheiten, gerundete Berichtswerte
  und Abrufdatum an jeder Onlinequelle. Der zusätzliche Vorlagenabgleich
  ergänzt Verzeichnisse sowie Linienarten/Schraffuren für Schwarz-Weiß-Darstellung.
- Ein doppelter Satzpunkt in der Beschreibung der Messbedingungen wurde
  bei dieser Prüfung berichtigt.

## Nach den Antworten, vor dem Hochladen

1. Bestätigte Angaben in `versuchsangaben.json` eintragen und Originalpaper
   abgleichen. Energie/Tagesbedarf bei Bedarf neu berechnen.
2. Verbleibende Messabweichungen nachvollziehbar darstellen und gegebenenfalls
   mit der Laborleitung klären. Unbekanntes als unbekannt belassen.
3. Notebook vollständig ausführen, Bericht neu erzeugen, Seitenzahl und PDF
   visuell prüfen; ZIP aus einem separaten Ordner ausführen.
4. Arbeitsfassungs- und Offen-Hinweise nur entfernen, soweit die betreffenden
   Punkte tatsächlich geklärt sind; Texte durch die Gruppe abschließend lesen.
5. Abgabe `Lab2_Gruppe_6.zip`, enthaltenes PDF `Bericht_2_Gruppe_6.pdf`,
   Hauptnotebook und sämtliche benötigten Daten/Bibliotheken. Anschließend
   manuell über Sakai einreichen; ein Upload wurde nicht durchgeführt.
