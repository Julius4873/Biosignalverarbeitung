"""Reproduzierbare EKG-Auswertung. Keine Veraenderung der Rohdaten.

Das Notebook MainCode2.ipynb steuert diese Hilfsfunktionen. Statistik und
Energieintegration werden dort explizit ausgefuehrt. Zeiten aus timestamp_us,
ADC-Einheiten bleiben Counts (unbekannte Verstaerkung/Referenz).
"""
from dataclasses import dataclass
from pathlib import Path
import hashlib
import json

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from scipy import signal

BLUE = "#345b8b"
ORANGE = "#c87831"
GREEN = "#327d68"
plt.rcParams.update({"font.size": 11, "axes.labelsize":11, "xtick.labelsize":10,
                     "ytick.labelsize":10, "axes.spines.top": False,
                     "axes.spines.right": False, "figure.dpi": 110,
                     "axes.grid": True, "grid.alpha": 0.18,
                     "savefig.bbox": "tight"})


@dataclass
class Record:
    name: str
    time: np.ndarray
    raw: np.ndarray
    filtered: np.ndarray
    fs: float
    peaks: np.ndarray
    rr: np.ndarray
    hr_time: np.ndarray
    hr: np.ndarray
    hr_grid: np.ndarray
    hr_smooth: np.ndarray
    audit: dict


def load_record(path, prominence=30, max_time=None):
    """40-Hz-Tiefpass, direkte R-Peaks; Belastung zusaetzlich Baselinefilter.

    Mindestabstand 0.3 s (200 bpm obere Detektorgrenze). Ein Abschlussartefakt
    wird nur mit explizitem max_time ausgegrenzt und im Audit dokumentiert.
    Keine automatische Entfernung langer RR-Intervalle in der Ruhemessung.
    """
    data = pd.read_csv(path, sep=";")
    if list(data.columns) != ["timestamp_us", "adc"] or data.isna().any().any():
        raise ValueError(f"Unerwartete/fehlende Rohdaten: {path}")
    time = data.timestamp_us.to_numpy(dtype=float) / 1e6
    time -= time[0]
    raw = data.adc.to_numpy(dtype=float)
    dt = np.diff(time)
    if not np.all(dt > 0):
        raise ValueError(f"Nicht monotone Zeitstempel in {path}")
    fs = (len(time) - 1) / time[-1]
    low = signal.sosfiltfilt(signal.butter(4, 40, fs=fs, output="sos"), raw)
    # Fuer Bewegung stoert die wandernde Baseline die absolute Hoehenschwelle.
    if max_time is not None or prominence < 30:
        filtered = signal.sosfiltfilt(signal.butter(2, 0.5, btype="highpass", fs=fs,
                                                  output="sos"), low)
        baseline = 0.0
    else:
        filtered = low
        baseline = float(np.median(low))
    valid_time = time <= (time[-1] if max_time is None else max_time)
    end = int(np.count_nonzero(valid_time))
    peaks, _ = signal.find_peaks(filtered[:end], height=baseline+prominence,
                                prominence=prominence, distance=int(.3*fs))
    rr = np.diff(time[peaks])
    hr = 60 / rr
    hr_time = (time[peaks][1:] + time[peaks][:-1]) / 2
    grid = np.arange(np.ceil(hr_time[0]), np.floor(hr_time[-1])+1)
    hri = np.interp(grid, hr_time, hr)
    smooth = signal.sosfiltfilt(signal.butter(2, .1, fs=1, output="sos"), hri)
    alternatives = {}
    thresholds = (20, 30, 40) if prominence == 30 else (10, 15, 20)
    for threshold in thresholds:
        other, _ = signal.find_peaks(filtered[:end], height=baseline+threshold,
                                     prominence=threshold, distance=int(.3*fs))
        alternatives[str(threshold)] = int(len(other))
    audit = {"datei": Path(path).name, "n": len(time), "dauer_s": float(time[-1]),
             "fs_eff_hz": fs, "dt_min_ms": float(dt.min()*1000),
             "dt_max_ms": float(dt.max()*1000), "wn_40hz": 80/fs,
             "r_zacken": len(peaks), "rr_min_s": float(rr.min()),
             "rr_max_s": float(rr.max()), "ausgewertet_bis_s": float(time[end-1]),
             "primaere_schwelle_adc": prominence, "schwellenvergleich": alternatives,
             "signalfilter": "Tiefpass 40 Hz, Ordnung 4, zero phase" +
             ("; Hochpass 0.5 Hz, Ordnung 2" if baseline == 0 else ""),
             "sha256": hashlib.sha256(Path(path).read_bytes()).hexdigest()}
    return Record(Path(path).stem, time, raw, filtered, fs, peaks, rr,
                  hr_time, hr, grid, smooth, audit)


