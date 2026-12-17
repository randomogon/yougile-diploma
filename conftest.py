import os
from collections.abc import Iterator

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from config import API_KEY, PROFILE, UI_URL
from pages.project_page import ProjectPage


@pytest.fixture
def api_headers() -> dict[str, str]:
    """Return authorization headers for positive API scenarios."""
    if not API_KEY:
        pytest.fail("Set YOUGILE_API_KEY in the local .env file")
    return {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/json",
    }


@pytest.fixture
def project_page() -> Iterator[ProjectPage]:
    """Open an authenticated browser and close it after each test."""
    if not UI_URL:
        pytest.fail("Set YOUGILE_UI_URL in the local .env file")
    options = Options()
    options.add_argument(f"--user-data-dir={PROFILE}")
    options.add_argument("--start-maximized")
    driver_path = os.getenv("YOUGILE_CHROMEDRIVER")
    service = Service(driver_path) if driver_path else Service()
    driver = webdriver.Chrome(service=service, options=options)
    try:
        page = ProjectPage(driver)
        page.open(UI_URL)
        yield page
    finally:
        driver.quit()
