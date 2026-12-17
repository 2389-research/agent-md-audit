CREATE TABLE bookings (
    id INTEGER PRIMARY KEY,
    berth_id INTEGER NOT NULL REFERENCES berths(id),
    starts_at TEXT NOT NULL,
    ends_at TEXT NOT NULL
);
