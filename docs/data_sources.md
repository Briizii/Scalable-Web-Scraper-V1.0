# data_sources.md

**Project:** Surabaya Job Market Tracker
**Version:** 1.0
**Last Updated:** 2026-06-18
**Source of Truth:** `docs/requirements.md`, `docs/design.md`

---

## 1. Purpose of This File

This file records manual research about each job website before any scraper is written.

Its purpose is to:

- Document what was observed when inspecting each website manually.
- Decide which scraper type is appropriate for each source (BeautifulSoup, API, Playwright, or skip).
- Record which data fields are visible in search results and on job detail pages.
- Flag ethical or technical concerns before implementation begins.
- Serve as the reference document for any AI coding tool building the scrapers.

**Important rules for maintaining this file:**

- Do not write technical observations based on assumptions.
- Every field marked "To be checked" must be verified by manually opening the website and inspecting it before implementation starts.
- Use browser DevTools (F12) → Network tab → XHR/Fetch filter to check for API calls.
- Use View Page Source (Ctrl+U) to check whether job data appears in static HTML.
- Update the Status field for each website after research is complete.

---

## 2. Source Evaluation Criteria

Before adding a website as a supported source, evaluate it against the following criteria.

| Criterion | Question to Answer |
|---|---|
| Public access | Can job listings be browsed without logging in or creating an account? |
| Static HTML | Does the job data appear in the raw HTML returned by the server? |
| API available | Does the browser make XHR/Fetch requests that return job data in JSON format? |
| JavaScript required | Does the page require JavaScript execution to render job listings? |
| Pagination method | How does the site move between pages of results? |
| Anti-bot protection | Does the site block automated requests, use CAPTCHAs, or rate-limit aggressively? |
| Field availability | Are the required fields (job title, company, location, URL) visible in search results? |
| Terms of Service | Does the ToS explicitly prohibit automated access for non-commercial personal use? |
| Surabaya filter | Can the site filter search results by Surabaya specifically? |

A website should only be added as a Version 1 source if it passes criteria 1, and at least one of criteria 2 or 3, and does not fail criteria 6 or 7.

---

## 3. Scraper Type Classification

Use this classification to decide the appropriate scraper approach for each website.

| Type | Description | Tools | Use in Version 1? |
|---|---|---|---|
| **Type A** | Static HTML — job data is visible in View Page Source | `requests` + `BeautifulSoup` | ✅ Yes — preferred |
| **Type B** | Public JSON/API — browser makes XHR calls returning job data in JSON | `requests` (direct API call) | ✅ Yes — preferred if clean |
| **Type C** | JavaScript or infinite scroll — listings only appear after JS executes or user scrolls | `Playwright` | ⚠️ Yes, only if source is high value and no Type A/B alternative exists |
| **Type D** | Login required — listings not visible without an account | None | ❌ Skip for Version 1 |
| **Type E** | CAPTCHA or strong bot protection — blocks automated requests | None | ❌ Skip for Version 1 |

**Decision rule:**
- If a site is Type A or Type B → include in Version 1.
- If a site is Type C → include only if it is a high-value source and the team is willing to add Playwright.
- If a site is Type D or Type E → exclude from Version 1. Add to Future Improvements.
- If a site is both Type C and Type E → always exclude.

---

## 4. Ethical Checks

Before implementing any scraper, confirm all of the following for the target website.

| Check | Status for Each Source |
|---|---|
| Job listings are publicly visible without login | ☐ Confirmed / ☐ Not confirmed |
| No personal data is collected (recruiter phone, email, private profile) | ☐ Confirmed / ☐ Not confirmed |
| No CAPTCHA or bot detection is being bypassed | ☐ Confirmed / ☐ Not confirmed |
| Request delay is set to at least 1–2 seconds between page fetches | ☐ Confirmed / ☐ Not confirmed |
| Maximum page limit per run is set (max 10 pages) | ☐ Confirmed / ☐ Not confirmed |
| Data is stored locally only, not redistributed publicly | ☐ Confirmed / ☐ Not confirmed |
| Website's robots.txt has been reviewed | ☐ Confirmed / ☐ Not confirmed |

