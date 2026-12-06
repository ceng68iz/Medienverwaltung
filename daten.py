import json
from pathlib import Path

# Die JSON-Datendatei liegt im selben Ordner wie dieses Skript.
DATENDATEI = Path(__file__).with_name("bibliotheksdaten.json")
STANDARD_KATEGORIEN = {"Buch", "Zeitschrift", "E-Book", "Hoerbuch"}


def laden():
    """Liest Medien, Ausleihen und Kategorien aus der JSON-Datei (ohne/defekte Datei: Startwerte)."""
    daten = {
        "medien": {},
        "ausleihen": [],
        "kategorien": set(STANDARD_KATEGORIEN),
    }

    if not DATENDATEI.exists():
        return daten

    try:
        with open(DATENDATEI, "r", encoding="utf-8") as datei:
            rohdaten = json.load(datei)
    except (json.JSONDecodeError, OSError):
        print("[Warnung] bibliotheksdaten.json ist leer oder beschaedigt. Starte mit Standardwerten.")
        return daten

    if not isinstance(rohdaten, dict):
        print("[Warnung] Ungueltiges Datenformat in bibliotheksdaten.json. Starte mit Standardwerten.")
        return daten

    daten["medien"] = rohdaten.get("medien", {})
    daten["ausleihen"] = rohdaten.get("ausleihen", [])
    daten["kategorien"] = set(rohdaten.get("kategorien", STANDARD_KATEGORIEN))

    return daten


def speichern(daten):
    """Schreibt Kategorien, Medien und Ausleihen formatiert in die JSON-Datei."""
    json_daten = {
        "kategorien": sorted(daten["kategorien"]),
        "medien": daten["medien"],
        "ausleihen": daten["ausleihen"],
    }

    with open(DATENDATEI, "w", encoding="utf-8") as datei:
        json.dump(json_daten, datei, ensure_ascii=False, indent=4)