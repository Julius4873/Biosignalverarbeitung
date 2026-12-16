"""Erzeugt einen LaTeX-Bericht aus den Notebook-Ergebnissen (max. 10 Seiten).

Fehlende Angaben bleiben sichtbar. Kein Ersatz durch erfundene Messwerte.
"""
from pathlib import Path
import json
import re

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'ergebnisse'
REPORT=ROOT/'bericht'
REPORT.mkdir(exist_ok=True)
config=json.loads((ROOT/'versuchsangaben.json').read_text(encoding='utf-8'))
stats=json.loads((OUT/'herzfrequenz_hrv.json').read_text(encoding='utf-8'))
cl=json.loads((OUT/'klasse_vergleich.json').read_text(encoding='utf-8'))
energy=json.loads((OUT/'energie_ergebnisse.json').read_text(encoding='utf-8'))
audit=json.loads((OUT/'datenpruefung.json').read_text(encoding='utf-8'))
checks=json.loads((OUT/'vergleich_lab2functions.json').read_text(encoding='utf-8'))
recovery=json.loads((OUT/'erholung_ergebnisse.json').read_text(encoding='utf-8'))
for name in ['definitions.tex','deckblatt.tex']:
    if not (REPORT/name).is_file():
        raise FileNotFoundError(f"Mitgelieferte LaTeX-Vorlage fehlt: bericht/{name}")

def tex(value):
    text=str(value)
    for a,b in [('\\',r'\textbackslash{}'),('&',r'\&'),('%',r'\%'),('$',r'\$'),('#',r'\#'),('_',r'\_')]:
        text=text.replace(a,b)
    return text

def num(value,dec=1): return f'{value:.{dec}f}'.replace('.',',')
def scientific(value):
    mantissa,exponent=f'{value:.1e}'.split('e')
    return '$'+num(float(mantissa))+r'\times10^{'+str(int(exponent))+'}$'
def value(key): return tex(config[key]) if config[key] is not None else r'\offen{noch zu bestätigen}'
def fig(name,width=r'\linewidth',caption=''):
    short={'aufgabe1_messsystem':'Messkette des EKG-Systems',
           'aufgabe3_ekg_wellen':'EKG mit P-, QRS- und T-Markierungen',
           'aufgabe5_r_zacken':'Algorithmisch erkannte R-Zacken',
           'filtervergleich':'Vergleich der EKG-Filter',
           'aufgabe7_herzfrequenz':'Histogramm der mittleren Herzfrequenz',
           'aufgabe7_hrv':'Histogramm der Herzfrequenzvariabilität',
           'aufgabe8_herzfrequenz':'Herzfrequenz im gesamten Versuch',
           'aufgabe9_herzfrequenz':'Herzfrequenz bei Belastungsbeginn',
           'aufgabe10_herzfrequenz':'Herzfrequenz um das Belastungsende',
           'aufgabe10_erholung':'Herzfrequenzerholung im Liegen',
           'aufgabe11_energie':'Geschätzter metabolischer Energieverbrauch',
           'signalqualitaet_belastung':'Signalqualität am Aufnahmeende'}.get(name,caption)
    return (r'\begin{figure}[H]\centering'+'\n'+
            r'\includegraphics[width='+width+r']{../ergebnisse/'+name+r'.pdf}'+'\n'+
            (r'\caption['+short+']{'+caption+'}'+r'\label{fig:'+name+'}\n' if caption else '')+r'\end{figure}'+'\n')