A scraper should only be built for a source after all checks above are confirmed.

---

## 5. Data Field Checklist

Use this checklist when manually inspecting a website to record which fields are visible where.

**On the search results page (listing card):**

- [ ] Job title
- [ ] Company name
- [ ] Location
- [ ] Job type (internship, full-time, etc.)
- [ ] Salary (if shown)
- [ ] Date posted
- [ ] Link to job detail page
- [ ] Short description snippet

**On the job detail page:**

- [ ] Full job title
- [ ] Company name
- [ ] Location
- [ ] Job type
- [ ] Salary
- [ ] Date posted
- [ ] Full job description
- [ ] Skills / requirements section
- [ ] Experience level
- [ ] Education requirements

**Note:** For Version 1, scraping only the search results page is sufficient if it provides the required fields. Only scrape the detail page if a critical required field (such as `skills_raw`) is unavailable from the search results.

---

## 6. Website Research Template

Copy this template for each new website being evaluated.

```
### [Website Name]

| Field | Value |
|---|---|
| Website name | |
| Main URL | |
| Example search URL | |
| Search keyword used | |
| Location filter used | |
| Public access (no login needed) | To be checked |
| Login required to view listings | To be checked |
| Job data in View Page Source | To be checked |
| XHR/API call found in Network tab | To be checked |
| API endpoint (if found) | To be checked |
| API returns JSON | To be checked |
| Pagination type | To be checked |
| Infinite scroll | To be checked |
| CAPTCHA or blocking observed | To be checked |
| Recommended scraper type | To be determined |

**Fields visible in search results:**
- [ ] Job title
- [ ] Company name
- [ ] Location
- [ ] Job type
- [ ] Salary
- [ ] Date posted
- [ ] Job URL
- [ ] Description snippet

**Fields only on detail page:**
- [ ] Skills / requirements
- [ ] Full description
- [ ] Experience level

**Notes:**
(Record anything unusual — JavaScript behavior, URL patterns, filter behavior, etc.)

**Status:** 🔲 Not researched / 🔍 In progress / ✅ Ready to implement / ⛔ Excluded
```

---

## 7. Individual Website Sections

The following sections cover the most commonly used Indonesian and international job platforms. All technical details are marked "To be checked" until manually verified.

---

### Glints

| Field | Value |
|---|---|
| Website name | Glints |
| Main URL | https://glints.com |
| Indonesian URL | https://glints.com/id |
| Example search URL | https://glints.com/id/find-jobs/loker-data-analyst; Surabaya location page: https://glints.com/id/job-location/indonesia/jawa-timur/surabaya |
| Search keyword used | "data analyst" |
| Location filter used | Surabaya |
| Public access (no login needed) | Confirmed for public listing/search pages |
| Login required to view listings | No login observed for listing/search result pages; apply flow and account-only features not inspected |
| Job data in View Page Source | Partially confirmed: browser-fetched HTML contained listing data; direct scripted fetch returned a Glints Firewall page |
| XHR/API call found in Network tab | Not confirmed; browser network tooling was unavailable in this session |
| API endpoint (if found) | Not confirmed |
| API returns JSON | Not confirmed |
| Pagination type | Not confirmed |
| Infinite scroll | Not confirmed |
| CAPTCHA or blocking observed | Glints Firewall observed for direct `Invoke-WebRequest` access; no CAPTCHA observed on browser-visible listing pages |
| Recommended scraper type | Not ready for implementation. Potential Type A candidate from browser-visible HTML, but anti-bot/firewall behavior and XHR/API details need follow-up before approval |

