from urllib.parse import urljoin
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

DEFAULT_TIMEOUT = 15

class BasePage:
    def __init__(self, driver, base_url=""):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    def open(self, path=""):
        url = urljoin(self.base_url + "/", path.lstrip("/"))
        self.driver.get(url)

    # Wait helpers
    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_present(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    # Element helpers
    def find(self, locator):
        return self.wait_present(locator)

    def finds(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.wait_clickable(locator).click()

    def type(self, locator, text, clear=True):
        el = self.wait_visible(locator)
        if clear:
            el.clear()
        el.send_keys(text)
        return el

    def get_text(self, locator):
        return self.wait_visible(locator).text