def summary(rec, person, sex):
    return {"Aufnahme": rec.name, "Person": person or "Zuordnung offen",
            "Geschlecht": sex or "offen", "Dauer_s": rec.time[-1],
            "R_Zacken": len(rec.peaks), "RR_Intervalle": len(rec.rr),
            "Herzfrequenz_Mittel_bpm": float(np.mean(rec.hr)),
            "SD_Herzfrequenz_bpm": float(np.std(rec.hr, ddof=0)),
            "HRV_SD_RR_ms": float(1000*np.std(rec.rr, ddof=0)),
            "RMSSD_ms_zusaetzlich": float(1000*np.sqrt(np.mean(np.diff(rec.rr)**2))),
            "60_durch_mittleres_RR_bpm": float(60/np.mean(rec.rr))}


def savefig(fig, folder, name):
    folder = Path(folder)
    folder.mkdir(exist_ok=True, parents=True)
    fig.savefig(folder / f"{name}.pdf")
    fig.savefig(folder / f"{name}.png", dpi=150)
    return fig


def system_diagram(config, folder):
    fig, ax = plt.subplots(figsize=(6.6, 2.8))
    ax.set(xlim=(0, 11), ylim=(0, 3.2))
    ax.axis("off")
    boxes = [(0.05, 1.15, 2.0, 1.2, "Elektroden\nManubrium / V6\nReferenz C7"),
             (2.65, 1.15, 2.0, 1.2, "EKG-Sensor\nVerstärkung, Filter\nModell: " + (config["sensor"] or "offen")),
             (5.2, 1.15, 2.3, 1.2, "Mikrocontroller\n" + ("RedBoard Qwiic\nATmega328P / ADC" if config["board"] else "Boardmodell offen") +
              "\nCode: A5"),
             (8.2, 1.15, 2.7, 1.2, "USB-UART: CH340C\nUSB: 12 Mbit/s\nLaptop / Python\nCSV-Speicherung")]
    for x, y, w, h, label in boxes:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.03",
                                    ec=BLUE, fc="#edf2f7"))
        ax.text(x+w/2, y+h/2, label, ha="center", va="center", fontsize=9)
    for left, right, label in [(2.05, 2.65, "Potential\nanalog"),
                               (4.65, 5.2, "VOUT\nanalog"),
                               (7.5, 8.2, "UART\n1 MBaud")]:
        ax.annotate("", (right, 1.85), (left, 1.85), arrowprops={"arrowstyle": "->", "color": BLUE})
        ax.text((left+right)/2, 2.5, label, ha="center", fontsize=8)
    ax.annotate("", (3.65, 1.12), (6.2, .35),
                arrowprops={"arrowstyle": "->", "linestyle": "--", "color": ORANGE})
    ax.text(4.6, .18, "3,3 V (rot), gemeinsame Masse (schwarz); Sensor → ADC: gelb", ha="center", fontsize=8)
    fig.tight_layout()
    return savefig(fig, folder, "aufgabe1_messsystem")


def filter_plot(rec, folder):
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.3))
    m = (rec.time >= 10) & (rec.time < 15)
    dec = max(1, int(rec.fs/500))
    ix = np.flatnonzero(m)[::dec]
    axes[0].plot(rec.time[ix], rec.raw[ix], alpha=.55, lw=.7, label="Rohdaten")
    for cutoff, color in [(30,GREEN),(45,ORANGE)]:
        candidate = signal.sosfiltfilt(signal.butter(4,cutoff,fs=rec.fs,output="sos"),rec.raw)
        axes[0].plot(rec.time[ix],candidate[ix],lw=.8,alpha=.8,color=color,
                     ls='--' if cutoff==30 else ':',label=f"{cutoff} Hz")
    axes[0].plot(rec.time[ix], rec.filtered[ix], lw=.9, label="40 Hz")
    axes[0].set(xlabel="Zeit (s)", ylabel="ADC-Counts")
    axes[0].legend(fontsize=9, ncol=2)
    # Vollstaendige Daten fuer Spektrum, keine vorausgehende Unterabtastung.
    f, p = signal.welch(rec.raw, fs=rec.fs, nperseg=int(rec.fs*4))
    _, q = signal.welch(rec.filtered, fs=rec.fs, nperseg=int(rec.fs*4))
    axes[1].semilogy(f, p, alpha=.7, label="Rohdaten")
    axes[1].semilogy(f, q, label="40 Hz")
    axes[1].axvline(50, color=ORANGE, ls=":", label="50 Hz")
    axes[1].set(xlim=(0, 100), xlabel="Frequenz (Hz)", ylabel="PSD (Counts²/Hz)")
    axes[1].legend(fontsize=9)
    fig.tight_layout()
    return savefig(fig, folder, "filtervergleich")


