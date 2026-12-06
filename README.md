# Medienverwaltung
# Bibliotheksverwaltung

## Kurzbeschreibung

Die Bibliotheksverwaltung ist eine lokale Kommandozeilenanwendung zur Verwaltung eines Medienbestands (Bücher, Zeitschriften, E-Books, Hörbücher), von Kategorien sowie von Ausleihen und Rückgaben inklusive Überfälligkeitsprüfung.

Das Projekt entsteht als Gruppen- bzw. Projektarbeit im Modul **Grundlagen Programmieren** im **BSc Wirtschaftsinformatik an der FHNW**. Die Umsetzung verwendet Python und eine einfache TXT-Datei (`bibliotheksdaten.txt`) zur dauerhaften Datenspeicherung.

**Projektstand:** Die Storys 1 bis 4 sind vollständig umgesetzt (Zeitraum- und Überfälligkeitslogik, Kategorieverwaltung, Medienverwaltung inkl. Löschen und Suche sowie Ausleih- und Rückgabeverwaltung).

## Analyse

### Problemstellung

Ohne eine zentrale Übersicht ist schwer nachvollziehbar, welche Medien im Bestand vorhanden sind, welche Kategorie sie haben, ob ein Medium aktuell verfügbar oder ausgeliehen ist und welche Rückgabefristen bereits überschritten wurden. Zudem sollen alle Bestands-, Kategorie- und Ausleihdaten nach dem Beenden des Programms erhalten bleiben.

### Szenario

Ein Bibliotheksmitarbeiter oder Benutzer verwaltet Kategorien (hinzufügen, anzeigen, löschen) und erfasst neue Medien mit ISBN/Medien-ID, Titel, Autor und Kategorie über ein Auswahlmenü. Nicht mehr benötigte, freie Medien können nach Sicherheitsabfrage gelöscht werden. Über eine Suchfunktion lassen sich Medien bereits anhand einzelner Buchstaben oder Teilbegriffe (z. B. `H` oder `Harry Potter`) auffinden. Medien können an Personen ausgeliehen werden (Standardfrist: 14 Tage), aktive Ausleihen sowie überfällige Medien werden getrennt vom Gesamtbestand angezeigt, und bei der Rückgabe erscheinen alle relevanten Buch- und Ausleihinformationen.

### Benutzerrollen

Es gibt eine fachliche Rolle: den **Bibliotheksverwalter / Benutzer**, der Medien, Kategorien und Ausleihen lokal verwaltet. Es bestehen keine getrennten Benutzerkonten, Anmeldungen oder Berechtigungsstufen.

## Hauptfunktionen

- Standard- und eigene Kategorien verwalten (hinzufügen, alphabetisch anzeigen, mit Löschschutz bei aktiver Verwendung nach Bestätigung löschen).
- Medien mit eindeutiger Medien-ID / ISBN, Titel, Autor und Kategorie (über nummeriertes Auswahlmenü) erfassen.
- Vorhandene, nicht ausgeliehene Medien nach Sicherheitsabfrage (`ja`/`nein`) aus dem Bestand löschen.
- Gesamtbestand aller Medien getrennt von den aktiven Ausleihen anzeigen.
- Medien nach Teilbegriffen in ISBN, Titel, Autor oder Kategorie durchsuchen (unabhängig von Gross-/Kleinschreibung, bereits ab einem Zeichen).
- Freie Medien an eine Person ausleihen; die Rückgabefrist wird automatisch auf 14 Tage ab Ausleihdatum berechnet.
- Ausgeliehene Medien zurücknehmen und detaillierte Rückgabeinformationen (ISBN, Titel, Autor, Kategorie, Ausleiher, Frist) anzeigen.
- Beim Programmstart sowie manuell im Menü alle überfälligen Ausleihen inklusive Verzugstagen prüfen.
- Kategorien, Medien und Ausleihen lokal in einer UTF-8-codierten TXT-Datei speichern und laden.

## User Stories

Die Zuordnung richtet sich nach den umgesetzten Programmmodulen (`story_01` bis `story_04`):

| Nr. | User Story | Tatsächlicher Funktionsumfang | Stand |
|---|---|---|---|
| 1 | Medienzeitraum & Fristen | Heutiges Datum ermitteln, Datumsformat `JJJJ-MM-TT` prüfen, Rückgabedatum (+14 Tage) berechnen und Überfälligkeit bestimmen. | Umgesetzt |
| 2 | Kategorien verwalten | Kategorien hinzufügen, alphabetisch auflisten und nach Bestätigung löschen. Schutz vor dem Löschen noch verwendeter Kategorien. | Umgesetzt |
| 3 | Medien verwalten | Medien erfassen (mit nummeriertem Kategoriemenü), anzeigen, nach Teiltext suchen und nicht ausgeliehene Medien nach Bestätigung löschen. | Umgesetzt |
| 4 | Ausleihen verwalten | Freie Medien ausleihen, aktive Ausleihen getrennt vom Bestand anzeigen, Rückgaben mit Detailausgabe durchführen und überfällige Medien prüfen. | Umgesetzt |

