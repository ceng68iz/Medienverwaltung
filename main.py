from daten import laden
from story_01_medienzeitraum import datum_heute_str
from story_02_Kategorien_verwalten import kategorien_verwalten
from story_03_medien import (
    medien_anzeigen,
    medium_bearbeiten,
    medium_erfassen,
    medium_loeschen,
    medium_suchen,
)
from story_04_ausleihen import (
    ausleihe_erfassen,
    ausleihen_anzeigen,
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
        print("2: Medium bearbeiten")
        print("3: Medium loeschen")
        print("4: Alle Medien anzeigen")
        print("5: Aktive Ausleihen anzeigen")
        print("6: Medium suchen")
        print("7: Medium ausleihen")
        print("8: Medium zurueckgeben")
        print("9: Ueberfaellige Medien pruefen")
        print("10: Kategorien verwalten")
        print("0: Beenden")

        auswahl = input("\nWaehle eine Option (0-10): ").strip()

        if auswahl == "1":
            print("\n--- Medium erfassen ---")
            medium_erfassen(daten)
        elif auswahl == "2":
            print("\n--- Medium bearbeiten ---")
            medium_bearbeiten(daten)
        elif auswahl == "3":
            print("\n--- Medium loeschen ---")
            medium_loeschen(daten)
        elif auswahl == "4":
            print("\n--- Alle Medien ---")
            medien_anzeigen(daten)
        elif auswahl == "5":
            print("\n--- Aktive Ausleihen ---")
            ausleihen_anzeigen(daten)
        elif auswahl == "6":
            print("\n--- Medium suchen ---")
            medium_suchen(daten)
        elif auswahl == "7":
            print("\n--- Medium ausleihen ---")
            ausleihe_erfassen(daten)
        elif auswahl == "8":
            print("\n--- Medium zurueckgeben ---")
            medium_zurueckgeben(daten)
        elif auswahl == "9":
            ueberfaellige_medien_anzeigen(daten)
        elif auswahl == "10":
            kategorien_verwalten(daten)
        elif auswahl == "0":
            print("\nProgramm wird beendet. Auf Wiedersehen!")
            break
        else:
            print("\nUngueltige Eingabe, bitte eine Zahl von 0 bis 10 eingeben.")


if __name__ == "__main__":
    hauptmenue()