import pytest
import allure
from data.test_data import TestData
from page_objects.main_page import MainPage
from page_objects.order_page import OrderPage

class TestOrder:
    @allure.title("Тест оформления заказа через кнопку в хедере")
    @pytest.mark.parametrize('name, last_name, address, phone, date, comment', [TestData.ORDER_TEST_CASES[0]])
    def test_order_via_header_button(self, driver, name, last_name, address, phone, date, comment):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        main_page.go_to_site()
        main_page.click_header_order_button()
        
        # Заполняем первую страницу
        order_page.fill_first_step(name, last_name, address, phone)
        
        # Заполняем вторую страницу
        order_page.fill_second_step(date, comment)
        
        # Подтверждаем заказ в модальном окне
        order_page.confirm_order()
        
        # Дожидаемся появления модального окна успеха
        order_page.wait_for_success_modal()
        
        # Проверяем сообщение об успехе
        assert "Заказ оформлен" in order_page.get_success_message()

    @allure.title("Тест оформления заказа через кнопку в футере")
    @pytest.mark.parametrize('name, last_name, address, phone, date, comment', [TestData.ORDER_TEST_CASES[1]])
    def test_order_via_footer_button(self, driver, name, last_name, address, phone, date, comment):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        main_page.go_to_site()
        main_page.click_footer_order_button()
        
        # Заполняем первую страницу
        order_page.fill_first_step(name, last_name, address, phone)
   
        # Заполняем вторую страницу
        order_page.fill_second_step(date, comment)
        
        # Подтверждаем заказ в модальном окне
        order_page.confirm_order()
        
        # Дожидаемся появления модального окна успеха
        order_page.wait_for_success_modal()
        
        # Проверяем сообщение об успехе
        assert "Заказ оформлен" in order_page.get_success_message()