values={
 'HR':num(stats[0]['Herzfrequenz_Mittel_bpm']),
 'HRV':num(stats[0]['HRV_SD_RR_ms']),
 'SDHR':num(stats[0]['SD_Herzfrequenz_bpm']),
 'HRALT':num(stats[0]['60_durch_mittleres_RR_bpm']),
 'HR5':num(stats[1]['Herzfrequenz_Mittel_bpm']),
 'HRV5':num(stats[1]['HRV_SD_RR_ms']),
 'CLHR':num(cl['gesamt_hr_mittel']), 'CLHRMED':num(cl['gesamt_hr_median']),
 'CLHRV':num(cl['gesamt_hrv_mittel']), 'CLHRVMED':num(cl['gesamt_hrv_median']),
 'MHR':num(cl['geschlecht_mittel']['m']['hr_bpm']),
 'WHR':num(cl['geschlecht_mittel']['w']['hr_bpm']),
 'MHRV':num(cl['geschlecht_mittel']['m']['hrv_ms']),
 'WHRV':num(cl['geschlecht_mittel']['w']['hrv_ms']),
 'HRMIN':num(cl['hr_min']), 'HRMAX':num(cl['hr_max']),
 'CLN':str(cl['n']), 'CLNM':str(cl['anzahl_geschlecht'].get('m',0)),
 'CLNW':str(cl['anzahl_geschlecht'].get('w',0)),
 'OTHER':str(cl['andere_n']), 'HRBELOW':str(cl['andere_hr_unter_jannis']),
 'HRVBELOW':str(cl['andere_hrv_unter_jannis']),
 'HRVMIN':num(cl['hrv_min'],2), 'HRVMAX':num(cl['hrv_max'],2),
 'NAMEN':tex(', '.join(config['autoren'])),
 'GROUP':tex(config['gruppe']),
 'GROUPTITLE':tex(config.get('gruppe_titelblatt',config['gruppe'])),
 'ERGOHR':num(recovery['ergometer_vor_treten_mittel_bpm']),
 'PIN':value('analogpin_bestaetigt'), 'BOARD':value('board'), 'SENSOR':value('sensor'),
 'BEDINGUNGEN':value('ruhebedingungen'), 'PERSON5':value('ruhe_5min_person'),
 'PERSONLAST':value('belastung_person'),
 'START':value('belastung_start_s'), 'STOP':value('belastung_stop_s'),
 'BEOBACHTUNG':value('beobachtung_akku_netzteil_gehaeuse'),
}
text=r'''\documentclass[a4paper,oneside,10pt]{article}
\input{definitions.tex}
\usepackage{booktabs}
\def\labtitle{Biosignalverarbeitung}
\def\labcode{MGST-B-3-BB-BS-ILV}
\def\labname{Elektrokardiografie: Herzfrequenz, HRV und Energieverbrauch\\Arbeitsfassung -- offene Versuchsangaben}
\def\labnum{2}
\def\study{Bachelor Medizin-, Gesundheits- und Sporttechnologien}
\def\term{3.}
\def\lecturer{Dr. Gerda Strutzenberger, Aitor Morillo}
\def\group{MGST-BA-25-VZ, Gruppe @@GROUPTITLE@@}
\def\student{@@NAMEN@@}
\begin{document}
\pagestyle{plain}
\input{deckblatt.tex}
\normalfont
\pagenumbering{Roman}
\begingroup\small
\setlength{\parskip}{0pt}
\tableofcontents
\listoffigures
\listoftables
\endgroup
\clearpage
\pagenumbering{arabic}
\section{Messsystem und Störeinflüsse (Aufgaben 1--2)}
\textbf{Ziel und Messstrategie:} Aus EKG-Aufnahmen von Jannis werden Herzfrequenz,
RR-Variabilität und der modellierte Energieverbrauch bei Belastung bestimmt.
Ausgangsruhe, Tretphase und Erholung werden unter ihren tatsächlichen
Messbedingungen verglichen; Zeitbasis und Filter werden vor der Kennwertbildung geprüft.
Abbildung~\ref{fig:aufgabe1_messsystem} zeigt die Messkette.
\textbf{Arbeitsfassung:} Einzelne Hardwareangaben sind noch zu bestätigen.
@@SYSTEM@@
\textbf{Elektroden:} Die Messelektroden werden gemäß Anleitung am Manubrium und links
bei V6, die Referenz bei C7 angelegt. Sie koppeln die Körperpotentiale an den Sensor;
saubere Haut und fixierte Leitungen vermindern Kontakt- und Bewegungsartefakte.

\textbf{Sensor:} Das analoge EKG-Modul verstärkt die geringe Potentialdifferenz und
stellt sie an VOUT bereit. Versorgung gemäß Anleitung: rot 3,3 V, schwarz GND,
gelb VOUT; Modell: @@SENSOR@@.

\textbf{Mikrocontroller/ADC:} Der gespeicherte Sketch digitalisiert VOUT mit
\texttt{analogRead(A5)} und erzeugt Mikrosekunden-Zeitstempel. Board: @@BOARD@@;
tatsächlich belegter Analogpin: @@PIN@@ (Anleitung: A0, Code: A5).

\textbf{Serieller Pfad und Computer:} Der Sketch verwendet 1\,000\,000 Baud,
standardmäßig 8N1, und sendet je Messwert acht Byte. Python dekodiert die Pakete
und speichert CSV; die beobachtete Rate ist etwa 5158,8 Samples/s, entsprechend
41,3 kB/s Nutzpaketen bzw. etwa 413 kbit/s UART-Leitungsbelegung.
Das RedBoard Qwiic wurde bestätigt. Es verwendet eine CH340C-Brücke
\cite{redboard}; deren USB-Full-Speed-Busrate beträgt 12 Mbit/s
(unabhängig von UART-Baudrate und Abtastrate).
Die eingebundenen I$^2$C-Bibliotheken werden im Sketch nicht genutzt; die
Sensorleitung ist analog und hat keinen digitalen Bustakt.

\textbf{Aufgabe 2:} @@BEOBACHTUNG@@
Netzteilkopplung kann Gleichtaktstörungen bei 50 Hz einbringen, die bei
unsymmetrischen Elektrodenimpedanzen im Differenzsignal sichtbar werden \cite{emi}.
Ein möglicher Effekt des Gehäusekontakts ist ein verändertes Bezugspotential
mit geringerer Störeinkopplung. Eine solche Verringerung war bei uns jedoch
nicht eindeutig erkennbar; sie bleibt eine theoretische Erklärung.
@@OHNEKABEL@@
\clearpage

\section{EKG-Morphologie und Aufnahme (Aufgaben 3--5)}
@@WELLEN@@
\textbf{Aufgabe 3:} Abbildung~\ref{fig:aufgabe3_ekg_wellen} zeigt die EKG-Morphologie.
Die P-Welle entspricht der Depolarisation der Vorhöfe,
der QRS-Komplex der Depolarisation der Kammern und die T-Welle deren
Repolarisation. Die Vorhofrepolarisation wird meist vom QRS-Komplex überlagert.
Diese elektrischen Vorgänge gehen der mechanischen Reaktion voraus bzw.
begleiten sie; das EKG misst keine direkte Muskelkraft \cite{ekg}.
P und T sind exemplarisch, der QRS-Bereich schematisch markiert.
@@BEDINGUNGEN@@ Die Nachaufnahme ist eine Erholungsmessung von Jannis.

\textbf{Aufgabe 4:} \texttt{Lab2Code1.ino} liest A5 und setzt danach
\texttt{micros()}. Es sendet Syncbyte \texttt{0xAA}, vier Byte Zeitstempel,
zwei Byte ADC und eine XOR-Prüfsumme im Little-Endian-Format mit
\texttt{Serial.write}. Die Variable \texttt{sampleRateHz=1000} ist ungenutzt:
\texttt{if (1)} begrenzt die Abtastrate nicht.
\texttt{serialRead.ipynb} liest seriell, sucht Paketgrenzen, prüft die Prüfsumme
und puffert CSV-Zeilen \texttt{timestamp\_us;adc}. Bei einer falschen Prüfsumme
wird ein Byte verworfen und erneut synchronisiert. Die Baudrate muss zum Sketch
passen; der gespeicherte Stand hat 1 MBaud statt der 500 kBaud aus der Anleitung.
@@RPEAKS@@
\textbf{Aufgabe 5:} Abbildung~\ref{fig:aufgabe5_r_zacken} zeigt einen Ausschnitt der
746 erkannten R-Zacken. Die direkte Peak-Suche nutzt 30 Counts Höhe/Prominenz
über der Baseline und 0,3 s Mindestabstand. 30/40 Counts liefern gleiche Peaks,
20 Counts einen zusätzlichen Kandidaten. Die drei \texttt{Lab2Functions}-Schritte
liefern 745 Zeitpunkte, alle innerhalb 30 ms zum Hauptverfahren;
die Intervallsuche lässt den letzten Schlag weg.
\clearpage

\section{Signalverarbeitung und Kennwerte (Aufgabe 6)}
\begin{table}[H]\centering
\caption{Aufnahmedauer, Anzahl der Messwerte und effektive Abtastrate.}\label{tab:aufnahmen}
\begin{tabular}{lrrr}\toprule
Aufnahme & Dauer (s) & Messwerte (1) & $f_\mathrm{eff}$ (Hz)\\\midrule
Vor Sport, sitzend & 598,8 & 3\,088\,992 & 5158,8\\
Nach Sport, liegend & 298,6 & 1\,540\,320 & 5158,8\\
Belastungsdatei & 358,3 & 1\,848\,160 & 5158,8\\\bottomrule
\end{tabular}\end{table}
Die Zeitstempel sind monoton (Abstände 192--204 $\mu$s). Für $N$ Messwerte
mit erstem und letztem Zeitstempel $t_1,t_N$ in Sekunden gilt
$f_\mathrm{eff}=(N-1)/(t_N-t_1)$ in Hz. Die Board-Zeitbasis ist nicht extern kalibriert.
Mangels kalibrierter Verstärkung bleiben die Signalwerte ADC-Counts.
@@FILTER@@
Abbildung~\ref{fig:filtervergleich} vergleicht Filterwirkung und Spektrum.
Der Butterworth-Tiefpass vierter Ordnung wird bei 40 Hz vorwärts/rückwärts
angewendet. Er vermindert den 50-Hz-Anteil bei erhaltener EKG-Morphologie;
30 Hz glättet stärker, 45 Hz lässt mehr hochfrequente Störung bestehen.
Mit $f_s$ als Abtastrate in Hz und dimensionslosem $W_n$ gilt hier
$W_n=2\cdot40/f_s\approx0{,}0155$; 0,08 würde 1000 Hz voraussetzen.
Nach- und Belastungsaufnahme erhalten zusätzlich einen 0,5-Hz-Hochpass
zweiter Ordnung gegen Baselinewanderung. Die HRV verwendet ungeglättete RR-Abstände.

Mit R-Zacken-Zeitpunkten $t_{R,i}$ und $RR_i=t_{R,i+1}-t_{R,i}$ in Sekunden gilt
\begin{equation}
 HR_i=\frac{60}{RR_i},\qquad
 \overline{HR}=\frac1n\sum_i HR_i,\qquad
 HRV=1000\sqrt{\frac1n\sum_i(RR_i-\overline{RR})^2}\;\mathrm{ms}.
\end{equation}
Hier ist $i$ der Intervallindex, $n$ die Zahl der RR-Intervalle,
$HR_i$ die momentane Frequenz in bpm, $\overline{HR}$ ihr arithmetisches Mittel,
$\overline{RR}$ der mittlere RR-Abstand und $HRV$ dessen Standardabweichung in ms.
\begin{table}[H]\centering
\caption{Herzfrequenz und zeitliche Streuung bei Jannis (SD: Standardabweichung).}\label{tab:kennwerte}
\begin{tabular}{lrrr}\toprule
Aufnahme & $\overline{HR}$ (bpm) & SD(HR) (bpm) & SD(RR) (ms)\\\midrule
Jannis, 10-min-Datei & @@HR@@ & @@SDHR@@ & @@HRV@@\\
Jannis, nach Sport liegend & @@HR5@@ & 6,1 & @@HRV5@@\\\bottomrule
\end{tabular}\end{table}
Alle 745 Ausgangs-RR-Intervalle werden mit \texttt{ddof=0} verwendet; ohne
klinische Schlagklassifikation wird SD(RR) statt gesicherter SDNN angegeben.
Berichtswerte sind gerundet, volle Rechenwerte und Klassenexport bleiben gespeichert.
Wegen der nichtlinearen Kehrwertbildung unterscheiden sich
$60/\overline{RR}=@@HRALT@@$ und $\overline{60/RR}=@@HR@@$ bpm.
Die SD(RR)-Werte vor und nach Sport sind wegen unterschiedlicher Dauer,
Körperhaltung und des Erholungstrends nur deskriptiv vergleichbar \cite{hrvstandard}.
\clearpage

\section{Klassenvergleich (Aufgabe 7)}
Verwendet werden sämtliche @@CLN@@ Einträge aus WS25 und WS26, Stand 16.12.2026
\cite{klasse}: @@CLNM@@ männlich, @@CLNW@@ weiblich. Die 47 Tabellenzeilen enthalten
eine Kopfzeile; es gibt keinen Semesterfilter und keine Ausreißerentfernung.
Abbildungen~\ref{fig:aufgabe7_herzfrequenz} und~\ref{fig:aufgabe7_hrv} zeigen diesen
freigegebenen Zwischenstand; endgültige Vollständigkeit wird nicht behauptet.
@@HISTHR@@
@@HISTHRV@@
\textbf{7(a):} Die Verteilungen der Geschlechter überlappen bei beiden Kennzahlen.
Die männlichen Einträge weisen in diesem Tabellenstand im Mittel @@MHR@@ bpm
gegenüber @@WHR@@ bpm bei den weiblichen Einträgen auf; die mittlere HRV beträgt
@@MHRV@@ gegenüber @@WHRV@@ ms.
Die HRV-Werte streuen von @@HRVMIN@@ bis @@HRVMAX@@ ms; hohe Werte beeinflussen
besonders den Mittelwert, ohne ihre Ursache aus der Tabelle klären zu können.
Ungleiche Gruppengrößen, zwei Jahrgänge und Unterschiede in Training,
Messbedingungen oder HRV-Berechnung begrenzen Aussagen über Geschlechtereffekte.

\textbf{7(b):} Jannis liegt mit @@HR@@ bpm über dem Tabellenmittel von @@CLHR@@ bpm
(Median @@CLHRMED@@ bpm); @@HRBELOW@@ der @@OTHER@@ anderen Einträge liegen darunter.
Seine HRV von @@HRV@@ ms liegt unter dem Mittelwert @@CLHRV@@ ms, aber über dem Median
@@CLHRVMED@@ ms; @@HRVBELOW@@ der @@OTHER@@ anderen Einträge sind niedriger. Das ist eine relative
Einordnung dieser Stichprobe und kein eigenständiger Fitnessnachweis.

\textbf{7(c):} Die AHA nennt 60--100 bpm als übliche Erwachsenen-Ruhefrequenz
\cite{aha}; die Klasse liegt bei @@HRMIN@@--@@HRMAX@@ bpm.
NHANES nennt ab 20 Jahren Mittelwerte von 71 bpm (männlich) und 74 bpm
(weiblich) \cite{nhanes}, gegenüber @@MHR@@ bzw. @@WHR@@ bpm in unserer Klasse.
Dieses umgekehrte Muster belegt keinen Populationseffekt; Alter,
Jahrgänge und Messbedingungen unterscheiden sich.
Jannis' sitzende Vormessung weicht von der geforderten Liegeruhe ab;
Koffein und Aufregung sind nicht dokumentiert. Die Liegeaufnahme nach Sport
zeigt Erholung, keinen Ausgangsruhepuls.
\clearpage

\section{Belastungsbeginn und Dynamik (Aufgaben 8--9)}
@@PERSONLAST@@: zwei Minuten nicht treten, danach drei Minuten konstante
Drehzahl; eine konstante Leistung in Watt ist nicht dokumentiert.
Die Datei umfasst 358,3 statt 600 s, auswertbares EKG bis 330 s;
danach folgen Artefakt und Signalverlust.
@@HRLAST@@
\textbf{Aufgabe 8:} Abbildung~\ref{fig:aufgabe8_herzfrequenz}: Grau zeigt die
ungeglättete RR-Herzfrequenz; blau ist auf 1 Hz
interpoliert und mit Butterworth-Tiefpass zweiter Ordnung bei 0,1 Hz
vorwärts/rückwärts geglättet. Außerhalb erkannter Schläge wird nicht extrapoliert.
Die Schwellen 10/15/20 Counts ergeben 754/752/745 Peaks bis 330 s und zeigen
die verbleibende Artefaktunsicherheit der Belastungskurve.
@@HRSTART@@
\textbf{9(a):} Abbildung~\ref{fig:aufgabe9_herzfrequenz} markiert den Beginn bei @@START@@ s.

\textbf{9(b):} Die ersten 120 s ergeben ein Ergometer-Ausgangsmittel von @@ERGOHR@@ bpm.
Anschließend steigt die Herzfrequenz deutlich und nähert sich 180 bpm.
Der bestätigte Beginn bei 120 s fällt ungefähr mit diesem Anstieg zusammen;
eine exakte Latenz wird aus dem geglätteten Signal nicht bestimmt.
Antizipatorische Aktivierung kann einen Anstieg vor dem Treten verursachen;
autonome Regulation und Kreislaufdynamik können den weiteren Verlauf verzögern.
Auch ein Nullphasenfilter glättet einen Übergang beidseitig und eignet sich
deshalb nicht allein zur Bestimmung einer exakten Latenz.

\textbf{9(c):} Das Herzzeitvolumen $CO=HR\cdot SV$ (Liter/min) ist das Produkt
aus Herzfrequenz $HR$ (Schläge/min) und Schlagvolumen $SV$ (Liter/Schlag).
Zentraler Antrieb, autonome Regulation und Muskelpumpe können es schon bei
Belastungsbeginn rasch erhöhen \cite{co}.
Die Muskelaktivierung allein setzt den Blutfluss jedoch nicht augenblicklich
auf einen neuen stationären Wert: Frequenz, Schlagvolumen und Rückstrom passen
sich dynamisch an; aus EKG allein sind $SV$ und damit $CO$ nicht bestimmbar.
\clearpage

\section{Belastungsende und Erholung (Aufgabe 10)}
\textbf{10(a):} Bestätigtes Ende des Tretens: @@STOP@@ s.
Die separate Liegeaufnahme \texttt{5min\_ruhe.csv} begann laut ungefährer
Gruppenangabe etwa 10 s nach dem Stopp, also bei ca. 310 s auf der gemeinsamen
Protokollzeitachse. Die Dateien werden als getrennte Kurven dargestellt:
Es gibt keine gemeinsame Geräteuhr; die ca. 20 s überlappenden Verläufe passen
nicht deckungsgleich zusammen (Abb.~\ref{fig:aufgabe10_herzfrequenz}).
@@STOPWINDOW@@
@@HRSTOP@@
Ab etwa 331 s tritt ein starker Ausschlag auf; anschließend fehlen die typischen
EKG-Komplexe weitgehend. Ein nahezu konstanter ADC-Wert ist kein Ruhepuls und
darf weder zu null bpm noch zu einer künstlichen Erholungskurve umgerechnet werden.
Die Ursache (z.B. gelöster Kontakt oder Messende) ist aus den Daten allein nicht
eindeutig nachweisbar.

\textbf{10(b):} In der Liegeaufnahme (Abb.~\ref{fig:aufgabe10_erholung}) sinkt die Herzfrequenz
von 135,7 bpm in den ersten 30 s auf 118,7 bpm in den letzten 30 s.
Weder der Ergometer-Ausgangswert von @@ERGOHR@@ bpm noch das separate
Vormessmittel von @@HR@@ bpm wird erreicht; der kleinste RR-Frequenzwert beträgt
114,7 bpm. Eine Zeit bis zur vollständigen Erholung kann daher nicht angegeben
werden. Mit der geschätzten Pause reicht die Nachaufnahme bis etwa 309 s
nach dem Stopp, ohne beobachtete Rückkehr. Sitzender Ausgangswert und liegende
Nachmessung haben unterschiedliche Haltungsbedingungen.

\textbf{10(c):} Ausdauertrainierte Personen zeigen häufig eine schnellere frühe
Herzfrequenzerholung, unter anderem durch parasympathische Reaktivierung.
Intensität, Dauer, Körperhaltung und individueller Zustand beeinflussen den
Vergleich ebenfalls \cite{recovery}. Diese allgemeine Erklärung ersetzt keinen
gemessenen Athletenvergleich; Temperatur, Stoffwechsel und sympathische
Aktivierung können eine längere Erholungsphase mitprägen.
\clearpage

\section{Energieverbrauch (Aufgaben 11--12)}
\textbf{Aufgabe 11:} Die Kurve in Abbildung~\ref{fig:aufgabe11_energie} nutzt das HR-Modell von
Hiilloskorpi et al. \cite{hiilloskorpi}. Für Männer, Körpermasse $m$ in kg
und Herzfrequenz $h$ in bpm, liefern $e_\mathrm{niedrig}$ und $e_\mathrm{hoch}$
die geschätzte metabolische Energierate in kcal/min:
\begin{align}
e_\mathrm{niedrig}&=4{,}56-0{,}0265h-0{,}1506m+0{,}00189hm,\\
e_\mathrm{hoch}&=3{,}56-0{,}0138h-0{,}1358m+0{,}00189hm.
\end{align}
Die Koeffizienten sind sekundär belegt \cite{dimitrov}; \offen{Abgleich mit dem Sakai-Originalpaper.}
Das HR-Modell benötigt keine individuelle Maximalfrequenz. Sein publizierter
Schätzfehler von 1,41 kcal/min ist keine individuelle Fehlergrenze \cite{hiilloskorpi}.
Für 120--300 s wird die hohe, sonst die niedrige Intensität angesetzt:
eine Protokollannahme, keine gemessene MET-Klassifikation.
@@ENERGYPLOT@@
@@ENERGYTEXT@@
Der Anstieg passt zur höheren Stoffwechselanforderung beim Treten.
Sprünge bei 120 und 300 s sind teilweise modellbedingt, der Quellwechsel bei
ca. 310 s ist zusätzlich nur ungefähr zugeordnet. Daraus wird kein augenblicklicher
physiologischer Wechsel abgeleitet.

\textbf{Aufgabe 12:} Numerische Trapezregel über die Zeit in Minuten:
\begin{equation}E_\mathrm{kcal}=\sum_j\int_{\mathrm{Segment}\,j} e(t)\,\mathrm{d}t_\mathrm{min},\qquad
E_\mathrm{J}=4184E_\mathrm{kcal},\quad E_\mathrm{cal}=1000E_\mathrm{kcal}.
\end{equation}
Hier ist $j$ das Quellensegment, $e(t)$ die Rate in kcal/min und
$t_\mathrm{min}$ die Zeit in Minuten;
$E_\mathrm{kcal},E_\mathrm{J},E_\mathrm{cal}$ sind die Energiezahlenwerte in
kcal, Joule und kleinen Kalorien. Gerundet wird erst zur Darstellung;
die Modellunsicherheit ist größer als die letzte Rechenstelle.
Bis 310 s werden die Ergometerdaten, danach die Liegedaten bevorzugt.
Die getrennte Integration zählt die Überlappung nicht doppelt und ergänzt keine
fehlenden Randwerte; die Summe bleibt eine Modellschätzung aus den erfassten Segmenten.
@@ENERGYTABLE@@
Referenzen: Ritter Sport Alpenmilch 100 g, 547 kcal \cite{ritter};
Bitburger Premium Pils, 40 kcal/100 ml bzw. 200 kcal/0,5 l \cite{bier}.
Die dimensionslosen Äquivalente sind $n_\mathrm{Tafeln}=E_\mathrm{kcal}/547$
und $n_\mathrm{Bier}=E_\mathrm{kcal}/200$ (Portion: 0,5 l).
Der Ruheenergiebedarf $REE=10m+6{,}25H-5A+s$ in kcal/Tag verwendet Körpermasse
$m$ in kg, Größe $H$ in cm, Alter $A$ in Jahren und Geschlechtskorrektur
$s=5$ (männlich) bzw. $-161$ (weiblich) \cite{mifflin}.
Jannis' Angaben 82,5 kg, 182 cm und 22 Jahre ergeben rund 1860 kcal/Tag,
gegenüber seiner groben Eigenangabe von 1700 kcal/Tag. Die angegebene
Tagesbedarfsspanne 2500--3000 kcal dient als Referenz für den Prozentanteil;
2--3 Trainingseinheiten/Woche belegen keinen exakten PAL.

\section{Reproduzierbarkeit und Quellen (Aufgabe 13)}
\texttt{MainCode2.ipynb} bearbeitet die Aufgaben der Reihe nach und wurde vollständig
ausgeführt. Die ZIP enthält alle Rohdaten, Bibliotheken, Ergebnisse und eigenständigen
LaTeX-Quellen; SHA-256-Prüfsummen sichern die unveränderten Rohdaten.
\textbf{Noch offen:} EKG-Sensormodell, A0/A5, Originalpaper-Abgleich und
die genaue Beobachtung ohne Ladekabel; die 10-s-Zeitzuordnung bleibt ungefähr.
Codefunktionalität ersetzt keine fehlende Messung; der ZIP-Stand bleibt als
Arbeitsfassung gekennzeichnet. Die Grenze von zehn Seiten einschließlich Deckblatt wird geprüft.

\begingroup\small
\begin{thebibliography}{99}
\setlength{\itemsep}{2pt}\setlength{\parsep}{0pt}\setlength{\parskip}{0pt}
\bibitem{klasse} HeartRateData, gemeinsamer Tabellenstand vom 16.12.2026.
\url{https://docs.google.com/spreadsheets/d/1IZlOrsPcqqN9A8LrEouLDmAJqMR-j0uEoi3fHgGO_qM/edit}.
\bibitem{ekg} NCBI Bookshelf, \emph{Electrocardiography}, Clinical Methods,
Kapitel 33. \url{https://www.ncbi.nlm.nih.gov/books/NBK354/}.
\bibitem{aha} American Heart Association, \emph{Target Heart Rates Chart}.
\url{https://www.heart.org/en/healthy-living/exercise-and-physical-activity/fitness-basics/target-heart-rates}.
\bibitem{co} \emph{Analysis of Cardiac Output Control in Response to Challenges},
NCBI Bookshelf. \url{https://www.ncbi.nlm.nih.gov/books/NBK54474/}.
\bibitem{recovery} Stanley et al., \emph{Cardiac parasympathetic reactivation
following exercise: implications for training prescription}, 2013.
\url{https://pubmed.ncbi.nlm.nih.gov/23912805/}.
\bibitem{hiilloskorpi} H. K. Hiilloskorpi et al., \emph{Use of heart rate to
predict energy expenditure from low to high activity levels}, Int. J. Sports
Med. 24(5), 332--336, 2003. DOI: 10.1055/s-2003-40701.
Abstract/Modellvergleich: \url{https://pubmed.ncbi.nlm.nih.gov/12868043/}.
\bibitem{dimitrov} \emph{Determining Energy Expenditure from Heart Rate
Monitoring during Training Sessions at Bulgarian Wrestlers},
Int. J. Bioautomation 23(3), 251--258, 2019, S. 253, Gl. 3--6.
DOI: 10.7546/ijba.2019.23.3.000524.
\url{https://pdfs.semanticscholar.org/4ec3/0a73cd51328ae8b24accbe98a355b191a8a6.pdf}.
\bibitem{mifflin} Mifflin et al., \emph{A new predictive equation for resting
energy expenditure in healthy individuals}, Am. J. Clin. Nutr. 51, 241--247,
1990. \url{https://pubmed.ncbi.nlm.nih.gov/2305711/}.
\bibitem{ritter} Produktspezifikation Ritter Sport Alpenmilch, 100 g,
Stand 10/2025: 547 kcal.
\url{https://www.promostore.de/media/Produktinformationen/150/Produktspezifikation_RitterSPORT_Alpenmilch_100g.pdf}.
\bibitem{bier} Bitburger, \emph{Premium Pils}, Herstellerangaben: 40 kcal/100 ml.
\url{https://www.bitburger-international.com/de/unsere-marken/bitburger/unsere-produkte/bitburger-premium-pils}.
\bibitem{redboard} SparkFun, \emph{RedBoard Qwiic Hookup Guide}.
\url{https://learn.sparkfun.com/tutorials/redboard-qwiic-hookup-guide/all}.
\bibitem{emi} Analog Devices, \emph{Gettin' In Tune with the EMI Filter}.
\url{https://www.analog.com/en/resources/technical-articles/gettin-in-tune-emi-filter.html}.
\bibitem{hrvstandard} Laborde et al., \emph{Heart Rate Variability and Cardiac
Vagal Tone in Psychophysiological Research}, Front. Psychol. 8:213, 2017.
\url{https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2017.00213/full}.
\bibitem{nhanes} Ostchega et al., \emph{Resting Pulse Rate Reference Data for
Children, Adolescents, and Adults: United States, 1999--2008},
National Health Statistics Reports 41, 2011.
\url{https://pubmed.ncbi.nlm.nih.gov/21905522/}.
\end{thebibliography}\endgroup
\textbf{Hilfsmittel:} KI-Unterstützung bei Code und Text; Endfreigabe durch die Gruppe.
\end{document}
'''
plots={
 'SYSTEM':fig('aufgabe1_messsystem',caption='Messkette laut Anleitung und vorhandenem Sketch; offene Hardwareangaben sind markiert.'),
 'WELLEN':fig('aufgabe3_ekg_wellen',caption='Jannis: vor Sport sitzend und nach Sport liegend. P, QRS und T exemplarisch in der Ausgangsmessung.'),
 'RPEAKS':fig('aufgabe5_r_zacken',caption='Fünf Sekunden Ruhe-EKG mit algorithmisch erkannten R-Zacken.'),
 'FILTER':fig('filtervergleich',caption='Vergleich von Rohdaten und Tiefpassvarianten sowie Leistungsdichtespektrum.'),
 'HISTHR':fig('aufgabe7_herzfrequenz',caption=f"Gruppe {config['gruppe']}, alle {cl['n']} Einträge: mittlere Herzfrequenz; gleiche Klassenränder je Geschlecht."),
 'HISTHRV':fig('aufgabe7_hrv',caption=f"Gruppe {config['gruppe']}, alle {cl['n']} Einträge: HRV in Millisekunden; Jannis ist gestrichelt markiert."),
 'HRLAST':fig('aufgabe8_herzfrequenz',caption='Ergometer- und Liegeaufnahme getrennt dargestellt; Liegebeginn laut ungefährer Gruppenangabe ca. 10 s nach Belastungsende.'),
 'HRSTART':fig('aufgabe9_herzfrequenz',caption='Die ersten drei Minuten; Ereignismarker nur bei bestätigtem Startzeitpunkt.'),
 'HRSTOP':fig('aufgabe10_erholung',caption='Liegeaufnahme auf der Zeitachse seit Belastungsende; Beginn nach geschätzten 10 s.'),
 'STOPWINDOW':fig('aufgabe10_herzfrequenz',caption='Bereich 240--480 s mit Stopp bei 300 s. Blau: Ergometerdatei; grün: Liegeaufnahme, ungefähr ab 310 s zugeordnet. Keine künstliche Verbindung.'),
 'QUALITY':fig('signalqualitaet_belastung',width=r'.88\linewidth',caption='Rohdaten am Aufnahmeende: Artefakt und anschließendes Fehlen typischer EKG-Komplexe.'),
 'ENERGYPLOT':fig('aufgabe11_energie',caption='Persönliche Modellschätzung für den auswertbaren Abschnitt mit bestätigter Tretphase 120--300 s; keine direkte Kalorimetrie.'),
}
values.update(plots)
values['OHNEKABEL']=(tex(config['beobachtung_ohne_ladekabel']) if config.get('beobachtung_ohne_ladekabel')
                     else r'\offen{Die Beobachtung im Akkubetrieb ist noch zu ergänzen.}')
