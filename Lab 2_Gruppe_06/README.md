# Labor 2 – Gruppe B6

Der bisherige Ordnername `Lab 2_Gruppe_06` ist historisch. Die offizielle
Gruppe lautet laut Bewertung und Klassentabelle **B6**. Abgabedateien,
Deckblatt, Notebook und Histogramme verwenden B6.

Arbeitsfassung auf Basis der echten Messdateien. Noch nicht abgabefertig:
Sensormodell, Pinbestätigung, Pause vor der Liegeaufnahme und Originalpaper-Abgleich fehlen.

## Dateien

- `MainCode2.ipynb`: ausgeführtes Hauptnotebook für Aufgaben 1–13.
- `Pythoncode/lab2_auswertung.py`: selbst geschriebene Hilfsbibliothek.
- `Pythoncode/Lab2Functions.py`: unveränderte vorgegebene R-Zacken-Funktionen,
  im Notebook zusätzlich zum Hauptverfahren geprüft.
- `Pythoncode/10min_ruhe.csv`, `5min_ruhe.csv`, `belastung.csv`: unveränderte Rohdaten.
- `daten/HeartRateData.csv`: Download der echten Klassentabelle, Stand 16.12.2026.
- `versuchsangaben.json`: persönliche Parameter, Versuchszeiten und Beobachtungen.
  `null` bedeutet unbekannt, nicht null Sekunden oder null Kilogramm.
- `ergebnisse/`: Plots als PDF/PNG, CSV-/JSON-Ergebnisse, Prüfsummen und Laufstatus.
- `bericht/Bericht_2_Gruppe_B6.pdf`: LaTeX-Bericht, höchstens 10 Seiten einschließlich Deckblatt.
- `ANFORDERUNGSPRUEFUNG.md`: vollständiger Abgleich mit Lab1-Bewertung und Lab2-Aufgaben.

## Reproduzieren

Python 3.11 oder neuer verwenden; getestet mit Python 3.14.

```powershell
python -m pip install -r requirements.txt
```

Dann `MainCode2.ipynb` öffnen und alle Zellen ausführen. Es benötigt keine
Internetverbindung und startet keine Hardwareaufnahme. Das Arbeitsverzeichnis
ist dieser Lab2-Ordner. Die Auswertung kann mehrere Minuten dauern; alle
Rohdaten werden auf ihrer ursprünglichen Zeitbasis verarbeitet.

Nach Ergänzungen in `versuchsangaben.json` das Notebook erneut ausführen und
den Bericht aktualisieren:

```powershell
python erstelle_bericht.py
Set-Location bericht
pdflatex -interaction=nonstopmode -halt-on-error Bericht_2_Gruppe_B6.tex
pdflatex -interaction=nonstopmode -halt-on-error Bericht_2_Gruppe_B6.tex
```

`erstelle_notebook.py` rekonstruiert das Notebook aus dem lesbaren Zellgenerator;
das ist nur nach Änderungen am Generator nötig, da gespeicherte Ausgaben dabei
zurückgesetzt werden. Für reguläre Nutzung direkt das vorhandene Notebook öffnen.

## Festgestellte Ergebnisse

- Jannis, `10min_ruhe.csv`: 746 R-Zacken, mittlere HR **76,14 bpm**, HRV als
  Standardabweichung der RR-Abstände **107,24 ms**, `ddof=0`.
- `5min_ruhe.csv`: Jannis nach Sport im Liegen, **123,86 bpm**, SD(RR) **22,85 ms**.
  Das ist eine Erholungsmessung, keine zweite unabhängige Ausgangsruheperson.
- `10min_ruhe.csv`: Jannis vor Sport im Sitzen; Abweichung zur Liegeposition der Anleitung.
- `belastung.csv`: 358,25 s lang. Ab etwa 331 s starker Artefakt und danach
  nahezu konstantes Signal; nur bis 330 s für die Pulsauswertung genutzt.
- Die tatsächliche Abtastrate ist etwa 5158,8 Hz. Der Arduino-Code verwendet
  A5 und 1.000.000 Baud; A0/500.000 Baud aus der Anleitung nicht still übernehmen.
  RedBoard Qwiic wurde bestätigt, Sensormodell und tatsächlicher Anschluss noch offen.
- Bestätigte Tretphase: 120–300 s, konstante Drehzahl (keine bestätigte konstante Wattzahl).
- Jannis: männlich, 22 Jahre, 182 cm, 82,5 kg, Training 2–3 Mal/Woche.
  Mifflin-Ruheenergie 1857,5 kcal/Tag; Eigenangabe ca. 1700 kcal und Tagesbedarf 2500–3000 kcal.
  Kein ungeprüfter PAL angesetzt. Energie nur über den auswertbaren Belastungsabschnitt.
- Die Klassentabelle enthält WS25 und WS26. Die Hauptauswertung nutzt die
  15 aktuellen WS26-Einträge; beide Jahrgänge zusammen werden separat gezeigt.
  Jannis ist als `WS26_Jannis_B6` bereits mit den passenden Werten eingetragen.

## Noch zu klären

1. EKG-Sensormodell und tatsächlich belegter Analogpin A0/A5.
2. Zeitabstand der separaten Liegeaufnahme zum Stopp bei 300 s. Ohne diese Angabe
   keine lückenlose gemeinsame Zeitachse und keine exakte Erholungsdauer ab Stopp.
3. Originalpaper aus Sakai zur Kontrolle der Modellkoeffizienten.
4. Akku/Netzteil/Gehäusekontakt wurde nicht getestet. Nur Theorie ausweisen,
   keine erfundenen Beobachtungen oder Störamplituden.

## Aufgabenstatus

| Aufgabe | Stand |
|---|---|
| 1 | Messkette gezeichnet und beschrieben; konkrete Hardware-/Pinangaben offen |
| 2 | Nicht durchgeführt; theoretische Erklärung klar von Beobachtungen getrennt |
| 3 | Jannis vor Sport sitzend und nach Sport liegend, P/QRS/T-Markierungen vorhanden |
| 4 | Arduino-/Python-Aufnahme beschrieben; Abweichungen zur Anleitung dokumentiert |
| 5 | R-Zacken erkannt, markiert und gegen vorgegebene Funktionen geprüft |
| 6 | Jannis vor und nach Sport berechnet; Ausgangs-HRV aus der sitzenden Voraufnahme |
| 7 | Echte WS26-Klassendaten, zwei Histogramme, Interpretation und Literaturvergleich |
| 8 | Vorhandene Belastung ausgewertet; Signalverlust sichtbar markiert |
| 9 | Bestätigter Start 120 s markiert, Verlauf und Physiologie beschrieben |
| 10 | Stopp 300 s und Datenlücke dargestellt; separate Liegeerholung ausgewertet, Zeitabstand offen |
| 11 | Persönliche Modellkurve für auswertbaren Abschnitt; Originalpaper-Abgleich offen |
| 12 | Integration und Energieäquivalente für auswertbaren Abschnitt, Tagesbedarf als Nutzerschätzung |
| 13 | Notebook läuft; vollständige fachliche Abgabe braucht fehlende Angaben/Messung |

Die Plots für 10/11 zeigen bei fehlenden Angaben ausdrücklich den verfügbaren
Ausschnitt bzw. die Modellvorbereitung, keine vorgetäuschten vollständigen Ergebnisse.

KI wurde für Programmierung, Auswertung und Textentwurf eingesetzt. Tatsächliche
Beobachtungen werden von der Gruppe ergänzt. Die Rohdaten wurden nicht verändert.
