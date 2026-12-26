
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent
DOWNLOAD_FOLDER = BASE_DIR / "YouTube_Downloads"

# Create download directory automatically
DOWNLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

# Application settings
APP_NAME = "YOUTUBE MP3 DOWNLOADER"
JS_RUNTIME = "node"

# Retry settings
RETRIES = 5
FRAGMENT_RETRIES = 5
EXTRACTOR_RETRIES = 3
RETRY_SLEEP = "http:5"
