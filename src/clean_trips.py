"""Small cleaning helpers for trip records."""

from __future__ import annotations

import csv
from pathlib import Path


def normalize_member_type(value: str) -> str:
    """Return a normalized rider category."""
    cleaned = value.strip().lower()
    if cleaned in {"student", "staff", "visitor"}:
        return cleaned
    return "unknown"


def is_long_trip(duration_min: int) -> bool:
    """Return True when a trip is longer than the simple review threshold."""
    return duration_min >= 20


def station_pair(start_station: str, end_station: str) -> str:
    """Format a station-to-station trip pair."""
    return f"{start_station}->{end_station}"


def project_root() -> Path:
    """Return the project root when this file is inside src."""
    return Path(__file__).resolve().parents[1]


def default_trips_path() -> Path:
    """Return the default raw trips file."""
    return project_root() / "data" / "raw" / "trips.csv"


def cleaned_trip_rows(path: Path) -> list[dict[str, str]]:
    """Return a small cleaned view of trip records."""
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    cleaned = []
    for row in rows:
        duration_min = int(row["duration_min"])
        cleaned.append(
            {
                "trip_id": row["trip_id"],
                "station_pair": station_pair(row["start_station"], row["end_station"]),
                "member_type": normalize_member_type(row["member_type"]),
                "duration_min": str(duration_min),
                "long_trip": str(is_long_trip(duration_min)).lower(),
            }
        )
    return cleaned


def main() -> None:
    """Print a cleaned trip preview."""
    rows = cleaned_trip_rows(default_trips_path())
    print("trip_id,station_pair,member_type,duration_min,long_trip")
    for row in rows:
        print(
            ",".join(
                [
                    row["trip_id"],
                    row["station_pair"],
                    row["member_type"],
                    row["duration_min"],
                    row["long_trip"],
                ]
            )
        )


if __name__ == "__main__":
    main()