def ecg_plots(rest, additional, config, folder):
    fig, axes = plt.subplots(2, 1, figsize=(6.6, 3.3), sharex=True)
    for ax, rec, label in zip(axes, (rest, additional),
            (config["ruhe_10min_person"]+" · vor Sport, sitzend",
             (config["ruhe_5min_person"] or "Zuordnung offen")+" · nach Sport, liegend")):
        ids = np.flatnonzero((rec.time >= 10) & (rec.time < 15))[::max(1,int(rec.fs/500))]
        ax.plot(rec.time[ids], rec.filtered[ids], lw=.9, color=BLUE)
        ax.set(ylabel="ADC-Counts")
        ax.text(.99,.88,"vor Sport, sitzend" if rec is rest else "nach Sport, liegend",
                ha="right",transform=ax.transAxes,fontsize=9,bbox={"facecolor":"white","edgecolor":"none","alpha":.85})
    r = rest.peaks[np.flatnonzero((rest.time[rest.peaks] >= 11) & (rest.time[rest.peaks] < 12))[0]]
    for offset_a, offset_b, label in [(-.25, -.07, "P-Welle"), (.08, .36, "T-Welle")]:
        a = np.searchsorted(rest.time, rest.time[r]+offset_a)
        b = np.searchsorted(rest.time, rest.time[r]+offset_b)
        k = a + np.argmax(rest.filtered[a:b])
        axes[0].annotate(label, (rest.time[k], rest.filtered[k]),
                         (rest.time[k]-.12, rest.filtered[k]+20),
                         arrowprops={"arrowstyle":"->"}, fontsize=10)
    axes[0].axvspan(rest.time[r]-.045, rest.time[r]+.065, alpha=.16, color=ORANGE)
    axes[0].annotate("QRS", (rest.time[r],rest.filtered[r]),
                     (rest.time[r]+.15,rest.filtered[r]+4), arrowprops={"arrowstyle":"->"})
    axes[1].set_xlabel("Zeit (s)")
    fig.tight_layout()
    savefig(fig, folder, "aufgabe3_ekg_wellen")
    fig2, ax = plt.subplots(figsize=(6.6, 1.9))
    ids = np.flatnonzero((rest.time >= 10) & (rest.time < 15))[::max(1,int(rest.fs/500))]
    p = rest.peaks[(rest.time[rest.peaks] >= 10) & (rest.time[rest.peaks] < 15)]
    ax.plot(rest.time[ids], rest.filtered[ids], color=BLUE, lw=1)
    ax.plot(rest.time[p], rest.filtered[p], "x", color=ORANGE, label="erkannte R-Zacken")
    for k in p:
        ax.annotate("R", (rest.time[k],rest.filtered[k]), xytext=(0,5), textcoords="offset points", ha="center", fontsize=9)
    ax.set(xlabel="Zeit (s)", ylabel="ADC-Counts")
    ax.legend(loc="lower right", fontsize=9)
    fig2.tight_layout()
    savefig(fig2, folder, "aufgabe5_r_zacken")
    return fig, fig2


def class_data(path, cohort="alle"):
    data = pd.read_csv(path, dtype=str).rename(columns={
        "Herzfrequenz [bpm]":"hr_bpm", "Herzfrequenzvariabilitaet [ms]":"hrv_ms",
        "Geschlecht m/w/d":"geschlecht"})
    for col in ("hr_bpm", "hrv_ms"):
        data[col] = pd.to_numeric(data[col].str.replace(",", ".", regex=False), errors="coerce")
    data["geschlecht"] = data.geschlecht.str.strip().str.lower()
    current = data.copy() if cohort == "alle" else data[data.Name.str.startswith(cohort, na=False)].copy()
    if current.empty or current[["hr_bpm","hrv_ms"]].isna().any().any():
        raise ValueError("Klassendaten unvollstaendig: bitte pruefen.")
    if (current[["hr_bpm","hrv_ms"]] <= 0).any().any():
        raise ValueError("Nichtpositive Werte in Klassentabelle.")
    if current.Name.isna().any() or current.Name.duplicated().any():
        raise ValueError("Fehlende oder doppelte Personenkennung in Klassentabelle.")
    if not current.geschlecht.isin(['m','w','d']).all():
        raise ValueError("Unbekannte Geschlechtskennung; keine Zeile still auslassen.")
    return data, current


def class_plots(data, own_hr, own_hrv, folder, prefix="aufgabe7", cohort="alle", group="6"):
    figures = []
    for col, value, xlabel, bins, name in [
            ("hr_bpm", own_hr, "Mittlere Herzfrequenz (bpm)", np.arange(45, 111, 5), "herzfrequenz"),
            ("hrv_ms", own_hrv, "HRV: Standardabweichung RR (ms)", np.arange(20, 161, 15), "hrv")]:
        fig, ax = plt.subplots(figsize=(6.0, 2.1))
        if prefix == "aufgabe7":
            step = 5 if col == "hr_bpm" else 50
            lo = step*np.floor(min(data[col].min(),value)/step)
            hi = step*np.ceil(max(data[col].max(),value)/step)
            bins = np.arange(lo, hi+step, step)
        if prefix != "aufgabe7":
            bins = np.histogram_bin_edges(data[col].dropna(), bins="sturges")
        for sex, color, label in [("m", BLUE, "männlich"), ("w", ORANGE, "weiblich"), ("d", GREEN, "divers")]:
            values = data.loc[data.geschlecht==sex,col].dropna()
            if len(values):
                ax.hist(values, bins=bins, color=color, alpha=.45, edgecolor=color,
                        linewidth=.6,hatch={'m':'//','w':'..','d':'xx'}[sex],
                        label=f"{label} (n={len(values)})")
        ax.axvline(value, color="#242424", ls="--", label=f"Gruppe {group} / Jannis: {value:.1f}")
        ax.set(xlabel=xlabel, ylabel="Anzahl Personen")
        ax.yaxis.get_major_locator().set_params(integer=True)
        ax.legend(fontsize=9)
        fig.tight_layout()
        savefig(fig, folder, f"{prefix}_{name}")
        figures.append(fig)
    return figures


