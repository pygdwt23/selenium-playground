from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.playground_demos.base import DemoPage


class TodoAppPage(DemoPage):
    path = "todo-app"
    new_task_field = (By.ID, "sampletodotext")
    add_task_button = (By.ID, "addbutton")
    task_rows = (By.CSS_SELECTOR, "main ul li")
    remaining_summary = (By.CSS_SELECTOR, "main header p")

    def add_task(self, task):
        field = self.find(self.new_task_field)
        field.clear()
        field.send_keys(task)
        self.find_clickable(self.add_task_button).click()
        self.wait.until(lambda driver: any(task in row.text for row in driver.find_elements(*self.task_rows)))

    def complete_task(self, task):
        def find_task(driver):
            for row in driver.find_elements(*self.task_rows):
                if task in row.text:
                    return row
            return False

        row = self.wait.until(find_task)
        checkbox = row.find_element(By.CSS_SELECTOR, "input[type='checkbox']")
        if not checkbox.is_selected():
            checkbox.click()
        return checkbox.is_selected()

    def task_names(self):
        return [row.text.strip() for row in self.driver.find_elements(*self.task_rows)]

    def remaining_text(self):
        return self.find_visible(self.remaining_summary).text.strip()