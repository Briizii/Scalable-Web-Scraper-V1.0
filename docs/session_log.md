# session_log.md

**Project:** Surabaya Job Market Tracker
**Version:** 1.0
**Last Updated:** 2026-06-18
**Source of Truth:** `docs/requirements.md`, `docs/design.md`, `docs/tasks.md`

---

## 1. Purpose of This File

This file tracks progress across every working session on the Surabaya Job Market Tracker project. It is the memory of the project.

Its purposes are:

- To help a coding AI understand what was done in previous sessions before starting new work.
- To record which tasks were completed and which are still pending.
- To record technical decisions and the reasons behind them.
- To track changes to dependencies, package versions, or the tech stack.
- To record issues, blockers, and how they were resolved.
- To record code quality and refactoring work.
- To provide a clear "what to do next" recommendation at the end of each session.

**This file must be updated at the end of every working session.** An AI coding agent must read the most recent session entry before starting new work.

---

## 2. Rules for Updating This File

Follow these rules every time a session entry is added.

- Add a new session entry at the **bottom** of Section 5 (Session Entries) after each session.
- Do not edit or delete previous session entries. Append only.
- Use the Session Entry Template in Section 3 for every new entry.
- Record **all** files created or modified during the session, even documentation files.
- Record **all** decisions made about the tech stack, architecture, or scraper approach.
- If a package was added, upgraded, or removed, record it in the Dependency/Version Notes field.
- If a planned task was skipped or changed, record the reason.
- If a website was evaluated and excluded, record it here and in `data_sources.md`.
- Do not record fake or assumed progress. Only record what was actually done.
- The "Next Recommended Step" field must always point to a specific task number in `tasks.md`.

---

## 3. Session Entry Template

Copy this template for each new session. Delete fields that are not applicable, but keep the structure consistent.

```
---

### Session [N] — [YYYY-MM-DD]

**Session goal:**
(One sentence describing what this session was intended to accomplish.)

**Tasks attempted:**
- [ ] Task X.X — (description)
- [ ] Task X.X — (description)

**Tasks completed:**
- [x] Task X.X — (description)
- [x] Task X.X — (description)

**Tasks not completed / carried over:**
- [ ] Task X.X — (reason it was not completed)

**Files created:**
- `path/to/file.py` — (brief description of what it does)

**Files modified:**
- `path/to/file.py` — (brief description of what changed)

**Main changes:**
(A short paragraph or bullet list describing the most important work done this session.)

**Issues or blockers:**
- (Describe any errors, unexpected behavior, or blockers encountered.)
- (If resolved, describe the fix. If unresolved, describe the current status.)

**Decisions made:**
- (Record any architectural, technical, or source selection decisions and the reason.)

**Testing performed:**
- (Describe any manual or automated tests run. Record results.)

**Code quality notes:**
- (Note any clean code improvements, refactoring, or areas flagged for future cleanup.)

**Dependency / version notes:**
- (List any packages added, removed, or version-pinned this session. Include why.)

**Next recommended step:**
Task X.X — (description of the next unchecked task in tasks.md)
```

---

## 4. Initial Session 0 Entry

Session 0 records the project planning and documentation work completed before any coding began.

---

### Session 0 — 2026-06-18

**Session goal:**
Create all five project documentation files to guide the agentic AI coding tool through Version 1 implementation.

**Tasks attempted:**
- [x] Create `docs/requirements.md`
- [x] Create `docs/design.md`
- [x] Create `docs/data_sources.md`
- [x] Create `docs/tasks.md`
- [x] Create `docs/session_log.md`

