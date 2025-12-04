# QA Pytest Sprint 6: Автоматизация тестирования сайта "QA Scooter"

Этот проект содержит автоматизированные тесты для учебного сервиса [«QA Scooter»](https://qa-scooter.praktikum-services.ru/), созданные в рамках спринта 6.
Тесты написаны с использованием **Python**, **Selenium WebDriver**, **Pytest** и паттерна **Page Object Model (POM)**.

## 🚀 Стек технологий
- **Язык:** Python 3.8+
- **Фреймворк для тестов:** Pytest
- **Управление браузером:** Selenium WebDriver 4.x
- **Браузер:** Mozilla Firefox (geckodriver)
- **Паттерн проектирования:** Page Object Model (POM)
- **Система отчетности:** Allure

## 📁 Структура проекта
qa_pytest_sprint_6/
├── allure_results/ # Результаты для генерации отчета Allure
├── page_objects/ # Классы Page Object
│ ├── base_page.py # Базовый класс для всех страниц
│ ├── main_page.py # Главная страница
│ └── order_page.py # Страница оформления заказа
├── tests/ # Тестовые сценарии
│ ├── test_questions.py # Тесты раздела "Вопросы о важном"
│ ├── test_logos.py # Тесты кликабельности логотипов
│ └── test_order.py # Тесты процесса заказа самоката
├── conftest.py # Фикстуры Pytest (настройка драйвера и т.д.)
├── requirements.txt # Зависимости проекта
├── .gitignore # Исключаемые файлы из Git
└── README.md # Документация проекта