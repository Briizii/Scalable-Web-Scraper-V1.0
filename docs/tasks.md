# tasks.md

**Project:** Surabaya Job Market Tracker
**Version:** 1.0
**Last Updated:** 2026-06-18
**Source of Truth:** `docs/requirements.md`, `docs/design.md`, `docs/data_sources.md`

---

## Coding Agent Rules

Before starting any task, read and follow these rules.

- **Read the docs before coding.** Always read `requirements.md`, `design.md`, and `data_sources.md` before writing any code.
- **Follow requirements.md and design.md.** Do not make architectural decisions that contradict these documents.
- **Only work on the next unchecked task** unless the user explicitly instructs otherwise.
- **Do not build a universal scraper.** Each supported website gets its own scraper file. Nothing more.
- **Do not bypass login, CAPTCHA, or anti-bot systems.** If a website requires these to access job listings, skip it and mark it as excluded in `data_sources.md`.
- **Do not add extra technologies** unless explicitly required by `design.md`. No databases, no frameworks, no schedulers.
- **Follow clean code and Python best practices.** Descriptive names, small focused functions, early returns, module docstrings.
- **Use modern stable versions of the tech stack.** Python 3.14.2 is approved for this local project, pandas 3.x, requests 2.x, beautifulsoup4 4.x, playwright 1.x if needed. No outdated or experimental versions.
- **After each completed task, update `tasks.md`** by checking the box and record a brief note in `docs/session_log.md`.

---

## Phase 1 — Project Setup

Set up the local development environment and project folder structure before writing any code.

- [x] **1.1** Install Python 3.14.2. Confirm version with `python --version`.
- [x] **1.2** Create the project root folder: `Scalable-Web-Scraper-V1.0/`.
- [x] **1.3** Create and activate a virtual environment inside the project root:
  ```
  python -m venv .venv
  source .venv/bin/activate      # macOS / Linux
  .venv\Scripts\activate         # Windows
  ```
- [x] **1.4** Create the full folder structure as defined in `design.md` Section 4:
  ```
  scrapers/
  pipeline/
  utils/
  config/
  data/raw/
  data/cleaned/
  data/dashboard/
  docs/
  ```
- [x] **1.5** Create empty `__init__.py` files in `scrapers/`, `pipeline/`, and `utils/`.
- [x] **1.6** Create `requirements.txt` with initial dependencies:
  ```
  requests>=2.31
  beautifulsoup4>=4.12
  lxml>=5.0
  pandas>=3.0
  python-dotenv>=1.0
  ```
- [x] **1.7** Install dependencies: `pip install -r requirements.txt`. Confirm no errors.
- [x] **1.8** Create `.gitignore` with at minimum:
  ```
  .venv/
  __pycache__/
  *.pyc
  data/
  .env
  ```
- [x] **1.9** Create `.env.example` with placeholder content (no real secrets):
  ```
  # Add any future environment variables here
  # Example: API_KEY=your_key_here
  ```
- [x] **1.10** Initialize a git repository: `git init`. Make an initial commit with the folder structure and docs only.

---

## Phase 2 — Documentation Setup

Confirm all five documentation files exist and are complete before implementation begins.

- [x] **2.1** Confirm `docs/requirements.md` exists and has been reviewed.
- [x] **2.2** Confirm `docs/design.md` exists and has been reviewed.
- [x] **2.3** Confirm `docs/data_sources.md` exists and has been reviewed.
- [x] **2.4** Confirm `docs/tasks.md` (this file) exists and is being followed.
- [x] **2.5** Create `docs/session_log.md` (see Prompt 5 for full content, or use the placeholder below):
  ```
  # session_log.md
  **Project:** Surabaya Job Market Tracker
  **Version:** 1.0

  ---

  ## Session Log

  | Date | Task | Action | Notes |
  |---|---|---|---|
  | 2026-06-18 | Phase 1 | Project setup started | — |
  ```
- [x] **2.6** Verify all docs are internally consistent (folder names, file names, and field names match across all files).

---

## Phase 3 — Data Source Research

Complete manual research on candidate job websites before writing any scraper. Do not skip this phase.

