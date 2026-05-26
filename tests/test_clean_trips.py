from src.clean_trips import is_long_trip, normalize_member_type, station_pair


def test_normalize_member_type_known_value():
    assert normalize_member_type(" Student ") == "student"


def test_normalize_member_type_unknown_value():
    assert normalize_member_type("contractor") == "unknown"


def test_is_long_trip():
    assert is_long_trip(20)
    assert not is_long_trip(19)


def test_station_pair():
    assert station_pair("ST-001", "ST-002") == "ST-001->ST-002"

