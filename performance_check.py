import datetime
import json
import time

import requests

from config import API_KEY, API_URL


LIMIT_MS = 2000
RESOURCES = ("projects", "boards", "task-list")


def main() -> int:
    """Измерить время последовательных GET-запросов без нагрузки."""
    if not API_KEY:
        print("Укажите YOUGILE_API_KEY в локальном .env")
        return 1
    print("PERF_LIMIT_MS", LIMIT_MS)
    print("START", datetime.datetime.now().astimezone().isoformat())
    passed = True
    for resource in RESOURCES:
        for iteration in range(1, 4):
            start = time.perf_counter()
            try:
                response = requests.get(
                    f"{API_URL}/{resource}",
                    headers={
                        "Authorization": f"Bearer {API_KEY}",
                        "Accept": "application/json",
                    },
                    timeout=10,
                )
                status = response.status_code
            except requests.RequestException:
                status = 0
            ms = round((time.perf_counter() - start) * 1000)
            ok = status == 200 and ms <= LIMIT_MS
            print(json.dumps({
                "path": resource, "iteration": iteration,
                "status": status, "ms": ms, "pass": ok,
            }))
            passed = passed and ok
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