- [x] **3.1** Read `docs/data_sources.md` Sections 2–5 (evaluation criteria, scraper types, ethical checks, field checklist).
- [ ] **3.2** Manually inspect **Glints** (`glints.com/id`):
  - Open a search for "data analyst Surabaya" without logging in.
  - Check View Page Source for job listing data.
  - Open DevTools → Network → XHR/Fetch — look for API calls returning JSON.
  - Fill in the Glints section in `data_sources.md`.
  - Note: Partially researched on 2026-06-22. Browser-visible listing pages were public, but direct scripted access hit a Glints Firewall page and Network/XHR could not be confirmed in this session.
- [x] **3.3** Manually inspect **JobStreet** (`jobstreet.co.id`):
  - Open a search for "data analyst Surabaya" without logging in.
  - Check View Page Source for job listing data.
  - Open DevTools → Network → XHR/Fetch — look for API calls returning JSON.
  - Fill in the JobStreet section in `data_sources.md`.
  - Note: Researched on 2026-06-22 and excluded from Version 1 because direct scripted access returned a Cloudflare managed challenge / 403.
- [x] **3.4** Manually inspect **Kalibrr** (`kalibrr.id`):
  - Repeat the same inspection process.
  - Fill in the Kalibrr section in `data_sources.md`.
  - Note: Researched on 2026-06-22 and conditionally approved as a Type A static HTML source. Role/location filters must be strict because Kalibrr tag/location pages can return broad matches.
- [ ] **3.5** Manually inspect **Indeed Indonesia** (`id.indeed.com`):
  - Repeat the same inspection process.
  - Note: Indeed is known to block automated requests. Test a basic `requests` call first before investing further.
  - Fill in the Indeed section in `data_sources.md`.
- [ ] **3.6** Manually inspect **LinkedIn Jobs** (`linkedin.com/jobs`):
  - Check whether job listings are visible without logging in.
  - If login is required or blocking is observed, mark as ⛔ Excluded immediately.
  - Fill in the LinkedIn section in `data_sources.md`.
- [ ] **3.7** Optionally inspect **Loker.id** and **Karir.com** as backup sources. Fill in their sections if researched.
- [ ] **3.8** After inspecting all candidates, update the **Final Source Selection Table** (Section 8 of `data_sources.md`) with the confirmed status of each source.
- [ ] **3.9** Confirm that at least **two sources** have reached ✅ status in `data_sources.md` before proceeding to Phase 4.
- [ ] **3.10** Record research findings and source decisions in `docs/session_log.md`.

---

## Phase 4 — First Scraper Implementation

Build one working scraper for the highest-confidence source identified in Phase 3. Do not build multiple scrapers at once.

### 4A — Configuration and Shared Utilities

- [x] **4.1** Create `config/settings.py` with the following constants (as defined in `design.md` Section 15):
  - `TARGET_ROLE_KEYWORDS` — list of role keyword strings
  - `TARGET_LOCATION` — `"Surabaya"`
  - `MAX_PAGES_PER_SCRAPER` — `10`
  - `REQUEST_DELAY_SECONDS` — `2`
  - `RAW_DATA_DIR` — `"data/raw"`
  - `CLEANED_DATA_DIR` — `"data/cleaned"`
  - `DASHBOARD_DATA_DIR` — `"data/dashboard"`
  - `DATE_FORMAT` — `"%Y%m%d"`
- [x] **4.2** Create `utils/logger.py` with four functions:
  - `log_info(message)` — prints `[INFO] message`
  - `log_success(message)` — prints `[SUCCESS] message`
  - `log_warning(message)` — prints `[WARNING] message`
  - `log_error(message)` — prints `[ERROR] message`
- [x] **4.3** Create `utils/file_utils.py` with at minimum:
  - `ensure_directory_exists(path)` — creates the folder if it does not exist
  - `save_records_to_csv(records, filepath)` — saves a list of dicts to a CSV file using pandas
  - `build_raw_filename(source_name)` — returns a dated filename like `raw_jobstreet_20260618.csv`
  - `get_latest_cleaned_csv(cleaned_dir)` — returns the path to the most recent cleaned CSV file

### 4B — First Scraper

