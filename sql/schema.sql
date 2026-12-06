PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS airports (code TEXT PRIMARY KEY, name TEXT NOT NULL, latitude REAL, longitude REAL);
CREATE TABLE IF NOT EXISTS traffic (airport_code TEXT REFERENCES airports(code), month TEXT NOT NULL, segment TEXT CHECK(segment IN ('international','domestic')), passengers INTEGER NOT NULL CHECK(passengers>=0), PRIMARY KEY(airport_code,month,segment));
CREATE TABLE IF NOT EXISTS operations (airport_code TEXT REFERENCES airports(code), month TEXT NOT NULL, movements INTEGER NOT NULL CHECK(movements>=0), PRIMARY KEY(airport_code,month));
