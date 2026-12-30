# Price Tracker

A scheduled web scraper that collects
prices, cleans them with Pandas, stores history in SQLite, and serves it
through a Flask REST API.

## Features
- Scrapes [N] pages politely (1 s delay, custom User-Agent, timeouts)
- Cleans and validates data with Pandas (types, duplicates, bad prices)
- Stores full price history (not just the latest price) in SQLite
- REST API with filtering, pagination, latest price and price history
- Scheduled daily with APScheduler; failures logged to `scraper.log`
- [Tests: N pytest tests for parsing and cleaning]

## Tech stack
Python, Requests, BeautifulSoup, Pandas, SQLite, Flask, APScheduler, pytest

## Project structure
```
scraper/
  parse_books.py   # HTML -> list of dicts
  scrape_all.py    # fetch pages with delay, session, logging
  clean.py         # Pandas cleaning and validation
  db.py            # SQLite schema and saving
  pipeline.py      # scrape -> clean -> save
  scheduler.py     # APScheduler daily job
  api.py           # Flask REST API
  tests/           # pytest tests
```

## Setup
```
git clone https://github.com/Dee0216/price-tracker.git
cd price-tracker
python -m venv venv
venv\Scripts\activate        # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

## Usage
Run one scrape now:
```
python scraper/pipeline.py
```
Run the daily scheduler:
```
python scraper/scheduler.py
```
Start the API:
```
python scraper/api.py
```
Run the tests:
```
pytest -v
```

## API endpoints
| Endpoint | Description |
|---|---|
| `GET /health` | [fill in] |
| `GET /books` | [fill in; list the filters: search, min_price, max_price, rating, in_stock, limit, offset] |
| `GET /books/<id>` | [fill in] |
| `GET /books/<id>/prices` | [fill in] |
| `GET /stats` | [fill in] |

Example:
```
GET /books?max_price=15&rating=5&in_stock=true&limit=2
```
[Paste a real, shortened JSON response from your API here.]

## Design decisions
- **Two tables (`books`, `prices`)**: [one sentence on why]
- **`INSERT OR IGNORE` plus a UNIQUE url**: [one sentence on why]
- **Politeness**: [one sentence: delay, User-Agent, robots.txt]

## Limitations / next steps
- [e.g. SQLite allows one writer at a time]
- [e.g. add price-drop alerts, Dockerfile]