"""Simple station summary helpers."""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path


def count_station_activity(rows: list[dict[str, str]]) -> dict[str, int]:
    """Count trip starts and ends for each station."""
    counts: Counter[str] = Counter()
    for row in rows:
        counts[row["start_station"]] += 1
        counts[row["end_station"]] += 1
    return dict(counts)


def project_root() -> Path:
    """Return the project root when this file is inside src."""
    return Path(__file__).resolve().parents[1]


def raw_data_dir() -> Path:
    """Return the raw data folder."""
    return project_root() / "data" / "raw"


def load_trip_rows(path: Path) -> list[dict[str, str]]:
    """Load trip records from a CSV file."""
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    """Print station activity counts from the raw trips file."""
    rows = load_trip_rows(raw_data_dir() / "trips.csv")
    counts = count_station_activity(rows)

    print("station_id,total_activity")
    for station_id, total_activity in sorted(counts.items()):
        print(f"{station_id},{total_activity}")


if __name__ == "__main__":
    main()
