# Flight Price Tracker (December Cheap Flights)

A Python project with:

- **Streamlit app** (recommended) for an interactive UI.
- **CLI** for terminal-based usage.

It checks cheap flight options for **December travel dates** between:

- **Start:** 2026-12-18
- **End:** 2027-12-24

Data source: Amadeus test API.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## API credentials

Create Amadeus test credentials and export:

```bash
export AMADEUS_CLIENT_ID="your_client_id"
export AMADEUS_CLIENT_SECRET="your_client_secret"
```

## Run the Streamlit app (recommended)

```bash
streamlit run app.py
```

Then open the local URL shown in your terminal (usually `http://localhost:8501`).

## Run the CLI

```bash
cheap-flights --origin JFK --destination LHR
```

Optional flags:

- `--start-date YYYY-MM-DD` (default `2026-12-18`)
- `--end-date YYYY-MM-DD` (default `2027-12-24`)
- `--adults 1`
- `--max-results 10`
- `--non-stop`

### CLI example

```bash
cheap-flights --origin SFO --destination CDG --non-stop
```

## Test

```bash
PYTHONPATH=src python -m pytest -q
```