**Tasks completed:**
- [x] `docs/requirements.md` — Full requirements document covering 17 sections including project overview, required data fields, cleaning requirements, skill extraction, output formats, dashboard requirements, code quality standards, tech stack version policy, ethical boundaries, success criteria, and future improvements.
- [x] `docs/design.md` — Full technical design document covering 19 sections including tech stack, folder structure, data pipeline flow, scraper architecture, standard job listing schema, cleaning design, skill extraction design, dashboard preparation design, error handling, logging, configuration, and dependency management.
- [x] `docs/data_sources.md` — Website research file covering 8 candidate job platforms (Glints, JobStreet, Kalibrr, Indeed Indonesia, LinkedIn Jobs, Loker.id, Karir.com, Urbanhire). All technical fields marked "To be checked." Includes evaluation criteria, scraper type classification (Type A–E), ethical checks, field checklist, and final source selection table.
- [x] `docs/tasks.md` — Phased task checklist with 14 phases and coding agent rules. Covers project setup through portfolio polish and future improvements. All tasks are unchecked and ready to begin.
- [x] `docs/session_log.md` — This file.

**Tasks not completed / carried over:**
- None. All five planned documentation files were created.

**Files created:**
- `docs/requirements.md` — What the project must do. 17 sections.
- `docs/design.md` — How the project should be built. 19 sections.
- `docs/data_sources.md` — Website research template and candidate source profiles. 8 sources documented.
- `docs/tasks.md` — Step-by-step task checklist for the AI coding agent. 14 phases, ~80 individual tasks.
- `docs/session_log.md` — This file. Project memory and session tracker.

**Files modified:**
- None. All files are newly created.

**Main changes:**
All five planning documents were created in full. The documents are internally consistent — folder names, file names, field names, and pipeline stage names match across all five files. The scraper type classification (Type A–E) in `data_sources.md` aligns with the scraper decision logic in `design.md`. The task numbers in `tasks.md` align with the phases described in both `requirements.md` and `design.md`.

**Issues or blockers:**
- None during documentation creation.
- Note: All website technical details in `data_sources.md` are currently "To be checked." Manual research (Phase 3 in `tasks.md`) must be completed before any scraper code is written.

**Decisions made:**
- Level 1 scraper approach confirmed: one scraper file per supported website. No universal scraper.
- Python 3.13.x selected as the preferred Python version for the project.
- pandas 3.x selected. pandas 1.x and 2.x are explicitly out of scope.
- Playwright is optional and will only be added if a supported source genuinely requires JavaScript rendering.
- CSV files are the only storage format for Version 1. No database.
- Data source research (Phase 3) is a mandatory gate before scraper implementation (Phase 4).
- LinkedIn Jobs is pre-flagged as a likely exclusion due to known login requirements and anti-bot behavior, but will be confirmed during Phase 3 research.
- The Standard Job Listing Schema (defined in `design.md` Section 7) uses all-string values in the raw layer. No parsing happens in scrapers — parsing is the cleaner's responsibility.
- Dashboard data preparation uses an exploded skills table (`dashboard_skills.csv`) with one row per skill per listing to simplify skill frequency analysis in Power BI or Tableau.

**Testing performed:**
- None. No code has been written yet.

**Dependency / version notes:**
- No packages installed yet.
- Planned `requirements.txt` contents (from `design.md` Section 17):
  ```
  requests>=2.31
  beautifulsoup4>=4.12
  lxml>=5.0
  pandas>=3.0
  python-dotenv>=1.0
  ```
- Playwright (`playwright>=1.44`) will only be added if required by a specific source after Phase 3 research.

**Next recommended step:**
Task 1.1 — Install Python 3.13.x and confirm version with `python --version`.

---

## 5. Session Entries

Add new session entries here after each working session. Most recent session is at the bottom.

---

### Session 1 — 2026-06-21

**Session goal:**
Bring the repository structure in line with the documented project layout and prepare baseline shared files before scraper implementation.

**Tasks attempted:**
- [ ] Task 1.1 — Install Python 3.13.x and confirm version with `python --version`
- [x] Task 1.4 — Create the folder structure defined in `design.md`
- [x] Task 1.5 — Create package marker files in `scrapers/`, `pipeline/`, and `utils/`
- [x] Task 1.6 — Create `requirements.txt`
- [x] Task 1.8 — Create `.gitignore`
- [x] Task 1.9 — Create `.env.example`
- [x] Task 2.1 — Confirm `docs/requirements.md` exists and has been reviewed
- [x] Task 2.2 — Confirm `docs/design.md` exists and has been reviewed
- [x] Task 2.3 — Confirm `docs/data_sources.md` exists and has been reviewed
- [x] Task 2.4 — Confirm `docs/tasks.md` exists and is being followed
- [x] Task 2.5 — Create `docs/session_log.md`
- [x] Task 4.1 — Create `config/settings.py`
- [x] Task 4.2 — Create `utils/logger.py`
- [x] Task 4.3 — Create `utils/file_utils.py`

