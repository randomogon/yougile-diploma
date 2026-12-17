from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class ProjectPage:
    """Read-only interactions with the YouGile sample project."""

    def __init__(self, driver: WebDriver) -> None:
        """Store the browser and initialize explicit waits."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

    def open(self, url: str) -> None:
        """Navigate to the project and wait for its board tab."""
        self.driver.get(url)
        self.board_tab("Сайт для зоомагазина")

    def visible(self, xpath: str) -> WebElement:
        """Return the first visible element matching an XPath."""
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
        """Return the visible tab for the named board."""
        return self.visible(
            "//div[contains(@class, 'whitespace-nowrap') "
            f"and normalize-space(text())='{name}']"
        )

    def select_board(self, name: str) -> None:
        """Switch to the named board without changing project data."""
        self.board_tab(name).click()

    def column(self, name: str) -> WebElement:
        """Scroll to a column and return its visible heading."""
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
        """Return the task card with the requested title."""
        return self.visible(
            f"//span[normalize-space(text())='{title}' and @class='']"
        )

    def open_task(self, title: str) -> None:
        """Open a task card without editing it."""
        self.task(title).click()

    def task_details(self, title: str) -> WebElement:
        """Return the title displayed inside the opened task details."""
        return self.visible(
            "//span[contains(@class, 'text-18') "
            f"and normalize-space(text())='{title}']"
        )

    def project_title(self) -> str:
        """Return the project title shown in the header."""
        element = self.visible(
            "//*[normalize-space(text())='Проект “Пример проекта”']"
        )
        return element.text
