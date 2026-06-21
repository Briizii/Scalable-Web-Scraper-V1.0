# design.md

**Project:** Surabaya Job Market Tracker
**Version:** 1.0
**Last Updated:** 2026-06-18
**Source of Truth:** `docs/requirements.md`

---

## 1. Technical Overview

The Surabaya Job Market Tracker is a Python-based data pipeline. It collects public job listing data from a curated set of Indonesian job websites, cleans and normalizes the data, and exports it as CSV files ready for a Power BI or Tableau dashboard.

The pipeline has four clearly separated stages:

```
[1] SCRAPING
    Python scrapers fetch raw job listings from supported websites.
    Each scraper saves its own raw CSV file.

[2] CLEANING
    A pandas cleaning script reads all raw CSV files, deduplicates,
    normalizes, and filters the data. Saves one combined cleaned CSV.

[3] SKILL EXTRACTION (optional)
    A skill extraction function parses job descriptions and tags
    known skills. Adds a skills_cleaned column to the cleaned data.

[4] DASHBOARD PREPARATION
    A preparation script reshapes the cleaned data into one or more
    flat CSV files optimized for Power BI or Tableau.
```

Each stage is implemented in its own Python module. No stage directly depends on another stage's internal implementation — they communicate only through CSV files on disk.

---

## 2. Tech Stack

| Layer | Tool | Reason |
|---|---|---|
| Language | Python | Primary language for scraping, cleaning, and preparation |
| HTTP requests | requests | Simple, stable library for fetching static HTML pages |
| HTML parsing | BeautifulSoup (bs4) | Easy-to-read HTML parser, good for beginners |
| HTML parser engine | lxml | Faster HTML parsing engine for BeautifulSoup |
| JavaScript rendering | Playwright | Only used when a target website requires JS to load listings |
| Data cleaning | pandas | Industry-standard data manipulation library |
| Data storage | CSV files | Simple, portable, dashboard-friendly format for Version 1 |
| Configuration | python-dotenv | Loads environment variables from a `.env` file |
| Dashboard | Power BI Desktop or Tableau Public/Desktop | External tool; uses the exported CSV files |

Playwright is an **optional dependency**. It should only be installed and used when a specific supported source requires JavaScript rendering. If all Version 1 sources can be scraped with `requests` + `BeautifulSoup`, Playwright should not be added.

---

## 3. Recommended Tech Stack Versions

The project must use modern, stable, and widely supported versions of all tools. The following table lists the recommended versions as of the project start date.

| Tool | Recommended Version | Install Name | Notes |
|---|---|---|---|
| Python | 3.14.2 | — | Approved local project version. Do not use end-of-life Python versions. |
| requests | 2.x (latest stable) | `requests` | Do not pin to a minor version unless needed. |
| beautifulsoup4 | 4.x (latest stable) | `beautifulsoup4` | Always import as `from bs4 import BeautifulSoup`. |
| lxml | latest stable | `lxml` | Optional but recommended parser for BeautifulSoup. |
| pandas | 3.x (latest stable) | `pandas` | Do not use 1.x or 2.x unless forced by a conflict. |
| Playwright | 1.x (latest stable) | `playwright` | Optional. Only add if needed for JS rendering. |
| python-dotenv | latest stable | `python-dotenv` | For `.env` file support. |

**Version rules:**

- Do not use beta, release candidate, or pre-release versions of any package.
- Do not use Python 3.10 or below (end-of-life or near end-of-life).
- Pin versions in `requirements.txt` using `>=major.minor` or `==major.minor.patch` format as appropriate.
- Check for updates before starting implementation and record the confirmed versions in `docs/session_log.md`.

---

## 4. Folder Structure

