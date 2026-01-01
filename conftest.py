import sys
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# ✅ ADD PROJECT ROOT TO PYTHON PATH
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

BASE_URL = "https://www.saucedemo.com/"

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get(BASE_URL)
    yield driver
    driver.quit()
