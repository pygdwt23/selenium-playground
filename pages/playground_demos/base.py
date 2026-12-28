from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = "https://www.testmuai.com/selenium-playground/"


class DemoPage:
    path = None
    heading = (By.CSS_SELECTOR, "main h1")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        if self.path is None:
            raise NotImplementedError("Demo page must define a route")
        self.driver.get(f"{BASE_URL}{self.path}/")
        self.wait.until(lambda driver: driver.execute_script("return document.readyState") == "complete")
        self.wait.until(EC.visibility_of_element_located(self.heading))
        return self

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_clickable(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
            element,
        )
        return self.wait.until(EC.element_to_be_clickable(locator))