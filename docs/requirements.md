# requirements.md

**Project:** Surabaya Job Market Tracker
**Version:** 1.0
**Last Updated:** 2026-06-18

---

## 1. Project Overview

The Surabaya Job Market Tracker is a beginner-friendly but professional Python data project. It collects public job listing data for Data Analyst, Data Science, and Business Intelligence internship roles in Surabaya, Indonesia.

The project covers the full pipeline from data collection to a visual dashboard:

```
Selected job websites
→ Python scrapers
→ raw CSV files
→ pandas cleaning / filtering
→ cleaned CSV files
→ dashboard-ready CSV files
→ Power BI or Tableau dashboard
```

The project is designed for portfolio purposes. It demonstrates practical skills in web scraping, data cleaning, and data visualization using a clean, modular, and maintainable codebase.

---

## 2. Project Goal

The primary goal is to build a working data pipeline that:

- Collects public job listing data from a curated set of supported Indonesian job websites.
- Produces standardized, cleaned datasets suitable for analysis and dashboarding.
- Gives meaningful insight into the Surabaya internship job market for data-related roles.

The secondary goal is to demonstrate good data engineering practices in a beginner-friendly way, making the project readable and understandable without requiring advanced knowledge.

---

## 3. Target User

**Primary user:** The project owner, who uses the collected data to build a portfolio dashboard and understand the local internship job market.

**Secondary user:** Other learners or junior data practitioners who read the code as a learning reference.

The project should be readable and understandable by someone with basic Python knowledge. It should not require advanced engineering skills to run or maintain.

---

## 4. Target Job Roles

The scraper should collect listings for the following job roles only:

- Data Analyst (internship / magang)
- Data Science / Data Scientist (internship / magang)
- Business Intelligence / BI Analyst (internship / magang)

Related roles that may be included if closely relevant:

- Data Engineering (internship)
- Analytics Engineer (internship)

Roles outside these categories should be excluded during the cleaning step.

---

## 5. Target Location

- **Primary location:** Surabaya, East Java, Indonesia
- **Acceptable additions:** Remote roles where the employer is based in Surabaya, or hybrid roles explicitly listing Surabaya as the base location.

Listings with no location data should be retained in the raw data but flagged during cleaning. They should not be included in the dashboard-ready dataset unless the location can be inferred.

---

## 6. Supported Source Policy

The project uses a **Level 1 scraper approach**:

- Only a fixed list of supported job websites will be scraped.
- The system is not a universal scraper. It does not attempt to scrape every website.
- Each supported website will have its own dedicated scraper module.
- Scrapers are independent of each other. One scraper failing must not stop others from running.
- The user can choose which supported sources to run.
- New sources can be added in future versions by creating a new scraper module.

Supported sources for Version 1 will be defined separately in `docs/data_sources.md`.

---

## 7. Required Data Fields

Each collected job listing should capture the following fields. Fields marked as **Required** must be present. Fields marked as **Optional** should be captured if available.

| Field | Status | Description |
|---|---|---|
| `job_title` | Required | The job title as listed on the source website |
| `company` | Required | The name of the hiring company |
| `location` | Required | City or region where the job is based |
| `job_type` | Optional | Employment type (internship, full-time, contract, etc.) |
| `salary_raw` | Optional | Salary information as it appears on the source (unformatted) |
| `date_posted` | Optional | The date the listing was posted or last updated |
| `job_url` | Required | Direct URL to the original job listing |
| `source` | Required | Lowercase name of the website where the listing was found |
| `scraped_at` | Required | Timestamp of when the data was collected |
| `skills_raw` | Optional | Raw skill text from the job description, if available |
| `experience_level` | Optional | Required experience level (entry-level, fresh graduate, etc.) |
| `description_snippet` | Optional | A short excerpt from the job description, if available |

Fields that are not available from a specific source should be stored as empty strings or `NaN`, not removed from the dataset.

---

## 8. Data Cleaning Requirements

The cleaning step transforms raw CSV files into cleaned CSV files. The following rules apply:

**Deduplication:**
- Remove duplicate listings with the same `job_title`, `company`, and `location`.
- If duplicates exist across sources, retain the one with the most complete data.

