"""Checker for Netherlands (Amsterdam) wind observation, industry 31 UAV / Drone / Robotics."""
import json, os

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "nl_weather.json")
THRESHOLD_WIND_KMH = 20.0  # km/h max wind for small UAV operations


def load(path=None):
    with open(path or DATA_PATH) as f:
        return json.load(f)


def current_wind(data=None):
    data = data or load()
    return data["current"]["wind_speed_10m"]


def reading_time(data=None):
    data = data or load()
    return data["current"]["time"]


def alert_fires(data=None):
    return current_wind(data) >= THRESHOLD_WIND_KMH


def main():
    data = load()
    print("Netherlands wind:", current_wind(data), "km/h at", reading_time(data))
    print("Threshold:", THRESHOLD_WIND_KMH, "km/h")
    print("Alert fires:", alert_fires(data))


if __name__ == "__main__":
    main()