def class_overview(data, folder):
    """Kompakte Tabelle der gesamten gewählten Stichprobe; keine Ausreißerentfernung."""
    rows=[]
    for label, subset in [('Männlich',data[data.geschlecht=='m']),
                          ('Weiblich',data[data.geschlecht=='w']),
                          ('Divers',data[data.geschlecht=='d']),('Gesamt',data)]:
        if subset.empty:
            continue
        rows.append({'Gruppe':label,'n':len(subset),'HR_Mittel_bpm':subset.hr_bpm.mean(),
                     'HR_Median_bpm':subset.hr_bpm.median(),'HRV_Mittel_ms':subset.hrv_ms.mean(),
                     'HRV_Median_ms':subset.hrv_ms.median()})
    frame=pd.DataFrame(rows)
    frame.to_csv(Path(folder)/'aufgabe7_klassenuebersicht.csv',index=False)
    shown=[[r['Gruppe'],str(r['n'])]+[f"{r[c]:.1f}".replace('.',',') for c in
            ['HR_Mittel_bpm','HR_Median_bpm','HRV_Mittel_ms','HRV_Median_ms']] for r in rows]
    fig,ax=plt.subplots(figsize=(8.5,2.1))
    ax.axis('off')
    table=ax.table(cellText=shown,colLabels=['Gruppe','n','HR Mittel\n(bpm)',
         'HR Median\n(bpm)','HRV Mittel\n(ms)','HRV Median\n(ms)'],cellLoc='center',loc='center')
    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1,1.8)
    for (row,col),cell in table.get_celld().items():
        cell.set_edgecolor('white')
        if row==0:
            cell.set_height(cell.get_height()*1.6)
            cell.set_facecolor(BLUE)
            cell.set_text_props(color='white',weight='bold')
        else:
            cell.set_facecolor('#edf2f7' if row%2 else '#f7f9fb')
            if row==len(rows):
                cell.set_text_props(weight='bold')
    fig.tight_layout()
    savefig(fig,folder,'aufgabe7_klassenuebersicht')
    return frame


def plot_hr(rec, config, folder, task, window=None, recovery=None):
    fig, ax = plt.subplots(figsize=(6.6, 2.2))
    if task == 10:
        stop = config["belastung_stop_s"]
        window = (max(0, stop-60), stop+180) if stop is not None else (max(0,rec.time[-1]-240),rec.time[-1])
    ax.plot(rec.hr_time, rec.hr, color="#a6aeb8", lw=.6, label="60 / RR, ungeglättet")
    ax.plot(rec.hr_grid, rec.hr_smooth, color=BLUE, lw=1.6, label="Tiefpass 0,1 Hz, zero phase")
    if recovery is not None and config.get("pause_vor_liegeaufnahme_s") is not None:
        shift=config["belastung_stop_s"]+config["pause_vor_liegeaufnahme_s"]
        ax.plot(shift+recovery.hr_grid,recovery.hr_smooth,color=GREEN,lw=1.5,ls='--',
                label="Liegeaufnahme (ca. +10 s)")
    for key, label, color in [("belastung_start_s", "Beginn Treten", GREEN),
                               ("belastung_stop_s", "Ende Treten", ORANGE)]:
        value = config[key]
        if value is not None and (window is None or window[0] <= value <= window[1]):
            ax.axvline(value, color=color, ls="--", label=f"{label}: {value:g} s")
    if window:
        ax.set_xlim(*window)
    else:
        end=rec.time[-1]
        if recovery is not None and config.get("pause_vor_liegeaufnahme_s") is not None:
            end=max(end,config["belastung_stop_s"]+config["pause_vor_liegeaufnahme_s"]+recovery.time[-1])
        ax.set_xlim(0,end)
    if window is None or rec.audit["ausgewertet_bis_s"] < window[1]:
        ax.axvspan(rec.audit["ausgewertet_bis_s"], window[1] if window else ax.get_xlim()[1], color=ORANGE, alpha=.13,
                   label="Ergometerdatei: ab 330 s unbrauchbar" if recovery is not None else "Ab 330 s: kein auswertbares EKG")
    ax.set(xlabel="Zeit seit Aufnahmebeginn (s)", ylabel="Herzfrequenz (bpm)")
    if task==10 and config["belastung_stop_s"] is None:
        ax.text(.02,.04,"Endzeit des Tretens unbekannt; keine gesicherte Erholungsphase", transform=ax.transAxes, fontsize=8)
    ax.legend(fontsize=9, loc="upper left", ncol=2)
    fig.tight_layout()
    return savefig(fig,folder,f"aufgabe{task}_herzfrequenz")


