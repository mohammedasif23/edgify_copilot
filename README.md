# Edgify Copilot

An offline-first Raspberry Pi 5 driving copilot for identifying road hazards, monitoring cabin air quality, and giving timely voice alerts.

## What it does

- Detects speed breakers, potholes, animals, and vehicles with a lightweight on-device model.
- Projects a curved forward path using steering/IMU data to prioritize hazards in the driving corridor.
- Uses GPS and an offline SQLite database for known speed-breaker alerts.
- Monitors cabin CO2 with an SCD41 and prompts the driver to ventilate when needed.
- Runs without a network connection using local inference and Piper or espeak-ng alerts.

## Repository layout

| Area | Owner | Purpose |
| --- | --- | --- |
| `hardware/` | Team 03 — Embedded & Sensors | Wiring, sensor tests, PCB assets |
| `ai-models/` | Team 02 — AI Systems & Tooling | Training, labels, and exported models |
| `edge-app/` | Team 04 — Full-Stack & Edge Software | Pi runtime, detection, alerts, systemd service |
| `cad-design/` | Team 01 — 3D Product & Visual Design | Enclosure and mount design assets |
| `docs-pilots/` | Team 05 — Strategy & Pilot Ops | BOM, road tests, and pilot/grant notes |

## Quick start (Raspberry Pi 5)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python edge-app/main.py
```

Copy the exported NCNN model into `ai-models/weights/`, place the offline hazard database at `edge-app/data/speed_breakers.sqlite`, and adjust values in `edge-app/config.py` for the vehicle and pilot route.

## Team rules

1. Keep runtime code offline-first; do not make the driving loop depend on a cloud API.
2. Run the relevant standalone hardware test before merging sensor changes.
3. Do not commit raw drive videos, trained-weight binaries, secrets, or generated caches.
4. Record every road-test anomaly and its resolution in `docs-pilots/road_test_log.md`.
5. Use small, focused pull requests and include the hardware/model version tested.

## Asset note

CAD files, Gerbers, rendered visuals, raw datasets, model binaries, and the production SQLite database are intentionally excluded from this starter commit. Add approved project assets to their designated folders or release storage.
