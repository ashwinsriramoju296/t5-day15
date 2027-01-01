"""Checker for Kuwait (Kuwait City) dust observation, industry 1 Oil."""
import json, os

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "kw_aq.json")
THRESHOLD_DUST = 100.0  # ug/m3 dust for oil field outdoor ops


def load(path=None):
    with open(path or DATA_PATH) as f:
        return json.load(f)


def current_dust(data=None):
    data = data or load()
    return data["current"]["dust"]


def reading_time(data=None):
    data = data or load()
    return data["current"]["time"]


def alert_fires(data=None):
    return current_dust(data) >= THRESHOLD_DUST


def main():
    data = load()
    print("Kuwait dust:", current_dust(data), "ug/m3 at", reading_time(data))
    print("Threshold:", THRESHOLD_DUST, "ug/m3")
    print("Alert fires:", alert_fires(data))


if __name__ == "__main__":
    main()
