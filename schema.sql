PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS cases (

    id TEXT PRIMARY KEY,

    case_number TEXT,

    title TEXT NOT NULL,

    description TEXT,

    status TEXT,

    created_at TEXT,

    updated_at TEXT,

    metadata TEXT

);

CREATE TABLE IF NOT EXISTS entities (

    id TEXT PRIMARY KEY,

    case_id TEXT NOT NULL,

    name TEXT,

    entity_type TEXT,

    metadata TEXT,

    FOREIGN KEY(case_id) REFERENCES cases(id) ON DELETE CASCADE

);

CREATE TABLE IF NOT EXISTS events (

    id TEXT PRIMARY KEY,

    case_id TEXT NOT NULL,

    title TEXT,

    verb TEXT,

    subject TEXT,

    object TEXT,

    location TEXT,

    absolute_datetime TEXT,

    relative_time TEXT,

    source_sentence TEXT,

    confidence REAL,

    metadata TEXT,

    FOREIGN KEY(case_id) REFERENCES cases(id) ON DELETE CASCADE

);

CREATE TABLE IF NOT EXISTS facts (

    id TEXT PRIMARY KEY,

    case_id TEXT NOT NULL,

    subject TEXT,

    predicate TEXT,

    object TEXT,

    confidence REAL,

    metadata TEXT,

    FOREIGN KEY(case_id) REFERENCES cases(id) ON DELETE CASCADE

);

CREATE TABLE IF NOT EXISTS evidences (

    id TEXT PRIMARY KEY,

    case_id TEXT NOT NULL,

    evidence_type TEXT,

    description TEXT,

    source TEXT,

    confidence REAL,

    metadata TEXT,

    FOREIGN KEY(case_id) REFERENCES cases(id) ON DELETE CASCADE

);

CREATE INDEX IF NOT EXISTS idx_cases_number
ON cases(case_number);

CREATE INDEX IF NOT EXISTS idx_entities_case
ON entities(case_id);

CREATE INDEX IF NOT EXISTS idx_events_case
ON events(case_id);

CREATE INDEX IF NOT EXISTS idx_facts_case
ON facts(case_id);

CREATE INDEX IF NOT EXISTS idx_evidences_case
ON evidences(case_id);