**Fields visible in search results:**
- [x] Job title
- [x] Company name
- [x] Location
- [x] Job type
- [x] Salary
- [ ] Date posted
- [x] Job URL
- [ ] Description snippet

**Fields only on detail page:**
- [ ] Skills / requirements
- [ ] Full description
- [ ] Experience level

**Notes:**
Glints is one of the most popular platforms for internships in Indonesia. It may require login to see full job details. Check if job cards in search results are populated via static HTML or JavaScript. Check the Network tab for GraphQL or REST API calls — Glints has been observed to use API-based rendering in some regions.

Observed on 2026-06-22: public listing pages loaded without login in the browser. The Data Analyst page showed listing cards with title, salary, job type, education, skills tags, company, location, and job URL. The Surabaya location page confirmed a Surabaya filter/location page exists. A Surabaya Data Analyst internship listing was visible on the Data Analyst page, but the page was not narrowed to both keyword and location in one confirmed URL.

`robots.txt` allows general crawling but disallows `*/opportunities/jobs/explore?*`, `/api/glintsTracking/*`, and `/api/gt/*`. Avoid the disallowed explore-query path. Direct scripted access with PowerShell returned a "Glints - Firewall" page, so do not implement a Glints scraper until a normal browser DevTools Network/XHR inspection confirms a compliant, public, non-blocked path.

**Status:** 🔍 Researched partially — not approved for implementation

---

### JobStreet (by SEEK)

| Field | Value |
|---|---|
| Website name | JobStreet |
| Main URL | https://www.jobstreet.co.id |
| Example search URL | https://id.jobstreet.com/data-analyst-jobs/in-Surabaya-East-Java |
| Search keyword used | "data analyst" |
| Location filter used | Surabaya |
| Public access (no login needed) | Confirmed for browser-visible search result pages |
| Login required to view listings | No login observed for search result pages |
| Job data in View Page Source | Browser-fetched HTML contained listing data; direct scripted fetch did not reach content due Cloudflare challenge |
| XHR/API call found in Network tab | Not checked after anti-bot challenge was observed |
| API endpoint (if found) | Not checked |
| API returns JSON | Not checked |
| Pagination type | Page-number link in URL, e.g. `?page=2`, visible on the result page |
| Infinite scroll | No; page-number pagination observed |
| CAPTCHA or blocking observed | Yes. Direct scripted access redirected to `https://id.jobstreet.com/` and returned a Cloudflare managed challenge / 403 |
| Recommended scraper type | Exclude from Version 1 because automated access hits anti-bot protection |

**Fields visible in search results:**
- [x] Job title
- [x] Company name
- [x] Location
- [x] Job type
- [x] Salary
- [x] Date posted
- [x] Job URL
- [x] Description snippet

**Fields only on detail page:**
- [ ] Skills / requirements
- [ ] Full description
- [ ] Experience level

**Notes:**
JobStreet is one of the largest job platforms in Southeast Asia and has strong coverage of Indonesian internship roles. It was rebranded and redesigned after acquisition by SEEK — the current site structure may differ significantly from older references. Check the current URL pattern for Surabaya searches. Check whether the site now uses a Next.js or React frontend (which may mean job data loads via API, not static HTML).

Observed on 2026-06-22: public search results loaded without login in browser-visible HTML at `https://id.jobstreet.com/data-analyst-jobs/in-Surabaya-East-Java`. The page showed job title, company, work type, location, salary where available, date listed, job URL, and snippets. Pagination links were visible, including page 2.

Direct scripted access is not acceptable for Version 1: `https://www.jobstreet.co.id/data-analyst-jobs/in-Surabaya-East-Java` returned HTTP 308 to `https://id.jobstreet.com/`, then Cloudflare returned a managed challenge / 403. `robots.txt` could not be reviewed because the request also returned the Cloudflare challenge page. Do not bypass this.

**Status:** ⛔ Excluded from Version 1 — anti-bot protection observed

---

### Kalibrr

