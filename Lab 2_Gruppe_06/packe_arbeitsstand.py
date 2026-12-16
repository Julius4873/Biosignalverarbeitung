"""Packt nur abgaberelevante Dateien; Originaldaten werden nicht geaendert."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json
import argparse

root=Path(__file__).resolve().parent
group=json.loads((root/'versuchsangaben.json').read_text(encoding='utf-8'))['gruppe']
parser=argparse.ArgumentParser()
parser.add_argument('--output',type=Path,default=root/f'Lab2_Gruppe_{group}_Arbeitsstand.zip')
target=parser.parse_args().output.resolve()
fixed=[root/name for name in ['MainCode2.ipynb','README.md','requirements.txt',
        'versuchsangaben.json','erstelle_notebook.py','erstelle_bericht.py','packe_arbeitsstand.py',
        'ANFORDERUNGSPRUEFUNG.md','OFFENE_PUNKTE_VOR_ABGABE.md',
        'FRAGEN_AN_DIE_GRUPPE.md','FRAGEN_AN_DIE_GRUPPE.png','VORLAGENABGLEICH.md']]
fixed += [root/'Pythoncode'/name for name in ['lab2_auswertung.py','Lab2Functions.py',
          '10min_ruhe.csv','5min_ruhe.csv','belastung.csv','arduino_log.csv','serialRead.ipynb']]
fixed += [root/'bericht'/name for name in [f'Bericht_2_Gruppe_{group}.pdf',f'Bericht_2_Gruppe_{group}.tex',
                                         'definitions.tex','deckblatt.tex']]
files=fixed.copy()
for folder in ['daten','ergebnisse','bericht','quellen','Labcode']:
    files.extend(p for p in (root/folder).rglob('*') if p.is_file()
                 and p.suffix.lower() not in ['.log','.aux','.pyc','.npz']
                 and not (p.name.startswith('Bericht_2_Gruppe_') and p.stem!=f'Bericht_2_Gruppe_{group}'))
if any(not p.is_file() for p in files): raise FileNotFoundError('Pflichtdatei fehlt')
notebook=json.loads((root/'MainCode2.ipynb').read_text(encoding='utf-8'))
codes=[c for c in notebook['cells'] if c['cell_type']=='code']
assert all(c['execution_count'] is not None for c in codes)
assert not any(o.get('output_type')=='error' for c in codes for o in c['outputs'])
with ZipFile(target,'w',ZIP_DEFLATED,compresslevel=6) as archive:
    for path in sorted(set(files)):
        archive.write(path,path.relative_to(root).as_posix())
with ZipFile(target) as archive:
    assert archive.testzip() is None
    print('ZIP geprüft:',target,'–',len(archive.namelist()),'Dateien,',target.stat().st_size,'Bytes')