```
Scalable-Web-Scraper-V1.0/
│
├── docs/                          # Project documentation
│   ├── requirements.md
│   ├── design.md
│   ├── data_sources.md
│   ├── tasks.md
│   └── session_log.md
│
├── scrapers/                      # One file per supported source
│   ├── __init__.py
│   ├── scraper_jobstreet.py       # Scraper for JobStreet
│   ├── scraper_glints.py          # Scraper for Glints (if supported)
│   └── scraper_<source>.py        # Additional scrapers follow the same pattern
│
├── pipeline/                      # Data processing stages
│   ├── __init__.py
│   ├── cleaner.py                 # Reads raw CSVs, cleans, saves cleaned CSV
│   ├── skill_extractor.py         # Extracts and normalizes skill tags
│   └── dashboard_prep.py          # Prepares dashboard-ready CSV files
│
├── utils/                         # Shared utility functions
│   ├── __init__.py
│   ├── file_utils.py              # CSV saving, directory creation, file naming
│   └── logger.py                  # Simple logging/print helper
│
├── data/                          # All data files (excluded from version control)
│   ├── raw/                       # Raw CSV files from scrapers
│   │   └── raw_jobstreet_20260618.csv
│   ├── cleaned/                   # Combined cleaned CSV files
│   │   └── cleaned_jobs_20260618.csv
│   └── dashboard/                 # Dashboard-ready CSV files
│       ├── dashboard_jobs.csv
│       └── dashboard_skills.csv
│
├── config/                        # Configuration files
│   └── settings.py                # Shared constants and configuration values
│
├── run_pipeline.py                # Main entry point — runs the full pipeline
├── requirements.txt               # Python dependencies
├── .env.example                   # Template for environment variables
├── .gitignore                     # Excludes data/, .env, __pycache__, etc.
└── README.md                      # Setup and usage instructions
```

**Notes:**

- The `data/` folder should be added to `.gitignore`. Raw and cleaned data files are generated at runtime.
- The `scrapers/` folder contains one file per supported source. Adding a new source means adding one new file here.
- The `pipeline/` folder contains the three processing stages as separate modules.
- The `utils/` folder holds shared helpers used across the project.

---

## 5. Data Pipeline Flow

The full pipeline runs in four steps. Each step reads from and writes to CSV files, so steps can also be run independently.

```
STEP 1 — RUN SCRAPERS
─────────────────────────────────────────────────────────
  run_pipeline.py
    → calls each enabled scraper in scrapers/
    → each scraper fetches listings from its website
    → each scraper saves: data/raw/raw_<source>_<date>.csv

STEP 2 — CLEAN DATA
─────────────────────────────────────────────────────────
  pipeline/cleaner.py
    → reads all raw CSV files from data/raw/
    → deduplicates, normalizes, and filters listings
    → saves: data/cleaned/cleaned_jobs_<date>.csv

STEP 3 — EXTRACT SKILLS (optional)
─────────────────────────────────────────────────────────
  pipeline/skill_extractor.py
    → reads cleaned CSV
    → matches skills against a predefined skill list
    → adds skills_cleaned column
    → saves updated: data/cleaned/cleaned_jobs_<date>.csv

STEP 4 — PREPARE DASHBOARD DATA
─────────────────────────────────────────────────────────
  pipeline/dashboard_prep.py
    → reads cleaned CSV
    → creates flat, aggregated, or reshaped views
    → saves: data/dashboard/dashboard_jobs.csv
    → saves: data/dashboard/dashboard_skills.csv
```

At any point, the user can re-run a single step without repeating earlier steps. For example, the dashboard prep can be re-run after changing visualization logic without re-scraping.

---

## 6. Scraper Architecture

Each scraper is a self-contained Python module in the `scrapers/` folder. All scrapers follow the same interface contract so they can be called uniformly from `run_pipeline.py`.

**Interface contract:**

Every scraper module must expose a single public function:

```
scrape() -> list[dict]
```

- Takes no required arguments.
- Returns a list of job listing dictionaries, each matching the Standard Job Listing Schema (Section 7).
- If scraping fails, it must log the error and return an empty list. It must not raise an exception to the caller.

**Scraper responsibilities:**

- Fetch one or more pages of job listings from its assigned website.
- Extract the required and optional fields from the HTML.
- Handle missing fields safely (use `""` or `None` as defaults).
- Return a list of cleaned raw records matching the standard schema.
- Not perform any cleaning, normalization, or filtering beyond what is strictly necessary to extract the data.

**What scrapers must NOT do:**

