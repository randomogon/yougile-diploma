import os
from collections.abc import Iterator

import allure
import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from config import API_KEY, API_URL, LOGIN, LOGIN_URL, PASSWORD, TEAM_URL
from pages.login_page import LoginPage
from pages.project_page import ProjectPage
from data_factory import ProjectData


@pytest.fixture(scope="session")
def api_headers() -> dict[str, str]:
    """Подготовить заголовки авторизации API."""
    if not API_KEY:
        pytest.fail("Укажите YOUGILE_API_KEY в локальном .env")
    return {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/json",
    }


@pytest.fixture(scope="session")
def user_id(api_headers: dict[str, str]) -> str:
    """Найти ID пользователя, от имени которого выполняется UI-тест."""
    if not LOGIN or not PASSWORD or not TEAM_URL:
        pytest.fail("Заполните YOUGILE_LOGIN, YOUGILE_PASSWORD и "
                    "YOUGILE_TEAM_URL в локальном .env")
    response = requests.get(
        f"{API_URL}/users", headers=api_headers,
        params={"limit": 1000}, timeout=20,
    )
    assert response.status_code == 200
    for user in response.json()["content"]:
        if user.get("email", "").lower() == LOGIN.lower():
            return user["id"]
    pytest.fail("Пользователь не найден в компании, доступной API-ключу")


@pytest.fixture
def project(
    api_headers: dict[str, str], user_id: str
) -> Iterator[ProjectData]:
    """Создать уникальный проект и удалить его данные после теста."""
    data = ProjectData(api_headers)
    try:
        data.prepare(user_id)
        yield data
    finally:
        data.cleanup()


@pytest.fixture
def project_page() -> Iterator[ProjectPage]:
    """Запустить чистый браузер, выполнить вход и закрыть его после теста."""
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--lang=ru-RU")
    driver_path = os.getenv("YOUGILE_CHROMEDRIVER")
    service = Service(driver_path) if driver_path else Service()
    driver = webdriver.Chrome(service=service, options=options)
    try:
        with allure.step("Авторизоваться в YouGile в новом браузере"):
            LoginPage(driver).sign_in(LOGIN_URL, LOGIN, PASSWORD)
        page = ProjectPage(driver)
        yield page
    finally:
        driver.quit()
