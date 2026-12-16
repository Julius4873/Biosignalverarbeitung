"""Erstellt das lesbare MainCode2-Notebook; Ausfuehrung getrennt via nbclient."""
from pathlib import Path
import json
import nbformat as nbf

root=Path(__file__).resolve().parent
group=json.loads((root/'versuchsangaben.json').read_text(encoding='utf-8'))['gruppe']
cells=[]
def md(text): cells.append(nbf.v4.new_markdown_cell(text))
def code(text): cells.append(nbf.v4.new_code_cell(text))

md(f"""# Labor 2 – Elektrokardiografie – Gruppe {group}
Julius Weber, Jannis Hammerer, Matthias Winter

Dieses Notebook bearbeitet die Aufgaben 1–13. Es arbeitet offline mit den
beiliegenden Rohdaten und dem heruntergeladenen Stand der Klassentabelle.
**Nicht bestätigte Versuchsangaben stehen in `versuchsangaben.json` auf `null`.**
Entsprechende Ergebnisse werden ausdrücklich als offen markiert. Fehlende
Aufnahmen werden bei ungefährer Zeitzuordnung getrennt dargestellt;
fehlende Signalabschnitte werden nicht künstlich ergänzt.

Ausführung: Ordner als Arbeitsverzeichnis, Python mit `requirements.txt`,
anschließend **Alle Zellen ausführen**. Rohdaten werden nicht überschrieben.
""")
code("""from pathlib import Path
import sys, json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display, Markdown, Image
ROOT = Path.cwd()
if not (ROOT / 'versuchsangaben.json').exists():
    ROOT = ROOT / 'Biosignalverarbeitung' / 'Lab 2_Gruppe_06'
sys.path.insert(0, str(ROOT / 'Pythoncode'))
import lab2_auswertung as lab
CONFIG = json.loads((ROOT / 'versuchsangaben.json').read_text(encoding='utf-8'))
DATA = ROOT / 'Pythoncode'
OUT = ROOT / 'ergebnisse'
OUT.mkdir(exist_ok=True)
print('Gruppe', CONFIG['gruppe'], '– Klassentabellenstand:', CONFIG['klassentabelle_download_am'])
print('Fehlende Angaben:', ', '.join(k for k,v in CONFIG.items() if v is None))
""")
md("""## Datenprüfung und Zeitbasis
Die Zeitstempel sind Mikrosekunden. Die echte Abtastrate wird aus ihnen
berechnet, nicht aus der ungenutzten Arduino-Konstanten `sampleRateHz=1000`.
Die Belastung wird nur bis 330 s für die Pulsauswertung genutzt: anschließend
tritt ein großer Artefakt auf und das Signal ist nahezu konstant.
""")
code("""ruhe = lab.load_record(DATA/'10min_ruhe.csv', prominence=30)
zweite = lab.load_record(DATA/'5min_ruhe.csv', prominence=15)
last = lab.load_record(DATA/'belastung.csv', prominence=15,
                       max_time=CONFIG['belastung_letzter_auswertbarer_zeitpunkt_s'])
records = [ruhe, zweite, last]
audit = pd.DataFrame([r.audit for r in records])
display(audit.drop(columns=['sha256','schwellenvergleich']).round(1))
audit.to_csv(OUT/'datenpruefung.csv',index=False)
lab.dump_json(OUT/'datenpruefung.json', [r.audit for r in records])
""")
md("""## Aufgabe 1 – Messsystem
Elektroden nehmen Potentialdifferenzen auf; der Sensor verstärkt und filtert
das Signal. VOUT führt analog zum ADC des Mikrocontrollers, während 3,3 V und
GND die Versorgung und gemeinsame Referenz bilden. Der gespeicherte Sketch
liest **A5**, die Anleitung nennt **A0**: tatsächliche Verdrahtung noch bestätigen.
Über den seriellen Datenpfad werden 8-Byte-Pakete bei 1.000.000 Baud übertragen.
Das bestätigte RedBoard Qwiic verwendet eine CH340C-Brücke und USB Full Speed
mit 12 Mbit/s Busgeschwindigkeit. Die lediglich eingebundenen I²C-Bibliotheken
werden im Sketch nicht verwendet; ein I²C-Sensorbus gehört nicht zum Messpfad.
""")
code("""lab.system_diagram(CONFIG,OUT)
display(Image(filename=str(OUT/'aufgabe1_messsystem.png')))
plt.close('all')
""")
md("""## Aufgabe 2 – Akku, Netzteil und Gehäusekontakt
Netzteil und Netzkopplung können Gleichtaktstörungen, unter anderem bei 50 Hz,
verursachen. Elektrodenimpedanz-Unterschiede können diese in ein Differenzsignal
umsetzen. Berühren des Gehäuses kann Körperkopplung, Bezugspotential und
Störamplitude verändern. Ein verändertes Bezugspotential kann die Netzeinkopplung
verringern; bei der Gruppe war diese Verbesserung beim Gehäusekontakt jedoch
nicht eindeutig erkennbar. Qualitative Beobachtung und theoretische Erklärung
werden getrennt; es wurde kein statistischer Signifikanztest durchgeführt.
""")
code("""display(Markdown('**Tatsächliche Beobachtung:** ' +
    (CONFIG['beobachtung_akku_netzteil_gehaeuse'] or 'Noch nicht mitgeteilt.')))
display(Markdown('**Ohne Ladekabel:** ' +
    (CONFIG.get('beobachtung_ohne_ladekabel') or 'Beobachtung noch zu ergänzen.')))
""")
md("""## Filterwahl und Aufgabe 3 – Ruhe-EKG, P-Welle, QRS und T-Welle
Butterworth-Tiefpass vierter Ordnung mit 40 Hz und Vorwärts-/Rückwärtsfilterung.
Die Grenzfrequenz in der normierten Konvention ist `Wn = 2*40/fs`, bei dieser
Messung ungefähr 0,0155; 0,08 wäre nur bei 1000 Hz passend. Nullphasiges Filtern
vermeidet eine zeitliche Verschiebung der R-Zacken. Die 5-min-Datei wird wegen
Baselinewanderung zusätzlich mit 0,5 Hz hochpassgefiltert. Beide Aufnahmen sind
von Jannis: 10 Minuten vor Sport im Sitzen, 5 Minuten nach Sport im Liegen.
Die zweite Datei ist eine Erholungsmessung und keine unabhängige Ruheperson.

P: Vorhofdepolarisation; QRS: Kammerdepolarisation; T: Kammerrepolarisation.
Die Vorhofrepolarisation wird meist vom QRS-Komplex überlagert. Elektrische
Erregung und mechanische Kontraktion sind nicht identisch. Die eingezeichneten
P-/T-Punkte und der QRS-Bereich sind illustrative Markierungen im Labor-EKG,
keine diagnostische Wellenabgrenzung.
""")
code("""lab.filter_plot(ruhe,OUT)
lab.ecg_plots(ruhe,zweite,CONFIG,OUT)
display(Image(filename=str(OUT/'filtervergleich.png')))
display(Image(filename=str(OUT/'aufgabe3_ekg_wellen.png')))
plt.close('all')
""")
md("""## Aufgabe 4 – Aufnahmeprogramm
`Labcode/Lab2Code1/Lab2Code1.ino` liest mit `analogRead(A5)` den Rohwert und
speichert `micros()` als Zeitstempel. Ein Paket besteht aus Syncbyte `0xAA`,
4 Byte Zeitstempel, 2 Byte ADC und 1 Byte XOR-Prüfsumme (Little Endian).
`Serial.write` sendet binär bei 1 MBaud. `if (1)` wartet nicht auf 1000 Hz;
`sampleRateHz` und `lastMicros` haben im gespeicherten Sketch keine Wirkung.
`serialRead.ipynb` sucht die Paketgrenzen, prüft die Prüfsumme und schreibt
`timestamp_us;adc` als CSV. Bei falscher Prüfsumme verwirft es ein Byte und
synchronisiert erneut. Die eingesetzte Firmware weicht in Pin und Baudrate
von der Anleitung ab; tatsächliche Anschlüsse bestätigen.

Für eine neue 10-min-Aufnahme sind `DURATION=10*60`, die passende COM-Schnittstelle
und die zum Sketch passende Baudrate einzustellen. Das Aufnahmeprogramm wird
hier nicht automatisch gestartet.
""")
md("""## Aufgabe 5 – R-Zacken
Direkte Peak-Suche im gefilterten EKG: Mindestabstand 0,3 s (Detektorgrenze
200 bpm), Höhe/Prominenz 30 Counts im 10-min-EKG und 15 Counts in den anderen
Aufnahmen. Schwellenvariationen werden im Audit ausgegeben. Die vorhandenen
`Lab2Functions` werden zum Vergleich ebenfalls mit allen drei Schritten
angewendet; deren relative Distanzschwelle ist kein fester physiologischer
Mindestabstand. Die Statistik nutzt die direkt erkannten Peaks auf der
ursprünglichen Zeitbasis. Es werden keine RR-Abstände der Ruhemessung entfernt.
""")
code("""display(Image(filename=str(OUT/'aufgabe5_r_zacken.png')))
vergleich = {r.name: lab.derivative_check(r) for r in records}
display(pd.DataFrame(vergleich).T)
lab.dump_json(OUT/'vergleich_lab2functions.json',vergleich)
print('Schwellenvariation:', {r.name:r.audit['schwellenvergleich'] for r in records})
""")
md("""## Aufgabe 6 – Mittlere Herzfrequenz und HRV
`RR = diff(t_R)` in Sekunden; `HR = 60/RR` in bpm.
HRV für die Klassentabelle ist hier **Standardabweichung der RR-Abstände in ms**,
mit `numpy.std(..., ddof=0)` entsprechend der Aufgabenanleitung. Die
Standardabweichung der Herzfrequenz in bpm wird getrennt ausgewiesen.
RMSSD ist eine zusätzliche Kennzahl und wird nicht in die SD-RR-Spalte eingetragen.
Ohne klinische Klassifikation normaler Schläge ist SD(RR) eine präzisere
Bezeichnung als unbesehen von SDNN zu sprechen.
""")
code("""# Die geforderte Statistik wird explizit in MainCode2 berechnet.
RR_s = np.diff(ruhe.time[ruhe.peaks])
HR_bpm = 60.0 / RR_s
mittlere_HR_bpm = float(np.mean(HR_bpm))
HRV_ms = float(np.std(RR_s, ddof=0)*1000)
SD_HR_bpm = float(np.std(HR_bpm, ddof=0))
print(f'Jannis: HR = {mittlere_HR_bpm:.1f} bpm; HRV = {HRV_ms:.1f} ms; SD(HR) = {SD_HR_bpm:.1f} bpm')
print(f'Andere Mittelung: 60 / mean(RR) = {60/np.mean(RR_s):.1f} bpm')
statistik = pd.DataFrame([
    lab.summary(ruhe,CONFIG['ruhe_10min_person'],CONFIG['ruhe_10min_geschlecht']),
    lab.summary(zweite,CONFIG['ruhe_5min_person'],CONFIG['ruhe_5min_geschlecht'])])
display(statistik.round(1))
statistik.to_csv(OUT/'herzfrequenz_hrv.csv',index=False)
lab.dump_json(OUT/'herzfrequenz_hrv.json',statistik.to_dict(orient='records'))
""")
md("""## Aufgabe 7 – Klassendaten und Vergleich
Quelle: beigefügter CSV-Download der HeartRateData-Tabelle, Stand 16.12.2026.
Nach aktueller Gruppenentscheidung werden **sämtliche Einträge beider Jahrgänge**
verwendet, ohne Semesterfilter. Der erneut heruntergeladene Stand enthält 46
Datensätze plus Kopfzeile (47 Tabellenzeilen), davon 27 männlich und 19 weiblich.
Eine endgültig vollständige Liste wird nicht behauptet. Komma- und Punktdezimalzahlen
werden numerisch gelesen; es findet keine Ausreißerentfernung statt.
Die Herkunft aus zwei Jahrgängen und stark streuende HRV-Werte begrenzen den Vergleich.
Die beiden Histogramme haben je Geschlecht identische Klassenränder.
""")
code("""alle,klasse = lab.class_data(ROOT/'daten'/'HeartRateData.csv',CONFIG['klasse_jahrgang'])
klassenstatistik = klasse.groupby('geschlecht')[['hr_bpm','hrv_ms']].agg(['count','mean','std','median','min','max'])
display(klassenstatistik.round(1))
klassenstatistik.to_csv(OUT/'klassenstatistik.csv')
klasse.to_csv(OUT/'aufgabe7_alle_klassendaten.csv',index=False)
display(lab.class_overview(klasse,OUT).round(1))
display(Image(filename=str(OUT/'aufgabe7_klassenuebersicht.png')))
lab.class_plots(klasse,mittlere_HR_bpm,HRV_ms,OUT,group=CONFIG['gruppe'])
for name in ['herzfrequenz','hrv']:
    display(Image(filename=str(OUT/f'aufgabe7_{name}.png')))
eigener_eintrag=klasse.loc[klasse.Name.eq(CONFIG['klasseneintrag'])]
display(eigener_eintrag)
andere=klasse.loc[~klasse.Name.eq(CONFIG['klasseneintrag'])]
klasse_info={'n':len(klasse),'semesterfilter':False,'tabellenzeilen_mit_kopf':len(klasse)+1,
 'anzahl_geschlecht':klasse.geschlecht.value_counts().to_dict(),
 'gesamt_hr_mittel':float(klasse.hr_bpm.mean()),'gesamt_hr_median':float(klasse.hr_bpm.median()),
 'gesamt_hrv_mittel':float(klasse.hrv_ms.mean()),'gesamt_hrv_median':float(klasse.hrv_ms.median()),
 'hr_min':float(klasse.hr_bpm.min()),'hr_max':float(klasse.hr_bpm.max()),
 'hrv_min':float(klasse.hrv_ms.min()),'hrv_max':float(klasse.hrv_ms.max()),
 'andere_n':len(andere),'andere_hr_unter_jannis':int((andere.hr_bpm<mittlere_HR_bpm).sum()),
 'andere_hrv_unter_jannis':int((andere.hrv_ms<HRV_ms).sum()),
 'geschlecht_mittel':klasse.groupby('geschlecht')[['hr_bpm','hrv_ms']].mean().to_dict(orient='index')}
display(klasse_info)
lab.dump_json(OUT/'klasse_vergleich.json',klasse_info)
plt.close('all')
""")
md("""### 7a–c – Interpretation
Die Zahlen und die darauf abgestimmte Interpretation stehen im Laborbericht.
Ein überlappendes Histogramm belegt keine Gleichheit der Geschlechter. Kleine,
ungleiche Stichproben, unterschiedliche Trainingszustände, Atmung, Stress und
Messbedingungen können einen Unterschied verdecken. Eine unterschiedliche
Berechnung von HRV (SD-RR/RMSSD, Zeitfenster, Artefaktbehandlung) begrenzt den
Vergleich zusätzlich. Der Literaturbereich 60–100 bpm für die Ruhefrequenz
Erwachsener ist eine Orientierung, keine vorhergesagte Klassenverteilung.
Ruhebedingungen müssen durch das Protokoll und nicht allein durch den Zahlenwert
belegt werden. Eine Morgenmessung vor dem Aufstehen ist nicht mit jeder
Laboraufnahme gleichzusetzen (AHA, Quelle im Bericht).
""")
md("""## Aufgabe 8 – Herzfrequenz beim Belastungsversuch
RR-Herzfrequenz auf 1-Hz-Zeitgitter interpoliert, dann Butterworth-Tiefpass
zweiter Ordnung mit 0,1 Hz, `sosfiltfilt`. Das glättet die Darstellung, verändert
aber nicht die HRV-Statistik aus Aufgabe 6. Nach dem letzten auswertbaren Schlag
wird nicht extrapoliert. Die orange Fläche zeigt den verworfenen Endabschnitt.
""")
code("""lab.plot_hr(last,CONFIG,OUT,8,recovery=zweite)
lab.quality_plot(last,OUT)
display(Image(filename=str(OUT/'aufgabe8_herzfrequenz.png')))
display(Image(filename=str(OUT/'signalqualitaet_belastung.png')))
plt.close('all')
""")
md("""## Aufgabe 9 – Beginn der Belastung und Cardiac Output
Die ersten 180 s werden dargestellt. Ein Marker wird nur für einen bestätigten
Beginn des Tretens gesetzt. Der Anstieg kann wegen antizipatorischer Aktivierung
vor dem Treten beginnen oder wegen autonomer und hämodynamischer Dynamik
verzögert einsetzen. Ein Nullphasenfilter verschiebt Peaks nicht, kann aber
einen Übergang beidseitig glätten; daraus folgt keine exakte physiologische Latenz.

Cardiac Output (Herzzeitvolumen) ist `CO = Herzfrequenz * Schlagvolumen`, z.B.
in Litern pro Minute. Beim Belastungsbeginn ändern zentraler Antrieb,
Parasympathikus/Sympathikus, venöser Rückstrom und Schlagvolumen den Auswurf.
Die Reaktion kann schnell einsetzen, erreicht aber nicht augenblicklich einen
neuen stationären Zustand; aus EKG allein ist CO nicht bestimmbar.
""")
code("""lab.plot_hr(last,CONFIG,OUT,9,window=(0,180))
display(Image(filename=str(OUT/'aufgabe9_herzfrequenz.png')))
print('Bestätigter Beginn des Tretens:',CONFIG['belastung_start_s'])
plt.close('all')
""")
md("""## Aufgabe 10 – Erholung
Die separate Datei `5min_ruhe.csv` ist laut Bestätigung eine Liegeaufnahme
nach Sport von Jannis. Laut ungefährem Protokoll begann sie ca. 10 s nach dem
Ende des Tretens, auf der Belastungszeitachse also ca. bei 310 s. Die getrennten
Dateien haben keine gemeinsame Geräteuhr und werden nicht glatt verbunden.
Der geforderte Ausschnitt 240–480 s zeigt beide Kurven getrennt und den Stopp
bei 300 s. Die ca. 20 s überlappenden Aufnahmen werden nicht doppelt integriert.
Der Referenzwert vor Sport stammt
aus einer sitzenden Messung; der Haltungswechsel ist zu berücksichtigen.

Die frühe Abnahme der Herzfrequenz wird unter anderem durch parasympathische
Reaktivierung geprägt; Sympathikusrückgang, Temperatur und Stoffwechsel wirken
weiter. Ausdauertrainierte Personen zeigen häufig schnellere Erholung,
abhängig von Intensität, Dauer, Haltung und individueller Fitness.
""")
code("""lab.plot_hr(last,CONFIG,OUT,10,recovery=zweite)
display(Image(filename=str(OUT/'aufgabe10_herzfrequenz.png')))
ergometer_vor_treten_bpm=float(np.mean(last.hr[last.hr_time<CONFIG['belastung_start_s']]))
erholung, _ = lab.recovery_analysis(zweite,mittlere_HR_bpm,CONFIG,OUT,ergometer_baseline=ergometer_vor_treten_bpm)
display(Image(filename=str(OUT/'aufgabe10_erholung.png')))
display(erholung)
print('Ergometer-Ausgangsphase:',round(ergometer_vor_treten_bpm,1),'bpm; separate Vormessung:',round(mittlere_HR_bpm,1),'bpm')
print('Bestätigtes Ende des Tretens:',CONFIG['belastung_stop_s'])
plt.close('all')
""")
md("""## Aufgabe 11 – Metabolischer Energieverbrauch
Hiilloskorpi-HR-Modell für Männer, `m` in kg, `HR` in bpm, Ergebnis kcal/min:

* Niedrige Intensität: `4.56 - 0.0265*HR - 0.1506*m + 0.00189*HR*m`
* Hohe Intensität: `3.56 - 0.0138*HR - 0.1358*m + 0.00189*HR*m`

Für Frauen stehen die eigenen Koeffizienten in `lab2_auswertung.energy_rate`.
Die Koeffizienten sind mit der offen zugänglichen Sekundärquelle Zaekov et al.
(2019), S.253, abgeglichen. Der Abgleich mit dem Sakai-Originalpaper ist noch
offen. Jannis: männlich, 82,5 kg, 182 cm, 22 Jahre. Bestätigtes Protokoll:
120 s nicht treten, 180 s konstante Drehzahl, danach stoppen. Die hohe
Intensitätsgleichung wird während 120–300 s verwendet, davor/danach die niedrige.
Das ist eine dokumentierte Modellwahl nach Versuchsphase, keine gemessene
MET-Klassifikation. Das Modell ist eine populationsbasierte
Schätzung; es ersetzt keine indirekte Kalorimetrie.
""")
code("""energie_ergometer, _ = lab.energy_analysis(last,CONFIG,OUT)
lab.dump_json(OUT/'energie_ergometer_ergebnisse.json',energie_ergometer)
energie, _ = lab.combined_energy_analysis(last,zweite,CONFIG,OUT)
display(energie)
display(Image(filename=str(OUT/'aufgabe11_energie.png')))
plt.close('all')
""")
md("""## Aufgabe 12 – Energieintegration und Umrechnungen
Die gemeinsame Modellschätzung integriert Ergometerdaten bis 310 s und
anschließend die zugeordnete Liegeaufnahme. Diese hat im Überlappungsbereich
Vorrang. Es wird je Segment integriert: keine Doppelzählung, keine Brücke über
eine Zeitlücke. Die ursprüngliche Ergometer-Teilenergie bleibt separat gespeichert.
Integration nur über den auswertbaren Zeitabschnitt. Keine Extrapolation auf
10 Minuten oder über den Signalverlust hinweg. `1 kcal = 4184 J = 1000 cal`.
Referenzen: Ritter Sport Alpenmilch 100 g = 547 kcal; Bitburger Premium Pils =
40 kcal/100 ml, also 200 kcal pro 0,5 l. Sie dienen nur als Energieäquivalente.
Mifflin-St-Jeor ergibt mit den bestätigten Körperdaten 1857,5 kcal/Tag Ruheenergie.
Das wird von der Nutzerschätzung ca. 1700 kcal/Tag unterschieden.
Der angegebene Tagesbedarf 2500–3000 kcal/Tag dient als bezeichnete Referenzspanne.
Aus 2–3 Trainingseinheiten pro Woche allein wird kein genauer PAL abgeleitet.
""")
code("""# Explizite numerische Integration im Hauptnotebook, wenn Eingaben vorliegen.
if energie['status'] == 'zugeordnete_aufnahmesegmente':
    energy_series = pd.read_csv(OUT/'energie_zeitreihe_gesamt.csv')
    E_kcal=sum(float(np.trapezoid(g.energie_kcal_min,g.zeit_s/60))
               for _,g in energy_series.groupby('segment'))
    assert np.isclose(E_kcal,energie['kcal'])
    segments=[g.zeit_s.to_numpy() for _,g in energy_series.groupby('segment')]
    assert max(segments[0])<min(segments[1]) or max(segments[1])<min(segments[0])
    print('Modellgesamtenergie der erfassten Segmente:',round(E_kcal,2),'kcal')
    print('Alternative Quellenpriorität:',round(energie['alternativ_ergometer_vorrang_kcal'],2),'kcal')
elif energie['status'] == 'nur_auswertbarer_abschnitt':
    energy_series = pd.read_csv(OUT/'energie_zeitreihe.csv')
    E_kcal = float(np.trapezoid(energy_series.energie_kcal_min, energy_series.zeit_s/60))
    assert np.isclose(E_kcal,energie['kcal'])
    print('kcal:',E_kcal,'J:',E_kcal*4184,'cal:',E_kcal*1000)
    print('Tafeln:',E_kcal/CONFIG['ritter_sport_kcal_pro_tafel'])
    print('Bier 0,5 l:',E_kcal/(5*CONFIG['bier_kcal_pro_100ml']))
elif energie['status'] == 'szenarien_ohne_phasenzeiten':
    energy_series = pd.read_csv(OUT/'energie_szenarien.csv')
    for label,column in [('niedrig','niedrige_intensitaet_kcal_min'),('hoch','hohe_intensitaet_kcal_min')]:
        E_kcal=float(np.trapezoid(energy_series[column],energy_series.zeit_s/60))
        assert np.isclose(E_kcal,energie[f'szenario_{label}_kcal'])
        print(label, '– Szenario:',E_kcal,'kcal;',E_kcal*4184,'J;',E_kcal*1000,'cal')
    print('Phasenauswahl noch offen; Tagesbedarf laut Nutzer: 2500–3000 kcal/Tag.')
else:
    print('Fehlende Eingaben:',energie['fehlende_angaben'])
lab.dump_json(OUT/'energie_ergebnisse.json',energie)
""")
md("""## Aufgabe 13 – Reproduzierbarkeit und verbleibende Angaben
Die Rohdaten, Klassentabelle, selbst geschriebenen Bibliotheken und das
ausgeführte Notebook gehören in dieselbe ZIP-Datei. Der Bericht ist LaTeX-basiert
und auf höchstens zehn Seiten einschließlich Deckblatt ausgelegt. Die
Abgabefähigkeit hängt zusätzlich von vollständigen Versuchsangaben und den
geforderten Erholungsdaten ab. Eine fehlerfreie Codeausführung allein ersetzt
keine fehlende Messung.
""")
code("""required = ['aufgabe1_messsystem','filtervergleich','aufgabe3_ekg_wellen',
 'aufgabe5_r_zacken','aufgabe7_herzfrequenz','aufgabe7_hrv','aufgabe8_herzfrequenz',
 'aufgabe9_herzfrequenz','aufgabe10_herzfrequenz','aufgabe11_energie']
assert all((OUT/f'{name}.pdf').exists() for name in required)
assert len(ruhe.rr)==len(ruhe.peaks)-1 and np.all(ruhe.rr>0)
assert abs(mittlere_HR_bpm-76.1448)<.02 and abs(HRV_ms-107.2355)<.1
lab.dump_json(OUT/'laufstatus.json',{'plots_erzeugt':required,'offene_versuchsangaben':
 [k for k,v in CONFIG.items() if v is None], 'energie_status':energie['status'],
 'python':sys.version,'numpy':np.__version__,'pandas':pd.__version__})
print('Alle verfügbaren Daten ausgewertet und alle vorgesehenen Darstellungen erzeugt.')
print('Abschlussstatus siehe laufstatus.json; fehlende Messungen werden nicht erfunden.')
""")
nb=nbf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3", "language":"python", "name":"python3"}})
nbf.write(nb,root/'MainCode2.ipynb')
print(root/'MainCode2.ipynb')
