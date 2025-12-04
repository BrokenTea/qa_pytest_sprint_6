from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import allure

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://qa-scooter.praktikum-services.ru/"

    def find_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_element_located(locator),
            message=f"Can't find element by locator {locator}"
        )

    def find_element_clickable(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.element_to_be_clickable(locator),
            message=f"Element not clickable by locator {locator}"
        )

    def go_to_site(self):
        with allure.step("Открыть главную страницу"):
            self.driver.get(self.base_url)

    def click_element(self, locator):
        element = self.find_element_clickable(locator)
        with allure.step(f"Кликнуть по элементу {locator}"):
            element.click()

    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def wait_for_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.visibility_of_element_located(locator),
            message=f"Element {locator} not visible"
        )

    def click_element_js(self, locator):
        element = self.find_element(locator)
        with allure.step(f"Кликнуть по элементу через JS {locator}"):
            self.driver.execute_script("arguments[0].click();", element)

    def switch_to_new_window(self):
        WebDriverWait(self.driver, 10).until(EC.number_of_windows_to_be(2))
        self.driver.switch_to.window(self.driver.window_handles[1])
    
    def get_current_url(self):
        return self.driver.current_url