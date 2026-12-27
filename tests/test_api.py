import allure
import pytest
import requests

from config import API_URL


pytestmark = pytest.mark.api


@allure.feature("REST API")
@allure.story("Получение списков")
@allure.title("API-01. Получение списка проектов")
@allure.severity(allure.severity_level.CRITICAL)
def test_projects(api_headers: dict[str, str]) -> None:
    """Проверить список проектов и тип метки времени каждого проекта."""
    with allure.step("Запросить список проектов"):
        response = requests.get(
            f"{API_URL}/projects", headers=api_headers, timeout=20
        )
    with allure.step("Проверить статус и данные проектов"):
        assert response.status_code == 200
        body = response.json()
        assert isinstance(body["paging"], dict)
        assert isinstance(body["content"], list)
        for project in body["content"]:
            assert isinstance(project["id"], str) and project["id"]
            assert isinstance(project["title"], str)
            assert isinstance(project["timestamp"], int)


@allure.feature("REST API")
@allure.story("Получение списков")
@allure.title("API-02. Получение списка досок")
@allure.severity(allure.severity_level.CRITICAL)
def test_boards(api_headers: dict[str, str]) -> None:
    """Проверить список досок и наличие связи каждой доски с проектом."""
    with allure.step("Запросить список досок"):
        response = requests.get(
            f"{API_URL}/boards", headers=api_headers, timeout=20
        )
    with allure.step("Проверить статус и связь досок с проектами"):
        assert response.status_code == 200
        body = response.json()
        assert isinstance(body["paging"], dict)
        assert isinstance(body["content"], list)
        for board in body["content"]:
            assert isinstance(board["id"], str) and board["id"]
            assert isinstance(board["title"], str)
            assert isinstance(board["projectId"], str)
            assert board["projectId"]


@allure.feature("REST API")
@allure.story("Получение списков")
@allure.title("API-03. Получение списка задач")
@allure.severity(allure.severity_level.CRITICAL)
def test_tasks(api_headers: dict[str, str]) -> None:
    """Проверить список задач и признаки завершения и архивации."""
    with allure.step("Запросить список задач"):
        response = requests.get(
            f"{API_URL}/task-list", headers=api_headers, timeout=20
        )
    with allure.step("Проверить статус и признаки состояния задач"):
        assert response.status_code == 200
        body = response.json()
        assert isinstance(body["paging"], dict)
        assert isinstance(body["content"], list)
        for task in body["content"]:
            assert isinstance(task["id"], str) and task["id"]
            assert isinstance(task["title"], str)
            assert isinstance(task["completed"], bool)
            assert isinstance(task["archived"], bool)


@allure.feature("REST API")
@allure.story("Проверка авторизации")
@allure.title("API-04. Запрос без токена")
@allure.severity(allure.severity_level.CRITICAL)
def test_no_token() -> None:
    """Проверить отказ в доступе без заголовка авторизации."""
    with allure.step("Запросить проекты без заголовка Authorization"):
        response = requests.get(f"{API_URL}/projects", timeout=20)
    with allure.step("Проверить отказ в доступе"):
        assert response.status_code == 401
        body = response.json()
        assert body["statusCode"] == 401
        assert body["error"] == "Unauthorized"
        assert body["message"] == "Unauthorized"
        assert "content" not in body
        assert "Authorization" not in response.request.headers


@allure.feature("REST API")
@allure.story("Проверка авторизации")
@allure.title("API-05. Запрос с неверным токеном")
@allure.severity(allure.severity_level.CRITICAL)
def test_invalid_token() -> None:
    """Проверить отказ в доступе с неверным токеном."""
    with allure.step("Запросить проекты с неверным Bearer-токеном"):
        response = requests.get(
            f"{API_URL}/projects",
            headers={"Authorization": "Bearer invalid-test-token"},
            timeout=20,
        )
    with allure.step("Проверить код и описание ошибки авторизации"):
        assert response.status_code == 401
        body = response.json()
        assert body["statusCode"] == 401
        assert body["message"] == "Unauthorized"
        assert body["error"] == "Unauthorized"
        assert "content" not in body
        assert response.request.headers["Authorization"] == (
            "Bearer invalid-test-token"
        )
