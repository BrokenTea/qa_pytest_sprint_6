from selenium.webdriver.common.by import By
from page_objects.base_page import BasePage
import allure

class MainPage(BasePage):
    QUESTION_LOCATORS = [
        (By.ID, "accordion__heading-0"),
        (By.ID, "accordion__heading-1"), 
        (By.ID, "accordion__heading-2"),
        (By.ID, "accordion__heading-3"),
        (By.ID, "accordion__heading-4"),
        (By.ID, "accordion__heading-5"),
        (By.ID, "accordion__heading-6"),
        (By.ID, "accordion__heading-7")
    ]

    ANSWER_LOCATORS = [
        (By.ID, "accordion__panel-0"),
        (By.ID, "accordion__panel-1"),
        (By.ID, "accordion__panel-2"),
        (By.ID, "accordion__panel-3"),
        (By.ID, "accordion__panel-4"),
        (By.ID, "accordion__panel-5"),
        (By.ID, "accordion__panel-6"),
        (By.ID, "accordion__panel-7")
    ]

    ORDER_HEADER_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g' and text()='Заказать']")
    ORDER_FOOTER_BUTTON = (By.XPATH, "//div[contains(@class, 'Home_ThirdPart')]//button[text()='Заказать']")
    SCOOTER_LOGO = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")
    YANDEX_LOGO = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")

    @allure.step("Кликнуть на вопрос номер {index}")
    def click_question(self, index):
        locator = self.QUESTION_LOCATORS[index]
        element = self.find_element_clickable(locator)
        self.scroll_to_element(element)
        try:
            element.click()
        except:
            self.click_element_js(locator)

    @allure.step("Получить текст ответа для вопроса {index}")
    def get_answer_text(self, index):
        element = self.wait_for_element(self.ANSWER_LOCATORS[index])
        return element.text

    @allure.step("Кликнуть на кнопку заказа в хедере")
    def click_header_order_button(self):
        self.click_element(self.ORDER_HEADER_BUTTON)

    @allure.step("Кликнуть на кнопку заказа в футере")
    def click_footer_order_button(self):
        element = self.find_element(self.ORDER_FOOTER_BUTTON)
        self.scroll_to_element(element)
        self.click_element(self.ORDER_FOOTER_BUTTON)

    @allure.step("Кликнуть на логотип Самоката")
    def click_scooter_logo(self):
        self.click_element(self.SCOOTER_LOGO)

    @allure.step("Кликнуть на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element(self.YANDEX_LOGO)