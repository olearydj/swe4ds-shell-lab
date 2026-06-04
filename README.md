# SWE4DS Shell Lab

EDITED ON GITHUB

Small Python project for exploring bike-share station activity from sample CSV files.

The project cleans trip records, summarizes station activity, and keeps a short draft report with operating notes.

## Project Structure

```text
data/
  raw/          Original CSV and notes files
  processed/    Derived summary files
docs/           Data dictionary and project questions
reports/        Draft written summary
scripts/        Shell helper scripts
src/            Python source files
tests/          Lightweight tests
```

## Data

The raw data includes:

- station metadata in `data/raw/stations.csv`
- bike-share trips in `data/raw/trips.csv`
- maintenance notes in `data/raw/maintenance-notes.txt`

The processed station summary is stored in `data/processed/station-summary.csv`.

## Usage

Show a quick project summary:

```bash
./scripts/show-summary.sh
```

If the script is not executable in your shell:

```bash
bash scripts/show-summary.sh
```

Preview cleaned trip records:

```bash
python src/clean_trips.py
```

Summarize station activity:

```bash
python src/summarize_stations.py
```

## Development Notes

The Python scripts use only the standard library.

Run tests with:

```bash
python -m pytest
```
