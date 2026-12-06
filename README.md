# Medienverwaltung
# Bibliotheksverwaltung

## Kurzbeschreibung

Die Bibliotheksverwaltung ist eine lokale Kommandozeilenanwendung zur Verwaltung eines Medienbestands (Bücher, Zeitschriften, E-Books, Hörbücher), von Kategorien sowie von Ausleihen und Rückgaben inklusive Überfälligkeitsprüfung.

Das Projekt entsteht als Einzelarbeit im Modul **Grundlagen Programmieren** im **BSc Wirtschaftsinformatik an der FHNW**. Die Umsetzung verwendet Python und eine strukturierte JSON-Datei (`bibliotheksdaten.json`) zur dauerhaften Datenspeicherung.

**Projektstand:** Die Storys 1 bis 4 sind vollständig umgesetzt (Zeitraum- und Überfälligkeitslogik, Kategorieverwaltung, Medienverwaltung inkl. Bearbeiten, Löschen und Suche sowie Ausleih- und Rückgabeverwaltung).

## Motivation

In einer kleinen Bibliothek oder einer privaten Mediensammlung geht ohne zentrale Übersicht schnell verloren, welche Medien im Bestand vorhanden sind, welcher Kategorie sie angehören, ob ein Exemplar aktuell verfügbar oder ausgeliehen ist und welche Rückgabefristen bereits überschritten wurden. Ziel des Projekts war es, eine praxisnahe, leicht verständliche und modular aufgebaute Konsolenanwendung zu entwickeln, die diese Arbeitsabläufe zuverlässig abbildet und alle Daten dauerhaft speichert.

## Analyse

### Problemstellung

Ohne strukturierte Datenhaltung müssen Bestandslisten, Ausleihen und Fristen manuell nachgeführt werden, was zu unübersichtlichen Listen, doppelten Einträgen oder übersehenen Rückgabefristen führt. Zudem sollen sämtliche Änderungen nach dem Beenden des Programms erhalten bleiben.

### Szenario

Ein Bibliotheksverwalter oder Benutzer verwaltet Kategorien (hinzufügen, anzeigen, löschen) und erfasst neue Medien mit ISBN/Medien-ID, Titel, Autor und Kategorie über ein nummeriertes Auswahlmenü. Bestehende Medien können nachträglich bearbeitet und nicht mehr benötigte, freie Medien nach Sicherheitsabfrage gelöscht werden. Über eine Suchfunktion lassen sich Medien bereits anhand einzelner Buchstaben oder Teilbegriffe (z. B. `H` oder `Harry Potter`) auffinden. Freie Medien können an Personen ausgeliehen werden (Standardfrist: 14 Tage), aktive Ausleihen sowie überfällige Medien werden getrennt vom Gesamtbestand angezeigt, und bei der Rückgabe erscheinen alle relevanten Buch- und Ausleihinformationen.

### Benutzerrollen

Es gibt eine fachliche Rolle: den **Bibliotheksverwalter / Benutzer**, der Medien, Kategorien und Ausleihen lokal verwaltet. Es bestehen keine getrennten Benutzerkonten, Anmeldungen oder Berechtigungsstufen.

## Funktionalität

* Standard- und eigene Kategorien verwalten (hinzufügen, alphabetisch anzeigen, mit Löschschutz bei aktiver Verwendung nach Bestätigung löschen).
* Medien mit eindeutiger Medien-ID / ISBN, Titel, Autor und Kategorie (über nummeriertes Auswahlmenü) erfassen.
* Bestehende Medien nachträglich bearbeiten (Titel, Autor und Kategorie aktualisieren; leere Eingabe behält den bisherigen Wert).
* Vorhandene, nicht ausgeliehene Medien nach Sicherheitsabfrage (`ja`/`nein`) aus dem Bestand löschen.
* Gesamtbestand aller Medien getrennt von den aktiven Ausleihen anzeigen.
* Medien nach Teilbegriffen in ISBN, Titel, Autor oder Kategorie durchsuchen (unabhängig von Gross-/Kleinschreibung, bereits ab einem Zeichen).
* Freie Medien an eine Person ausleihen; die Rückgabefrist wird automatisch auf 14 Tage ab Ausleihdatum berechnet.
* Ausgeliehene Medien zurücknehmen und detaillierte Rückgabeinformationen (ISBN, Titel, Autor, Kategorie, Ausleiher, Frist) anzeigen.
* Beim Programmstart sowie manuell im Menü alle überfälligen Ausleihen inklusive Verzugstagen prüfen.
* Kategorien, Medien und Ausleihen lokal in einer UTF-8-codierten JSON-Datei (`bibliotheksdaten.json`) speichern und laden.

