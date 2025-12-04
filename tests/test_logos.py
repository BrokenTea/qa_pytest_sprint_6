import pytest
import time

class TestLogos:
    def test_scooter_logo_redirects_to_main_page(self, main_page):
        main_page.go_to_site()
        
        # Переходим на страницу заказа
        main_page.click_header_order_button()
        
        # Кликаем на логотип Самоката
        main_page.click_scooter_logo()
        
        # Проверяем, что вернулись на главную страницу
        assert main_page.driver.current_url == main_page.base_url

    def test_yandex_logo_opens_dzen(self, main_page):
        main_page.go_to_site()
        
        # Сохраняем текущее окно
        original_window = main_page.driver.current_window_handle
        
        # Кликаем на логотип Яндекса
        main_page.click_yandex_logo()
        
        # Переключаемся на новое окно
        main_page.switch_to_new_window()
        time.sleep(2)
        
        # Проверяем, что открылась страница Дзена
        current_url = main_page.driver.current_url
        assert "dzen.ru" in current_url or "yandex.ru" in current_url
        
        # Закрываем новое окно и возвращаемся к исходному
        main_page.driver.close()
        main_page.driver.switch_to.window(original_window)