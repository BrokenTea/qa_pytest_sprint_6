import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.options import Options as FirefoxOptions
import allure
import sys
import os

# Добавляем корневую директорию проекта в Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

@pytest.fixture(scope='function')
def driver():
    firefox_options = FirefoxOptions()
    
    service = FirefoxService(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service, options=firefox_options)
    driver.maximize_window()
    
    yield driver
    
    driver.quit()