## User Stories

Die Zuordnung richtet sich nach den umgesetzten Programmmodulen (`story_01` bis `story_04`):

| Nr. | User Story | Beschreibung & Umsetzung | Stand |
| --- | --- | --- | --- |
| 1 | Medienzeitraum & Fristen | Als Bibliotheksverwalter möchte ich das heutige Datum ermitteln, Datumsangaben im Format `JJJJ-MM-TT` prüfen, Rückgabefristen (+14 Tage) automatisch berechnen und überfällige Ausleihen erkennen. | Umgesetzt |
| 2 | Kategorien verwalten | Als Bibliotheksverwalter möchte ich Kategorien hinzufügen, alphabetisch anzeigen und nach Bestätigung löschen können, wobei noch verwendete Kategorien vor dem Löschen geschützt sind. | Umgesetzt |
| 3 | Medien verwalten | Als Bibliotheksverwalter möchte ich Medien mit eindeutiger ISBN und Kategorieauswahl erfassen, bearbeiten, mit Verfügbarkeitsstatus anzeigen, nach Teiltext durchsuchen und nicht ausgeliehene Medien löschen. | Umgesetzt |
| 4 | Ausleihen verwalten | Als Bibliotheksverwalter möchte ich freie Medien ausleihen, aktive Ausleihen getrennt vom Bestand anzeigen, Rückgaben mit Detailübersicht durchführen und überfällige Medien prüfen. | Umgesetzt |

## Projektmanagement und Herausforderungen

Das Projekt wurde als Einzelarbeit schrittweise entlang der vier User Stories geplant, programmiert und nach jedem Entwicklungsschritt direkt im Terminal getestet.

