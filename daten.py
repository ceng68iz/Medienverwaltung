from pathlib import Path

# Die Datendatei liegt im selben Ordner wie dieses Skript.
DATENDATEI = Path(__file__).with_name("bibliotheksdaten.txt")
STANDARD_KATEGORIEN = {"Buch", "Zeitschrift", "E-Book", "Hoerbuch"}


def laden():
    """Liest Medien, Ausleihen und Kategorien aus der Textdatei (ohne Datei: Startwerte)."""
    daten = {
        "medien": {},
        "ausleihen": [],
        "kategorien": set(STANDARD_KATEGORIEN),
    }

    if not DATENDATEI.exists():
        return daten

    # Mit Datei kommen die Kategorien aus der Datei, nicht aus den Startwerten.
    daten["kategorien"] = set()

    with open(DATENDATEI, "r", encoding="utf-8") as datei:
        for zeile in datei:
            zeile = zeile.strip()
            if zeile == "":
                continue

            # Jede Zeile: ART|Feld|Feld|... (das Zeichen | ist in Eingaben verboten)
            teile = zeile.split("|")
            art = teile[0]

            if art == "KATEGORIE":
                # Format: KATEGORIE|Name
                daten["kategorien"].add(teile[1])
            elif art == "MEDIUM":
                # Format: MEDIUM|ISBN|Titel|Autor|Kategorie
                medien_id = teile[1]
                daten["medien"][medien_id] = {
                    "titel": teile[2],
                    "autor": teile[3],
                    "kategorie": teile[4],
                }
            elif art == "AUSLEIHE":
                # Format: AUSLEIHE|ISBN|Ausleiher|Ausleihdatum|Rueckgabedatum
                daten["ausleihen"].append({
                    "medien_id": teile[1],
                    "ausleiher": teile[2],
                    "ausleihdatum": teile[3],
                    "rueckgabedatum": teile[4],
                })

    return daten


def speichern(daten):
    """Schreibt Kategorien, Medien und Ausleihen in die Textdatei."""
    with open(DATENDATEI, "w", encoding="utf-8") as datei:
        for kategorie in daten["kategorien"]:
            datei.write(f"KATEGORIE|{kategorie}\n")

        for medien_id in daten["medien"]:
            m = daten["medien"][medien_id]
            datei.write(f"MEDIUM|{medien_id}|{m['titel']}|{m['autor']}|{m['kategorie']}\n")

        for a in daten["ausleihen"]:
            datei.write(f"AUSLEIHE|{a['medien_id']}|{a['ausleiher']}|{a['ausleihdatum']}|{a['rueckgabedatum']}\n")
