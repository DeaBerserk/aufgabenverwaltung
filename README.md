# Aufgabenverwaltung (To-do-Liste mit Datenbank)

Ein kleines Kommandozeilen-Programm in Python, das Aufgaben in einer SQLite-Datenbank
speichert. Die Aufgaben bleiben auch nach dem Schließen erhalten.

## Was es kann
- Aufgaben hinzufügen
- alle Aufgaben anzeigen, offen oder erledigt
- Aufgaben als erledigt markieren
- Aufgaben löschen

## Starten
```bash
python3 aufgaben_cli.py
```
Beim ersten Start wird automatisch die Datei `aufgaben.db` angelegt, das ist die Datenbank.

## Was dahintersteckt
- die vier Grundoperationen einer Datenbank: anlegen, lesen, ändern, löschen
- parametrisierte SQL-Abfragen, die vor SQL-Injection schützen
- eine saubere Behandlung von Fehleingaben

## Was ich noch ergänzen möchte
- Aufgaben mit Fälligkeitsdatum und Priorität
- eine Suchfunktion
- die Liste in eine Datei exportieren
