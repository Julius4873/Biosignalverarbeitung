# Quellen und Provenienz

Abrufdatum der Webquellen und Klassentabelle: 16.12.2026.

- Aufgabenstellung: die vom Nutzer im Gespräch bereitgestellten Lab2-Aufgaben
  und Messanweisungen; kein Ersatz durch ein anderes Laborprotokoll.
- Klassentabelle: https://docs.google.com/spreadsheets/d/1IZlOrsPcqqN9A8LrEouLDmAJqMR-j0uEoi3fHgGO_qM/edit
  Export nach `daten/HeartRateData.csv`. WS26: 15 Einträge, WS25: 31.
  Keine Schreiboperation an der Tabelle vorgenommen; Jannis war bereits eingetragen.
- EKG-Wellen: https://www.ncbi.nlm.nih.gov/books/NBK354/
- Ruhefrequenz und Messbedingungen:
  https://www.heart.org/en/healthy-living/exercise-and-physical-activity/fitness-basics/target-heart-rates
- Cardiac Output / rasche Reaktion bei Belastungsbeginn:
  https://www.ncbi.nlm.nih.gov/books/NBK54474/
- Parasympathische Reaktivierung und Erholung:
  https://pubmed.ncbi.nlm.nih.gov/23912805/
- Hiilloskorpi et al., 2003, DOI 10.1055/s-2003-40701:
  https://pubmed.ncbi.nlm.nih.gov/12868043/
  Originalabstract geprüft. Volltextabruf beim Verlag lieferte eine HTML-Seite
  statt eines PDFs; Originalformeltabelle noch mit Sakai-Paper abzugleichen.
- Sekundärquelle für die HR-Modellkoeffizienten:
  *Determining Energy Expenditure from Heart Rate Monitoring during Training
  Sessions at Bulgarian Wrestlers*, Int. J. Bioautomation 23(3), 251–258, 2019,
  S. 253, Gleichungen 3–6, DOI 10.7546/ijba.2019.23.3.000524.
  https://pdfs.semanticscholar.org/4ec3/0a73cd51328ae8b24accbe98a355b191a8a6.pdf
- Mifflin-St-Jeor, 1990, Tages-Ruheenergie:
  https://pubmed.ncbi.nlm.nih.gov/2305711/
- Ritter Sport Alpenmilch, 100 g, 547 kcal, Spezifikation Stand 10/2025:
  https://www.promostore.de/media/Produktinformationen/150/Produktspezifikation_RitterSPORT_Alpenmilch_100g.pdf
- Bitburger Premium Pils, 40 kcal/100 ml, somit 200 kcal/0,5 l:
  https://www.bitburger-international.com/de/unsere-marken/bitburger/unsere-produkte/bitburger-premium-pils
- Hardware: Lab1 nennt RedBoard Qwiic / ATmega328P / CH340C; der Nutzer hat
  das RedBoard für Lab2 bestätigt. EKG-Sensormodell und A0/A5 noch offen.
  https://learn.sparkfun.com/tutorials/redboard-qwiic-hookup-guide/all

Die in der Anleitung genannten A0/500 kBaud werden von den tatsächlich
gespeicherten A5/1 MBaud unterschieden. USB Full Speed 12 Mbit/s ist eine
Spezifikation der CH340C-Brücke, keine aus den EKG-Zeitstempeln gemessene Rate.
