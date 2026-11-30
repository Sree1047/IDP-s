# Capstone Project 2 – Python / Selenium / Behave (Cucumber BDD) / REST / Robot Framework

## Flow
1. DemoQA web table: read first/last name of row 1.
2. reqres.in GET `?page=1`, `?page=2`: name must not exist. POST `/api/users/` with the name; ID stored and printed.
3. Frames page: ID typed into the iframe text box.
4. CURA: login, book 3 appointments (one per Excel row, run **in parallel**), validate the confirmation page and save a screenshot.

## Setup
```
python -m venv venv && venv\Scripts\activate
pip install -r requirements.txt
npm install -g allure-commandline        # needs Java; for the HTML report
python tools\create_facilities_excel.py  # data\facilities.xlsx (Excel)
python tools\create_test_db.py           # data\test_data.db (SQLite)
```
Optional: copy `.env.example` to `.env` and set `REQRES_API_KEY`. **Recommended:** reqres.in limits anonymous callers to
40 requests/day per IP (each full run uses 3); a free API key from reqres.in removes that limit.

## Run
```
python run_tests.py --browser chrome        # or edge  (browser parameter from the command line)
allure open reports\allure-report           # view the report
robot --pythonpath . --variable BROWSER:chrome --outputdir reports\robot robot   # Robot Framework suite
```

## Structure
| Path | Purpose |
|---|---|
| `features/` | Gherkin features, step definitions, `environment.py` hooks (failure screenshots) |
| `web/` | `driver_factory`, `base_page` (explicit waits), page objects in `web/pages` |
| `api/` | `api_client` (status validation), `users_api`, dataclass POJOs in `models.py` |
| `utils/` | config, logger, Excel/CSV/SQLite readers, JSON runtime store |
| `config/config.ini` | URLs, credentials, API paths/params, timeouts, paths |
| `data/` | `facilities.xlsx` (Excel), `api_checks.csv` (CSV), `test_data.db` (SQLite), `runtime_data.json` (JSON) |
| `robot/` | Robot Framework suite + keyword library |
| `reports/` | screenshots, logs, allure-results, allure-report, robot |

## Data sources used
Excel (facilities), CSV (expected status per API page), SQLite (comment template), JSON (name/ID hand-off), INI config (URLs, credentials, query params).

## Offline / quota-free verification
`python tools\mock_reqres.py` starts a local stand-in for reqres.in; then `set REQRES_BASE_URL=http://127.0.0.1:8099`
before running `run_tests.py` or `robot`. Leave `REQRES_BASE_URL` unset to hit the real API.

`features/99_failure_demo.feature` fails on purpose to prove failure screenshots; it is not part of `run_tests.py`.