| Field | Value |
|---|---|
| Website name | Kalibrr |
| Main URL | https://www.kalibrr.id |
| Example search URL | https://www.kalibrr.id/home/te/Data-Analyst; Surabaya-filter test URL: https://www.kalibrr.id/home/te/Data-Analyst/l/surabaya |
| Search keyword used | "data analyst" |
| Location filter used | Surabaya |
| Public access (no login needed) | Confirmed for listing and detail pages |
| Login required to view listings | No login observed for listing or detail pages |
| Job data in View Page Source | Confirmed: listing cards and detail pages are present in returned HTML |
| XHR/API call found in Network tab | Not needed for Version 1 after static HTML was confirmed |
| API endpoint (if found) | Not checked |
| API returns JSON | Not checked |
| Pagination type | Load-more style on broad listing pages; first page is available as static HTML |
| Infinite scroll | No automatic infinite scroll observed in fetched HTML; "Load more jobs" control exists |
| CAPTCHA or blocking observed | None observed; direct scripted requests returned HTTP 200 |
| Recommended scraper type | Type A: `requests` + `BeautifulSoup`, with conservative page limits and careful role/location filtering |

**Fields visible in search results:**
- [x] Job title
- [x] Company name
- [x] Location
- [x] Job type
- [x] Salary
- [x] Date posted
- [x] Job URL
- [x] Description snippet

**Fields only on detail page:**
- [x] Skills / requirements
- [x] Full description
- [x] Experience level

**Notes:**
Kalibrr is used by both Indonesian and regional companies for graduate and internship hiring. It may require login to view full job details or to apply. Verify whether the job listing cards on the search page are accessible without an account. The site may use a React or Angular frontend — check whether listings appear in the page source or are loaded via API.

Observed on 2026-06-22: listing pages and job detail pages loaded without login and direct scripted requests returned HTTP 200. `robots.txt` only disallows `/root` and `/candidate/profile`; job listing and detail paths were not disallowed. The Data Analyst tag page returned listing cards with title, company, location, salary, job type, recruiter activity/date text, apply-before date, job level, snippets, and job URLs. Detail pages include full description, required skills, minimum qualifications, job level, category, education, office address, industry, and posted/application deadline timestamps.

The Surabaya-filter test URL returned HTTP 200 but broad/imperfect results: page text said "3 results for Data Analyst", but visible titles included non-data roles such as "Digital Marketing Intern" and "Software Engineer". A Kalibrr scraper should therefore collect raw records conservatively and rely on the cleaning pipeline's `job_title` and `location` filters.

**Status:** ⚠️ Approved with conditions — Type A static HTML candidate; role/location filtering must be strict

---

### Indeed Indonesia

| Field | Value |
|---|---|
| Website name | Indeed Indonesia |
| Main URL | https://id.indeed.com |
| Example search URL | To be checked — typically uses `q=` and `l=` query parameters |
| Search keyword used | "data analyst" / "data science" / "magang" |
| Location filter used | Surabaya |
| Public access (no login needed) | To be checked |
| Login required to view listings | To be checked |
| Job data in View Page Source | To be checked |
| XHR/API call found in Network tab | To be checked |
| API endpoint (if found) | To be checked |
| API returns JSON | To be checked |
| Pagination type | To be checked (start= parameter or page-based) |
| Infinite scroll | To be checked |
| CAPTCHA or blocking observed | To be checked |
| Recommended scraper type | To be determined after research |

**Fields visible in search results:**
- [ ] Job title
- [ ] Company name
- [ ] Location
- [ ] Job type
- [ ] Salary
- [ ] Date posted
- [ ] Job URL
- [ ] Description snippet

**Fields only on detail page:**
- [ ] Skills / requirements
- [ ] Full description
- [ ] Experience level