- [ ] **4.4** Choose the first scraper source based on Phase 3 research results (the source with the clearest Type A or Type B classification).
- [ ] **4.5** Create `scrapers/scraper_<source>.py` for the chosen source.
- [ ] **4.6** Add a module-level docstring describing what the scraper targets.
- [ ] **4.7** Define the following constants at the top of the scraper file:
  - `BASE_URL` — the search URL with role and location filters applied
  - `SOURCE_NAME` — lowercase source identifier string (e.g., `"jobstreet"`)
  - `REQUEST_DELAY` — imported from or consistent with `config/settings.py`
- [ ] **4.8** Implement `fetch_listing_page(url) -> BeautifulSoup | None`:
  - Uses `requests.get()` with a descriptive User-Agent header.
  - Returns a `BeautifulSoup` object on success.
  - Returns `None` on any `requests` exception. Logs the error.
- [ ] **4.9** Implement `parse_single_listing(card) -> dict`:
  - Extracts all available fields from one listing card element.
  - Returns a dict matching the Standard Job Listing Schema (see `design.md` Section 7).
  - Uses `""` for any field that cannot be found — does not raise exceptions.
- [ ] **4.10** Implement `parse_listings(soup) -> list[dict]`:
  - Finds all listing card elements on one page.
  - Calls `parse_single_listing()` for each card.
  - Returns a list of dicts. Returns `[]` if no cards are found.
- [ ] **4.11** Implement `get_next_page_url(soup) -> str | None`:
  - Returns the URL of the next page of results.
  - Returns `None` if on the last page or if next page cannot be determined.
- [ ] **4.12** Implement `scrape() -> list[dict]`:
  - Starts from `BASE_URL`.
  - Loops through pages using `get_next_page_url()`.
  - Stops after `MAX_PAGES_PER_SCRAPER` pages.
  - Applies `time.sleep(REQUEST_DELAY)` between page fetches.
  - Returns all collected records as a list of dicts.
  - Returns `[]` and logs an error if the scrape fails entirely.
- [ ] **4.13** Manually test the scraper by running it from the Python REPL or a small test script. Confirm it returns a non-empty list of dicts.
- [ ] **4.14** Confirm that all Required fields (`source`, `job_title`, `company`, `location`, `job_url`, `scraped_at`) are non-empty in the returned records for at least 80% of listings.
- [ ] **4.15** Record scraper results and any issues in `docs/session_log.md`.

---

## Phase 5 — Raw Data Export

Connect the first scraper to the pipeline entry point and save raw output to CSV.

- [ ] **5.1** Create `run_pipeline.py` with the structure defined in `design.md` Section 9.
- [ ] **5.2** In `run_pipeline.py`, define `ENABLED_SCRAPERS` as a list containing the first scraper module.
- [ ] **5.3** Add a scraping loop that calls `scraper.scrape()` for each enabled scraper inside a `try/except` block.
- [ ] **5.4** On success, call `utils/file_utils.py → save_records_to_csv()` to save the records to `data/raw/raw_<source>_<date>.csv`.
- [ ] **5.5** Log success or failure for each scraper using `utils/logger.py`.
- [ ] **5.6** Run `run_pipeline.py` and confirm a raw CSV file is created in `data/raw/`.
- [ ] **5.7** Open the raw CSV and manually verify:
  - The column names match the Standard Job Listing Schema.
  - Required fields are populated.
  - No Python objects, lists, or `None` values appear in the CSV (all values are strings).
- [ ] **5.8** Record the raw output details (row count, file name, any issues) in `docs/session_log.md`.

---

## Phase 6 — Cleaning Pipeline

Build `pipeline/cleaner.py` to transform raw CSV files into a single cleaned CSV.

- [ ] **6.1** Create `pipeline/cleaner.py` with a module docstring.
- [ ] **6.2** Implement `load_raw_files(raw_dir) -> pd.DataFrame`:
  - Reads all `.csv` files from the raw data directory.
  - Concatenates them into one DataFrame.
  - Logs a warning and returns an empty DataFrame if no files are found.
- [ ] **6.3** Implement `drop_missing_required_fields(df) -> pd.DataFrame`:
  - Drops rows where any Required field is empty or NaN.
  - Required fields: `source`, `job_title`, `company`, `location`, `job_url`, `scraped_at`.
  - Logs how many rows were dropped.
