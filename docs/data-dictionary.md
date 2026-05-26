# Data Dictionary

## `data/raw/stations.csv`

- `station_id`: stable station identifier
- `station_name`: human-readable station name
- `neighborhood`: rough operating area
- `docks`: number of dock spaces at the station

## `data/raw/trips.csv`

- `trip_id`: stable trip identifier
- `start_station`: station where trip began
- `end_station`: station where trip ended
- `duration_min`: trip duration in minutes
- `member_type`: rider category
- `started_at`: local timestamp for trip start

## `data/processed/station-summary.csv`

- `station_id`: stable station identifier
- `trip_starts`: count of trips beginning at the station
- `trip_ends`: count of trips ending at the station
- `total_activity`: starts plus ends