if energy['status']=='szenarien_ohne_phasenzeiten':
    values['ENERGYTEXT']=r'\offen{Beginn und Ende der Intensitätsphasen fehlen.} Mit Jannis\textquotesingle{} bestätigter Masse von 82,5 kg werden beide Regressionsgleichungen für den vorhandenen Abschnitt als getrennte Szenarien berechnet. Das ist keine bestätigte Gesamtenergie des Experiments.'
    rows=[('Energie (kcal)','kcal'),('Energie (J)','joule'),('Energie (cal)','cal'),('Tafeln (100 g)','tafeln'),('Bier-Portionen (0,5 l)','bier_0_5l')]
    values['ENERGYTABLE']=r'\begin{center}\begin{tabular}{lrr}\toprule Größe & niedriges Szenario & hohes Szenario\\\midrule'+'\n'+''.join(tex(label)+' & '+num(energy['szenario_niedrig_'+key])+' & '+num(energy['szenario_hoch_'+key])+r'\\'+'\n' for label,key in rows)+r'\bottomrule\end{tabular}\end{center}'
    lo,hi=energy['anteil_tagesbedarf_szenarien_prozent']
    values['ENERGYTABLE']+='\nDie Szenarien entsprechen '+num(lo)+'--'+num(hi)+r'\,\% des angegebenen Tagesbedarfs von 2500--3000 kcal; kein endgültiges Versuchsergebnis.'
