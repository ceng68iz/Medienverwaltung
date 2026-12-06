from daten import speichern


def text_eingeben(aufforderung):
    """Fragt einen nicht-leeren Text ab; gibt bei leerer Eingabe einen leeren Text zurueck."""
    text = input(aufforderung).strip()
    if text == "":
        print("Fehler: Die Eingabe darf nicht leer sein.")
        return ""
    return text


def isbn_eingeben(aufforderung):
    """Fragt eine gueltige ISBN (10 oder 13 Ziffern, Bindestriche erlaubt) ab."""
    eingabe = input(aufforderung).strip()
    if eingabe == "":
        print("Fehler: Die ISBN darf nicht leer sein.")
        return ""

    nur_zeichen = eingabe.replace("-", "")
    if not nur_zeichen.isdigit() or len(nur_zeichen) not in (10, 13):
        print("Fehler: Bitte eine gueltige ISBN mit 10 oder 13 Ziffern eingeben (z. B. 978-3551557414).")
        return ""

    return eingabe


def kategorie_waehlen(daten, erlaubter_abbruch_text="Erfassung abgebrochen."):
    """Zeigt Kategorien als nummeriertes Menue an und gibt die gewaehlte Kategorie zurueck."""
    sortierte_kategorien = sorted(daten["kategorien"])
    if len(sortierte_kategorien) == 0:
        print("Fehler: Es sind keine Kategorien vorhanden.")
        print("Neue Kategorien legst du im Hauptmenue unter 'Kategorien verwalten' an.")
        return ""

    print("\nKategorie auswaehlen:")
    for idx, kat in enumerate(sortierte_kategorien, start=1):
        print(f"  {idx}: {kat}")
    print("  0: Abbrechen / Beibehalten")

    while True:
        eingabe = input("Nummer waehlen: ").strip()
        if eingabe == "0":
            print(erlaubter_abbruch_text)
            return ""
        if eingabe.isdigit():
            nummer = int(eingabe)
            if 1 <= nummer <= len(sortierte_kategorien):
                return sortierte_kategorien[nummer - 1]
        print(f"Fehler: Bitte eine Zahl von 0 bis {len(sortierte_kategorien)} eingeben.")


def ist_ausgeliehen(daten, medien_id):
    """Gibt die aktive Ausleihe zu einer Medien-ID zurueck, sonst None."""
    for a in daten["ausleihen"]:
        if a["medien_id"] == medien_id:
            return a
    return None


def medium_erfassen(daten):
    """Erfasst ein neues Medium mit ID, Titel, Autor und vorhandener Kategorie."""
    medien_id = isbn_eingeben("Medien-ID / ISBN eingeben: ")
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
    print(f"Medium '{titel}' ({autor}) erfolgreich erfasst und gespeichert.")


def medium_bearbeiten(daten):
    """Bearbeitet Titel, Autor und Kategorie eines vorhandenen Mediums (Enter = unveraendert)."""
    if len(daten["medien"]) == 0:
        print("Es sind keine Medien vorhanden, die bearbeitet werden koennen.")
        return

    medien_anzeigen(daten)
    medien_id = input("\nMedien-ID / ISBN des zu bearbeitenden Mediums eingeben: ").strip()

    if medien_id not in daten["medien"]:
        print("Fehler: Dieses Medium existiert nicht im Bestand.")
        return

    m = daten["medien"][medien_id]
    print(f"\nAktuelle Daten fuer ISBN '{medien_id}':")
    print(f"  Titel     : {m['titel']}")
    print(f"  Autor     : {m['autor']}")
    print(f"  Kategorie : {m['kategorie']}")
    print("\nHinweis: Mit Enter wird der jeweilige bisherige Wert beibehalten.")

    neuer_titel = input(f"Neuer Titel [{m['titel']}]: ").strip()
    if neuer_titel == "":
        neuer_titel = m["titel"]

    neuer_autor = input(f"Neuer Autor [{m['autor']}]: ").strip()
    if neuer_autor == "":
        neuer_autor = m["autor"]

    print(f"\nAktuelle Kategorie: {m['kategorie']}")
    kategorie_aendern = input("Kategorie ebenfalls aendern? (ja/nein) [nein]: ").strip().lower()
    if kategorie_aendern == "ja":
        gewaehlte_kategorie = kategorie_waehlen(
            daten, erlaubter_abbruch_text="Bisherige Kategorie wird beibehalten."
        )
        neue_kategorie = gewaehlte_kategorie if gewaehlte_kategorie != "" else m["kategorie"]
    else:
        neue_kategorie = m["kategorie"]

    daten["medien"][medien_id] = {
        "titel": neuer_titel,
        "autor": neuer_autor,
        "kategorie": neue_kategorie,
    }
    speichern(daten)
    print(f"\nMedium '{neuer_titel}' (ISBN: {medien_id}) erfolgreich aktualisiert.")