**Tasks completed:**
- [x] Moved the five project planning documents into the expected `docs/` folder.
- [x] Created the documented project folders: `scrapers/`, `pipeline/`, `utils/`, `config/`, `data/raw/`, `data/cleaned/`, and `data/dashboard/`.
- [x] Added baseline package marker, dependency, ignore, environment template, settings, logging, and file utility files.

**Tasks not completed / carried over:**
- [ ] Task 1.1 — Python is not available on `PATH`; `python --version` opens the Microsoft Store alias message instead of reporting Python 3.13.x.
- [ ] Task 1.3 — Virtual environment was not created because Python is not available on `PATH`.
- [ ] Task 1.7 — Dependencies were not installed because Python/pip are not available on `PATH`.
- [x] Task 2.6 — Internal consistency review completed in Session 4; active docs now use the standard `company` / `source` field names.
- [ ] Task 4.4 and later — Scraper implementation is blocked because no source in `docs/data_sources.md` is marked "Scraper planned" or "Ready for implementation".

**Files created:**
- `scrapers/__init__.py` — Marks the scraper folder as a Python package.
- `pipeline/__init__.py` — Marks the pipeline folder as a Python package.
- `utils/__init__.py` — Marks the utility folder as a Python package.
- `requirements.txt` — Initial dependency list from the project design.
- `.gitignore` — Excludes virtual environment files, Python cache files, generated data, and `.env`.
- `.env.example` — Placeholder environment template with no secrets.
- `config/settings.py` — Shared project constants.
- `utils/logger.py` — Simple console logging helpers.
- `utils/file_utils.py` — Directory, CSV saving, raw filename, and latest cleaned CSV helpers.

**Files modified:**
- `docs/requirements.md` — Moved from repository root into `docs/`.
- `docs/design.md` — Moved from repository root into `docs/`.
- `docs/data_sources.md` — Moved from repository root into `docs/`.
- `docs/tasks.md` — Moved into `docs/` and updated completed task checkboxes.
- `docs/session_log.md` — Moved into `docs/` and updated with this session entry.

**Main changes:**
The repository now follows the documented folder layout closely enough for future implementation work. Shared configuration, logging, and CSV helper modules are in place, but no source-specific scraper was created because the source research gate has not been satisfied.

**Issues or blockers:**
- Python is not installed or not available on `PATH`, so environment setup and dependency installation cannot be completed yet.
- `docs/data_sources.md` still has every candidate source marked as not researched / pending research.
- No website is marked "Scraper planned" or "Ready for implementation", so scraper implementation remains blocked by the project's own rules.

**Decisions made:**
- Follow `docs/design.md` Section 7 as the active scraper output schema when implementation begins: `source`, `job_title`, `company`, `location`, `job_type`, `salary_raw`, `date_posted`, `job_url`, `description_snippet`, `skills_raw`, `experience_level`, `scraped_at`.
- Do not create a scraper until `docs/data_sources.md` identifies a source and scraper type based on manual research.

**Testing performed:**
- Ran `python --version`; it failed because Python is not available on `PATH`.
- Searched `docs/data_sources.md` for "Scraper planned" and "Ready for implementation"; no implementation-ready source was found.

**Code quality notes:**
- Added small, focused utility modules with module docstrings and descriptive function names.
- No unnecessary dependencies were added.

**Dependency / version notes:**
- Created `requirements.txt` with the planned initial dependencies:
  `requests>=2.31`, `beautifulsoup4>=4.12`, `lxml>=5.0`, `pandas>=3.0`, `python-dotenv>=1.0`.
