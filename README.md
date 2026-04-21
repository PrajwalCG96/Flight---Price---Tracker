# Flight Price Tracker (December Cheap Flights)

This project is a lightweight Python CLI that checks cheap flight options for **December travel dates** between:

- **Start:** 2026-12-18
- **End:** 2027-12-24

It queries the Amadeus test API and prints the lowest found fare per date, then shows the overall cheapest option.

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

## Usage

```bash
cheap-flights --origin JFK --destination LHR
```

Optional flags:

- `--start-date YYYY-MM-DD` (default `2026-12-18`)
- `--end-date YYYY-MM-DD` (default `2027-12-24`)
- `--adults 1`
- `--max-results 10`
- `--non-stop`

### Example

```bash
cheap-flights --origin SFO --destination CDG --non-stop
```

## Test

```bash
python -m pytest -q
```
