import pytest
import allure
from data.test_data import TestData
from page_objects.main_page import MainPage

class TestQuestions:
    @allure.title("Тест ответов на вопросы в разделе 'Вопросы о важном'")
    @pytest.mark.parametrize('question_num, expected_answer', 
                             TestData.QUESTIONS_AND_ANSWERS)
    def test_question_dropdown(self, driver, question_num, expected_answer):
        main_page = MainPage(driver)
        main_page.go_to_site()
        
        main_page.click_question(question_num)
        
        actual_answer = main_page.get_answer_text(question_num)
        assert actual_answer == expected_answer