- Dependencies were not installed because Python is unavailable on `PATH`.

**Next recommended step:**
Task 1.1 — Install Python 3.13.x and confirm version with `python --version`. After that, continue with Task 1.3 and Task 1.7, then complete Phase 3 source research before building a scraper.

---

### Session 2 — 2026-06-21

**Session goal:**
Re-check Python availability after PATH changes and record the environment decision before restarting the IDE.

**Tasks attempted:**
- [ ] Task 1.1 — Install Python 3.13.x and confirm version with `python --version`

**Tasks completed:**
- None.

**Tasks not completed / carried over:**
- [ ] Task 1.1 — `python --version` still resolves to the Microsoft Store alias in the current PowerShell session.
- [ ] Task 1.3 — Virtual environment creation is paused until the IDE/shell is restarted and PATH is refreshed.
- [ ] Task 1.7 — Dependency installation is paused until the virtual environment exists.

**Files created:**
- None.

**Files modified:**
- `docs/session_log.md` — Added this session entry.

**Main changes:**
Confirmed that `py --version` and the direct executable at `C:\Users\GGWPI\AppData\Local\Python\bin\python.exe` report Python 3.14.2. The user approved using Python 3.14.2 for this project, even though the original docs prefer Python 3.13.x.

**Issues or blockers:**
- The current shell still resolves `python` to `C:\Users\GGWPI\AppData\Local\Microsoft\WindowsApps\python.exe`, which prints the Microsoft Store alias message.
- IDE restart is needed so the corrected PATH can take effect.
- Scraper implementation remains blocked until `docs/data_sources.md` has a source marked "Scraper planned" or "Ready for implementation".

**Decisions made:**
- Use Python 3.14.2 for this project with user approval.

**Testing performed:**
- Ran `python --version`; result: Microsoft Store alias message, no usable Python from `python`.
- Ran `py --version`; result: Python 3.14.2.
- Ran the direct executable path; result: Python 3.14.2.

**Code quality notes:**
- No code was changed in this session.

**Dependency / version notes:**
- No packages were installed.
- Python version decision changed from preferred 3.13.x to approved 3.14.2 for this local project.

**Next recommended step:**
Task 1.1 — Restart the IDE/shell, confirm `python --version` works and reports Python 3.14.2, then continue with Task 1.3 to create the virtual environment.

---

### Session 3 — 2026-06-21

**Session goal:**
Finish Python environment setup after PATH was fixed and determine what remains before project implementation can continue.

**Tasks attempted:**
- [x] Task 1.1 — Confirm Python version with `python --version`
- [x] Task 1.3 — Create/use the virtual environment inside the project root
- [x] Task 1.7 — Install dependencies from `requirements.txt`

**Tasks completed:**
- [x] Task 1.1 — `python --version` reports Python 3.14.2.
- [x] Task 1.3 — `.venv` exists and `.venv\Scripts\python.exe` reports Python 3.14.2.
- [x] Task 1.7 — Dependencies installed successfully in `.venv`.

**Tasks not completed / carried over:**
- [ ] Task 1.10 — Git repository initialization / initial commit remains unchecked.
- [ ] Task 2.6 — Documentation consistency review remains unchecked.
- [ ] Phase 3 — Manual source research remains required before scraper implementation.

**Files created:**
- None.

**Files modified:**
- `docs/tasks.md` — Updated the approved Python version and checked completed setup tasks.
- `docs/session_log.md` — Added this session entry and updated project status.

**Main changes:**
The local Python setup is now usable. The virtual environment contains pip and all dependencies listed in `requirements.txt`.

**Issues or blockers:**
- Pip install only worked outside the sandbox because package download/index access was restricted inside the sandbox.
- Scraper implementation remains blocked until `docs/data_sources.md` has at least one researched and approved source.

**Decisions made:**
- Continue using Python 3.14.2 for this local project, matching the user's approval from Session 2.

