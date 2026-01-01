CREATE TABLE IF NOT EXISTS drowsiness_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    alert_type TEXT NOT NULL,
    duration REAL
);