- Normalize or clean field values (that is the cleaner's job).
- Filter by role or location (that is the cleaner's job).
- Save files directly (file saving is handled by `run_pipeline.py` via `utils/file_utils.py`).
- Call other scrapers.
- Crash or raise unhandled exceptions.

**Choosing between requests and Playwright:**

```
Does the website render job listings in static HTML?
    YES → use requests + BeautifulSoup
    NO  → Does it require JavaScript, scrolling, or clicking to load listings?
              YES → use Playwright
              NO  → revisit the page structure before deciding
```

Default to `requests` + `BeautifulSoup`. Only add Playwright if it is genuinely required for a specific source.

---

## 7. Standard Job Listing Schema

Every scraper must return records that conform to this schema. This is the contract between the scrapers and the cleaning pipeline.

| Field | Type | Required | Source |
|---|---|---|---|
| `source` | `str` | Yes | Hardcoded in each scraper (e.g., `"jobstreet"`) |
| `job_title` | `str` | Yes | Extracted from listing |
| `company` | `str` | Yes | Extracted from listing |
| `location` | `str` | Yes | Extracted from listing |
| `job_type` | `str` | No | Extracted if available; otherwise `""` |
| `salary_raw` | `str` | No | Extracted as-is; otherwise `""` |
| `date_posted` | `str` | No | Extracted as-is (not yet parsed); otherwise `""` |
| `job_url` | `str` | Yes | Full URL to the listing page |
| `description_snippet` | `str` | No | Short excerpt from job description; otherwise `""` |
| `skills_raw` | `str` | No | Raw skills text from listing; otherwise `""` |
| `experience_level` | `str` | No | Extracted if available; otherwise `""` |
| `scraped_at` | `str` | Yes | ISO 8601 timestamp set at scrape time (e.g., `"2026-06-18T14:30:00"`) |

**Rules:**

- All field values must be strings. Do not store `None`, integers, or dates in the raw schema. Use `""` for missing optional fields.
- `source` must always be lowercase and match the scraper file name suffix (e.g., `scraper_jobstreet.py` → `"jobstreet"`).
- `job_url` must be an absolute URL (starting with `https://`).
- `scraped_at` must be generated using `datetime.now().isoformat()` at the time of scraping.

---

## 8. Source-Specific Scraper Design

Each scraper is independent and follows its own logic for navigating and parsing its assigned website. The shared contract is the standard schema (Section 7) and the `scrape()` function interface (Section 6).

**General internal structure of a scraper:**

```
scraper_<source>.py

  MODULE DOCSTRING
    Brief description of what this scraper targets.

  CONSTANTS (top of file)
    BASE_URL        — the search URL for the target website
    SOURCE_NAME     — the source identifier string (e.g., "jobstreet")
    REQUEST_DELAY   — seconds to wait between page requests

  scrape() -> list[dict]
    Entry point. Orchestrates pagination and returns all records.

  fetch_listing_page(url) -> BeautifulSoup | None
    Fetches one page and returns a parsed BeautifulSoup object.
    Returns None on network error.

  parse_listings(soup) -> list[dict]
    Extracts all job listing cards from one page.
    Returns a list of raw dictionaries.

  parse_single_listing(card) -> dict
    Extracts fields from one listing card element.
    Returns a dictionary matching the standard schema.

  get_next_page_url(soup) -> str | None
    Returns the URL of the next page, or None if on the last page.
```

This structure is a pattern, not a strict requirement. Scrapers may vary if the website structure requires it, as long as the public `scrape()` interface is preserved.

**Pagination handling:**

Scrapers should handle multi-page results. The recommended approach is a `while True` loop that fetches a page, parses it, appends results, and then checks for a next page URL. The loop exits when no next page is found or when a maximum page limit is reached.

A reasonable maximum page limit for Version 1 is 10 pages per source per run. This avoids excessive requests.

**Request delay:**

Each scraper should include a short delay between page requests. A delay of 1–3 seconds is recommended. Use `time.sleep()` for simplicity in Version 1.

---

## 9. Main Program Flow

`run_pipeline.py` is the single entry point for the full pipeline. It coordinates the four pipeline stages in sequence.

**Pseudocode:**

```
load configuration from config/settings.py

define ENABLED_SCRAPERS as a list of scraper modules to run
    (initially all supported scrapers, but user can comment out any)

─── STAGE 1: SCRAPING ───────────────────────────────────

for each scraper in ENABLED_SCRAPERS:
    try:
        records = scraper.scrape()
        if records is empty:
            log warning: no records from this source
        else:
            save records to data/raw/raw_<source>_<date>.csv
            log success: N records saved from <source>
    except any unexpected error:
        log error: scraper <source> failed with message
        continue to next scraper

─── STAGE 2: CLEANING ───────────────────────────────────

run pipeline/cleaner.py
    reads all raw CSV files from data/raw/
    saves data/cleaned/cleaned_jobs_<date>.csv
    log: N records in cleaned dataset

─── STAGE 3: SKILL EXTRACTION ───────────────────────────

run pipeline/skill_extractor.py
    reads cleaned CSV
    adds skills_cleaned column
    saves updated cleaned CSV
    log: skill extraction complete

─── STAGE 4: DASHBOARD PREPARATION ─────────────────────

run pipeline/dashboard_prep.py
    reads cleaned CSV
    saves data/dashboard/dashboard_jobs.csv
    saves data/dashboard/dashboard_skills.csv
    log: dashboard files ready

─── DONE ────────────────────────────────────────────────

log: pipeline complete
```

**Design notes:**

- The scraping stage uses a `try/except` block around each scraper individually. A failure in one scraper does not stop the others.
- Stages 2–4 are called unconditionally after scraping. If no raw files exist, the cleaner should log a warning and exit gracefully.
- The user can disable individual scrapers by commenting them out in the `ENABLED_SCRAPERS` list.
- In a future version, command-line arguments could replace the hardcoded list.

---

## 10. Data Cleaning Design

The cleaner is implemented in `pipeline/cleaner.py`. Its job is to take all raw CSV files, merge them into one dataset, and produce a single clean CSV.

**Internal structure:**

```
cleaner.py

  load_raw_files(raw_dir) -> DataFrame
    Reads all CSV files from data/raw/.
    Concatenates them into one DataFrame.
    Adds source column if missing.

  drop_missing_required_fields(df) -> DataFrame
    Drops rows where any Required field is empty or NaN.
    Logs count of dropped rows.

  deduplicate(df) -> DataFrame
    Removes duplicate rows based on job_title + company + location.
    Keeps the row with the most non-empty fields.

  filter_by_location(df) -> DataFrame
    Keeps rows where location contains "Surabaya" (case-insensitive).
    Flags rows with missing location as location_flagged = True.

  filter_by_role(df, role_keywords) -> DataFrame
    Keeps rows where job_title matches any keyword in role_keywords.
    Case-insensitive keyword matching.

  normalize_text_fields(df) -> DataFrame
    Strips whitespace, normalizes casing for:
    job_title, company, location.

  normalize_job_type(df) -> DataFrame
    Maps raw job_type values to controlled vocabulary:
    Internship, Full-Time, Contract, Unknown.

  parse_date_posted(df) -> DataFrame
    Attempts to parse date_posted into YYYY-MM-DD format.
    Stores NaN if unparseable.

  parse_salary(df) -> DataFrame
    Keeps salary_raw as-is.
    Attempts to extract salary_min and salary_max as integers.
    Stores NaN if unparseable.

  clean(raw_dir, output_path) -> None
    Orchestrates all cleaning steps in order.
    Saves the cleaned DataFrame to output_path.
```

**Cleaning step order:**

1. Load and merge all raw CSVs.
2. Drop rows missing Required fields.
3. Normalize text fields.
4. Normalize `job_type`.
5. Parse `date_posted`.
6. Parse salary fields.
7. Filter by location.
8. Filter by role.
9. Deduplicate.
10. Save cleaned CSV.

**Important rules:**

- The cleaner must never modify raw CSV files.
- Each cleaning step should be its own function. No step should do more than one kind of transformation.
- Every step should log how many rows it removed, if any.

---

## 11. Skill Extraction Design

Skill extraction is implemented in `pipeline/skill_extractor.py`. It is an optional step that can be skipped without affecting the rest of the pipeline.

**How it works:**

1. Read the cleaned CSV.
2. For each row, examine the `skills_raw` and `description_snippet` fields.
3. Match the text against a predefined skill list (case-insensitive).
4. Write the matched skills as a comma-separated string into a new `skills_cleaned` column.
5. Save the updated DataFrame back to the cleaned CSV (or to a new file).

**Predefined skill list (starting set):**

```
Python, SQL, Excel, Power BI, Tableau, R, Statistics, Machine Learning,
Data Visualization, Pandas, NumPy, Scikit-learn, TensorFlow, Keras,
Google Sheets, Looker, Metabase, Business Intelligence, Data Analysis,
Data Engineering, ETL, Spark, Airflow, dbt, Git, BigQuery, MySQL,
PostgreSQL, MongoDB, SPSS, SAS, Matplotlib, Seaborn, PowerPoint
```

This list is stored as a constant in `pipeline/skill_extractor.py` or in `config/settings.py`. It should be easy to extend without changing extraction logic.

**Normalization rules:**

- Matching is case-insensitive.
- Common aliases should be mapped to canonical names before writing to `skills_cleaned`:
  - `"ms excel"`, `"microsoft excel"` → `"Excel"`
  - `"power bi"`, `"powerbi"` → `"Power BI"`
  - `"python3"`, `"python 3"` → `"Python"`
- If no skills are found, `skills_cleaned` is stored as `""`.

**Internal structure:**

```
skill_extractor.py

  SKILL_LIST        — predefined list of known skills
  SKILL_ALIASES     — dict mapping aliases to canonical names

  normalize_skill_text(text) -> str
    Lowercases and strips text for matching.

  extract_skills(text) -> str
    Matches text against SKILL_LIST.
    Returns comma-separated canonical skill names.

  run_extraction(cleaned_csv_path) -> None
    Reads the cleaned CSV.
    Applies extract_skills to each row.
    Saves the updated CSV in place.
```

---

## 12. Dashboard Data Preparation

Dashboard preparation is implemented in `pipeline/dashboard_prep.py`. It reshapes the cleaned data into flat, analysis-friendly CSV files.

**Output files:**

**`dashboard_jobs.csv`** — one row per job listing, with all fields relevant to the dashboard:

```
source, job_title, company, location, job_type, salary_min, salary_max,
date_posted, job_url, skills_cleaned, experience_level, scraped_at
```

This is largely the cleaned CSV with unnecessary columns removed. It is kept as a flat table for easy use in Power BI or Tableau.

**`dashboard_skills.csv`** — one row per skill per listing, for skills frequency analysis:

```
job_title, company, source, skill
```

Each listing with multiple skills in `skills_cleaned` is expanded into one row per skill. This enables counting skill frequency in the dashboard without formula complexity.

**Example transformation:**

```
Cleaned row:
  job_title = "Data Analyst Intern"
  company   = "PT Maju Bersama"
  skills_cleaned = "Python, SQL, Excel"

Expanded in dashboard_skills.csv:
  "Data Analyst Intern", "PT Maju Bersama", "jobstreet", "Python"
  "Data Analyst Intern", "PT Maju Bersama", "jobstreet", "SQL"
  "Data Analyst Intern", "PT Maju Bersama", "jobstreet", "Excel"
```

**Internal structure:**

```
dashboard_prep.py

  prepare_jobs_table(df) -> DataFrame
    Selects and renames columns for dashboard_jobs.csv.

  prepare_skills_table(df) -> DataFrame
    Explodes skills_cleaned into one row per skill.
    Returns a flat skill-per-row DataFrame.

  run_preparation(cleaned_csv_path, output_dir) -> None
    Reads cleaned CSV.
    Calls prepare_jobs_table and saves dashboard_jobs.csv.
    Calls prepare_skills_table and saves dashboard_skills.csv.
```

---

## 13. Error Handling Strategy

The project follows a defensive, fail-safe approach to errors. The goal is to always produce output, even partial output, rather than crashing.

**Scraper-level errors:**

| Error Type | Handling |
|---|---|
| Network error (`requests.exceptions.RequestException`) | Log the error, return empty list |
| HTTP error (4xx, 5xx) | Log the status code, return empty list |
| HTML structure not found (`AttributeError`, `TypeError`) | Log the field name, store `""` for that field, continue |
| Pagination loop runs too long | Stop after max page limit, log a warning |
| Playwright timeout | Log the error, return empty list |

**Pipeline-level errors:**

| Error Type | Handling |
|---|---|
| No raw CSV files found | Log a warning, exit the cleaning stage gracefully |
| Cleaned CSV is empty after filtering | Log a warning, still save the empty CSV |
| Skill extraction encounters unexpected text | Skip that row's skill extraction, store `""` |
| Dashboard prep finds no `skills_cleaned` data | Save an empty `dashboard_skills.csv` with headers only |

**Wrapping convention:**

Each scraper call in `run_pipeline.py` is wrapped in a `try/except Exception` block. This is intentionally broad — the goal is to prevent one scraper from blocking others, not to handle every specific error type at the pipeline level. Specific error handling lives inside each scraper.

---

## 14. Logging and Progress Messages

The project uses simple, readable console output instead of a full logging framework in Version 1. All messages go through `utils/logger.py` to allow easy upgrading to Python's `logging` module later.

**Message types:**

```
[INFO]    General progress messages (e.g., "Scraping JobStreet...")
[SUCCESS] Step completed successfully (e.g., "Saved 42 records to raw_jobstreet_20260618.csv")
[WARNING] Non-fatal issues (e.g., "No records found from Glints. Skipping.")
[ERROR]   Failures that were caught (e.g., "JobStreet scraper failed: ConnectionError")
```

**`utils/logger.py` functions:**

```
log_info(message)    → prints [INFO] message
log_success(message) → prints [SUCCESS] message
log_warning(message) → prints [WARNING] message
log_error(message)   → prints [ERROR] message
```

All functions print to `stdout`. Error messages may optionally print to `stderr` in a future version.

**What to log at each stage:**

- Scraping: start of each scraper, number of pages fetched, number of records saved, any errors.
- Cleaning: number of rows loaded, number dropped at each step, final row count saved.
- Skill extraction: number of rows processed, number with at least one skill found.
- Dashboard prep: output file names and row counts saved.

---

## 15. Configuration Design

Configuration is stored in `config/settings.py`. This file holds shared constants and settings used across the project.

**`config/settings.py` contents:**

```python
# Target roles for filtering (used by cleaner)
TARGET_ROLE_KEYWORDS = [
    "data analyst", "data science", "data scientist",
    "business intelligence", "bi analyst",
    "data engineer", "analytics engineer"
]

# Target location keyword (used by cleaner)
TARGET_LOCATION = "Surabaya"

# Maximum pages per scraper run (anti-abuse limit)
MAX_PAGES_PER_SCRAPER = 10

# Delay between page requests in seconds
REQUEST_DELAY_SECONDS = 2

# Data directories
RAW_DATA_DIR    = "data/raw"
CLEANED_DATA_DIR = "data/cleaned"
DASHBOARD_DATA_DIR = "data/dashboard"

# Date format for file naming
DATE_FORMAT = "%Y%m%d"
```

**Rules:**

- Scrapers and pipeline modules must import constants from `config/settings.py` rather than hardcoding values.
- Do not put secrets, API keys, or tokens in `settings.py`. Use a `.env` file and `python-dotenv` for those (even if Version 1 has none).
- Keep `settings.py` flat and readable. No classes or logic in this file.

---

## 16. Clean Code and Best Practices

**Naming:**
- All variables, functions, and file names use `snake_case`.
- Function names are verb phrases: `fetch_page`, `parse_listing`, `normalize_text`, `extract_skills`.
- Variable names are descriptive: `listing_cards`, `raw_records`, `cleaned_df`, `next_page_url`.
- Avoid single-letter variable names except in short comprehensions.

**Functions:**
- Each function does one thing.
- Functions should generally fit on one screen (around 20–30 lines as a soft guide).
- Prefer early returns to reduce nesting:

```
# Preferred
def parse_single_listing(card):
    if card is None:
        return {}
    ...

# Avoid
def parse_single_listing(card):
    if card is not None:
        ...
```

**Comments:**
- Module-level docstrings explain what the module does.
- Function-level docstrings explain what the function does and what it returns.
- Inline comments explain *why*, not *what*. Avoid comments that restate obvious code.

**Avoiding duplication:**
- CSV saving logic lives in `utils/file_utils.py`, not in each scraper.
- Logging calls use `utils/logger.py`, not raw `print()` throughout the codebase.
- The skill list and role keywords live in `config/settings.py`, not scattered across files.

**Avoiding over-engineering:**
- No abstract base classes or class hierarchies for scrapers in Version 1.
- No dependency injection frameworks.
- No custom retry logic beyond a simple `try/except`.
- No async code in Version 1 (synchronous scraping is sufficient for a small number of sources).

---

## 17. Dependency Management

**Virtual environment:**
- Always use a virtual environment. The recommended approach is Python's built-in `venv`:

```
python -m venv .venv
source .venv/bin/activate       # macOS / Linux
.venv\Scripts\activate          # Windows
```

- The `.venv` folder must be added to `.gitignore`.

**`requirements.txt`:**
- All dependencies must be listed with a minimum or pinned version.
- Recommended format for flexible projects: `package>=major.minor`
- Recommended format for reproducible projects: `package==major.minor.patch`

**Example `requirements.txt` (Version 1 without Playwright):**

```
requests>=2.31
beautifulsoup4>=4.12
lxml>=5.0
pandas>=3.0
python-dotenv>=1.0
```

**Example addition if Playwright is needed:**

```
playwright>=1.44
```

After adding Playwright, also run:

```
playwright install chromium
```

**Rules:**
- Do not add a package unless it is used.
- Do not add packages for features that are out of scope for Version 1.
- Update `requirements.txt` whenever a new dependency is added.
- Do not commit `.venv/` or `__pycache__/` to version control.

---

## 18. Version 1 Limitations

The following are known technical limitations of Version 1, accepted by design:

- **No database.** All data is stored in CSV files. This limits query flexibility and performance at large scale, but is sufficient for portfolio purposes.
- **No scheduling.** The pipeline must be run manually. There is no cron job or task scheduler.
- **No incremental scraping.** Each run collects all available listings. There is no mechanism to collect only new listings since the last run.
- **No automated deduplication across runs.** Listings may appear in multiple dated raw files if re-scraped.
- **No test suite.** Version 1 does not include unit or integration tests.
- **No CLI interface.** Scrapers to run are configured by editing `run_pipeline.py`, not via command-line flags.
- **No live dashboard connection.** The dashboard must be manually refreshed by reloading the CSV files.
- **Synchronous scraping only.** Requests are made sequentially. Performance is not a concern at the current scale.
- **Skill extraction is keyword-based only.** It will miss skills that are phrased unusually or not on the predefined list.

---

## 19. Future Technical Improvements

These are technical improvements candidates for Version 2 or later, in rough priority order:

1. **Add a CLI interface** — Use `argparse` to let users choose which scrapers to run and which pipeline stages to execute without editing code.
2. **Add unit tests** — Use `pytest` to test cleaning functions, skill extraction, and field parsing logic.
3. **Add incremental scraping** — Track `job_url` values from previous runs and skip already-collected listings.
4. **Add SQLite storage** — Replace CSV files with a local SQLite database for better querying and deduplication across runs.
5. **Add scheduling** — Use APScheduler or a cron job to run the pipeline automatically on a schedule.
6. **Add async scraping** — Use `asyncio` with `httpx` or `aiohttp` to fetch multiple pages concurrently (relevant when supporting many sources).
7. **Add NLP-based skill extraction** — Replace keyword matching with a spaCy or HuggingFace model for more flexible skill detection.
8. **Add a Streamlit dashboard** — Build an in-Python dashboard as an alternative to Power BI / Tableau.
9. **Add data quality reporting** — Generate a summary report after each pipeline run showing field completeness, deduplication stats, and skill coverage.
10. **Package as a CLI tool** — Use `pyproject.toml` and `setuptools` to install the pipeline as a command-line tool.
