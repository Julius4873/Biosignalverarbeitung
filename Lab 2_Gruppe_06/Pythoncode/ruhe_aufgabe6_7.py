"""Ruhe-EKG: Herzfrequenz und Standardabweichungen fuer Aufgabe 6/7.

Ausfuehren: python ruhe_aufgabe6_7.py
Die HRV nach Laboranleitung ist std(ungeglaettete Herzfrequenz), ddof=0.
SD(RR) wird separat ausgegeben; die Einheit der Klassentabelle entscheidet,
welcher Wert dort einzutragen ist. Keine automatische Online-Eintragung.
"""
from pathlib import Path
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.signal import butter, sosfiltfilt, find_peaks


def main():
    folder = Path(__file__).resolve().parent
    data = pd.read_csv(folder / "10min_ruhe.csv", sep=";")
    time = data["timestamp_us"].to_numpy(dtype=float) / 1e6
    time -= time[0]
    raw = data["adc"].to_numpy(dtype=float)
    dt = np.diff(time)
    if not np.all(dt > 0):
        raise ValueError("Zeitstempel sind nicht streng monoton.")
    fs = (len(time) - 1) / time[-1]
    # EKG filtern, anschliessend die Herzfrequenz NICHT weiter glaetten.
    filtered = sosfiltfilt(butter(4, 40, fs=fs, output="sos"), raw)
    baseline = np.median(filtered)
    peaks, _ = find_peaks(
        filtered, height=baseline + 30, prominence=30,
        distance=int(0.3 * fs),
    )
    # Die ausgepraegten R-Zacken erlauben hier eine direkte Peak-Suche.
    # Schwellenvariation prueft, ob T-Wellen/Artefakte das Ergebnis veraendern.
    sensitivity = {}
    for threshold in (20, 30, 40):
        check, _ = find_peaks(
            filtered, height=baseline + threshold, prominence=threshold,
            distance=int(0.3 * fs),
        )
        sensitivity[str(threshold)] = {
            "anzahl": int(len(check)),
            "gleiche_indizes": bool(np.array_equal(peaks, check)),
        }
    rr = np.diff(time[peaks])
    hr = 60 / rr
    result = {
        "person": "Jannis", "geschlecht": "maennlich", "gruppe": "B6",
        "quelle": "10min_ruhe.csv", "dauer_s": float(time[-1]),
        "messpunkte": len(time), "abtastrate_effektiv_hz": float(fs),
        "filter": "Butterworth Tiefpass 4. Ordnung, 40 Hz, sosfiltfilt",
        "r_zacken": len(peaks), "rr_intervalle": len(rr),
        "mittlere_herzfrequenz_bpm": float(np.mean(hr)),
        "hrv_std_herzfrequenz_bpm_ddof0": float(np.std(hr)),
        "std_rr_ms_ddof0": float(np.std(rr) * 1000),
        "60_durch_mittleres_rr_bpm": float(60 / np.mean(rr)),
        "rr_min_s": float(rr.min()), "rr_max_s": float(rr.max()),
        "schwellenpruefung": sensitivity,
        "hinweis": "Keine weitere Glaettung der Herzfrequenz; keine RR-Intervalle entfernt. Einheit der Klassentabelle vor Eintragung pruefen.",
    }
    (folder / "ruhe_aufgabe6_7_ergebnisse.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    fig, axes = plt.subplots(4, 1, figsize=(12, 10))
    for ax, start in zip(axes[:3], (10, 290, 580)):
        selection = (time >= start) & (time < start + 10)
        selected_peaks = peaks[(time[peaks] >= start) & (time[peaks] < start + 10)]
        ax.plot(time[selection], filtered[selection], lw=0.8)
        ax.plot(time[selected_peaks], filtered[selected_peaks], "rx", label="R-Zacken")
        ax.set(xlabel="Zeit (s)", ylabel="ADC, gefiltert")
        ax.legend()
    axes[3].plot(time[peaks[1:]], hr, lw=0.7)
    axes[3].set(xlabel="Zeit (s)", ylabel="Herzfrequenz (bpm)")
    fig.tight_layout()
    fig.savefig(folder / "ruhe_aufgabe6_7_kontrolle.png", dpi=140)
    plt.close(fig)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
