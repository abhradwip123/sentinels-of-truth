FACTS_TABLE = """
CREATE TABLE IF NOT EXISTS verified_facts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    claim TEXT NOT NULL UNIQUE,

    verification_status TEXT NOT NULL,

    confidence REAL NOT NULL,

    reasoning TEXT,

    sources TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""