elif energy['status']=='offen':
    values['ENERGYTEXT']=r'\offen{Persönliche Energiekurve: Masse, Geschlecht der Belastungsperson sowie bestätigte Belastungszeiten fehlen.} Die Abbildung zeigt ausdrücklich nur die Koeffizienten des männlichen Niedrigintensitätsmodells, keine gemessenen persönlichen Kalorien.'
    values['ENERGYTABLE']=r'\offen{Numerische Gesamtenergie und persönliche Äquivalente sind ohne die Eingaben nicht bestimmbar. Alter, Größe und PAL fehlen zusätzlich für den Tagesbedarf.}'
else:
    if energy['status']=='zugeordnete_aufnahmesegmente':
        values['ENERGYTEXT']='Die zugeordneten Aufnahmesegmente liefern insgesamt rund '+num(energy['kcal'],0)+' kcal. Bei Ergometer-Vorrang in der Überlappung wären es '+num(energy['alternativ_ergometer_vorrang_kcal'],0)+' kcal; dies zeigt den Einfluss der Quellenwahl, kein statistisches Unsicherheitsintervall.'
    else:
        values['ENERGYTEXT']='Für den auswertbaren Abschnitt von '+num(energy['beginn_s'],0)+' bis '+num(energy['ende_s'],0)+' s ergibt sich eine Modellenergie von rund '+num(energy['kcal'],0)+' kcal. Die fehlenden Enddaten werden nicht ergänzt.'
    lines=[('Energie','kcal',num(energy['kcal'],0)),('Energie','cal',scientific(energy['cal'])),('Energie','J',scientific(energy['joule'])),
           ('Ritter-Sport-Tafeln (100 g)','1',num(energy['ritter_sport_100g_tafeln'],2)),('Bier-Portionen (0,5 l)','1',num(energy['bier_0_5l'],2))]
    energy_caption='Modellenergie der zugeordneten Aufnahmesegmente ohne Doppelzählung.' if energy['status']=='zugeordnete_aufnahmesegmente' else 'Modellenergie nur für den Abschnitt 1--329 s.'
    values['ENERGYTABLE']=r'\begin{table}[H]\centering\caption{'+energy_caption+r'}\label{tab:energie}\begin{tabular}{llr}\toprule Größe & Einheit & Wert\\\midrule'+'\n'+''.join(tex(k)+' & '+u+' & '+v+r'\\'+'\n' for k,u,v in lines)+r'\bottomrule\end{tabular}\end{table}'
    if 'anteil_tagesbedarf_nutzer_prozent' in energy:
        lo,hi=energy['anteil_tagesbedarf_nutzer_prozent']
        values['ENERGYTABLE']+='\nAnteil am angegebenen Tagesbedarf von 2500--3000 kcal: '+num(lo)+'--'+num(hi)+r'\,\%. Referenz: ausdrückliche Nutzerschätzung, kein gemessener Tagesverbrauch.'
for key,val in values.items(): text=text.replace('@@'+key+'@@',str(val))
if '@@' in text: raise RuntimeError('Nicht ersetzte Berichtsvorlage')
# Abrufdatum direkt bei jeder Onlinequelle, nicht nur pauschal im Fliesstext.
text=re.sub(r'(\\url\{[^}]+\})',lambda match:match.group(1)+r' (abgerufen am 16.12.2026)',text)
target=REPORT/f"Bericht_2_Gruppe_{config['gruppe']}.tex"
target.write_text(text,encoding='utf-8')
print(target)
