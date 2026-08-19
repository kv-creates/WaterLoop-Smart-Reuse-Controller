# WaterLoop Smart Reuse Controller

## WaterLoop

Greywater reuse controller simulator that prioritizes non-potable water for garden, cleaning, and flushing while preserving safety reserves.

```mermaid
flowchart LR
S[Sensors] --> E[Edge processing] --> M[Compact message] --> A[Human or cloud action]
```

## Run

```bash
python run.py
```

Creates `artifacts/reuse_plan.csv`. The package is hardware-neutral but designed for ESP8266, ESP32, Arduino, MQTT, LoRa, or Blynk extensions. All sample readings are synthetic. This is a prototype, not a certified medical, electrical, agricultural, or environmental control system.

## License

MIT
