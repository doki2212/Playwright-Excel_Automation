from pathlib import Path
import os
from dotenv import load_dotenv

# Project root: DAM_DAILY_TREND_REPORT/
BASE_DIR = Path(__file__).resolve().parent.parent

# Load .env from project root
load_dotenv(BASE_DIR / ".env")

# Environment values
BASE_URL = os.getenv("BASE_URL", "")
DAM_USERNAME = os.getenv("DAM_USERNAME", "")
DAM_PASSWORD = os.getenv("DAM_PASSWORD", "")

# Folders
REPORTS_DIR = BASE_DIR / "reports"
CSV_DIR = REPORTS_DIR / "csv"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"
PIVOT_DIR = REPORTS_DIR / "pivot"
CHARTS_DIR = REPORTS_DIR / "charts"
LOGS_DIR = BASE_DIR / "logs"

# Files
TEXT_REPORT_FILE = REPORTS_DIR / "daily_report.txt"
LOG_FILE = LOGS_DIR / "app.log"

# Runtime settings
HEADLESS = os.getenv("HEADLESS", "False").lower() == "true"
TIMEOUT = int(os.getenv("TIMEOUT", "30000"))  # milliseconds

# Create folders automatically
for folder in [REPORTS_DIR, CSV_DIR, SCREENSHOTS_DIR, PIVOT_DIR, CHARTS_DIR, LOGS_DIR]:
    folder.mkdir(parents=True, exist_ok=True)