import os
from pathlib import Path


def load_env(path: Path) -> None:
    """Загрузить настройки из файла, не заменяя переменные среды."""
    if not path.is_file():
        return
    for raw_line in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        name, sep, value = line.partition("=")
        name = name.strip()
        if not sep or not name.startswith("YOUGILE_"):
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
            value = value[1:-1]
        os.environ.setdefault(name, value)


ROOT = Path(__file__).resolve().parent
load_env(ROOT / ".env")

API_URL = os.getenv(
    "YOUGILE_API_URL", "https://yougile.com/api-v2"
).rstrip("/")
API_KEY = os.getenv("YOUGILE_API_KEY", "")
LOGIN_URL = os.getenv("YOUGILE_LOGIN_URL", "https://ru.yougile.com/team/")
TEAM_URL = os.getenv("YOUGILE_TEAM_URL", "").rstrip("/")
LOGIN = os.getenv("YOUGILE_LOGIN", "")
PASSWORD = os.getenv("YOUGILE_PASSWORD", "")
