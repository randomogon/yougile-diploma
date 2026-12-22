from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import TEAM_URL


class ProjectPage:
    """Действия на странице проекта YouGile."""

    def __init__(self, driver: WebDriver) -> None:
        """Запомнить браузер и настроить явные ожидания."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

    def open(self, title: str, board: str) -> None:
        """Открыть созданный проект и дождаться вкладки доски."""
        self.driver.get(TEAM_URL)
        self.visible(
            "//div[contains(@class, 'truncate') "
            f"and normalize-space(text())='{title}']"
        ).click()
        self.project_title(title)
        self.board_tab(board)

    def visible(self, xpath: str) -> WebElement:
        """Найти первый видимый элемент по XPath."""
        return self.wait.until(
            lambda driver: next(
                (
                    element
                    for element in driver.find_elements(By.XPATH, xpath)
                    if element.is_displayed()
                ),
                None,
            )
        )

    def board_tab(self, name: str) -> WebElement:
        """Найти вкладку указанной доски."""
        return self.visible(
            "//div[contains(@class, 'whitespace-nowrap') "
            f"and normalize-space(text())='{name}']"
        )

    def select_board(self, name: str) -> None:
        """Переключиться на указанную доску."""
        self.board_tab(name).click()

    def column(self, name: str) -> WebElement:
        """Прокрутить доску до нужной колонки и вернуть её заголовок."""
        xpath = (
            "//span[contains(@class, 'line-clamp-3') "
            f"and normalize-space(text())='{name}']"
        )
        element = self.wait.until(
            EC.presence_of_element_located((By.XPATH, xpath))
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'nearest', "
            "inline: 'nearest'});", element
        )
        return self.visible(xpath)

    def task(self, title: str) -> WebElement:
        """Найти карточку задачи по заголовку."""
        return self.visible(
            f"//span[normalize-space(text())='{title}' and @class='']"
        )

    def open_task(self, title: str) -> None:
        """Открыть карточку задачи."""
        self.task(title).click()

    def task_details(self, title: str) -> WebElement:
        """Найти заголовок в открытой карточке."""
        return self.visible(
            "//span[contains(@class, 'text-18') "
            f"and normalize-space(text())='{title}']"
        )

    def project_title(self, title: str) -> str:
        """Вернуть название активного проекта в левой панели."""
        return self.visible(
            "//div[contains(@class, 'bg-panel-background-active')]"
            "//div[contains(@class, 'truncate') "
            f"and normalize-space(text())='{title}']"
        ).text