## Projektstruktur

Die Python-Dateien liegen gemeinsam im Projektordner:

```text
Bibliotheksverwaltung/
├── main.py
├── daten.py
├── story_01_medienzeitraum.py
├── story_02_Kategorien_verwalten.py
├── story_03_medien.py
├── story_04_ausleihen.py
├── bibliotheksdaten.txt   (wird beim ersten Speichern automatisch erzeugt)
└── README.md
```

Die lokale Datei `bibliotheksdaten.txt` wird beim ersten Speichervorgang automatisch im selben Verzeichnis wie `daten.py` angelegt. Existiert sie noch nicht, startet die Anwendung mit den vier Standardkategorien (`Buch`, `Zeitschrift`, `E-Book`, `Hoerbuch`).

## Architektur

Die Anwendung ist modular aufgebaut. `main.py` dient als Einstiegspunkt, lädt beim Start einmalig die Daten, prüft sofort auf überfällige Medien und steuert das Hauptmenü. Alle Fachfunktionen greifen auf dieselbe zentrale Datenstruktur (`daten`-Dictionary) zu und speichern Änderungen über `daten.py`.

| Datei | Aufgabe, Verantwortung und Zusammenarbeit |
|---|---|
| `main.py` | Einstiegspunkt der Anwendung. Lädt die Daten über `daten.laden()`, zeigt das heutige Datum und überfällige Medien an und steuert die Hauptmenü-Schleife (`0` bis `9`). |
| `daten.py` | Verwaltet den Speicherpfad `bibliotheksdaten.txt` via `pathlib.Path`. `laden()` liest `KATEGORIE`, `MEDIUM` und `AUSLEIHE` ein (oder setzt Standardkategorien); `speichern()` schreibt den aktuellen Gesamtzustand in die TXT-Datei. |
| `story_01_medienzeitraum.py` | Enthält Zeit- und Fristlogik (`AUSLEIHDAUER_TAGE = 14`, `DATUMSFORMAT = "%Y-%m-%d"`): `datum_heute_str()`, `ist_gueltiges_datum()`, `datum_eingeben()`, `berechne_rueckgabedatum()` und `ist_ueberfaellig()`. |
| `story_02_Kategorien_verwalten.py` | Stellt das Untermenü `kategorien_verwalten()` sowie `kategorie_hinzufuegen()`, `kategorie_loeschen()`, `kategorien_anzeigen()`, `kategorie_finden()` und `kategorie_wird_verwendet()` bereit. |
| `story_03_medien.py` | Enthält die Bestandsverwaltung: `text_eingeben()`, `kategorie_waehlen()` (nummeriertes Auswahlmenü), `ist_ausgeliehen()`, `medium_erfassen()`, `medium_loeschen()`, `medien_anzeigen()` und `medium_suchen()`. |
| `story_04_ausleihen.py` | Enthält die Ausleihverwaltung: `ausleihen_anzeigen()`, `ausleihe_erfassen()`, `medium_zurueckgeben()` und `ueberfaellige_medien_anzeigen()`. Nutzt Hilfsfunktionen aus `story_01_medienzeitraum.py` und `story_03_medien.py`. |
| `README.md` | Dokumentiert Zweck, Nutzung, Struktur, Datenhaltung und Einschränkungen des Projekts. |

## Technologien

| Technologie | Verwendung |
|---|---|
| Python | Konsoleneingaben, Funktionen, Entscheidungen, Schleifen und Modulstruktur. |
| Python-Standardbibliothek `datetime` | Datumsvalidierung (`strptime`), Berechnung der 14-Tage-Frist (`timedelta`) und Überfälligkeitsprüfung. |
| Python-Standardbibliothek `pathlib` | Plattformunabhängiger Speicherpfad relativ zu `daten.py`. |
| TXT mit UTF-8 | Lokale Datenhaltung mit Pipe-Trennzeichen (`|`). |
| Dictionaries, Listen und Sets | Medienbestand (`dict`), aktive Ausleihen (`list`) und eindeutige Kategorien (`set`). |

Die Anwendung benötigt keine externen Python-Pakete.

## Datenhaltung

### Gemeinsame Programmdaten

| Schlüssel | Typ | Inhalt |
|---|---|---|
| `medien` | `dict` | Schlüssel ist die `medien_id` (ISBN); Wert ist ein Dictionary mit `titel`, `autor` und `kategorie`. |
| `ausleihen` | `list` | Liste von Dictionaries mit `medien_id`, `ausleiher`, `ausleihdatum` und `rueckgabedatum`. |
| `kategorien` | `set` | Eindeutige Kategorienamen (Startwerte: `Buch`, `Zeitschrift`, `E-Book`, `Hoerbuch`). |

### Eingabeprüfung

