from src.summarize_stations import count_station_activity


def test_count_station_activity():
    rows = [
        {"start_station": "ST-001", "end_station": "ST-002"},
        {"start_station": "ST-002", "end_station": "ST-001"},
        {"start_station": "ST-001", "end_station": "ST-003"},
    ]

    assert count_station_activity(rows) == {
        "ST-001": 3,
        "ST-002": 2,
        "ST-003": 1,
    }

