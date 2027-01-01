import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from checker import (load, current_no2, reading_time, alert_fires, THRESHOLD_NO2)


def test_data_loads():
    data = load()
    assert isinstance(data, dict)


def test_current_block_present():
    data = load()
    assert "current" in data


def test_no2_present():
    val = current_no2()
    assert val is not None


def test_no2_is_number():
    val = current_no2()
    assert isinstance(val, (int, float))


def test_no2_positive():
    val = current_no2()
    assert val >= 0


def test_threshold_value():
    assert THRESHOLD_NO2 == 25.0


def test_reading_time_present():
    t = reading_time()
    assert isinstance(t, str) and len(t) > 0


def test_alert_fires_matches_reading():
    val = current_no2()
    expected = val > THRESHOLD_NO2
    assert alert_fires() == expected


def test_alert_fires_true_for_this_reading():
    # Madrid NO2 30.1 ug/m3 on 2027-01-01 > 25.0
    assert alert_fires() is True