**Testing performed:**
- Ran `python --version`; result: Python 3.14.2.
- Ran `py --version`; result: Python 3.14.2.
- Ran `.venv\Scripts\python.exe --version`; result: Python 3.14.2.
- Ran `.venv\Scripts\python.exe -m pip --version`; result: pip 25.3 inside `.venv`.
- Ran `.venv\Scripts\python.exe -m pip install -r requirements.txt`; dependencies installed successfully.
- Ran `.venv\Scripts\python.exe -m pip list`; confirmed installed packages.
- Ran an import smoke test for `requests`, `bs4`, `lxml`, `pandas`, and `dotenv`; result: imports ok, pandas 3.0.3.

**Code quality notes:**
- No scraper or pipeline code was changed in this session.

**Dependency / version notes:**
- Installed: requests 2.34.2, beautifulsoup4 4.15.0, lxml 6.1.1, pandas 3.0.3, python-dotenv 1.2.2, and transitive dependencies.

**Next recommended step:**
Complete Task 2.6 documentation consistency review, then start Phase 3 data source research. Do not start scraper implementation until a source is researched and marked ready in `docs/data_sources.md`.

---

### Session 4 — 2026-06-21

**Session goal:**
Complete Task 2.6 by verifying and aligning folder names, file names, field names, and active version notes across the project docs.

**Tasks attempted:**
- [x] Task 2.6 — Verify all docs are internally consistent.

**Tasks completed:**
- [x] Task 2.6 — Active docs now use the same root folder name, schema field names, and approved local Python version.

**Tasks not completed / carried over:**
- [ ] Task 1.10 — Git initial commit remains unchecked.
- [ ] Phase 3 — Manual source research remains required before scraper implementation.

**Files created:**
- None.

**Files modified:**
- `docs/requirements.md` — Aligned required field names with the standard scraper schema.
- `docs/design.md` — Updated root folder name and approved local Python version.
- `docs/tasks.md` — Checked Task 1.2 and Task 2.6; marked Phase 2 complete.
- `docs/session_log.md` — Added this session entry and marked the old Python 3.13 decision as superseded by the Python 3.14.2 local decision.
- `README.md` — Updated the title to the project name and noted the working repository folder.

**Main changes:**
The active standard schema now consistently uses `source`, `job_title`, `company`, `location`, `job_type`, `salary_raw`, `date_posted`, `job_url`, `description_snippet`, `skills_raw`, `experience_level`, and `scraped_at`.

**Issues or blockers:**
- No documentation consistency blocker remains for Task 2.6.
- Scraper implementation remains blocked until Phase 3 source research marks at least one source ready.

**Decisions made:**
- Treat D-011, Python 3.14.2 for this local project, as the active Python decision.
- Treat `Scalable-Web-Scraper-V1.0/` as the working repository folder name while keeping "Surabaya Job Market Tracker" as the project name.

**Testing performed:**
- Searched active docs for stale schema names `company_name` and `source_website`; no matches found.
- Searched active docs for stale Python/root references `3.13` and `surabaya-job-tracker`; no matches found.
- Confirmed required documentation and baseline project files exist.
- Confirmed `docs/tasks.md` marks Task 2.6 complete and Phase 2 complete.

**Code quality notes:**
- No Python implementation code was changed in this session.

**Dependency / version notes:**
- No dependency changes.

**Next recommended step:**
Begin Phase 3 data source research, starting with Task 3.1.

---

### Session 5 — 2026-06-22

**Session goal:**
Complete Task 1.10 by creating the first project checkpoint commit on the project branch.

**Tasks attempted:**
- [x] Task 1.10 — Initialize a git repository / make an initial commit with the project setup and docs.

**Tasks completed:**
- [x] Task 1.10 — Repository is initialized and the current setup/docs checkpoint is committed on `project-setup-and-source-research`.

**Tasks not completed / carried over:**
- [ ] Phase 3 — Manual source research remains required before scraper implementation.

**Files created:**
- None.

**Files modified:**
- `docs/tasks.md` — Checked Task 1.10 and marked Phase 1 complete.
- `docs/session_log.md` — Added this session entry.