* **Umstellung von Textdatei auf JSON (`daten.py`):** Ursprünglich war eine einfache Textdatei geplant; durch die Umstellung auf eine strukturierte JSON-Datei (`bibliotheksdaten.json`) konnten verschachtelte Daten (`medien`, `ausleihen`, `kategorien`) sauber abgebildet und Sonderzeichen problemlos gespeichert werden. Zusätzlich wurde eine Fehlerbehandlung für fehlende oder beschädigte Dateien ergänzt.
* **Trennung von Bestand, Kategorien und Ausleihen:** Durch die Aufteilung in klar abgegrenzte Module (`story_01` bis `story_04`) und Prüf-Hilfsfunktionen (`ist_ausgeliehen`, `kategorie_wird_verwendet`) wird verhindert, dass ausgeliehene Medien oder aktiv genutzte Kategorien versehentlich gelöscht werden.
* **Konsolenbedienung & Übersicht:** Bei schnellen Menüdurchläufen scrollen Ausgaben im Terminal rasch nach oben. Klare Abschnittsüberschriften, Statusanzeigen (`verfuegbar` / `ausgeliehen`) und eine vorbereitete `bibliotheksdaten.json` mit Demodaten sorgen für eine übersichtliche Bedienung und Vorführung.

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
├── bibliotheksdaten.json
└── README.md
```

Die lokale Datei `bibliotheksdaten.json` enthält vorbereitete Demodaten und wird bei jeder Änderung automatisch aktualisiert. Existiert sie noch nicht, startet die Anwendung mit den vier Standardkategorien (`Buch`, `Zeitschrift`, `E-Book`, `Hoerbuch`).

## Architektur

Die Anwendung ist modular aufgebaut. `main.py` dient als Einstiegspunkt, lädt beim Start einmalig die Daten, prüft sofort auf überfällige Medien und steuert das Hauptmenü. Alle Fachfunktionen greifen auf dieselbe zentrale Datenstruktur (`daten`-Dictionary) zu und speichern Änderungen über `daten.py`.

| Datei | Aufgabe, Verantwortung und Zusammenarbeit |
| --- | --- |
| `main.py` | Einstiegspunkt der Anwendung. Lädt die Daten über `daten.laden()`, zeigt das heutige Datum und überfällige Medien an und steuert die Hauptmenü-Schleife (`0` bis `10`). |
| `daten.py` | Verwaltet den Speicherpfad `bibliotheksdaten.json` via `pathlib.Path` und `json`. `laden()` liest `kategorien`, `medien` und `ausleihen` aus der JSON-Datei (oder setzt Standardkategorien); `speichern()` serialisiert den Gesamtzustand formatiert in JSON. |
| `story_01_medienzeitraum.py` | Enthält Zeit- und Fristlogik (`AUSLEIHDAUER_TAGE = 14`, `DATUMSFORMAT = "%Y-%m-%d"`): `datum_heute_str()`, `ist_gueltiges_datum()`, `datum_eingeben()`, `berechne_rueckgabedatum()` und `ist_ueberfaellig()`. |
| `story_02_Kategorien_verwalten.py` | Stellt das Untermenü `kategorien_verwalten()` sowie `kategorie_hinzufuegen()`, `kategorie_loeschen()`, `kategorien_anzeigen()`, `kategorie_finden()` und `kategorie_wird_verwendet()` bereit. |
| `story_03_medien.py` | Enthält die Bestandsverwaltung: `text_eingeben()`, `kategorie_waehlen()` (nummeriertes Auswahlmenü), `ist_ausgeliehen()`, `medium_erfassen()`, `medium_bearbeiten()`, `medium_loeschen()`, `medien_anzeigen()` und `medium_suchen()`. |
| `story_04_ausleihen.py` | Enthält die Ausleihverwaltung: `ausleihen_anzeigen()`, `ausleihe_erfassen()`, `medium_zurueckgeben()` und `ueberfaellige_medien_anzeigen()`. Nutzt Hilfsfunktionen aus `story_01_medienzeitraum.py` und `story_03_medien.py`. |
| `README.md` | Dokumentiert Motivation, User Stories, Funktionalität, Projektmanagement, Architektur und Bedienung des Projekts. |

## Technologien

| Technologie | Verwendung |
| --- | --- |
| Python | Konsoleneingaben, Funktionen, Entscheidungen, Schleifen und Modulstruktur. |
| Python-Standardbibliothek `json` | Strukturierte Serialisierung und Deserialisierung der Bibliotheksdaten (`json.dump` / `json.load`). |
| Python-Standardbibliothek `datetime` | Datumsvalidierung (`strptime`), Berechnung der 14-Tage-Frist (`timedelta`) und Überfälligkeitsprüfung. |
| Python-Standardbibliothek `pathlib` | Plattformunabhängiger Speicherpfad relativ zu `daten.py`. |
| Dictionaries, Listen und Sets | Medienbestand (`dict`), aktive Ausleihen (`list`) und eindeutige Kategorien (`set`). |

Die Anwendung benötigt keine externen Python-Pakete.

## Datenhaltung

### Gemeinsame Programmdaten

| Schlüssel | Typ | Inhalt |
| --- | --- | --- |
| `medien` | `dict` | Schlüssel ist die `medien_id` (ISBN); Wert ist ein Dictionary mit `titel`, `autor` und `kategorie`. |
| `ausleihen` | `list` | Liste von Dictionaries mit `medien_id`, `ausleiher`, `ausleihdatum` und `rueckgabedatum`. |
| `kategorien` | `set` | Eindeutige Kategorienamen (Startwerte: `Buch`, `Zeitschrift`, `E-Book`, `Hoerbuch`). |

### Eingabeprüfung

* **Textfelder & ISBN:** Dürfen beim Neuerfassen nicht leer sein. Durch die Speicherung als JSON sind sämtliche Sonderzeichen problemlos möglich.
* **Eindeutige ISBN:** Beim Erfassen eines Mediums wird geprüft, ob die Medien-ID / ISBN bereits existiert.
* **Kategorieauswahl:** Erfolgt beim Erfassen und Bearbeiten eines Mediums über ein nummeriertes Auswahlmenü (`1` bis `n`, `0` zum Abbrechen).
* **Bearbeiten mit Beibehalten:** Beim Bearbeiten eines Mediums übernimmt das Drücken von `Enter` den bisherigen Titel bzw. Autor ohne Änderung.
* **Datumsformat:** `JJJJ-MM-TT` (z. B. `2026-12-06`). Leere Eingabe (`Enter`) übernimmt automatisch das heutige Datum; ein Ausleihdatum in der Zukunft wird abgelehnt.
* **Löschschutz:** Kategorien können nicht gelöscht werden, solange mindestens ein Medium diese Kategorie nutzt. Medien können nicht gelöscht werden, solange sie ausgeliehen sind. Beide Löschvorgänge verlangen eine explizite Bestätigung (`ja`/`nein`).

### Speicherdatei

Das Programm speichert alle Daten formatiert in **`bibliotheksdaten.json`** neben `daten.py`:

```json
{
    "kategorien": [
        "Buch",
        "E-Book",
        "Hoerbuch",
        "Zeitschrift"
    ],
    "medien": {
        "978-3551557414": {
            "titel": "Harry Potter und der Stein der Weisen",
            "autor": "J. K. Rowling",
            "kategorie": "Buch"
        }
    },
    "ausleihen": [
        {
            "medien_id": "978-3551557414",
            "ausleiher": "Max Muster",
            "ausleihdatum": "2026-12-06",
            "rueckgabedatum": "2026-12-20"
        }
    ]
}
```

Jede Änderung (Kategorie hinzufügen/löschen, Medium erfassen/bearbeiten/löschen, Medium ausleihen/zurückgeben) wird unmittelbar in `bibliotheksdaten.json` gespeichert.

## Programmstart und Demo-Ablauf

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

3. Beim Start zeigt das System das heutige Datum sowie allfällige überfällige Ausleihen an und öffnet anschliessend das Hauptmenü. Dank der enthaltenen Demodaten in `bibliotheksdaten.json` können alle Funktionen direkt vorgeführt werden (z. B. Option `4` für den Medienbestand, `6` für die Suche, `7` für eine neue Ausleihe, `5` für aktive Ausleihen und `8` für die Rückgabe).

### Hauptmenü

| Auswahl | Aktion |
| --- | --- |
| 1 | Neues Medium erfassen (inkl. nummeriertem Kategoriemenü). |
| 2 | Bestehendes Medium bearbeiten (Titel, Autor, Kategorie). |
| 3 | Vorhandenes, verfügbares Medium nach Bestätigung löschen. |
| 4 | Alle Medien im Bestand mit Verfügbarkeitsstatus anzeigen. |
| 5 | Alle aktiven Ausleihen getrennt vom Bestand anzeigen. |
| 6 | Medien nach Suchbegriff (ISBN, Titel, Autor, Kategorie) durchsuchen. |
| 7 | Freies Medium ausleihen (14 Tage Frist). |
| 8 | Ausgeliehenes Medium zurückgeben (mit Detailübersicht). |
| 9 | Überfällige Ausleihen manuell prüfen. |
| 10 | Kategorien verwalten (Untermenü: 1 Hinzufügen, 2 Löschen, 3 Anzeigen, 4 Zurück). |
| 0 | Anwendung beenden. |

## Projektumsetzung

Alle Module (`main.py`, `daten.py`, `story_01_medienzeitraum.py`, `story_02_Kategorien_verwalten.py`, `story_03_medien.py`, `story_04_ausleihen.py`), die JSON-Datenhaltung sowie die Dokumentation (`README.md`) wurden vollständig in Eigenarbeit konzipiert, programmiert und getestet.

## Bekannte Einschränkungen

* **Einzelexemplare pro ISBN:** Die `medien_id` / ISBN dient als eindeutiger Schlüssel im Dictionary `medien`. Mehrere physische Exemplare desselben Buchs benötigen daher eigene Medien-IDs (z. B. `978-3551557414-1` und `978-3551557414-2`).
* **Feste Standard-Ausleihdauer:** Die Ausleihfrist beträgt standardmässig 14 Tage (`AUSLEIHDAUER_TAGE = 14`) und wird beim Ausleihen nicht individuell pro Vorgang abgefragt.
* **Keine Ausleihhistorie:** Nach der Rückgabe wird der Eintrag aus `ausleihen` entfernt; abgeschlossene Ausleihen werden nicht in einem separaten Archiv gespeichert.
* **Keine Benutzerverwaltung:** Ausleiher werden als Freitext erfasst, es existiert keine eigene Leserdatenbank.

## Fazit

Die Bibliotheksverwaltung deckt den gesamten Kernablauf einer kleinen Bibliothek in einer übersichtlichen, modular aufgebauten Python-Konsolenanwendung ab. Durch die klare Trennung von Zeitlogik, Kategorien, Medienbestand und Ausleihen sowie die dauerhafte Speicherung in `bibliotheksdaten.json` ist das Programm leicht verständlich, erweiterbar und im Alltag direkt einsetzbar.