- [ ] **6.4** Implement `normalize_text_fields(df) -> pd.DataFrame`:
  - Strips leading/trailing whitespace from `job_title`, `company`, `location`.
  - Applies title case or consistent casing as appropriate.
- [ ] **6.5** Implement `normalize_job_type(df) -> pd.DataFrame`:
  - Maps raw `job_type` values to: `Internship`, `Full-Time`, `Contract`, `Unknown`.
  - Case-insensitive matching. Unrecognized values map to `Unknown`.
- [ ] **6.6** Implement `parse_date_posted(df) -> pd.DataFrame`:
  - Attempts to parse `date_posted` into `YYYY-MM-DD` string format.
  - Stores `NaN` if the value cannot be parsed.
- [ ] **6.7** Implement `parse_salary(df) -> pd.DataFrame`:
  - Retains `salary_raw` as-is.
  - Attempts to extract numeric values into `salary_min` and `salary_max` columns.
  - Stores `NaN` if salary data is missing or unparseable.
- [ ] **6.8** Implement `filter_by_location(df) -> pd.DataFrame`:
  - Keeps rows where `location` contains `"Surabaya"` (case-insensitive).
  - Adds a boolean `location_flagged` column for rows with missing or unrecognized locations.
  - Logs how many rows were filtered out.
- [ ] **6.9** Implement `filter_by_role(df) -> pd.DataFrame`:
  - Keeps rows where `job_title` matches any keyword from `TARGET_ROLE_KEYWORDS` in `config/settings.py`.
  - Case-insensitive keyword matching.
  - Logs how many rows were filtered out.
- [ ] **6.10** Implement `deduplicate(df) -> pd.DataFrame`:
  - Removes duplicate rows based on the combination of `job_title`, `company`, and `location`.
  - When duplicates exist, retains the row with the most non-empty fields.
  - Logs how many duplicates were removed.
- [ ] **6.11** Implement `clean(raw_dir, output_path) -> None`:
  - Calls each cleaning function in order (see `design.md` Section 10 for the correct sequence).
  - Saves the final DataFrame to `output_path` as a CSV.
  - Logs the final row count.
- [ ] **6.12** Wire `clean()` into `run_pipeline.py` as Stage 2, running after scraping completes.
- [ ] **6.13** Run the full pipeline and confirm `data/cleaned/cleaned_jobs_<date>.csv` is created.
- [ ] **6.14** Open the cleaned CSV and verify:
  - Only Surabaya listings are present.
  - Only target role listings are present.
  - No duplicate rows from the same source.
  - Required fields are populated.
  - `date_posted` values are in `YYYY-MM-DD` format where parseable.
- [ ] **6.15** Record cleaning results (row counts before and after each step) in `docs/session_log.md`.

---

## Phase 7 — Skill Extraction

Build `pipeline/skill_extractor.py` as an optional, skippable step in the pipeline.

- [ ] **7.1** Create `pipeline/skill_extractor.py` with a module docstring.
- [ ] **7.2** Define `SKILL_LIST` as a list of canonical skill names (see `design.md` Section 11 for the starting set). Store it in `config/settings.py` or at the top of this module.
- [ ] **7.3** Define `SKILL_ALIASES` as a dict mapping common variations to canonical names (e.g., `"ms excel"` → `"Excel"`, `"power bi"` → `"Power BI"`).
- [ ] **7.4** Implement `normalize_skill_text(text) -> str`:
  - Lowercases and strips the input text.
  - Applies alias normalization from `SKILL_ALIASES`.
- [ ] **7.5** Implement `extract_skills(text) -> str`:
  - Accepts a string (from `skills_raw` or `description_snippet`).
  - Returns a comma-separated string of canonical skills found in the text.
  - Returns `""` if no skills are matched.
- [ ] **7.6** Implement `run_extraction(cleaned_csv_path) -> None`:
  - Reads the cleaned CSV.
  - Applies `extract_skills()` to each row using `skills_raw` and `description_snippet`.
  - Adds a `skills_cleaned` column.
  - Saves the updated DataFrame back to the same path.
  - Logs how many rows had at least one skill matched.