def quality_plot(rec, folder):
    fig, axes = plt.subplots(2,1,figsize=(6.6,3.3))
    for ax,(a,b) in zip(axes,[(320,338),(338,348)]):
        m=np.flatnonzero((rec.time>=a)&(rec.time<b))[::max(1,int(rec.fs/500))]
        ax.plot(rec.time[m],rec.raw[m],lw=.7)
        ax.set(xlabel="Zeit (s)",ylabel="ADC-Counts")
    fig.tight_layout()
    return savefig(fig,folder,"signalqualitaet_belastung")


def recovery_analysis(rec, baseline, config, folder, ergometer_baseline=None):
    """Separate Nachbelastungsdatei; keine erfundene globale Zeitachse."""
    t,hr=rec.hr_time,rec.hr
    result={"person":config["ruhe_5min_person"],"datei":"5min_ruhe.csv",
            "haltung":"liegend nach Sport", "dauer_s":float(rec.time[-1]),
            "mittel_erste_30s_bpm":float(np.mean(hr[t<30])),
            "mittel_letzte_30s_bpm":float(np.mean(hr[t>t[-1]-30])),
            "minimum_bpm":float(hr.min()),"vor_sport_mittel_bpm":float(baseline),
            "pause_vor_aufnahme_s":config.get("pause_vor_liegeaufnahme_s"),
            "rueckkehr_innerhalb_plusminus5bpm":bool(np.any(abs(rec.hr_smooth-baseline)<=5)),
            "einschraenkung":"Andere Haltung; Pause von ca. 10 s ist eine ungefähre Protokollangabe, keine exakte Synchronisation."}
    pause=config.get("pause_vor_liegeaufnahme_s")
    if pause is not None:
        result['ende_der_nachaufnahme_nach_stopp_ca_s']=float(pause+rec.time[-1])
        result['beginn_nachaufnahme_auf_belastungszeitachse_ca_s']=float(config['belastung_stop_s']+pause)
    if ergometer_baseline is not None:
        result['ergometer_vor_treten_mittel_bpm']=float(ergometer_baseline)
        result['rueckkehr_zum_ergometerbereich_plusminus5bpm']=bool(np.any(abs(rec.hr_smooth-ergometer_baseline)<=5))
    fig,ax=plt.subplots(figsize=(6.6,2.2))
    shift=0 if pause is None else pause
    ax.plot(t+shift,hr,color="#a6aeb8",lw=.6)
    ax.plot(rec.hr_grid+shift,rec.hr_smooth,color=BLUE,lw=1.5,label="geglättete Herzfrequenz")
    ax.axhline(baseline,color=GREEN,ls="--",label=f"vor Sport, sitzend: {baseline:.1f} bpm")
    if ergometer_baseline is not None:
        ax.axhline(ergometer_baseline,color=ORANGE,ls=":",label=f"Ergometer vor Treten: {ergometer_baseline:.1f} bpm")
    ax.set(xlim=(0,240),xlabel="Zeit seit Belastungsende (s; Beginn ca. +10 s)" if pause is not None else "Zeit seit Beginn der Liegeaufnahme (s)",
           ylabel="Herzfrequenz (bpm)")
    ax.set_ylim(min(baseline,float(hr.min()))-5,max(float(hr.max()),baseline)+18)
    ax.legend(fontsize=9,loc="upper right")
    fig.tight_layout()
    savefig(fig,folder,"aufgabe10_erholung")
    dump_json(Path(folder)/"erholung_ergebnisse.json",result)
    return result,fig


def energy_rate(hr, mass, sex, high):
    """Hiilloskorpi HR-Modell, kcal/min, Koeffizienten aus Sekundaerquelle.

    Original: DOI 10.1055/s-2003-40701. Transkription bestaetigt in
    Zaekov et al., Bioautomation 2019, 23(3), S.253, Gl.3-6.
    Keine implizite Personenmasse und keine automatische Intensitaetsannahme.
    """
    if sex=="m":
        low=4.56-.0265*hr-.1506*mass+.00189*hr*mass
        hard=3.56-.0138*hr-.1358*mass+.00189*hr*mass
    elif sex=="w":
        low=-4.70+.0449*hr-.0019*mass+.00052*hr*mass
        hard=-5.92+.0577*hr-.0167*mass+.00052*hr*mass
    else:
        raise ValueError("Geschlecht fuer das geschlechtsspezifische Modell fehlt.")
    return np.where(high,hard,low)


