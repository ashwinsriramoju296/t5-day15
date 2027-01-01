import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from checker import (load, current_dust, reading_time, alert_fires, THRESHOLD_DUST)


def test_data_loads():
    data = load()
    assert isinstance(data, dict)


def test_current_block_present():
    data = load()
    assert "current" in data


def test_dust_present():
    val = current_dust()
    assert val is not None


def test_dust_is_number():
    val = current_dust()
    assert isinstance(val, (int, float))


def test_dust_non_negative():
    val = current_dust()
    assert val >= 0


def test_threshold_value():
    assert THRESHOLD_DUST == 100.0


def test_reading_time_present():
    t = reading_time()
    assert isinstance(t, str) and len(t) > 0


def test_alert_fires_matches_reading():
    val = current_dust()
    expected = val >= THRESHOLD_DUST
    assert alert_fires() == expected


def test_alert_fires_true_for_this_reading():
    # Kuwait dust 364.0 ug/m3 on 2027-01-01 >= 100.0
    assert alert_fires() is True
