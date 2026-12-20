import allure
import pytest

from pages.project_page import ProjectPage


pytestmark = pytest.mark.ui
MAIN_BOARD = "Сайт для зоомагазина"
OTHER_BOARD = "Фрилансер"
TASK = "Авторизация пользователя по номеру телефона"


@allure.feature("Проекты")
@allure.story("Просмотр проекта")
@allure.title("UI-01. Открытие проекта")
@allure.description("Проверка заголовка тестового проекта.")
@allure.severity(allure.severity_level.CRITICAL)
def test_project_title(project_page: ProjectPage) -> None:
    with allure.step("Проверить заголовок открытого проекта"):
        assert project_page.project_title() == "Проект “Пример проекта”"


@allure.feature("Доски")
@allure.story("Просмотр и переключение досок")
@allure.title("UI-02. Просмотр колонок доски")
@allure.description("Проверка наличия трех колонок основной доски.")
@allure.severity(allure.severity_level.CRITICAL)
def test_board_columns(project_page: ProjectPage) -> None:
    with allure.step("Открыть доску сайта для зоомагазина"):
        project_page.select_board(MAIN_BOARD)
    with allure.step("Проверить заголовки колонок"):
        for name in ("Входящие задачи", "Дизайн", "Тестирование"):
            assert project_page.column(name).is_displayed()


@allure.feature("Задачи")
@allure.story("Просмотр карточек задач")
@allure.title("UI-03. Просмотр карточек задач")
@allure.description("Проверка отображения двух известных задач.")
@allure.severity(allure.severity_level.NORMAL)
def test_task_cards(project_page: ProjectPage) -> None:
    with allure.step("Открыть основную доску"):
        project_page.select_board(MAIN_BOARD)
        project_page.column("Входящие задачи")
    with allure.step("Проверить наличие карточек задач"):
        assert project_page.task(TASK).is_displayed()
        assert project_page.task("Фильтры по каталогу").is_displayed()


@allure.feature("Задачи")
@allure.story("Просмотр карточек задач")
@allure.title("UI-04. Открытие карточки задачи")
@allure.description("Проверка заголовка в деталях открытой задачи.")
@allure.severity(allure.severity_level.CRITICAL)
def test_open_task(project_page: ProjectPage) -> None:
    with allure.step("Открыть основную доску"):
        project_page.select_board(MAIN_BOARD)
        project_page.column("Входящие задачи")
    with allure.step("Открыть карточку задачи"):
        project_page.open_task(TASK)
    with allure.step("Проверить заголовок открытой карточки"):
        assert project_page.task_details(TASK).text == TASK


@allure.feature("Доски")
@allure.story("Просмотр и переключение досок")
@allure.title("UI-05. Переключение между досками")
@allure.description("Проверка перехода на другую доску и обратно.")
@allure.severity(allure.severity_level.CRITICAL)
def test_switch_board(project_page: ProjectPage) -> None:
    with allure.step("Открыть доску Фрилансер"):
        project_page.select_board(OTHER_BOARD)
    with allure.step("Проверить колонку Бэклог"):
        assert project_page.column("Бэклог").is_displayed()
    with allure.step("Вернуться на основную доску"):
        project_page.select_board(MAIN_BOARD)
    with allure.step("Проверить колонку Входящие задачи"):
        assert project_page.column("Входящие задачи").is_displayed()
