# InfraGuard AI

**Serverinventar mit Python und SQL** · Lernprojekt von Azlan Ainto

Welche Server sind erfasst, welche Betriebssysteme laufen darauf und welche Angaben fehlen noch? InfraGuard AI zeigt den Weg vom ersten Datenbankeintrag bis zur sortierten Serverliste. Die lokale Demo startet mit zwei fiktiven Rechnern. Alle Daten liegen im Arbeitsspeicher und verfallen beim Schließen.

![Serverinventar mit zwei Demo-Servern und einem Formular für einen neuen Eintrag](docs/inventar.png)

## In einer Minute ausprobieren

Im Projektordner genügen für die Konsole Python ab 3.11 und SQLite ab 3.35. Der erste Befehl erzeugt zwei Datensätze, liest beide wieder aus und zeigt die Anzahl an. Der zweite startet vier Tests.

```bash
python src/infraguard/main.py
python -m unittest discover -s tests -v
```

Die optionale Desktopansicht verwendet PySide6. In einer aktivierten virtuellen Python-Umgebung lässt sie sich so starten.

```bash
python -m pip install "PySide6>=6.8,<7"
python desktop.py
```

Tragen Sie `app-demo-01`, `192.0.2.30` und `Debian 13` ein. Die dritte Zeile erscheint nach dem Klick auf **Eintragen**. Versuchen Sie anschließend, denselben Namen mit einer anderen Adresse anzulegen. Die Anwendung weist das Duplikat zurück und behält die drei bisherigen Einträge.

![Der dritte Eintrag erscheint nach dem Speichern in der Serverübersicht](docs/eintrag.png)

## Vom AWS-Lernprojekt zur lokalen Demo

In meiner Lernumgebung auf AWS EC2 habe ich Ubuntu eingerichtet, die SSH-Anmeldung auf Schlüssel beschränkt, Docker installiert und PostgreSQL mit getrennten Rollen für Anwendung und Administration eingerichtet. Mit Python habe ich einen Testserver erfasst und die aktualisierte Liste ausgelesen.

Diese öffentliche Fassung bildet den Ablauf mit Beispieldaten in SQLite nach. Die Desktopansicht, die Tests und die lokale Umsetzung wurden für das Portfolio mit KI-Unterstützung ergänzt. Die Demo benötigt keinen Zugriff auf AWS. Sie führt keine Netzwerkabfragen durch.

| Entscheidung | Wirkung |
| --- | --- |
| [Parametrisiertes INSERT](src/infraguard/main.py) | Eingaben werden als Werte an die Datenbank übergeben. Die erzeugte ID kommt direkt aus dem Einfügevorgang. |
| Normalisierte Hostnamen und IP-Adressen | Die Datenbank weist doppelte Namen und Adressen auch bei unterschiedlicher Schreibweise zurück. |
| Status `unknown` | Ein Inventareintrag belegt noch keine Erreichbarkeit. Ohne Messung bleibt der Status offen. |
| [PostgreSQL-Beispiel](postgresql.sql) | Eine temporäre Tabelle veranschaulicht denselben Ablauf in einer separaten Testsitzung. Das Skript endet mit einem Rollback. |

## Weiterentwicklung

Die [Tests](tests/test_inventory.py) prüfen Anlegen und Auslesen, Duplikate, ungültige Felder sowie IPv6 und Apostrophe. Als Nächstes sollen sich Änderungen an bestehenden Einträgen nachvollziehen lassen. Verfügbarkeitsmessungen und KI-Auswertungen sind mögliche spätere Schritte.

[Quellcode der Desktopansicht](desktop.py) · [MedFlow – weiteres Projekt in C#](https://github.com/Azlan-Ainto/MedFlow)