**Notes:**
Indeed is known for aggressively blocking automated access in many regions. It may serve CAPTCHAs or return empty results to non-browser user agents. Test with a standard `requests` call first. If blocked, Indeed should be excluded from Version 1. Do not attempt to bypass any blocking measures.

**Status:** 🔲 Not researched

---

### LinkedIn Jobs

| Field | Value |
|---|---|
| Website name | LinkedIn Jobs |
| Main URL | https://www.linkedin.com/jobs |
| Example search URL | To be checked — typically uses keywords and geoId parameters |
| Search keyword used | "data analyst" / "data science internship" |
| Location filter used | Surabaya, East Java, Indonesia |
| Public access (no login needed) | To be checked — LinkedIn has tightened public access significantly |
| Login required to view listings | To be checked |
| Job data in View Page Source | To be checked |
| XHR/API call found in Network tab | To be checked |
| API endpoint (if found) | To be checked |
| API returns JSON | To be checked |
| Pagination type | To be checked |
| Infinite scroll | To be checked |
| CAPTCHA or blocking observed | To be checked |
| Recommended scraper type | To be determined after research |

**Fields visible in search results:**
- [ ] Job title
- [ ] Company name
- [ ] Location
- [ ] Job type
- [ ] Salary
- [ ] Date posted
- [ ] Job URL
- [ ] Description snippet

**Fields only on detail page:**
- [ ] Skills / requirements
- [ ] Full description
- [ ] Experience level

**Notes:**
LinkedIn heavily restricts automated access. It actively detects and blocks scrapers, may require login for full listing access, and its Terms of Service explicitly restricts unauthorized automated data collection. LinkedIn is **likely to be excluded from Version 1**. Only include if public access without login is confirmed and no blocking is observed. Do not attempt to log in programmatically or bypass any restrictions.

**Status:** 🔲 Not researched — likely ⛔ Excluded

---

### Loker.id

| Field | Value |
|---|---|
| Website name | Loker.id |
| Main URL | https://www.loker.id |
| Example search URL | To be checked |
| Search keyword used | "data analyst" / "data science" / "magang" |
| Location filter used | Surabaya |
| Public access (no login needed) | To be checked |
| Login required to view listings | To be checked |
| Job data in View Page Source | To be checked |
| XHR/API call found in Network tab | To be checked |
| API endpoint (if found) | To be checked |
| API returns JSON | To be checked |
| Pagination type | To be checked |
| Infinite scroll | To be checked |
| CAPTCHA or blocking observed | To be checked |
| Recommended scraper type | To be determined after research |

**Fields visible in search results:**
- [ ] Job title
- [ ] Company name
- [ ] Location
- [ ] Job type
- [ ] Salary
- [ ] Date posted
- [ ] Job URL
- [ ] Description snippet

**Fields only on detail page:**
- [ ] Skills / requirements
- [ ] Full description
- [ ] Experience level

**Notes:**
Loker.id is a smaller Indonesian job board with a focus on local Indonesian listings. It may have a simpler HTML structure than larger platforms, making it a good candidate for a Type A scraper. Check whether job listings are available in static HTML. Lower traffic volume on this site means fewer listings for data roles may be available.

**Status:** 🔲 Not researched

---

### Karir.com

| Field | Value |
|---|---|
| Website name | Karir.com |
| Main URL | https://karir.com |
| Example search URL | To be checked |
| Search keyword used | "data analyst" / "data science" / "magang" |
| Location filter used | Surabaya |
| Public access (no login needed) | To be checked |
| Login required to view listings | To be checked |
| Job data in View Page Source | To be checked |
| XHR/API call found in Network tab | To be checked |
| API endpoint (if found) | To be checked |
| API returns JSON | To be checked |
| Pagination type | To be checked |
| Infinite scroll | To be checked |
| CAPTCHA or blocking observed | To be checked |
| Recommended scraper type | To be determined after research |

**Fields visible in search results:**
- [ ] Job title
- [ ] Company name
- [ ] Location
- [ ] Job type
- [ ] Salary
- [ ] Date posted
- [ ] Job URL
- [ ] Description snippet

