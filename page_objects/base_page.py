from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from data.test_data import TestData
import allure

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = TestData.BASE_URL

    @allure.step("Найти элемент по локатору {locator}")
    def find_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_element_located(locator))

    @allure.step("Найти кликабельный элемент по локатору {locator}")
    def find_element_clickable(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.element_to_be_clickable(locator))

    @allure.step("Открыть главную страницу")
    def go_to_site(self):
        self.driver.get(self.base_url)

    @allure.step("Кликнуть по элементу {locator}")
    def click_element(self, locator):
        element = self.find_element_clickable(locator)
        element.click()

    @allure.step("Прокрутить к элементу")
    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Ожидать элемент {locator}")
    def wait_for_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.visibility_of_element_located(locator))

    @allure.step("Кликнуть по элементу через JavaScript {locator}")
    def click_element_js(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Переключиться на новое окно")
    def switch_to_new_window(self):
        WebDriverWait(self.driver, 10).until(EC.number_of_windows_to_be(2))
        self.driver.switch_to.window(self.driver.window_handles[1])
    
    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Ожидать загрузку URL содержащего {text}")
    def wait_for_url_contains(self, text, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.url_contains(text)
        )
    
    @allure.step("Ожидать, что URL станет {url}")
    def wait_for_url_to_be(self, url, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.url_to_be(url)
        )
    
    @allure.step("Проверить, что текущий URL содержит {expected_text}")
    def is_current_url_contains(self, expected_text):
        current_url = self.get_current_url()
        return expected_text in current_url