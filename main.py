from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sqlite3
import time

app = FastAPI(title="Edgify Co-Pilot Local API")

# Allow local React dev server & phone browser over LAN
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_PATH = "edgify_hazards.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS hazards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hazard_type TEXT NOT NULL,
            lat REAL NOT NULL,
            lon REAL NOT NULL,
            heading REAL DEFAULT 0.0,
            created_at REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()

class HazardPin(BaseModel):
    hazard_type: str  # e.g., "speed_breaker", "pothole", "blind_spot"
    lat: float
    lon: float
    heading: float = 0.0

class AlertConfig(BaseModel):
    alert_distance_m: int = 120
    co2_threshold_ppm: int = 1200
    voice_volume: int = 85

current_config = AlertConfig()

@app.get("/api/status")
def get_status():
    # Replace mock sensor values with real ESP32/Pi 5 streams later
    return {
        "device": "Edgify Co-Pilot v1",
        "connected": True,
        "camera_active": True,
        "gps_fix": True,
        "co2_ppm": 690,
        "led_state": "GREEN_SOLID",
        "config": current_config.model_dump(),
    }

@app.get("/api/hazards")
def list_hazards():
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT id, hazard_type, lat, lon, heading FROM hazards ORDER BY id DESC LIMIT 20"
    ).fetchall()
    conn.close()
    return [
        {"id": r[0], "hazard_type": r[1], "lat": r[2], "lon": r[3], "heading": r[4]}
        for r in rows
    ]

@app.post("/api/hazards")
def add_hazard(pin: HazardPin):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO hazards (hazard_type, lat, lon, heading, created_at) VALUES (?, ?, ?, ?, ?)",
        (pin.hazard_type, pin.lat, pin.lon, pin.heading, time.time()),
    )
    conn.commit()
    conn.close()
    return {"status": "saved", "pin": pin.model_dump()}

@app.post("/api/config")
def update_config(cfg: AlertConfig):
    global current_config
    current_config = cfg
    return {"status": "updated", "config": current_config.model_dump()}