- **Textfelder & ISBN:** Dürfen nicht leer sein und das Trennzeichen `|` nicht enthalten, da dieses in der TXT-Datei als Feldtrenner dient.
- **Eindeutige ISBN:** Beim Erfassen eines Mediums wird geprüft, ob die Medien-ID / ISBN bereits existiert.
- **Kategorieauswahl:** Erfolgt beim Erfassen eines Mediums über ein nummeriertes Auswahlmenü (`1` bis `n`, `0` zum Abbrechen).
- **Datumsformat:** `JJJJ-MM-TT` (z. B. `2026-12-06`). Leere Eingabe (`Enter`) übernimmt automatisch das heutige Datum; ein Ausleihdatum in der Zukunft wird abgelehnt.
- **Löschschutz:** Kategorien können nicht gelöscht werden, solange mindestens ein Medium diese Kategorie nutzt. Medien können nicht gelöscht werden, solange sie ausgeliehen sind. Beide Löschvorgänge verlangen eine explizite Bestätigung (`ja`/`nein`).

### Speicherdatei

Das Programm speichert alle Daten in **`bibliotheksdaten.txt`** neben `daten.py`. Jede Zeile beginnt mit einem Datensatztyp, getrennt durch `|`:

| Datensatztyp | Gespeicherte Felder nach dem Typ | Beispiel |
|---|---|---|
| `KATEGORIE` | Name der Kategorie | `KATEGORIE\|Buch` |
| `MEDIUM` | ISBN, Titel, Autor, Kategorie | `MEDIUM\|978-3551557414\|Harry Potter\|J. K. Rowling\|Buch` |
| `AUSLEIHE` | ISBN, Ausleiher, Ausleihdatum, Rückgabedatum | `AUSLEIHE\|978-3551557414\|Max Muster\|2026-12-06\|2026-12-20` |

Jede Änderung (Kategorie hinzufügen/löschen, Medium erfassen/löschen, Medium ausleihen/zurückgeben) wird unmittelbar gespeichert.

## Programmstart

Voraussetzung ist eine installierte **Python-3-Umgebung** (empfohlen: Python 3.10 oder neuer).

1. Das Terminal im Projektordner öffnen, in dem `main.py` liegt.
2. Das Programm starten:

   **macOS / Linux:**

   ```bash
   python3 main.py
   ```

   **Windows:**

   ```powershell
   py main.py
   ```

3. Beim Start zeigt das System das heutige Datum sowie allfällige überfällige Ausleihen an und öffnet anschliessend das Hauptmenü.

### Hauptmenü

| Auswahl | Aktion |
|---|---|
| 1 | Neues Medium erfassen (inkl. nummeriertem Kategoriemenü). |
| 2 | Vorhandenes, verfügbares Medium nach Bestätigung löschen. |
| 3 | Alle Medien im Bestand mit Verfügbarkeitsstatus anzeigen. |
| 4 | Alle aktiven Ausleihen getrennt vom Bestand anzeigen. |
| 5 | Medien nach Suchbegriff (ISBN, Titel, Autor, Kategorie) durchsuchen. |
| 6 | Freies Medium ausleihen (14 Tage Frist). |
| 7 | Ausgeliehenes Medium zurückgeben (mit Detailübersicht). |
| 8 | Überfällige Ausleihen manuell prüfen. |
| 9 | Kategorien verwalten (Untermenü: 1 Hinzufügen, 2 Löschen, 3 Anzeigen, 4 Zurück). |
| 0 | Anwendung beenden. |

## Bekannte Einschränkungen

- **Einzelexemplare pro ISBN:** Die `medien_id` / ISBN dient als eindeutiger Schlüssel im Dictionary `medien`. Mehrere physische Exemplare desselben Buchs benötigen daher eigene Medien-IDs (z. B. `978-3551557414-1` und `978-3551557414-2`).
- **Feste Standard-Ausleihdauer:** Die Ausleihfrist beträgt standardmässig 14 Tage (`AUSLEIHDAUER_TAGE = 14`) und wird beim Ausleihen nicht individuell pro Vorgang abgefragt.
- **Keine nachträgliche Bearbeitung von Medien:** Titel, Autor oder Kategorie eines bestehenden Mediums können derzeit nicht direkt editiert werden; stattdessen muss das Medium gelöscht und neu erfasst werden.
- **Keine Ausleihhistorie:** Nach der Rückgabe wird der Eintrag aus `ausleihen` entfernt; abgeschlossene Ausleihen werden nicht in einem separaten Archiv gespeichert.
- **Keine Benutzerverwaltung:** Ausleiher werden als Freitext erfasst, es existiert keine eigene Leserdatenbank.

## Fazit

Die Bibliotheksverwaltung deckt den gesamten Kernablauf einer kleinen Bibliothek in einer übersichtlichen, modular aufgebauten Python-Konsolenanwendung ab. Durch die klare Trennung von Zeitlogik, Kategorien, Medienbestand und Ausleihen sowie die dauerhafte Speicherung in `bibliotheksdaten.txt` ist das Programm leicht verständlich, erweiterbar und im Alltag direkt einsetzbar.