**Location filtering:**
- Keep only listings where `location` contains "Surabaya" or is tagged as remote/hybrid with a Surabaya base.
- Listings with missing or ambiguous locations should be flagged but not automatically deleted.

**Role filtering:**
- Keep only listings relevant to the target job roles defined in Section 4.
- Filtering should use keyword matching on `job_title` (case-insensitive).

**Field normalization:**
- Normalize `job_title` values to a consistent format (strip extra whitespace, fix inconsistent casing).
- Normalize `company` values similarly.
- Normalize `location` values to a consistent format.
- Standardize `job_type` values to a controlled vocabulary (e.g., Internship, Full-Time, Contract, Unknown).

**Date handling:**
- Parse `date_posted` into a standard `YYYY-MM-DD` format where possible.
- If the date cannot be parsed, store as `NaN`.

**Salary handling:**
- Retain `salary_raw` as-is from the source.
- Attempt to extract a numeric salary range into separate `salary_min` and `salary_max` columns if the format allows.
- If salary data is missing or unparseable, store as `NaN`.

**Missing fields:**
- Never drop a row solely because optional fields are missing.
- Only drop rows missing Required fields (see Section 7) that cannot be recovered.

---

## 9. Skill Extraction Requirements

If `skills_raw` data is available, the cleaning pipeline should attempt to extract individual skills into a structured format.

Requirements:

- Extract a list of skills mentioned in the job description or skills field.
- Normalize skill names to a consistent format (e.g., "Ms. Excel" → "Excel", "python" → "Python").
- Store extracted skills as a comma-separated string in a `skills_cleaned` column.
- A predefined list of relevant skills should be used for matching (e.g., Python, SQL, Excel, Tableau, Power BI, R, Machine Learning, Statistics, etc.).
- Skills not on the predefined list may be captured as-is or ignored, depending on implementation.
- If no skills can be extracted, store `skills_cleaned` as an empty string or `NaN`.

This step is optional for Version 1 and should be implemented as a separate, modular function that can be skipped without breaking the pipeline.

---

## 10. Output Requirements

The pipeline must produce the following output files:

**Raw data:**
- One raw CSV file per scraper run, per source (e.g., `raw_jobstreet_20260618.csv`).
- Raw files must not be modified after creation. They serve as the source of truth for re-processing.

**Cleaned data:**
- One combined cleaned CSV file after running the cleaning pipeline (e.g., `cleaned_jobs_20260618.csv`).
- Contains all valid listings after deduplication, filtering, and normalization.

**Dashboard-ready data:**
- One or more CSV files optimized for dashboarding (e.g., `dashboard_jobs.csv`, `dashboard_skills.csv`).
- Dashboard-ready files may aggregate, reshape, or summarize data as needed for visualization.

All output files should be stored in a clearly named output directory. File naming should include a date stamp where relevant.

---

## 11. Dashboard Requirements

The dashboard should be buildable in Power BI or Tableau using the dashboard-ready CSV files as the data source.

**Required visualizations (minimum):**

- Number of active internship listings by source
- Distribution of listings by company
- Top skills required across all listings
- Listings over time (by `date_posted`)
- Listing count by job role / job title category

**Optional visualizations:**

- Salary range distribution (if salary data is available)
- Remote vs on-site vs hybrid breakdown
- Skills by company or job title

The dashboard does not need to be connected live to the scraper. It should be refreshable by re-running the pipeline and reloading the CSV files.

---

## 12. Code Quality Requirements

The codebase must follow these standards:

**Modularity:**
- Scraping, cleaning, skill extraction, and dashboard preparation must be separate modules or scripts.
- Each scraper must be in its own file with a single clear responsibility.
- Shared utilities (e.g., CSV saving, logging) should be in a shared module.

**Readability:**
- Variable and function names must be descriptive and written in `snake_case`.
- Functions should do one thing and be reasonably short.
- Avoid deeply nested logic. Prefer early returns and guard clauses.

**Error handling:**
- Each scraper must handle network errors, missing fields, and unexpected HTML structures gracefully.
- A failed scraper must log the error and continue. It must not crash the whole pipeline.
- Missing optional fields should default to an empty string or `NaN`, not raise exceptions.

