# conftest.py
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options as ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager

from Steps.LoginSteps import LoginSteps


@pytest.fixture(scope="session")
def base_url(request):
    return "https://www.facebook.com"

@pytest.fixture
def driver(request):
    drv = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    drv.maximize_window()
    yield drv
    drv.quit()

@pytest.fixture
def logged_in_driver(driver, base_url):
    """Before test - open facebook and logs in"""
    steps = LoginSteps(driver, base_url)
    steps.login_with("epidexa@gmail.com", "Tester123", submit=True)
    return driver