"""
Configuration settings for the Slooze Data Engineering Challenge
Loads environment variables and provides centralized config
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directory
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

# Database Configuration
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{DATA_DIR}/slooze.db")

# Scraper Configuration
SCRAPER_CONFIG = {
    "delay_min": int(os.getenv("SCRAPER_DELAY_MIN", 2)),
    "delay_max": int(os.getenv("SCRAPER_DELAY_MAX", 5)),
    "max_retries": int(os.getenv("SCRAPER_MAX_RETRIES", 3)),
    "timeout": int(os.getenv("SCRAPER_TIMEOUT", 10)),
}

# Application Settings
DEBUG_MODE = os.getenv("DEBUG_MODE", "True").lower() == "true"
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# IndiaMART Categories (you'll add more as you explore)
INDIAMART_CATEGORIES = {
    "Industrial Machinery": "https://dir.indiamart.com/impcat/industrial-machinery.html",
    "Electronic Components": "https://dir.indiamart.com/impcat/electronic-components.html",
    "Textile Products": "https://dir.indiamart.com/impcat/textile-products.html",
    "Building Materials": "https://dir.indiamart.com/impcat/building-material.html",
    "Packaging Materials": "https://dir.indiamart.com/impcat/packaging-material.html",
}

# User Agent Rotation (helps avoid blocking)
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
]

# Logging Configuration
LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "standard": {
            "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        },
    },
    "handlers": {
        "file": {
            "class": "logging.FileHandler",
            "filename": "scraper.log",
            "formatter": "standard",
        },
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "standard",
        },
    },
    "root": {
        "handlers": ["file", "console"],
        "level": LOG_LEVEL,
    },
}