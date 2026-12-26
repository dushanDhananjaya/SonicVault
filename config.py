
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent
DOWNLOAD_FOLDER = BASE_DIR / "YouTube_Downloads"

DOWNLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

# Application settings
APP_NAME = "YOUTUBE DOWNLOADER"
JS_RUNTIME = "node"

# Retry settings
RETRIES = 5
FRAGMENT_RETRIES = 5
EXTRACTOR_RETRIES = 3
RETRY_SLEEP = "http:5"

# Supported audio formats
AUDIO_FORMATS = {
    "1": ("mp3", "MP3"),
    "2": ("m4a", "M4A"),
    "3": ("wav", "WAV"),
    "4": ("flac", "FLAC"),
    "5": ("opus", "OPUS"),
}
