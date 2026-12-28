from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class playgroundCatalog:
    def __init__(self, driver):
        self.driver = driver

    def open_demo(self, demo_path):
        link = WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, f'main a[href$="/{demo_path}/"]'))
        )
        link_text = link.text.strip()
        link.click()
        heading = WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, 'h1'))
        )
        return link_text, heading.text.strip()