- [ ] **7.7** Wire `run_extraction()` into `run_pipeline.py` as Stage 3, running after cleaning.
- [ ] **7.8** Run the full pipeline and confirm `skills_cleaned` column is present in the cleaned CSV.
- [ ] **7.9** Spot-check 5–10 rows manually. Verify that extracted skills are accurate and correctly normalized.
- [ ] **7.10** Confirm that rows with no skill data return `""` in `skills_cleaned`, not errors.
- [ ] **7.11** Record skill extraction results in `docs/session_log.md`.

---

## Phase 8 — Multiple Source Integration

Only begin this phase after Phase 5 (raw data export) is verified working for the first source.

- [ ] **8.1** Choose the second source to implement based on the ✅ approved sources in `data_sources.md`.
- [ ] **8.2** Create `scrapers/scraper_<source2>.py` following the same structure as the first scraper (Phases 4.4–4.12).
- [ ] **8.3** Test the second scraper independently. Confirm it returns valid records matching the Standard Job Listing Schema.
- [ ] **8.4** Add the second scraper to `ENABLED_SCRAPERS` in `run_pipeline.py`.
- [ ] **8.5** Run the full pipeline with both scrapers enabled. Confirm:
  - Two raw CSV files are created in `data/raw/`.
  - Both sources appear in the cleaned CSV (`source` column).
  - The pipeline continues if one scraper fails (test by temporarily breaking one scraper and confirming the other still runs).
- [ ] **8.6** Check for cross-source duplicates in the cleaned CSV. Confirm `deduplicate()` handles them correctly.
- [ ] **8.7** Record results and row counts from the two-source run in `docs/session_log.md`.
- [ ] **8.8** If a third source is approved and time permits, repeat tasks 8.1–8.7 for that source.

---

## Phase 9 — Dashboard Data Preparation

Build `pipeline/dashboard_prep.py` to produce flat, analysis-ready CSV files.

- [ ] **9.1** Create `pipeline/dashboard_prep.py` with a module docstring.
- [ ] **9.2** Implement `prepare_jobs_table(df) -> pd.DataFrame`:
  - Selects the columns needed for the main dashboard table.
  - Columns: `source`, `job_title`, `company`, `location`, `job_type`, `salary_min`, `salary_max`, `date_posted`, `job_url`, `skills_cleaned`, `experience_level`, `scraped_at`.
  - Renames columns if needed for dashboard readability.
- [ ] **9.3** Implement `prepare_skills_table(df) -> pd.DataFrame`:
  - Takes the cleaned DataFrame.
  - Splits `skills_cleaned` on `","` to get individual skills.
  - Explodes each listing into one row per skill (see `design.md` Section 12 for the example).
  - Returns a DataFrame with columns: `job_title`, `company`, `source`, `skill`.
  - Strips whitespace from skill values.
  - Drops rows where `skill` is empty.
- [ ] **9.4** Implement `run_preparation(cleaned_csv_path, output_dir) -> None`:
  - Reads the cleaned CSV.
  - Calls `prepare_jobs_table()` and saves to `data/dashboard/dashboard_jobs.csv`.
  - Calls `prepare_skills_table()` and saves to `data/dashboard/dashboard_skills.csv`.
  - Logs file names and row counts for each output.
- [ ] **9.5** Wire `run_preparation()` into `run_pipeline.py` as Stage 4, running after skill extraction.
- [ ] **9.6** Run the full pipeline end to end. Confirm both dashboard CSV files are created.
- [ ] **9.7** Open `dashboard_jobs.csv` and verify all expected columns are present and populated.
- [ ] **9.8** Open `dashboard_skills.csv` and verify:
  - Each row contains exactly one skill.
  - Skills are correctly split from the comma-separated `skills_cleaned` values.
  - No empty skill rows are present.
- [ ] **9.9** Record dashboard preparation results in `docs/session_log.md`.

---

## Phase 10 — Power BI / Tableau Dashboard Instructions

Build the dashboard manually in Power BI Desktop or Tableau using the exported CSV files. This phase produces no Python code.

