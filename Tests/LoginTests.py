import pytest
from Steps.LoginSteps import LoginSteps

def test_login_page_loads(driver, base_url):
    assert "Facebook" in driver.title
