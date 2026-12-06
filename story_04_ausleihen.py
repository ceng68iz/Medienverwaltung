from datetime import datetime

from daten import speichern
from story_01_medienzeitraum import (
    DATUMSFORMAT,
    berechne_rueckgabedatum,
    datum_eingeben,
    datum_heute_str,
    ist_ueberfaellig,
)
from story_03_medien import ist_ausgeliehen, medien_anzeigen, text_eingeben


def ausleihen_anzeigen(daten):
    """Zeigt ausschliesslich alle aktiven Ausleihen mit Medien- und Ausleihdetails an."""
    if len(daten["ausleihen"]) == 0:
        print("Aktuell sind keine Medien ausgeliehen.")
        return

    for a in daten["ausleihen"]:
        medien_id = a["medien_id"]
        m = daten["medien"].get(medien_id, {"titel": "Unbekannt", "autor": "Unbekannt", "kategorie": "-"})
        print(
            f"ISBN: {medien_id} | Titel: {m['titel']} | Autor: {m['autor']} | "
            f"Ausgeliehen von: {a['ausleiher']} | Ausgeliehen am: {a['ausleihdatum']} | "
            f"Rueckgabe bis: {a['rueckgabedatum']}"
        )


def ausleihe_erfassen(daten):
    """Leiht ein vorhandenes, freies Medium an eine Person aus und legt die Frist fest."""
    if len(daten["medien"]) == 0:
        print("Es sind noch keine Medien vorhanden.")
        return

    print("\nBestand (Uebersicht):")
    medien_anzeigen(daten)

    medien_id = input("\nMedien-ID / ISBN des auszuleihenden Mediums eingeben: ").strip()
    if medien_id not in daten["medien"]:
        print("Fehler: Dieses Medium existiert nicht im Bestand.")
        return

    m = daten["medien"][medien_id]
    aktiv = ist_ausgeliehen(daten, medien_id)
    if aktiv is not None:
        print(f"Fehler: '{m['titel']}' (ISBN: {medien_id}) ist bereits von '{aktiv['ausleiher']}' ausgeliehen!")
        return

    ausleiher = text_eingeben("Name der ausleihenden Person: ")
    if ausleiher == "":
        return

    startdatum = datum_eingeben("Ausleihdatum")
    if startdatum == "":
        return
    if startdatum > datum_heute_str():
        print("Fehler: Das Ausleihdatum darf nicht in der Zukunft liegen.")
        return

    rueckgabe = berechne_rueckgabedatum(startdatum)

    daten["ausleihen"].append({
        "medien_id": medien_id,
        "ausleiher": ausleiher,
        "ausleihdatum": startdatum,
        "rueckgabedatum": rueckgabe,
    })
    speichern(daten)
    print(
        f"Ausleihe erfolgreich! '{m['titel']}' von {m['autor']} (ISBN: {medien_id}) "
        f"wurde an {ausleiher} verliehen. Rueckgabefrist bis: {rueckgabe}"
    )


def medium_zurueckgeben(daten):
    """Nimmt ein Medium zurueck, hebt die aktive Ausleihe auf und gibt detaillierte Infos aus."""
    if len(daten["ausleihen"]) == 0:
        print("Aktuell gibt es keine ausgeliehenen Medien zur Rueckgabe.")
        return

    print("\nAktuell ausgeliehene Medien:")
    ausleihen_anzeigen(daten)

    medien_id = input("\nMedien-ID / ISBN fuer die Rueckgabe eingeben: ").strip()
    gefundene_ausleihe = ist_ausgeliehen(daten, medien_id)

    if gefundene_ausleihe is None:
        print("Fehler: Keine aktive Ausleihe fuer diese Medien-ID gefunden.")
        return

    m = daten["medien"].get(medien_id, {"titel": "Unbekannt", "autor": "Unbekannt", "kategorie": "-"})
    daten["ausleihen"].remove(gefundene_ausleihe)
    speichern(daten)

    print("\nMedium erfolgreich zurueckgegeben:")
    print(f"  ISBN      : {medien_id}")
    print(f"  Titel     : {m['titel']}")
    print(f"  Autor     : {m['autor']}")
    print(f"  Kategorie : {m['kategorie']}")
    print(f"  Ausleiher : {gefundene_ausleihe['ausleiher']}")
    print(f"  Frist war : {gefundene_ausleihe['rueckgabedatum']}")


def ueberfaellige_medien_anzeigen(daten):
    """Listet alle ueberfaelligen Ausleihen mit Titel, Person und Anzahl Tage auf."""
    heute_str = datum_heute_str()
    heute = datetime.strptime(heute_str, DATUMSFORMAT)

    print(f"\n--- Ueberfaellige Ausleihen (heutiges Datum: {heute_str}) ---")
    gefunden = 0

    for a in daten["ausleihen"]:
        if ist_ueberfaellig(a["rueckgabedatum"], heute_str):
            faellig = datetime.strptime(a["rueckgabedatum"], DATUMSFORMAT)
            tage = (heute - faellig).days
            m = daten["medien"].get(a["medien_id"], {"titel": "Unbekannt", "autor": "Unbekannt"})
            print(
                f"ISBN: {a['medien_id']} | Titel: {m['titel']} | Autor: {m['autor']} | "
                f"Person: {a['ausleiher']} | Frist: {a['rueckgabedatum']} | "
                f"Ueberfaellig seit: {tage} Tag(en)"
            )
            gefunden = gefunden + 1

    if gefunden == 0:
        print("Keine ueberfaelligen Medien vorhanden.")