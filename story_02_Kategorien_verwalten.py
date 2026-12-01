from daten import speichern


def kategorie_finden(daten, name):
    """Gibt die gespeicherte Schreibweise der Kategorie zurueck (Gross-/Kleinschreibung egal), sonst ''."""
    for kategorie in daten["kategorien"]:
        if kategorie.lower() == name.lower():
            return kategorie
    return ""


def kategorie_wird_verwendet(daten, kategorie):
    """Gibt True zurueck, wenn mindestens ein Medium diese Kategorie hat."""
    for medien_id in daten["medien"]:
        if daten["medien"][medien_id]["kategorie"] == kategorie:
            return True
    return False


def kategorie_hinzufuegen(daten, name):
    """Fuegt eine neue Kategorie hinzu, wenn der Name gueltig und noch nicht vorhanden ist."""
    name = name.strip()
    if name == "":
        print("\nFehler: Der Name darf nicht leer sein.")
    elif "|" in name:
        print("\nFehler: Das Zeichen | ist nicht erlaubt.")
    elif kategorie_finden(daten, name) != "":
        print(f"\nKategorie {name} besteht bereits.")
    else:
        daten["kategorien"].add(name)
        speichern(daten)
        print(f"\nKategorie {name} wurde hinzugefuegt.")


def kategorie_loeschen(daten, name):
    """Loescht eine Kategorie nach Bestaetigung, ausser sie wird noch von Medien verwendet."""
    kategorie = kategorie_finden(daten, name.strip())
    if kategorie == "":
        print("\nKategorie wurde nicht gefunden.")
        return
    if kategorie_wird_verwendet(daten, kategorie):
        print("\nFehler: Die Kategorie wird noch von Medien verwendet und kann nicht geloescht werden.")
        return

    while True:
        antwort = input("Definitiv loeschen? (ja/nein): ").strip().lower()
        if antwort == "ja":
            daten["kategorien"].remove(kategorie)
            speichern(daten)
            print("\nKategorie wurde geloescht.")
            return
        if antwort == "nein":
            print("\nKategorie wurde nicht geloescht.")
            return
        print("\nBitte mit ja oder nein antworten.")


def kategorien_anzeigen(daten):
    """Gibt alle Kategorien alphabetisch sortiert aus."""
    if len(daten["kategorien"]) == 0:
        print("\nKeine Kategorien vorhanden.")
        return
    print("\nVorhandene Kategorien:")
    for kategorie in sorted(daten["kategorien"]):
        print(f"- {kategorie}")


def kategorien_verwalten(daten):
    """Untermenue zum Hinzufuegen, Loeschen und Anzeigen von Kategorien."""
    while True:
        print("\n--- Kategorien verwalten ---")
        print("1: Kategorie hinzufuegen")
        print("2: Kategorie loeschen")
        print("3: Kategorien anzeigen")
        print("4: Zurueck zum Hauptmenue")

        auswahl = input("\nWaehle einen Schritt (1-4): ").strip()
        if auswahl == "1":
            name = input("Name der neuen Kategorie: ")
            kategorie_hinzufuegen(daten, name)
        elif auswahl == "2":
            name = input("Name der zu loeschenden Kategorie: ")
            kategorie_loeschen(daten, name)
        elif auswahl == "3":
            kategorien_anzeigen(daten)
        elif auswahl == "4":
            break
        else:
            print("\nUngueltige Eingabe, bitte eine Zahl von 1 bis 4 waehlen.")
