from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from urllib.parse import urlparse

from pages.playground_demos.base import DemoPage


class DataListFilterPage(DemoPage):
    path = "data-list-filter-demo"
    search_field = (By.ID, "input-search")
    items = (By.CSS_SELECTOR, "main .searchable-container .items")

    def filter(self, query):
        field = self.find(self.search_field)
        field.clear()
        field.send_keys(query)

    def visible_item_texts(self):
        return [item.text.strip() for item in self.driver.find_elements(*self.items) if item.is_displayed()]

    def wait_for_visible_item_count(self, count):
        self.wait.until(lambda driver: len([
            item for item in driver.find_elements(*self.items) if item.is_displayed()
        ]) == count)


class DynamicDataLoadingPage(DemoPage):
    path = "dynamic-data-loading-demo"
    load_button = (By.ID, "save")

    def load_random_user(self):
        self.find_clickable(self.load_button).click()

    def result_text(self):
        return self.driver.find_element(By.CSS_SELECTOR, "main").text.strip()

    def wait_for_user(self, previous_text):
        self.wait.until(lambda driver: driver.find_element(By.CSS_SELECTOR, "main").text.strip() != previous_text)
        return self.result_text()


class BrokenImagePage(DemoPage):
    path = "broken-image"
    images = (By.CSS_SELECTOR, "main img")

    def image_statuses(self):
        return self.driver.execute_script("""
            return [...document.querySelectorAll("main img")].map((image) => ({
                alt: image.alt,
                loaded: image.complete && image.naturalWidth > 0,
                natural_width: image.naturalWidth
            }));
        """)


class FileDownloadGeneratorPage(DemoPage):
    path = "generate-file-to-download-demo"
    content_field = (By.ID, "textbox")
    generate_button = (By.ID, "create")
    download_link = (By.CSS_SELECTOR, "main a[download]")

    def generate_file(self, content):
        field = self.find(self.content_field)
        field.clear()
        field.send_keys(content)
        self.find_clickable(self.generate_button).click()

    def download_metadata(self):
        link = self.wait.until(EC.presence_of_element_located(self.download_link))
        href = link.get_attribute("href")
        filename = link.get_attribute("download") or urlparse(href).path.rsplit("/", 1)[-1]
        return filename, href


class DownloadFilePage(DemoPage):
    path = "download-file-demo"
    download_link = (By.XPATH, "//main//a[contains(normalize-space(), 'Download File')]")

    def download_metadata(self):
        link = self.find_visible(self.download_link)
        href = link.get_attribute("href")
        filename = link.get_attribute("download") or urlparse(href).path.rsplit("/", 1)[-1]
        return filename, href

    def open_file(self):
        previous_url = self.driver.current_url
        self.find_clickable(self.download_link).click()
        self.wait.until(EC.url_changes(previous_url))
        return self.driver.current_url


class VirtualDomPage(DemoPage):
    path = "virtual-dom"
    current_time = (By.XPATH, "//main//*[contains(., 'Current Time:')]")

    def current_time_text(self):
        return self.find_visible(self.current_time).text.strip()

    def wait_for_time_change(self, previous_time):
        self.wait.until(lambda driver: driver.find_element(*self.current_time).text.strip() != previous_time)
        return self.current_time_text()