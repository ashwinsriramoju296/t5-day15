# T5 AI-First Observatory: Adafruit IO + Grafana Cloud

Live pipeline, real readings only. Verified 2027-01-01 17:50 IST.

## What is live now

Adafruit IO (user alida-braxy), 3 new feeds created today:
- kuwait-pm10, kuwait-dust, kuwait-no2 (unit ug/m3, history on)

Real values published 2027-01-01T12:00Z from Open-Meteo air quality API
(lat 29.3759, lon 47.9774, Kuwait City):
- pm10 421 ug/m3
- dust 648 ug/m3
- no2 7.4 ug/m3
- pm2_5 61.7 ug/m3 (read only, no feed yet)
- temperature 17.7 C, Open-Meteo forecast at 12:15Z

Adafruit IO data point ids: pm10 0GBGNKC500CKQFBR4F415V3HHD,
dust 0GBGNKC50031MWZM7B77JSM5C3, no2 0GBGNKC5009BKXESN7YWN20BT5.

Grafana Cloud (org greenpalm2533):
- datasource grafanacloud-infinity (Infinity 4.1.9) queries the same Open-Meteo
  air quality URL. HTTP 200.
- numeric fields returned: dust 648, pm10 421.
- working query shape: type json, parser backend, columns
  [{selector: current.dust, type: number}, {selector: current.pm10, type: number}].

## Threshold and decision

Kuwait dust threshold 100 ug/m3. Reading 648 is 6.5x the threshold.
Decision: raise alert, advise pause on outdoor work.
Same rule as the day 15 Kuwait observation.

## What is still blocked

- Grafana alert rule create: connector has no create tool. PUT to
  /api/v1/provisioning/alert-rules/t5-kuwait-dust-threshold returned 404.
- OTLP log ingest tool returned 404.
- Adafruit feeds are private. Grafana Infinity reads the Open-Meteo source
  directly. Reading Adafruit feeds from Grafana needs the AIO key as a secret.
- Before today the Adafruit IO account had 0 feeds.

## Feed and read commands

Publish: Adafruit IO publish to feed kuwait-dust, value 648, lat 29.3759,
lon 47.9774, created_at 2027-01-01T12:00:00Z.
Grafana check: query grafanacloud-infinity with the URL above and the column
selectors current.dust and current.pm10.

Source: Open-Meteo air quality API, https://air-quality-api.open-meteo.com
No value here is invented.
