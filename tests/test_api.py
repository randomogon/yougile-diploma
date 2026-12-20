import allure
import pytest
import requests

from config import API_URL


pytestmark = pytest.mark.api


def check_list(
    resource: str, headers: dict[str, str]
) -> None:
    """Check status and structure of an authenticated list response."""
    with allure.step(f"GET /{resource}"):
        response = requests.get(
            f"{API_URL}/{resource}", headers=headers, timeout=20
        )
    with allure.step("Проверить статус 200 и структуру списка"):
        assert response.status_code == 200
        body = response.json()
        assert isinstance(body["content"], list)
        assert isinstance(body["paging"], dict)
        for item in body["content"]:
            assert isinstance(item["id"], str)
            assert item["id"]
            assert isinstance(item["title"], str)


@allure.feature("REST API")
@allure.story("Получение списков")
@allure.title("API-01. Получение списка проектов")
@allure.description("Авторизованный запрос списка проектов.")
@allure.severity(allure.severity_level.CRITICAL)
def test_projects(api_headers: dict[str, str]) -> None:
    check_list("projects", api_headers)


@allure.feature("REST API")
@allure.story("Получение списков")
@allure.title("API-02. Получение списка досок")
@allure.description("Авторизованный запрос списка досок.")
@allure.severity(allure.severity_level.CRITICAL)
def test_boards(api_headers: dict[str, str]) -> None:
    check_list("boards", api_headers)


@allure.feature("REST API")
@allure.story("Получение списков")
@allure.title("API-03. Получение списка задач")
@allure.description("Авторизованный запрос списка задач.")
@allure.severity(allure.severity_level.CRITICAL)
def test_tasks(api_headers: dict[str, str]) -> None:
    check_list("task-list", api_headers)


def check_unauthorized(headers: dict[str, str]) -> None:
    """Check that an unauthorized request is rejected."""
    with allure.step("GET /projects без действительного ключа"):
        response = requests.get(
            f"{API_URL}/projects", headers=headers, timeout=20
        )
    with allure.step("Проверить статус 401 и описание ошибки"):
        assert response.status_code == 401
        assert response.json()["statusCode"] == 401


@allure.feature("REST API")
@allure.story("Проверка авторизации")
@allure.title("API-04. Запрос без токена")
@allure.description("Список проектов недоступен без авторизации.")
@allure.severity(allure.severity_level.CRITICAL)
def test_no_token() -> None:
    check_unauthorized({})


@allure.feature("REST API")
@allure.story("Проверка авторизации")
@allure.title("API-05. Запрос с невалидным токеном")
@allure.description("Список проектов недоступен с неверным ключом.")
@allure.severity(allure.severity_level.CRITICAL)
def test_invalid_token() -> None:
    check_unauthorized({"Authorization": "Bearer invalid-test-token"})
