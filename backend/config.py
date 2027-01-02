from pathlib import Path
import os
from datetime import timedelta, timezone
ROOT_DIR = Path(__file__).resolve().parent.parent
DATABASE_DIR = ROOT_DIR / "database"
BACKEND_DIR = Path(__file__).resolve().parent
PAKISTAN_TIMEZONE = timezone(timedelta(hours=5), "PKT")
SECRET_KEY = os.getenv("SECRET_KEY", "change-this-development-secret")