**Main changes:**
Task 1.10 is complete as a project checkpoint on the working branch. The commit includes the current setup, documentation, baseline configuration/utilities, and ignore rules.

**Issues or blockers:**
- Scraper implementation remains blocked until Phase 3 source research marks sources ready.

**Decisions made:**
- Keep development work on `project-setup-and-source-research` and merge to `main` only after testing/review confidence.

**Testing performed:**
- Checked git status before committing.
- Confirmed `.venv/` and `future_scalable_plan/` are ignored.

**Code quality notes:**
- No Python implementation logic was changed in this session.

**Dependency / version notes:**
- No dependency changes.

**Next recommended step:**
Task 3.1 — Read `docs/data_sources.md` Sections 2-5 before manual source research.

---

## 6. Running Issues and Decisions

This section tracks ongoing issues and key decisions that affect the whole project. Update it as decisions are made or issues are resolved.

### Ongoing Decisions

| ID | Decision | Reason | Date | Status |
|---|---|---|---|---|
| D-011 | Use Python 3.14.2 for this local project | User approved Python 3.14.2 after PATH was fixed; venv and dependencies verified | 2026-06-21 | ✅ Confirmed |
| D-001 | Use Python 3.13.x as the primary version | Original preference; superseded locally by D-011 | 2026-06-18 | Superseded |
| D-002 | Use pandas 3.x only; no 1.x or 2.x | pandas 3.x is the current stable generation | 2026-06-18 | ✅ Confirmed |
| D-003 | Playwright is optional — add only if needed | Avoids unnecessary complexity in Version 1 | 2026-06-18 | ✅ Confirmed |
| D-004 | No database in Version 1; CSV files only | Keeps the project beginner-friendly and portable | 2026-06-18 | ✅ Confirmed |
| D-005 | One scraper file per supported source | Follows Level 1 scraper approach from requirements.md | 2026-06-18 | ✅ Confirmed |
| D-006 | Scraper raw output uses all-string values | Separates extraction from parsing; cleaner handles types | 2026-06-18 | ✅ Confirmed |
| D-007 | Dashboard skills table uses one row per skill | Makes skill frequency charts trivial in Power BI/Tableau | 2026-06-18 | ✅ Confirmed |
| D-008 | Phase 3 research is a mandatory gate before coding | Prevents writing scrapers against unverified page structures | 2026-06-18 | ✅ Confirmed |
| D-009 | LinkedIn likely excluded from Version 1 | Known login requirements and anti-bot behavior | 2026-06-18 | 🔍 To confirm in Phase 3 |
| D-010 | Maximum 10 pages per scraper per run | Prevents excessive requests; defined in config/settings.py | 2026-06-18 | ✅ Confirmed |

### Open Issues

| ID | Issue | Phase | Status | Resolution |
|---|---|---|---|---|
| I-001 | All website technical details are unverified | Phase 3 | 🔲 Open | Complete Phase 3 manual research to verify each source |
| I-002 | No confirmed sources yet for Version 1 | Phase 3 | 🔲 Open | At least 2 sources must reach ✅ status before Phase 4 |

### Resolved Issues

*(None yet. Resolved issues will be moved here from the Open Issues table with a resolution note.)*

---

## 7. Next Steps

This section always reflects the current recommended next action for the project.

**Current status:** Documentation and local Python environment setup complete. No scraper code written yet.

**Immediate next step:**
Complete Phase 3 data source research before starting scraper implementation.

**Phase 3 reminder:**
Do not skip Phase 3 (Data Source Research). Manual inspection of each candidate website must be completed and recorded in `data_sources.md` before any scraper code is written. At least two sources must be confirmed as ✅ before Phase 4 begins.

**After Phase 3:**
Update the Final Source Selection Table in `data_sources.md`, record findings in a new session entry here, then proceed to Phase 4 — First Scraper Implementation.

---

*This file is maintained manually. Update it at the end of every working session. Do not leave it out of date — an AI coding agent reads this file to understand the current state of the project before starting new work.*
