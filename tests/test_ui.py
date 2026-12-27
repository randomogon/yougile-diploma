import allure
import pytest

from pages.project_page import ProjectPage
from data_factory import ProjectData


pytestmark = pytest.mark.ui


@allure.feature("Проекты")
@allure.story("Просмотр проекта")
@allure.title("UI-01. Открытие проекта")
@allure.severity(allure.severity_level.CRITICAL)
def test_project_title(
    project: ProjectData, project_page: ProjectPage
) -> None:
    """Сверить название открытого проекта с созданным через API."""
    with allure.step("Создать доску для нового проекта"):
        project.board(project.main_board)
    with allure.step("Открыть проект и проверить его название"):
        project_page.open(project.title, project.main_board)
        assert project_page.project_title(
            project.title
        ) == project.title


@allure.feature("Доски")
@allure.story("Просмотр и переключение досок")
@allure.title("UI-02. Просмотр колонок доски")
@allure.severity(allure.severity_level.CRITICAL)
def test_board_columns(
    project: ProjectData, project_page: ProjectPage
) -> None:
    """Проверить видимость трёх колонок на созданной доске."""
    names = (project.first_column, "Дизайн", "Тестирование")
    with allure.step("Создать доску с тремя колонками"):
        board = project.board(project.main_board)
        for name in names:
            project.column(board, name)
    with allure.step("Открыть доску"):
        project_page.open(project.title, project.main_board)
        project_page.select_board(project.main_board)
    with allure.step("Проверить заголовки всех трёх колонок"):
        for name in names:
            assert project_page.column(name).is_displayed()


@allure.feature("Задачи")
@allure.story("Просмотр карточек задач")
@allure.title("UI-03. Просмотр карточек задач")
@allure.severity(allure.severity_level.NORMAL)
def test_task_cards(project: ProjectData, project_page: ProjectPage) -> None:
    """Проверить отображение обеих задач на доске проекта."""
    with allure.step("Создать доску, колонку и две задачи"):
        board = project.board(project.main_board)
        column = project.column(board, project.first_column)
        project.task(column, project.first_task)
        project.task(column, project.second_task)
    with allure.step("Открыть доску и найти колонку"):
        project_page.open(project.title, project.main_board)
        project_page.column(project.first_column)
    with allure.step("Проверить отображение обеих карточек"):
        assert project_page.task(project.first_task).is_displayed()
        assert project_page.task(project.second_task).is_displayed()


@allure.feature("Задачи")
@allure.story("Просмотр карточек задач")
@allure.title("UI-04. Открытие карточки задачи")
@allure.severity(allure.severity_level.CRITICAL)
def test_open_task(project: ProjectData, project_page: ProjectPage) -> None:
    """Сверить заголовок открытой карточки с названием задачи."""
    with allure.step("Создать доску, колонку и задачу"):
        board = project.board(project.main_board)
        column = project.column(board, project.first_column)
        project.task(column, project.first_task)
    with allure.step("Открыть доску и карточку"):
        project_page.open(project.title, project.main_board)
        project_page.column(project.first_column)
        project_page.open_task(project.first_task)
    with allure.step("Проверить заголовок в деталях задачи"):
        assert project_page.task_details(
            project.first_task
        ).text == project.first_task


@allure.feature("Доски")
@allure.story("Просмотр и переключение досок")
@allure.title("UI-05. Переключение между досками")
@allure.severity(allure.severity_level.CRITICAL)
def test_switch_board(project: ProjectData, project_page: ProjectPage) -> None:
    """Проверить смену колонок при переходе между досками и обратно."""
    with allure.step("Создать две доски с разными колонками"):
        main = project.board(project.main_board)
        project.column(main, project.first_column)
        other = project.board(project.other_board)
        project.column(other, "Бэклог")
    with allure.step("Открыть основную доску"):
        project_page.open(project.title, project.main_board)
    with allure.step("Переключиться на Фрилансер и проверить Бэклог"):
        project_page.select_board(project.other_board)
        assert project_page.column("Бэклог").is_displayed()
    with allure.step("Вернуться на основную доску и проверить колонку"):
        project_page.select_board(project.main_board)
        assert project_page.column(project.first_column).is_displayed()