- [ ] **10.1** Open Power BI Desktop (or Tableau Public/Desktop).
- [ ] **10.2** Load `data/dashboard/dashboard_jobs.csv` as the primary data source.
- [ ] **10.3** Load `data/dashboard/dashboard_skills.csv` as a secondary data source.
- [ ] **10.4** Build the following required visualizations (minimum):
  - [ ] **10.4a** Bar chart: Number of listings by `source`.
  - [ ] **10.4b** Bar chart: Top 10 companies by listing count.
  - [ ] **10.4c** Bar chart: Top 15 skills by frequency (from `dashboard_skills.csv`).
  - [ ] **10.4d** Line or bar chart: Listings by `date_posted` (over time).
  - [ ] **10.4e** Bar chart: Listing count by job role / `job_title` category.
- [ ] **10.5** Optionally build:
  - [ ] **10.5a** Distribution of `job_type` (Internship vs Full-Time vs Contract).
  - [ ] **10.5b** Salary range distribution (if salary data is available).
  - [ ] **10.5c** Skills by source or company.
- [ ] **10.6** Add a dashboard title and brief description.
- [ ] **10.7** Export the dashboard as a PDF or image for portfolio use.
- [ ] **10.8** Record dashboard build notes and screenshots in `docs/session_log.md`.

---

## Phase 11 — Testing and Validation

Validate the full pipeline output before portfolio publication.

- [ ] **11.1** Run the full pipeline from scratch on a clean `data/` directory. Confirm all four stages complete without errors.
- [ ] **11.2** Confirm raw CSV files are created with the correct naming format: `raw_<source>_<date>.csv`.
- [ ] **11.3** Confirm the cleaned CSV contains only Surabaya listings in target roles.
- [ ] **11.4** Confirm no duplicate listings exist in the cleaned CSV (same `job_title` + `company` + `location`).
- [ ] **11.5** Confirm Required fields (`source`, `job_title`, `company`, `location`, `job_url`, `scraped_at`) are non-empty in at least 80% of cleaned rows.
- [ ] **11.6** Confirm `skills_cleaned` is populated for all rows where `skills_raw` or `description_snippet` contained recognizable skills.
- [ ] **11.7** Confirm `dashboard_jobs.csv` and `dashboard_skills.csv` load correctly in Power BI or Tableau.
- [ ] **11.8** Simulate a scraper failure: temporarily make one scraper return an empty list or raise an exception. Confirm the pipeline continues and saves output from the remaining scraper(s).
- [ ] **11.9** Confirm that re-running the pipeline does not corrupt or append to existing dashboard CSV files (files should be overwritten cleanly on each run).
- [ ] **11.10** Record all test results and pass/fail status in `docs/session_log.md`.

---

## Phase 12 — Code Quality and Best Practice Checks

Review the full codebase against the standards defined in `requirements.md` Section 12 and `design.md` Section 16.

- [ ] **12.1** Review all files for clear, descriptive variable and function names using `snake_case`.
- [ ] **12.2** Confirm that each scraper module contains only logic for its assigned source and nothing else.
- [ ] **12.3** Confirm that cleaning logic lives entirely in `pipeline/cleaner.py` and is not mixed into any scraper.
- [ ] **12.4** Confirm that dashboard preparation logic lives entirely in `pipeline/dashboard_prep.py`.
- [ ] **12.5** Confirm that skill extraction logic lives entirely in `pipeline/skill_extractor.py`.
- [ ] **12.6** Check for unnecessary code duplication. CSV saving, logging, and directory creation should each exist in one place only.
- [ ] **12.7** Check every scraper's `parse_single_listing()` function: confirm missing fields default to `""` and do not raise exceptions.
- [ ] **12.8** Check `run_pipeline.py`: confirm each scraper call is wrapped in a `try/except` block so one failure does not stop the pipeline.
- [ ] **12.9** Review `requirements.txt`: confirm all listed packages are actually used. Remove any that are not.
- [ ] **12.10** Review `requirements.txt`: confirm all versions are stable, not beta or pre-release.
- [ ] **12.11** Confirm no end-of-life Python version is required anywhere in the code or documentation.
- [ ] **12.12** Review all inline comments: remove any that simply restate what the code does. Keep comments that explain *why*.
- [ ] **12.13** Confirm every module has a module-level docstring explaining its purpose.
- [ ] **12.14** Confirm every non-trivial function has at least a one-line docstring or a clear name that makes its purpose obvious.
- [ ] **12.15** Run the full project from start to finish using real or sample data. Confirm everything works end to end after the code quality review.

