import os
from pathlib import Path

# Base directory for the backend app
BASE_DIR = Path(__file__).resolve().parent.parent

# Upload settings
UPLOAD_DIR = BASE_DIR / "storage"
MAX_UPLOAD_SIZE_MB = int(os.getenv("MAX_UPLOAD_SIZE_MB", "5"))
MAX_UPLOAD_SIZE_BYTES = MAX_UPLOAD_SIZE_MB * 1024 * 1024
ALLOWED_IMAGE_TYPES = {"image/jpeg", "image/png", "image/gif"} # Add more if needed

# Grid settings
MAX_GRID_WIDTH = int(os.getenv("MAX_GRID_WIDTH", "250"))
MAX_GRID_HEIGHT = int(os.getenv("MAX_GRID_HEIGHT", "250"))
MIN_COLORS = int(os.getenv("MIN_COLORS", "2"))
MAX_COLORS = int(os.getenv("MAX_COLORS", "12"))

# Cleanup settings
UPLOAD_EXPIRY_HOURS = int(os.getenv("UPLOAD_EXPIRY_HOURS", "24"))

# Ensure upload directory exists
UPLOAD_DIR.mkdir(exist_ok=True)