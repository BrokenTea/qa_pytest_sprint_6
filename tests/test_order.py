import pytest

class TestOrder:
    ORDER_DATA = [
        ("Иван", "Петров", "ул. Тестовая 1", "89991112233", "01.12.2024", "Тестовый комментарий"),
        ("Мария", "Сидорова", "пр. Примерный 2", "89994445566", "05.12.2024", "Другой комментарий")
    ]

    @pytest.mark.parametrize('name, last_name, address, phone, date, comment', [ORDER_DATA[0]])
    def test_order_via_header_button(self, main_page, order_page, name, last_name, address, phone, date, comment):
        main_page.go_to_site()
        
        main_page.click_header_order_button()
        
        # Заполняем первую страницу
        order_page.fill_first_step(name, last_name, address, phone)
        
        # Заполняем вторую страницу
        order_page.fill_second_step(date, comment)
        
        # Подтверждаем заказ в модальном окне
        order_page.confirm_order()
        
        # Проверяем сообщение об успехе
        success_text = order_page.get_success_message()
        assert "Заказ оформлен" in success_text

    @pytest.mark.parametrize('name, last_name, address, phone, date, comment', [ORDER_DATA[1]])
    def test_order_via_footer_button(self, main_page, order_page, name, last_name, address, phone, date, comment):
        main_page.go_to_site()
        
        main_page.click_footer_order_button()
        
        # Заполняем первую страницу
        order_page.fill_first_step(name, last_name, address, phone)
   
        # Заполняем вторую страницу
        order_page.fill_second_step(date, comment)
        
        # Подтверждаем заказ в модальном окне
        order_page.confirm_order()
        
        # Проверяем сообщение об успехе
        success_text = order_page.get_success_message()
        assert "Заказ оформлен" in success_text