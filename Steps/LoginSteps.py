from Pages.LoginPage import LoginPage

class LoginSteps:
    def __init__(self, driver, base_url):
        self.page = LoginPage(driver, base_url)

    def open_login(self):
        self.page.is_loaded()

    def login_with(self, email, password, submit=True):
        self.page.login(email, password, submit=submit)
        return self.page


