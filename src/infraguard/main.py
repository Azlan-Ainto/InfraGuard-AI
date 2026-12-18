"""Server anlegen und auflisten. Die Demo arbeitet ausschließlich im Speicher."""

import re
import sqlite3
from contextlib import closing
from ipaddress import ip_address

SCHEMA = """
CREATE TABLE servers (
    id INTEGER PRIMARY KEY,
    hostname TEXT NOT NULL UNIQUE,
    ip_address TEXT NOT NULL UNIQUE,
    operating_system TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'unknown',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_seen_at TEXT
)
"""
SAMPLE = (
    ("web-demo-01", "192.0.2.10", "Ubuntu 24.04 LTS"),
    ("db-demo-01", "192.0.2.20", "Debian 13"),
)


def inventory() -> sqlite3.Connection:
    database = sqlite3.connect(":memory:")
    database.execute(SCHEMA)
    return database


def add_server(db: sqlite3.Connection, host: str, address: str, system: str) -> int:
    """Einzelnen Hostnamen, IP und System prüfen, dann atomar eintragen."""
    host, system = host.strip().lower(), system.strip()
    if not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", host):
        raise ValueError("Bitte einen einfachen Hostnamen ohne Punkte eingeben.")
    try:
        ip = str(ip_address(address.strip()))
    except ValueError as exc:
        raise ValueError("Bitte eine gültige IPv4- oder IPv6-Adresse eingeben.") from exc
    if not system:
        raise ValueError("Bitte das Betriebssystem ergänzen.")
    try:
        with db:
            row = db.execute(
                """INSERT INTO servers (hostname, ip_address, operating_system)
                   VALUES (?, ?, ?) RETURNING id""",
                (host, ip, system),
            ).fetchone()
        return row[0]
    except sqlite3.IntegrityError as exc:
        raise ValueError("Hostname oder IP-Adresse ist bereits vergeben.") from exc


def servers(db: sqlite3.Connection) -> list[tuple]:
    return db.execute(
        """SELECT id, hostname, ip_address, operating_system, status
           FROM servers ORDER BY id"""
    ).fetchall()


def main() -> None:
    with closing(inventory()) as db:
        for record in SAMPLE:
            add_server(db, *record)
        entries = servers(db)
        print("InfraGuard AI | Lokale Serverübersicht")
        for record in entries:
            print("  |  ".join(map(str, record)))
        print(f"Anzahl der Server: {len(entries)}")


if __name__ == "__main__":
    main()
