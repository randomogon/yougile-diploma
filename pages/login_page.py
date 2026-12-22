from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    """Страница входа в YouGile."""

    def __init__(self, driver: WebDriver) -> None:
        """Настроить браузер и ожидания формы входа."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def sign_in(self, url: str, login: str, password: str) -> None:
        """Открыть форму входа и авторизоваться по почте и паролю."""
        self.driver.get(url)
        email = self.wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "input[type=email]")
            )
        )
        password_field = self.wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "input[type=password]")
            )
        )
        email.send_keys(login)
        password_field.send_keys(password)
        self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[@role='button' or self::button]"
                 "[normalize-space(.)='Войти']")
            )
        ).click()
        result = self.wait.until(
            lambda driver: (
                "incorrect" if any(
                    element.is_displayed()
                    for element in driver.find_elements(
                        By.XPATH, "//*[normalize-space(text())="
                        "'Неверный e-mail или пароль']"
                    )
                ) else "success" if EC.invisibility_of_element_located(
                    (By.CSS_SELECTOR, "input[type=password]")
                )(driver) else False
            )
        )
        assert result == "success", (
            "YouGile отклонил данные входа. Проверьте локальный .env."
        )
