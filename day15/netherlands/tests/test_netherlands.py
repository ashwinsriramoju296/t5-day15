import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from checker import (load, current_wind, reading_time, alert_fires, THRESHOLD_WIND_KMH)


def test_data_loads():
    data = load()
    assert isinstance(data, dict)


def test_current_block_present():
    data = load()
    assert "current" in data


def test_wind_present():
    val = current_wind()
    assert val is not None


def test_wind_is_number():
    val = current_wind()
    assert isinstance(val, (int, float))


def test_wind_non_negative():
    val = current_wind()
    assert val >= 0


def test_threshold_value():
    assert THRESHOLD_WIND_KMH == 20.0


def test_reading_time_present():
    t = reading_time()
    assert isinstance(t, str) and len(t) > 0


def test_alert_fires_matches_reading():
    val = current_wind()
    expected = val >= THRESHOLD_WIND_KMH
    assert alert_fires() == expected


def test_alert_fires_true_for_this_reading():
    # Amsterdam wind 23.8 km/h on 2027-01-01 >= 20.0
    assert alert_fires() is True
