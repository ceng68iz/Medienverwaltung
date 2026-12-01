from datetime import datetime

from daten import speichern
from story_01_medienzeitraum import (
    DATUMSFORMAT,
    berechne_rueckgabedatum,
    datum_eingeben,
    datum_heute_str,
    ist_ueberfaellig,
)
from story_02_Kategorien_verwalten import kategorie_finden


def text_eingeben(aufforderung):
    """Fragt einen Text ab; gibt bei leerer Eingabe oder dem Zeichen | einen leeren Text zurueck."""
    text = input(aufforderung).strip()
    if text == "":
        print("Fehler: Die Eingabe darf nicht leer sein.")
        return ""
    if "|" in text:
        print("Fehler: Das Zeichen | ist nicht erlaubt.")
        return ""
    return text


def kategorie_waehlen(daten):
    """Fragt so lange nach einer vorhandenen Kategorie, bis sie stimmt; Enter bricht ab."""
    print("Verfuegbare Kategorien:", ", ".join(sorted(daten["kategorien"])))
    while True:
        eingabe = input("Kategorie waehlen (Enter zum Abbrechen): ").strip()
        if eingabe == "":
            print("Erfassung abgebrochen.")
            return ""
        kategorie = kategorie_finden(daten, eingabe)
        if kategorie != "":
            return kategorie
        print("Fehler: Diese Kategorie gibt es nicht.")
        print("Neue Kategorien legst du im Hauptmenue unter 'Kategorien verwalten' an.")


def medium_erfassen(daten):
    """Erfasst ein neues Medium mit ID, Titel, Autor und vorhandener Kategorie."""
    medien_id = text_eingeben("Medien-ID / ISBN eingeben: ")
    if medien_id == "":
        return
    if medien_id in daten["medien"]:
        print("Fehler: Ein Medium mit dieser ISBN existiert bereits.")
        return

    titel = text_eingeben("Titel des Mediums: ")
    if titel == "":
        return
    autor = text_eingeben("Autor / Urheber: ")
    if autor == "":
        return
    kategorie = kategorie_waehlen(daten)
    if kategorie == "":
        return

    daten["medien"][medien_id] = {
        "titel": titel,
        "autor": autor,
        "kategorie": kategorie,
    }
    speichern(daten)
    print(f"Medium '{titel}' erfolgreich erfasst und gespeichert.")


def medien_anzeigen(daten):
    """Zeigt alle Medien mit ihrem Status (verfuegbar oder ausgeliehen) an."""
    if len(daten["medien"]) == 0:
        print("Es sind noch keine Medien erfasst.")
        return

    for medien_id in daten["medien"]:
        m = daten["medien"][medien_id]
        status = "verfuegbar"
        for a in daten["ausleihen"]:
            if a["medien_id"] == medien_id:
                status = f"ausgeliehen von {a['ausleiher']} bis {a['rueckgabedatum']}"
        print(f"{medien_id} | {m['titel']} | {m['autor']} | {m['kategorie']} | {status}")


def ausleihe_erfassen(daten):
    """Leiht ein vorhandenes, freies Medium an eine Person aus und legt die Frist fest."""
    medien_id = input("Medien-ID / ISBN des auszuleihenden Mediums eingeben: ").strip()
    if medien_id not in daten["medien"]:
        print("Fehler: Dieses Medium existiert nicht im Bestand.")
        return

    # Ist das Medium bereits ausgeliehen?
    for a in daten["ausleihen"]:
        if a["medien_id"] == medien_id:
            print(f"Fehler: Das Medium ist bereits von '{a['ausleiher']}' ausgeliehen!")
            return

    ausleiher = text_eingeben("Name der ausleihenden Person: ")
    if ausleiher == "":
        return

    startdatum = datum_eingeben("Ausleihdatum")
    if startdatum == "":
        return
    # Texte im Format JJJJ-MM-TT lassen sich direkt vergleichen (S04: Strings vergleichen).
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
    print(f"Ausleihe erfolgreich! Rueckgabefrist bis: {rueckgabe}")


def medium_zurueckgeben(daten):
    """Nimmt ein Medium zurueck und hebt die aktive Ausleihe auf."""
    medien_id = input("Medien-ID / ISBN fuer die Rueckgabe eingeben: ").strip()

    gefundene_ausleihe = None
    for a in daten["ausleihen"]:
        if a["medien_id"] == medien_id:
            gefundene_ausleihe = a
            break

    if gefundene_ausleihe is None:
        print("Fehler: Keine aktive Ausleihe fuer diese Medien-ID gefunden.")
        return

    daten["ausleihen"].remove(gefundene_ausleihe)
    speichern(daten)
    print("Medium wurde erfolgreich zurueckgegeben.")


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
            m = daten["medien"][a["medien_id"]]
            print(
                f"ISBN: {a['medien_id']} | Titel: {m['titel']} | Autor: {m['autor']} | "
                f"Person: {a['ausleiher']} | Frist: {a['rueckgabedatum']} | "
                f"Ueberfaellig seit: {tage} Tag(en)"
            )
            gefunden = gefunden + 1

    if gefunden == 0:
        print("Keine ueberfaelligen Medien vorhanden.")
