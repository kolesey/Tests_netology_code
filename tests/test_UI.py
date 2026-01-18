import time
from os import times

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import pytest


@pytest.fixture
def driver():
    # Настройки браузера (можно добавить headless, если нужно)
    options = Options()
    options.add_argument("--start-maximized")

    service = Service()  # По умолчанию ищет chromedriver в PATH
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()

def test_yandex_opens(driver):
    driver.get("https://ya.ru")
    time.sleep(5)
    assert "Яндекс" in driver.title


















