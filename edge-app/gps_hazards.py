"""Offline lookup for known hazards stored in SQLite."""
import sqlite3


def nearby_hazards(database: str, latitude: float, longitude: float):
    with sqlite3.connect(database) as connection:
        return connection.execute(
            "SELECT latitude, longitude, type FROM hazards WHERE latitude BETWEEN ? AND ? AND longitude BETWEEN ? AND ?",
            (latitude - 0.001, latitude + 0.001, longitude - 0.001, longitude + 0.001),
        ).fetchall()