**Comments and documentation:**
- Each module should have a brief docstring explaining its purpose.
- Each function should have a short docstring or inline comment if its purpose is not immediately obvious.
- Complex logic should include inline comments.

**No over-engineering:**
- Do not use design patterns, abstractions, or frameworks that are not necessary for the current scope.
- Prefer simple, readable code over clever or highly optimized code.
- Do not add dependencies unless they solve a clear, specific problem.

---

## 13. Tech Stack Version Requirements

The project must use the following tech stack with modern stable versions:

| Tool | Version Policy | Notes |
|---|---|---|
| Python | 3.14.2 for this local project | User-approved local version; do not use end-of-life Python versions |
| pandas | 3.x (latest stable) | Do not use pandas 1.x or 2.x unless forced by a dependency conflict |
| requests | 2.x (latest stable) | Primary HTTP library for static pages |
| BeautifulSoup | 4.x (latest stable) | HTML parsing; install via `beautifulsoup4` package |
| Playwright | 1.x (latest stable) | Only use when JavaScript rendering is required; do not add if not needed |
| lxml | latest stable | Optional HTML parser for BeautifulSoup; preferred for performance |
| python-dotenv | latest stable | For managing environment variables and configuration if needed |

**Version policy rules:**

- Do not use beta, release candidate, or experimental versions.
- Do not use end-of-life Python versions (3.10 or below).
- Do not add new dependencies without a clear reason.
- Each added dependency must be listed in `requirements.txt` with a pinned or minimum version.

---

## 14. Ethical and Legal Boundaries

The project must operate within the following ethical and legal boundaries:

**Allowed:**
- Scraping publicly visible job listing pages without authentication.
- Collecting job title, company name, location, salary (if public), and job description text.
- Storing collected data locally for personal portfolio and analysis purposes.
- Respecting `robots.txt` guidelines where applicable.
- Using reasonable request delays to avoid overloading servers.

**Not allowed:**
- Scraping pages that require login or account creation.
- Bypassing CAPTCHAs or anti-bot systems.
- Collecting private user data, recruiter personal contact information, or applicant data.
- Sending excessive or automated high-volume requests to any website.
- Redistributing scraped data publicly or commercially.
- Violating the Terms of Service of any source website for commercial gain.

---

## 15. Out of Scope for Version 1

The following features are explicitly out of scope for Version 1:

- Scraping every job website (only supported sources are allowed)
- Real-time or scheduled automated scraping (runs are manual)
- A web application or API layer
- Database storage (PostgreSQL, MongoDB, etc.)
- Machine learning or predictive modeling
- Natural language processing beyond simple keyword extraction
- Notifications or alerts for new listings
- User authentication or multi-user support
- Deployment to a server or cloud environment
- Automatic dashboard refresh or live data connection

---

## 16. Success Criteria

Version 1 is considered successful when:

- [ ] At least two supported job websites are scraped successfully.
- [ ] The pipeline produces a raw CSV, a cleaned CSV, and a dashboard-ready CSV.
- [ ] The cleaned dataset contains no obvious duplicates from the same source.
- [ ] All Required fields (Section 7) are present and non-empty for at least 80% of listings.
- [ ] One scraper failing does not prevent the others from completing.
- [ ] The dashboard-ready CSV loads correctly into Power BI or Tableau.
- [ ] At least three dashboard visualizations are created from the data.
- [ ] The codebase is modular, with scraping, cleaning, and preparation in separate files.
- [ ] The project runs from end to end with a single script or clear step-by-step instructions.
- [ ] A `README.md` explains how to install dependencies and run the pipeline.

---

## 17. Future Improvements

The following improvements are candidates for Version 2 or later:

- Add support for more job listing sources (Glints, LinkedIn, Kalibrr, etc.)
- Add scheduled scraping using a task scheduler (cron, APScheduler, or Prefect)
- Store data in a lightweight database (SQLite) instead of CSV files
- Add more sophisticated skill extraction using NLP or a larger skills taxonomy
- Build a simple web-based dashboard using Streamlit or Dash
- Add a configuration file so users can customize target roles and locations without editing code
- Implement incremental scraping to only collect new listings since the last run
- Add data quality checks and validation reports
- Add unit tests for the cleaning and extraction functions
- Package the project as a reusable CLI tool
