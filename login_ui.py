import os

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from config import PROFILE, UI_URL


def main() -> None:
    """Open a dedicated Chrome profile for manual login."""
    options = Options()
    options.add_argument(f"--user-data-dir={PROFILE}")
    driver_path = os.getenv("YOUGILE_CHROMEDRIVER")
    service = Service(driver_path) if driver_path else Service()
    driver = webdriver.Chrome(service=service, options=options)
    try:
        driver.get(UI_URL or "https://ru.yougile.com/")
        input("Log in, open the sample project, then press Enter: ")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