def energy_analysis(rec, config, folder):
    needed=["masse_kg","belastung_geschlecht","belastung_start_s","belastung_stop_s"]
    missing=[key for key in needed if config.get(key) is None]
    fig,ax=plt.subplots(figsize=(6.6,2.0))
    if missing:
        if config.get("masse_kg") is not None and config.get("belastung_geschlecht") is not None:
            # Beide Originalregressionen rechnen, keine unbestaetigte Phase waehlen.
            t=rec.hr_grid
            rates=[energy_rate(rec.hr_smooth,config["masse_kg"],config["belastung_geschlecht"],np.full(len(t),v)) for v in (False,True)]
            totals=[float(np.trapezoid(rate,t/60)) for rate in rates]
            for rate,label in zip(rates,["durchgehend niedrige Intensität (Szenario)","durchgehend hohe Intensität (Szenario)"]):
                ax.plot(t,rate,label=label)
            ax.set(xlabel="Zeit (s)",ylabel="Modellverbrauch (kcal/min)")
            ax.legend(fontsize=9)
            fig.tight_layout()
            savefig(fig,folder,"aufgabe11_energie")
            result={"status":"szenarien_ohne_phasenzeiten","fehlende_angaben":missing,
                    "beginn_s":float(t[0]),"ende_s":float(t[-1]),
                    "szenario_niedrig_kcal":totals[0],"szenario_hoch_kcal":totals[1],
                    "szenario_niedrig_joule":totals[0]*4184,"szenario_hoch_joule":totals[1]*4184,
                    "szenario_niedrig_cal":totals[0]*1000,"szenario_hoch_cal":totals[1]*1000,
                    "szenario_niedrig_tafeln":totals[0]/config["ritter_sport_kcal_pro_tafel"],
                    "szenario_hoch_tafeln":totals[1]/config["ritter_sport_kcal_pro_tafel"],
                    "szenario_niedrig_bier_0_5l":totals[0]/(5*config["bier_kcal_pro_100ml"]),
                    "szenario_hoch_bier_0_5l":totals[1]/(5*config["bier_kcal_pro_100ml"]),
                    "ruheenergie_mifflin_kcal_tag":10*config["masse_kg"]+6.25*config["groesse_cm"]-5*config["alter_jahre"]+(5 if config["belastung_geschlecht"]=="m" else -161),
                    "grundumsatz_nutzer_schaetzung":config.get("grundumsatz_nutzer_kcal_tag"),
                    "tagesbedarf_nutzer_kcal":[config.get("tagesbedarf_nutzer_min_kcal"),config.get("tagesbedarf_nutzer_max_kcal")],
                    "vollstaendiges_experiment":False,
                    "hinweis":"Szenarien fuer vorhandenen Abschnitt, keine bestaetigte Gesamtenergie des Versuchs."}
            result["anteil_tagesbedarf_szenarien_prozent"]=[100*min(totals)/config["tagesbedarf_nutzer_max_kcal"],100*max(totals)/config["tagesbedarf_nutzer_min_kcal"]]
            pd.DataFrame({"zeit_s":t,"herzfrequenz_bpm":rec.hr_smooth,
                          "niedrige_intensitaet_kcal_min":rates[0],"hohe_intensitaet_kcal_min":rates[1]}).to_csv(Path(folder)/"energie_szenarien.csv",index=False)
            return result,fig
        # Modelle als massenabhaengige Koeffizienten statt fiktiver Kalorien.
        hr=rec.hr_smooth
        ax.plot(rec.hr_grid,4.56-.0265*hr,label="a(t), niedrige Intensität")
        ax.plot(rec.hr_grid,-.1506+.00189*hr,label="b(t), niedrige Intensität")
        ax.set(xlabel="Zeit (s)",ylabel="Modellkoeffizienten")
        ax.legend(fontsize=9)
        fig.tight_layout()
        savefig(fig,folder,"aufgabe11_energie")
        return {"status":"offen", "fehlende_angaben":missing,
                "hinweis":"Keine individuelle Energie ohne Masse, Geschlecht und bestaetigte Versuchszeiten."},fig
    start,stop=config["belastung_start_s"],config["belastung_stop_s"]
    if not 0 <= start < stop:
        raise ValueError("Belastungszeiten unplausibel.")
    t=rec.hr_grid
    high=(t>=start)&(t<stop)
    rate=energy_rate(rec.hr_smooth,config["masse_kg"],config["belastung_geschlecht"],high)
    if np.any(rate<0):
        raise ValueError("Negativer Energieverbrauch: Modell/Parameter pruefen, nicht still abschneiden.")
    kcal=float(np.trapezoid(rate,t/60))
    result={"status":"nur_auswertbarer_abschnitt", "beginn_s":float(t[0]),"ende_s":float(t[-1]),
            "dauer_s":float(t[-1]-t[0]), "kcal":kcal,"cal":kcal*1000,"joule":kcal*4184,
            "ritter_sport_100g_tafeln":kcal/config["ritter_sport_kcal_pro_tafel"],
            "bier_0_5l":kcal/(5*config["bier_kcal_pro_100ml"]),
            "originalpaper_geprueft":config["hiilloskorpi_original_geprueft"],
            "vollstaendiges_experiment":bool(t[-1]>=rec.time[-1]-1)}
    if all(config.get(k) is not None for k in ["alter_jahre","groesse_cm","pal"]):
        sexadd=5 if config["belastung_geschlecht"]=="m" else -161
        ree=10*config["masse_kg"]+6.25*config["groesse_cm"]-5*config["alter_jahre"]+sexadd
        result.update(ruheenergie_kcal_tag=ree,tagesbedarf_kcal=ree*config["pal"],
                      anteil_tagesbedarf_prozent=100*kcal/(ree*config["pal"]))
    result.update(ruheenergie_mifflin_kcal_tag=10*config["masse_kg"]+6.25*config["groesse_cm"]-5*config["alter_jahre"]+(5 if config["belastung_geschlecht"]=="m" else -161),
                  grundumsatz_nutzer_schaetzung=config.get("grundumsatz_nutzer_kcal_tag"),
                  tagesbedarf_nutzer_kcal=[config.get("tagesbedarf_nutzer_min_kcal"),config.get("tagesbedarf_nutzer_max_kcal")])
    if config.get("tagesbedarf_nutzer_min_kcal") and config.get("tagesbedarf_nutzer_max_kcal"):
        result['anteil_tagesbedarf_nutzer_prozent']=[100*kcal/config['tagesbedarf_nutzer_max_kcal'],100*kcal/config['tagesbedarf_nutzer_min_kcal']]
    ax.plot(t,rate,color=BLUE)
    for v,l in [(start,"Beginn Treten"),(stop,"Ende Treten")]:
        ax.axvline(v,color=ORANGE,ls="--",label=l)
    ax.set(xlabel="Zeit (s)",ylabel="Modellverbrauch (kcal/min)")
    ax.legend(fontsize=9)
    fig.tight_layout()
    savefig(fig,folder,"aufgabe11_energie")
    pd.DataFrame({"zeit_s":t,"herzfrequenz_bpm":rec.hr_smooth,"energie_kcal_min":rate}).to_csv(
        Path(folder)/"energie_zeitreihe.csv",index=False)
    return result,fig


