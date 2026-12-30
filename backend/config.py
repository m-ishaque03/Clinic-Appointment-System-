from pathlib import Path
import os
ROOT_DIR = Path(__file__).resolve().parent.parent
DATABASE_DIR = ROOT_DIR / "database"
FRONTEND_DIR = ROOT_DIR / "frontend"
SECRET_KEY = os.getenv("SECRET_KEY", "change-this-development-secret")
