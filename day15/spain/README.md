# Day 15 Piece 1 - Spain - NO2 observation (industry 24 Automotive / EV)

Observation -> alert -> decision on live public data.

- Country: Spain (Madrid, 40.4168 N, 3.7038 W)
- Industry: 24 Automotive / EV
- Dataset: Open-Meteo Air Quality API (https://air-quality-api.open-meteo.com/v1/air-quality)
- Reading: NO2 30.1 ug/m3 at 2027-01-01T08:00 Europe/Madrid (fetched 2027-01-01)
- Threshold: NO2 > 25.0 ug/m3 (WHO 24-hour guideline)
- Alert rule: fire when current NO2 exceeds 25.0 ug/m3
- Decision: reroute non-essential vehicle traffic and pause outdoor engine testing when NO2 is above the guideline

## Run tests
```
pip install pytest
python -m pytest tests/ -v
```
