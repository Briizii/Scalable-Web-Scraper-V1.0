"""Shared configuration values for the Surabaya Job Market Tracker."""

TARGET_ROLE_KEYWORDS = [
    "data analyst",
    "data science",
    "data scientist",
    "business intelligence",
    "bi analyst",
    "data engineer",
    "analytics engineer",
]

TARGET_LOCATION = "Surabaya"

MAX_PAGES_PER_SCRAPER = 10
REQUEST_DELAY_SECONDS = 2

RAW_DATA_DIR = "data/raw"
CLEANED_DATA_DIR = "data/cleaned"
DASHBOARD_DATA_DIR = "data/dashboard"

DATE_FORMAT = "%Y%m%d"
