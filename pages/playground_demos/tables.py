from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.playground_demos.base import DemoPage


class TablePaginationPage(DemoPage):
    path = "table-pagination-demo"
    page_size_dropdown = (By.ID, "maxRows")
    table_rows = (By.CSS_SELECTOR, "main table tbody tr")

    def set_page_size(self, size):
        dropdown = self.find(self.page_size_dropdown)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dropdown)
        Select(dropdown).select_by_value(str(size))

    def selected_page_size(self):
        return Select(self.find(self.page_size_dropdown)).first_selected_option.get_attribute("value")

    def visible_rows(self):
        return [row for row in self.driver.find_elements(*self.table_rows) if row.is_displayed()]


class TableSearchFilterPage(DemoPage):
    path = "table-search-filter-demo"
    task_filter = (By.ID, "task-table-filter")
    task_rows = (By.CSS_SELECTOR, "#task-table tbody tr")
    column_filter_button = (By.CSS_SELECTOR, "main .btn-filter")

    def filter_tasks(self, query):
        field = self.find(self.task_filter)
        field.clear()
        field.send_keys(query)

    def visible_task_rows(self):
        return [row.text.strip() for row in self.driver.find_elements(*self.task_rows) if row.is_displayed()]

    def enable_column_filters(self):
        self.find_clickable(self.column_filter_button).click()

    def fill_column_filter(self, placeholder, value):
        field = (By.XPATH, f"//main//input[@placeholder='{placeholder}']")
        element = self.find_clickable(field)
        element.clear()
        element.send_keys(value)

    def visible_column_filter_rows(self):
        rows = (By.CSS_SELECTOR, "main .input-section tbody tr")
        return [row.text.strip() for row in self.driver.find_elements(*rows) if row.is_displayed()]


class TableRecordsFilterPage(DemoPage):
    path = "table-records-filter-demo"
    records = (By.CSS_SELECTOR, "main table.table-filter tbody tr")
    filter_buttons = (By.CSS_SELECTOR, "main button")

    def filter_categories(self):
        return [button.text.strip() for button in self.driver.find_elements(*self.filter_buttons) if button.is_displayed()]

    def filter_by(self, category):
        button = (By.XPATH, f"//main//button[normalize-space()='{category}']")
        self.find_clickable(button).click()

    def visible_records(self):
        return [row.text.strip() for row in self.driver.find_elements(*self.records) if row.is_displayed()]


class TableSortSearchPage(DemoPage):
    path = "table-sort-search-demo"
    search_field = (By.CSS_SELECTOR, "main input[type='search']")
    table_rows = (By.CSS_SELECTOR, "main table tbody tr")

    def search(self, query):
        field = self.find(self.search_field)
        field.clear()
        field.send_keys(query)

    def sort_by(self, column):
        heading = (By.XPATH, f"//main//th[normalize-space()='{column}']")
        self.find_clickable(heading).click()

    def visible_rows(self):
        return [row.text.strip() for row in self.driver.find_elements(*self.table_rows) if row.is_displayed()]

    def header_sort_direction(self, column):
        heading = (By.XPATH, f"//main//th[normalize-space()='{column}']")
        return self.find(heading).get_attribute("aria-sort")


class TableDataDownloadPage(DemoPage):
    path = "table-data-download-demo"
    search_field = (By.CSS_SELECTOR, "main input[type='search']")
    export_buttons = (By.CSS_SELECTOR, "main .dt-button")
    table_rows = (By.CSS_SELECTOR, "main table tbody tr")

    def search(self, query):
        field = self.find(self.search_field)
        field.clear()
        field.send_keys(query)

    def visible_rows(self):
        return [row.text.strip() for row in self.driver.find_elements(*self.table_rows) if row.is_displayed()]

    def export_options(self):
        return [button.text.strip() for button in self.driver.find_elements(*self.export_buttons)]

    def click_export(self, format_name):
        button = (By.XPATH, f"//main//a[contains(@class,'dt-button')][.//span[normalize-space()='{format_name}']]")
        self.find_clickable(button).click()