def medium_loeschen(daten):
    """Loescht ein vorhandenes Medium nach Bestaetigung, sofern es nicht ausgeliehen ist."""
    if len(daten["medien"]) == 0:
        print("Es sind keine Medien vorhanden, die geloescht werden koennen.")
        return

    medien_anzeigen(daten)
    medien_id = input("\nMedien-ID / ISBN des zu loeschenden Mediums eingeben: ").strip()

    if medien_id not in daten["medien"]:
        print("Fehler: Dieses Medium existiert nicht im Bestand.")
        return

    if ist_ausgeliehen(daten, medien_id) is not None:
        print("Fehler: Das Medium ist aktuell ausgeliehen und kann erst nach der Rueckgabe geloescht werden.")
        return

    m = daten["medien"][medien_id]
    print(f"\nAusgewaehlt: [{medien_id}] '{m['titel']}' von {m['autor']} ({m['kategorie']})")

    while True:
        antwort = input("Medium definitiv loeschen? (ja/nein): ").strip().lower()
        if antwort == "ja":
            del daten["medien"][medien_id]
            speichern(daten)
            print(f"Medium '{m['titel']}' (ISBN: {medien_id}) wurde geloescht.")
            return
        if antwort == "nein":
            print("Loeschvorgang abgebrochen.")
            return
        print("Bitte mit 'ja' oder 'nein' antworten.")


def medien_anzeigen(daten):
    """Zeigt ausschliesslich die Medien mit ihrem Verfuegbarkeitsstatus an."""
    if len(daten["medien"]) == 0:
        print("Es sind noch keine Medien erfasst.")
        return

    for medien_id, m in daten["medien"].items():
        aktiv = ist_ausgeliehen(daten, medien_id)
        status = f"ausgeliehen (bis {aktiv['rueckgabedatum']})" if aktiv else "verfuegbar"
        print(f"ISBN: {medien_id} | Titel: {m['titel']} | Autor: {m['autor']} | Kategorie: {m['kategorie']} | Status: {status}")


def medium_suchen(daten):
    """Sucht Medien nach Suchbegriff in Titel, Autor, ISBN oder Kategorie (Teilstrings, case-insensitive)."""
    if len(daten["medien"]) == 0:
        print("Es sind noch keine Medien erfasst, nach denen gesucht werden kann.")
        return

    suchbegriff = input("Suchbegriff eingeben (z. B. 'H' oder 'Harry Potter'): ").strip().lower()
    if suchbegriff == "":
        print("Fehler: Bitte einen Suchbegriff eingeben.")
        return

    treffer = []
    for medien_id, m in daten["medien"].items():
        if (
            suchbegriff in medien_id.lower()
            or suchbegriff in m["titel"].lower()
            or suchbegriff in m["autor"].lower()
            or suchbegriff in m["kategorie"].lower()
        ):
            treffer.append((medien_id, m))

    if len(treffer) == 0:
        print(f"Keine Medien fuer '{suchbegriff}' gefunden.")
        return

    print(f"\nGefundene Medien ({len(treffer)}):")
    for medien_id, m in treffer:
        aktiv = ist_ausgeliehen(daten, medien_id)
        status = f"ausgeliehen von {aktiv['ausleiher']} bis {aktiv['rueckgabedatum']}" if aktiv else "verfuegbar"
        print(f"ISBN: {medien_id} | Titel: {m['titel']} | Autor: {m['autor']} | Kategorie: {m['kategorie']} | {status}")