def combined_energy_analysis(rec, recovery, config, folder):
    """Modellenergie beider Aufnahmen, mit protokollbasiertem Quellenvorrang.

    Die Liegeaufnahme beginnt ungefaehr zehn Sekunden nach Stopp. Ab ihrem
    zugeordneten Beginn erhaelt sie Vorrang; die rechnerische Ueberlappung wird
    niemals doppelt gezaehlt. Rand-/Uebergangsluecken werden nicht extrapoliert.
    Ein alternatives Vorrangszenario dokumentiert die Synchronisationsgrenze.
    """
    pause=config.get('pause_vor_liegeaufnahme_s')
    if pause is None:
        raise ValueError('Für gemeinsame Modellenergie fehlt die zeitliche Zuordnung.')
    shift=config['belastung_stop_s']+pause
    m,sex=config['masse_kg'],config['belastung_geschlecht']
    t1=rec.hr_grid
    t2=recovery.hr_grid+shift
    e1=energy_rate(rec.hr_smooth,m,sex,(t1>=config['belastung_start_s'])&(t1<config['belastung_stop_s']))
    e2=energy_rate(recovery.hr_smooth,m,sex,np.zeros(len(t2),dtype=bool))
    if np.any(e1<0) or np.any(e2<0):
        raise ValueError('Negative Modellrate: Parameter/Modell prüfen.')
    keep1=t1<=shift
    # Strikte Nichtueberlappung und Integration je Segment, keine Bruecke.
    left=pd.DataFrame({'segment':'ergometer','zeit_s':t1[keep1],
                       'herzfrequenz_bpm':rec.hr_smooth[keep1],'energie_kcal_min':e1[keep1]})
    right=pd.DataFrame({'segment':'liegend','zeit_s':t2,'herzfrequenz_bpm':recovery.hr_smooth,
                        'energie_kcal_min':e2})
    if left.zeit_s.iloc[-1]>=right.zeit_s.iloc[0]:
        raise ValueError('Ueberlappende Integrationssegmente.')
    def integral(frame):
        return float(np.trapezoid(frame.energie_kcal_min,frame.zeit_s/60))
    kcal=integral(left)+integral(right)
    # Gegenprobe: Ergometerdaten bis 329 s bevorzugen, Liegedaten erst danach.
    other=recovery.hr_grid+shift>t1[-1]
    alternative=float(np.trapezoid(e1,t1/60)+np.trapezoid(e2[other],t2[other]/60))
    covered=float(left.zeit_s.iloc[-1]-left.zeit_s.iloc[0]+right.zeit_s.iloc[-1]-right.zeit_s.iloc[0])
    result={'status':'zugeordnete_aufnahmesegmente','beginn_s':float(left.zeit_s.iloc[0]),
            'ende_s':float(right.zeit_s.iloc[-1]),'dauer_integrierte_segmente_s':covered,
            'aufnahmeende_protokoll_ca_s':float(shift+recovery.time[-1]),
            'uebergangsluecke_s':float(right.zeit_s.iloc[0]-left.zeit_s.iloc[-1]),
            'liegebeginn_protokoll_ca_s':float(shift),'pause_geschaetzt_s':pause,
            'ueberlappung_rohzeitachsen_ca_s':float(max(0,rec.audit['ausgewertet_bis_s']-shift)),
            'regel':'Liegeaufnahme hat ab ca. 310 s Vorrang; getrennte Integration ohne Überlappung und ohne Extrapolation.',
            'kcal':kcal,'cal':kcal*1000,'joule':kcal*4184,
            'ritter_sport_100g_tafeln':kcal/config['ritter_sport_kcal_pro_tafel'],
            'bier_0_5l':kcal/(5*config['bier_kcal_pro_100ml']),
            'ergometer_urspruengliche_teilenergie_kcal':float(np.trapezoid(e1,t1/60)),
            'alternativ_ergometer_vorrang_kcal':alternative,
            'abweichung_quellenvorrang_kcal':alternative-kcal,
            'vollstaendiges_experiment':False,'originalpaper_geprueft':config['hiilloskorpi_original_geprueft'],
            'hinweis':'Gesamtschätzung der auswertbaren erfassten Segmente; ungefähre Synchronisation, kleine Randlücken und Haltungswechsel bleiben.'}
    result['ruheenergie_mifflin_kcal_tag']=10*m+6.25*config['groesse_cm']-5*config['alter_jahre']+(5 if sex=='m' else -161)
    result['tagesbedarf_nutzer_kcal']=[config['tagesbedarf_nutzer_min_kcal'],config['tagesbedarf_nutzer_max_kcal']]
    result['anteil_tagesbedarf_nutzer_prozent']=[100*kcal/config['tagesbedarf_nutzer_max_kcal'],100*kcal/config['tagesbedarf_nutzer_min_kcal']]
    pd.concat([left,right],ignore_index=True).to_csv(Path(folder)/'energie_zeitreihe_gesamt.csv',index=False)
    fig,ax=plt.subplots(figsize=(6.6,2.0))
    ax.plot(left.zeit_s,left.energie_kcal_min,color=BLUE,label='Ergometersegment')
    ax.plot(right.zeit_s,right.energie_kcal_min,color=GREEN,ls='--',label='Liegesegment (ca. +10 s)')
    for when,label in [(config['belastung_start_s'],'Beginn Treten'),(config['belastung_stop_s'],'Ende Treten')]:
        ax.axvline(when,color=ORANGE,ls='--',label=label)
    ax.set(xlabel='Zeit seit Versuchsbeginn (s; nach Stopp ungefähr)',ylabel='Modellverbrauch (kcal/min)')
    ax.legend(fontsize=9,ncol=2)
    fig.tight_layout()
    savefig(fig,folder,'aufgabe11_energie')
    return result,fig


