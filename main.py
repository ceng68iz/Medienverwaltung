from daten import laden
from story_01_medienzeitraum import datum_heute_str
from story_02_Kategorien_verwalten import kategorien_verwalten
from story_03_medien_und_ausleihe import (
    ausleihe_erfassen,
    medien_anzeigen,
    medium_erfassen,
    medium_zurueckgeben,
    ueberfaellige_medien_anzeigen,
)


def hauptmenue():
    """Laedt die Daten, weist auf ueberfaellige Medien hin und startet das Hauptmenue."""
    daten = laden()

    print(f"\n[System-Hinweis] Heutiges Datum: {datum_heute_str()}")
    ueberfaellige_medien_anzeigen(daten)

    while True:
        print("\n========================================")
        print("   BIBLIOTHEKSVERWALTUNG - HAUPTMENUE   ")
        print("========================================")
        print("1: Medium erfassen")
        print("2: Alle Medien anzeigen")
        print("3: Medium ausleihen")
        print("4: Medium zurueckgeben")
        print("5: Ueberfaellige Medien pruefen")
        print("6: Kategorien verwalten")
        print("7: Beenden")

        auswahl = input("\nWaehle eine Option (1-7): ").strip()

        if auswahl == "1":
            print("\n--- Medium erfassen ---")
            medium_erfassen(daten)
        elif auswahl == "2":
            print("\n--- Alle Medien ---")
            medien_anzeigen(daten)
        elif auswahl == "3":
            print("\n--- Medium ausleihen ---")
            ausleihe_erfassen(daten)
        elif auswahl == "4":
            print("\n--- Medium zurueckgeben ---")
            medium_zurueckgeben(daten)
        elif auswahl == "5":
            ueberfaellige_medien_anzeigen(daten)
        elif auswahl == "6":
            kategorien_verwalten(daten)
        elif auswahl == "7":
            print("\nProgramm wird beendet. Auf Wiedersehen!")
            break
        else:
            print("\nUngueltige Eingabe, bitte eine Zahl von 1 bis 7 eingeben.")


if __name__ == "__main__":
    hauptmenue()