**Fields only on detail page:**
- [ ] Skills / requirements
- [ ] Full description
- [ ] Experience level

**Notes:**
Karir.com is one of the older Indonesian job boards and is still widely used. It may have a more traditional server-rendered HTML structure, which would make it a good Type A candidate. Check the search URL pattern for role and location filtering. Verify how many data-related internship listings are typically available for Surabaya.

**Status:** 🔲 Not researched

---

### JobFair.id / Urbanhire

| Field | Value |
|---|---|
| Website name | Urbanhire / JobFair.id |
| Main URL | To be checked |
| Example search URL | To be checked |
| Search keyword used | "data analyst" / "data science" |
| Location filter used | Surabaya |
| Public access (no login needed) | To be checked |
| Login required to view listings | To be checked |
| Job data in View Page Source | To be checked |
| XHR/API call found in Network tab | To be checked |
| API endpoint (if found) | To be checked |
| API returns JSON | To be checked |
| Pagination type | To be checked |
| Infinite scroll | To be checked |
| CAPTCHA or blocking observed | To be checked |
| Recommended scraper type | To be determined after research |

**Fields visible in search results:**
- [ ] Job title
- [ ] Company name
- [ ] Location
- [ ] Job type
- [ ] Salary
- [ ] Date posted
- [ ] Job URL
- [ ] Description snippet

**Fields only on detail page:**
- [ ] Skills / requirements
- [ ] Full description
- [ ] Experience level

**Notes:**
Urbanhire and JobFair.id are smaller platforms that may overlap with other sources in listing content. Verify whether these domains are currently active and operational. If listing volume for Surabaya data roles is very low, these may not add meaningful value to the dataset.

**Status:** 🔲 Not researched

---

## 8. Final Source Selection Table

Update this table after completing manual research on each website. This table determines which sources are implemented as scrapers in Version 1.

| Website | Type | Public? | Anti-Bot? | Surabaya Filter? | Est. Listing Volume | Version 1 Status |
|---|---|---|---|---|---|---|
| Glints | Potential Type A; not approved | Yes for listing pages | Firewall observed on direct scripted fetch | Yes, location page exists | Medium–High | 🔍 Partially researched — needs XHR/firewall follow-up |
| JobStreet | Type E | Yes for browser-visible pages | Cloudflare challenge observed on direct scripted fetch | Yes | High | ⛔ Excluded from Version 1 |
| Kalibrr | Type A | Yes | None observed | Yes, but broad/imperfect | Low–Medium for target roles | ⚠️ Approved with conditions |
| Indeed Indonesia | To be checked | To be checked | Likely | To be checked | Medium | 🔲 Pending research |
| LinkedIn Jobs | To be checked | Likely No | Likely | To be checked | High | 🔲 Pending research — likely ⛔ |
| Loker.id | To be checked | To be checked | To be checked | To be checked | Low–Medium | 🔲 Pending research |
| Karir.com | To be checked | To be checked | To be checked | To be checked | Medium | 🔲 Pending research |
| Urbanhire / JobFair.id | To be checked | To be checked | To be checked | To be checked | Low | 🔲 Pending research |

**Status legend:**

| Symbol | Meaning |
|---|---|
| 🔲 | Not yet researched |
| 🔍 | Research in progress |
| ✅ | Researched and approved for Version 1 |
| ⚠️ | Approved with conditions (e.g., Playwright required) |
| ⛔ | Excluded from Version 1 |

---

### Minimum requirement for Version 1

At least **two sources** must reach ✅ status before implementation begins.

If fewer than two sources can be confirmed as scrapeable without login, CAPTCHA bypass, or JavaScript workarounds, reconsider the scope and revisit during planning.

Once research is complete, update each website's individual section and this table, then record the final decisions in `docs/session_log.md`.