def derivative_check(rec):
    """Die bereitgestellten drei Lab2Functions-Schritte separat anwenden.

    Auf 500 Hz interpoliert fuer effizienten Vergleich. Die Hauptstatistik
    nutzt Originalzeitstempel; der Vergleich ersetzt keine Originalpeaks.
    """
    import Lab2Functions as ekg
    end=rec.audit["ausgewertet_bis_s"]
    t=np.arange(0,end,.002)
    y=np.interp(t,rec.time,rec.filtered)
    ts=pd.Series(t)
    derivative,candidates=ekg.decg_peaks(y,ts)
    peaks,threshold=ekg.d_ecg_peaks(derivative,candidates,ts,.4,.5)
    rt=ekg.Rwave_peaks(y,derivative,peaks,ts).to_numpy()
    primary=rec.time[rec.peaks]
    # Zeitlich naechste Referenz; Anzahl allein beweist keine Uebereinstimmung.
    distances=np.min(abs(rt[:,None]-primary[None,:]),axis=1) if len(rt) else np.array([])
    return {"r_zacken_vorgegebene_funktionen":len(rt),"r_zacken_hauptverfahren":len(primary),
            "anteil_innerhalb_30ms":float(np.mean(distances<.03)) if len(distances) else None,
            "ableitungsschwelle":float(threshold),
            "hinweis":"Vorgegebene relative Distanzschwelle ist kein fester physiologischer Mindestabstand."}


def dump_json(path,obj):
    def convert(value):
        if isinstance(value,np.generic): return value.item()
        raise TypeError(type(value).__name__)
    Path(path).write_text(json.dumps(obj,indent=2,ensure_ascii=False,default=convert),encoding="utf-8")
