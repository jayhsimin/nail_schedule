-- SQLite schema for LINE Booking Bot

CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    start_time TEXT NOT NULL,  -- ISO8601 format
    status TEXT DEFAULT 'active'  -- active, cancelled
);

CREATE TABLE IF NOT EXISTS conversation_state (
    user_id TEXT PRIMARY KEY,
    state TEXT,  -- waiting_time, waiting_date, etc.
    context_json TEXT  -- JSON string for additional context
);