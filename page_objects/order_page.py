from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from page_objects.base_page import BasePage
import allure

class OrderPage(BasePage):
    # Локаторы для первой страницы заказа
    NAME_FIELD = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME_FIELD = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_FIELD = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_FIELD = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_STATION = (By.XPATH, "//div[text()='Сокольники']")
    PHONE_FIELD = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    # Локаторы для второй страницы заказа
    DATE_FIELD = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD = (By.CLASS_NAME, "Dropdown-control")
    PERIOD_OPTION = (By.XPATH, "//div[text()='сутки']")
    COLOR_CHECKBOX = (By.ID, "black")
    COMMENT_FIELD = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//button[contains(@class, 'Button_Middle') and text()='Заказать']")
    
    # Локаторы для модального окна подтверждения
    CONFIRM_MODAL = (By.CLASS_NAME, "Order_Modal")
    CONFIRM_BUTTON = (By.XPATH, "//button[text()='Да']")
    CANCEL_BUTTON = (By.XPATH, "//button[text()='Нет']")
    
    # Локаторы для сообщения об успехе
    SUCCESS_MESSAGE = (By.CLASS_NAME, "Order_ModalHeader")
    
    # Локатор для модального окна успеха
    SUCCESS_MODAL = (By.CLASS_NAME, "Order_Modal")

    @allure.step("Заполнить первую страницу заказа")
    def fill_first_step(self, name, last_name, address, phone):
        self.find_element(self.NAME_FIELD).send_keys(name)
        self.find_element(self.LAST_NAME_FIELD).send_keys(last_name)
        self.find_element(self.ADDRESS_FIELD).send_keys(address)
        
        self.click_element(self.METRO_FIELD)
        self.click_element(self.METRO_STATION)
        
        self.find_element(self.PHONE_FIELD).send_keys(phone)
        self.click_element(self.NEXT_BUTTON)

    @allure.step("Заполнить вторую страницу заказа")
    def fill_second_step(self, date, comment):
        # Очищаем поле даты и вводим новое значение
        date_field = self.find_element(self.DATE_FIELD)
        date_field.clear()
        date_field.send_keys(date)
        # Нажимаем Enter для подтверждения даты и закрытия календаря
        date_field.send_keys(Keys.ENTER)
        
        # Кликаем на поле периода аренды
        self.click_element(self.RENTAL_PERIOD)
        # Выбираем опцию "сутки"
        self.click_element(self.PERIOD_OPTION)
        
        # Выбираем цвет
        self.click_element(self.COLOR_CHECKBOX)
        
        # Вводим комментарий
        self.find_element(self.COMMENT_FIELD).send_keys(comment)
        
        # Нажимаем кнопку "Заказать", чтобы открыть модальное окно подтверждения
        self.click_element(self.ORDER_BUTTON)

    @allure.step("Подтвердить заказ в модальном окне")
    def confirm_order(self):
        # Проверяем, что модальное окно появилось
        confirm_modal = self.find_element(self.CONFIRM_MODAL)
        
        # Нажимаем "Да" для подтверждения заказа
        self.click_element(self.CONFIRM_BUTTON)

    @allure.step("Получить сообщение об успешном заказе")
    def get_success_message(self):
        return self.find_element(self.SUCCESS_MESSAGE).text
    
    @allure.step("Дождаться отображения модального окна успеха")
    def wait_for_success_modal(self, timeout=10):
        return self.wait_for_element(self.SUCCESS_MODAL, timeout)