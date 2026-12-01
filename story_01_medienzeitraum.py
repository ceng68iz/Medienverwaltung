from datetime import datetime, timedelta

# Konstanten (S02): benannte Werte statt "magischer Zahlen" im Code
AUSLEIHDAUER_TAGE = 14
DATUMSFORMAT = "%Y-%m-%d"


def datum_heute_str():
    """Gibt das heutige Datum als Text im Format JJJJ-MM-TT zurueck."""
    return datetime.today().strftime(DATUMSFORMAT)


def ist_gueltiges_datum(text):
    """Prueft, ob der Text ein echtes Datum im Format JJJJ-MM-TT ist."""
    if len(text) != 10 or text[4] != "-" or text[7] != "-":
        return False
    try:
        datetime.strptime(text, DATUMSFORMAT)
        return True
    except ValueError:
        return False


def datum_eingeben(aufforderung):
    """Fragt ein Datum ab; Enter uebernimmt heute, bei Fehler kommt ein leerer Text zurueck."""
    eingabe = input(f"{aufforderung} (JJJJ-MM-TT) [Enter fuer heute]: ").strip()
    if eingabe == "":
        return datum_heute_str()
    if ist_gueltiges_datum(eingabe):
        return eingabe
    print("Fehler: Bitte ein gueltiges Datum im Format JJJJ-MM-TT eingeben, zum Beispiel 2026-10-19.")
    return ""


def berechne_rueckgabedatum(startdatum_str, tage=AUSLEIHDAUER_TAGE):
    """Gibt das Datum zurueck, das die angegebene Anzahl Tage nach dem Startdatum liegt."""
    start = datetime.strptime(startdatum_str, DATUMSFORMAT)
    ende = start + timedelta(days=tage)
    return ende.strftime(DATUMSFORMAT)


def ist_ueberfaellig(rueckgabedatum_str, vergleichsdatum_str=None):
    """Gibt True zurueck, wenn das Rueckgabedatum vor dem Vergleichsdatum (Standard: heute) liegt."""
    if vergleichsdatum_str is None:
        vergleichsdatum_str = datum_heute_str()

    faellig = datetime.strptime(rueckgabedatum_str, DATUMSFORMAT)
    vergleich = datetime.strptime(vergleichsdatum_str, DATUMSFORMAT)

    # Ein heute faelliges Medium gilt noch nicht als ueberfaellig.
    return vergleich > faellig
