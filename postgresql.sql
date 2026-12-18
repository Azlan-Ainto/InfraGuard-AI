-- Referenz für eine separate PostgreSQL-Testsitzung.
-- Die Demo legt die Tabelle nur für diese Sitzung an.
BEGIN;
CREATE TEMPORARY TABLE servers (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    hostname text NOT NULL UNIQUE,
    ip_address inet NOT NULL UNIQUE,
    operating_system text NOT NULL,
    status text NOT NULL DEFAULT 'unknown',
    created_at timestamptz NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_seen_at timestamptz
);

PREPARE register_demo_host(text, inet, text) AS
    INSERT INTO servers (hostname, ip_address, operating_system)
    VALUES ($1, $2, $3) RETURNING id;

EXECUTE register_demo_host('web-demo-01', '192.0.2.10', 'Ubuntu 24.04 LTS');
EXECUTE register_demo_host('db-demo-01', '192.0.2.20', 'Debian 13');
SELECT id, hostname, ip_address, operating_system, status
FROM servers ORDER BY id;
DEALLOCATE register_demo_host;
ROLLBACK;
