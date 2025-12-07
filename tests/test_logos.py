import pytest
import allure
from data.test_data import TestData
from page_objects.main_page import MainPage

class TestLogos:
    @allure.title("Тест: клик на логотип Самоката возвращает на главную страницу")
    def test_scooter_logo_redirects_to_main_page(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_site()
        
        # Переходим на страницу заказа через кнопку в хедере
        main_page.click_header_order_button()
        
        # Кликаем на логотип Самоката
        main_page.click_scooter_logo()
        
        # Проверяем, что вернулись на главную страницу
        main_page.wait_for_url_to_be(main_page.base_url)
        assert main_page.get_current_url() == main_page.base_url
        
    @allure.title("Тест: клик на логотип Яндекса открывает Дзен")
    def test_yandex_logo_opens_dzen(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_site()
        
        # Кликаем на логотип Яндекса
        main_page.click_yandex_logo()
        
        # Переключаемся на новое окно
        main_page.switch_to_new_window()
        
        # Ожидаем URL Дзена
        main_page.wait_for_url_contains(TestData.DZEN_URL)
        
        # Проверяем, что открылась страница Дзена
        assert main_page.is_current_url_contains(TestData.DZEN_URL)