---

## Phase 13 — Portfolio Polish

Prepare the project for public portfolio presentation.

- [ ] **13.1** Write `README.md` with the following sections:
  - Project overview (2–3 sentences)
  - Pipeline diagram (text-based is fine, matching the one in `design.md`)
  - Requirements: Python version, how to create a virtual environment
  - Installation: `pip install -r requirements.txt`
  - How to run: `python run_pipeline.py`
  - Output files: what is created and where
  - Dashboard: brief note on loading the CSV files into Power BI or Tableau
  - Data ethics statement (one short paragraph)
  - Tech stack list
- [ ] **13.2** Confirm `data/` is in `.gitignore` and no raw or cleaned CSV files are committed to the repository.
- [ ] **13.3** Confirm `.env` (if created) is in `.gitignore`.
- [ ] **13.4** Confirm `__pycache__/` and `.pyc` files are in `.gitignore`.
- [ ] **13.5** Review all docstrings and comments one final time for clarity and spelling.
- [ ] **13.6** Take a screenshot or export of the completed dashboard for the portfolio.
- [ ] **13.7** Make a final git commit with a descriptive message (e.g., `"Version 1 complete — two sources, full pipeline, dashboard ready"`).
- [ ] **13.8** Push to a public GitHub repository (if intended for portfolio sharing).
- [ ] **13.9** Record the final project status and any known limitations in `docs/session_log.md`.

---

## Phase 14 — Future Improvements

These tasks are out of scope for Version 1. Record them here for planning Version 2.

- [ ] **14.1** Add a third or fourth job source scraper after completing all Version 1 tasks.
- [ ] **14.2** Add a CLI interface using `argparse` to allow selecting scrapers and pipeline stages from the command line.
- [ ] **14.3** Add incremental scraping: track previously collected `job_url` values and skip already-collected listings.
- [ ] **14.4** Replace CSV storage with SQLite for better deduplication across runs.
- [ ] **14.5** Add a task scheduler (APScheduler or cron) for automated periodic scraping.
- [ ] **14.6** Add `pytest` unit tests for cleaning functions, skill extraction, and field parsing.
- [ ] **14.7** Expand the `SKILL_LIST` in `config/settings.py` based on observed listings.
- [ ] **14.8** Improve skill extraction using partial phrase matching or a larger skills taxonomy.
- [ ] **14.9** Add a Streamlit or Dash web dashboard as an alternative to Power BI / Tableau.
- [ ] **14.10** Add a data quality report: after each pipeline run, print a summary of field completeness, row counts per stage, and skill coverage.
- [ ] **14.11** Add async HTTP requests using `httpx` or `aiohttp` for faster multi-page scraping.
- [ ] **14.12** Package the project with `pyproject.toml` so it can be installed as a CLI tool.

---

## Progress Summary

Update this table after completing each phase.

| Phase | Description | Status |
|---|---|---|
| 1 | Project Setup | ✅ Complete |
| 2 | Documentation Setup | ✅ Complete |
| 3 | Data Source Research | 🔍 In progress |
| 4 | First Scraper Implementation | 🔍 In progress |
| 5 | Raw Data Export | 🔲 Not started |
| 6 | Cleaning Pipeline | 🔲 Not started |
| 7 | Skill Extraction | 🔲 Not started |
| 8 | Multiple Source Integration | 🔲 Not started |
| 9 | Dashboard Data Preparation | 🔲 Not started |
| 10 | Power BI / Tableau Dashboard | 🔲 Not started |
| 11 | Testing and Validation | 🔲 Not started |
| 12 | Code Quality Checks | 🔲 Not started |
| 13 | Portfolio Polish | 🔲 Not started |
| 14 | Future Improvements | 🔲 Backlog |

**Status legend:**

| Symbol | Meaning |
|---|---|
| 🔲 | Not started |
| 🔍 | In progress |
| ✅ | Complete |
| ⏸️ | Blocked or paused |
| ⛔ | Skipped / out of scope |
