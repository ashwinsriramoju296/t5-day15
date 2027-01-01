"""Checker for Spain (Madrid) NO2 observation, industry 24 Automotive / EV."""
import json, os

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "spain_aq.json")
THRESHOLD_NO2 = 25.0  # WHO 24-hour NO2 guideline (ug/m3)


def load(path=None):
    with open(path or DATA_PATH) as f:
        return json.load(f)


def current_no2(data=None):
    data = data or load()
    return data["current"]["nitrogen_dioxide"]


def reading_time(data=None):
    data = data or load()
    return data["current"]["time"]


def alert_fires(data=None):
    return current_no2(data) > THRESHOLD_NO2


def main():
    data = load()
    print("Spain NO2:", current_no2(data), "ug/m3 at", reading_time(data))
    print("Threshold:", THRESHOLD_NO2, "ug/m3")
    print("Alert fires:", alert_fires(data))


if __name__ == "__main__":
    main()
