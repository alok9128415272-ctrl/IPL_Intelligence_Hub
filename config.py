from pathlib import Path
import os

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None


BASE_DIR = Path(__file__).resolve().parent
if load_dotenv:
    load_dotenv(BASE_DIR / ".env")

DATA_RAW_DIR = BASE_DIR / "Data_Raw"
DATA_CLEANED_DIR = BASE_DIR / "Data_Cleaned"
DATA_API_DIR = BASE_DIR / "Data_API"
DATA_WAREHOUSE_DIR = BASE_DIR / "Data_Warehouse"
LOGS_DIR = BASE_DIR / "Logs"

CRICKET_API_KEY = os.getenv("CRICKET_API_KEY", "")
CRICKET_API_BASE_URL = os.getenv("CRICKET_API_BASE_URL", "https://api.cricapi.com/v1")

MYSQL_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "localhost"),
    "port": int(os.getenv("MYSQL_PORT", "3306")),
    "database": os.getenv("MYSQL_DATABASE", "ipl_intelligence_hub"),
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD", ""),
}
