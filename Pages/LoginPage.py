from selenium.webdriver.common.by import By
from .BasePage import BasePage

class LoginPage(BasePage):
    EMAIL = (By.ID, 'email')
    PASSWORD = (By.ID, 'password')
    LOG_IN_BTN = (By.ID, 'u_0_5_JY')

    def login(self, email, password, submit=True):
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        if submit:
            self.click(self.LOGIN_BTN)

    def is_loaded(self):
        self.wait_visible(self.EMAIL)
        return True

    def error_visible(self):
        return len(self.driver.find_elements(*self.ERROR_MSG)) > 0