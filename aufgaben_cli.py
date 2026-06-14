"""
Aufgabenverwaltung (To-do-Liste)
================================
Ein kleines Kommandozeilen-Programm, das Aufgaben in einer SQLite-Datenbank
speichert. Die Aufgaben bleiben auch nach dem Schließen erhalten.

Starten:  python3 aufgaben_cli.py
"""

import sqlite3
import os

# Die Datenbank-Datei liegt im selben Ordner wie dieses Skript.
DB_PFAD = os.path.join(os.path.dirname(__file__), "aufgaben.db")


def verbinde():
    """Verbindet mit der Datenbank und legt die Tabelle an, falls es sie noch nicht gibt."""
    conn = sqlite3.connect(DB_PFAD)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS aufgaben (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            text      TEXT NOT NULL,
            erledigt  INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    return conn


def aufgabe_hinzufuegen(text):
    """Speichert eine neue Aufgabe."""
    with verbinde() as conn:
        conn.execute("INSERT INTO aufgaben (text) VALUES (?)", (text,))
    print(f"  Hinzugefügt: {text}")


def aufgaben_anzeigen():
    """Liest alle Aufgaben aus der Datenbank und zeigt sie an."""
    with verbinde() as conn:
        zeilen = conn.execute("SELECT id, text, erledigt FROM aufgaben ORDER BY id").fetchall()

    if not zeilen:
        print("  Keine Aufgaben vorhanden.")
        return

    print("\n  Deine Aufgaben:")
    for aufgabe_id, text, erledigt in zeilen:
        haken = "[x]" if erledigt else "[ ]"
        print(f"   {aufgabe_id:>2}. {haken} {text}")


def aufgabe_erledigen(aufgabe_id):
    """Markiert eine Aufgabe als erledigt."""
    with verbinde() as conn:
        conn.execute("UPDATE aufgaben SET erledigt = 1 WHERE id = ?", (aufgabe_id,))
    print(f"  Aufgabe {aufgabe_id} als erledigt markiert.")


def aufgabe_loeschen(aufgabe_id):
    """Löscht eine Aufgabe."""
    with verbinde() as conn:
        conn.execute("DELETE FROM aufgaben WHERE id = ?", (aufgabe_id,))
    print(f"  Aufgabe {aufgabe_id} gelöscht.")


def frage_nach_zahl(text):
    """Fragt nach einer Zahl und fängt Fehleingaben sauber ab."""
    eingabe = input(text).strip()
    if not eingabe.isdigit():
        print("  Bitte eine gültige Zahl eingeben.")
        return None
    return int(eingabe)


def menue():
    """Die Hauptschleife: zeigt das Menü und reagiert auf die Auswahl."""
    print("=== Aufgabenverwaltung ===")
    while True:
        print("\n  1) Aufgabe hinzufügen")
        print("  2) Aufgaben anzeigen")
        print("  3) Aufgabe als erledigt markieren")
        print("  4) Aufgabe löschen")
        print("  5) Beenden")

        auswahl = input("  Auswahl: ").strip()

        if auswahl == "1":
            text = input("  Neue Aufgabe: ").strip()
            if text:
                aufgabe_hinzufuegen(text)
            else:
                print("  Leere Aufgabe wird nicht gespeichert.")
        elif auswahl == "2":
            aufgaben_anzeigen()
        elif auswahl == "3":
            aufgaben_anzeigen()
            nummer = frage_nach_zahl("  Welche Aufgabe ist erledigt? (Nummer): ")
            if nummer is not None:
                aufgabe_erledigen(nummer)
        elif auswahl == "4":
            aufgaben_anzeigen()
            nummer = frage_nach_zahl("  Welche Aufgabe löschen? (Nummer): ")
            if nummer is not None:
                aufgabe_loeschen(nummer)
        elif auswahl == "5":
            print("  Bis bald!")
            break
        else:
            print("  Ungültige Auswahl, bitte 1 bis 5 eingeben.")


if __name__ == "__main__":
    menue()
