import os
from pathlib import Path

from dotenv import load_dotenv


ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")

API_URL = os.getenv(
    "YOUGILE_API_URL", "https://yougile.com/api-v2"
).rstrip("/")
API_KEY = os.getenv("YOUGILE_API_KEY", "")
UI_URL = os.getenv("YOUGILE_UI_URL", "")
PROFILE = ROOT / ".browser-profile"
