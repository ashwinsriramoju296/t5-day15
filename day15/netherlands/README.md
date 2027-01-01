# Day 15 Piece 2 - Netherlands - Wind observation (industry 31 UAV / Drone / Robotics)

Observation -> alert -> decision on live public data.

- Country: Netherlands (Amsterdam, 52.37 N, 4.90 E)
- Industry: 31 UAV / Drone / Robotics
- Dataset: Open-Meteo Forecast API (https://api.open-meteo.com/v1/forecast)
- Reading: wind speed 23.8 km/h at 2027-01-01T08:15 Europe/Amsterdam (fetched 2027-01-01)
- Threshold: wind speed >= 20.0 km/h for small UAV operations
- Alert rule: fire when current 10 m wind speed is at or above 20.0 km/h
- Decision: ground small UAV sorties and hold outdoor flights until wind drops below threshold

## Run tests
```
pip install pytest
python -m pytest tests/ -v
```
