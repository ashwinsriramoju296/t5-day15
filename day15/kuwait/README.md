# Day 15 Piece 3 - Kuwait - Dust observation (industry 1 Oil)

Observation -> alert -> decision on live public data.

- Country: Kuwait (Kuwait City, 29.3759 N, 47.9774 E)
- Industry: 1 Oil
- Dataset: Open-Meteo Air Quality API (https://air-quality-api.open-meteo.com/v1/air-quality)
- Reading: dust 364.0 ug/m3 at 2027-01-01T10:00 Asia/Kuwait (fetched 2027-01-01)
- Threshold: dust >= 100.0 ug/m3 for oil field outdoor operations
- Alert rule: fire when current dust is at or above 100.0 ug/m3
- Decision: suspend outdoor oil field work and switch to indoor maintenance until dust drops

## Run tests
```
pip install pytest
python -m pytest tests/ -v
```
