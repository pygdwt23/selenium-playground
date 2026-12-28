from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.playground_demos.base import DemoPage


class BootstrapDatePickerPage(DemoPage):
    path = "bootstrap-date-picker-demo"
    single_date_field = (By.CSS_SELECTOR, "#sandbox-container1 input")
    date_range_fields = (By.CSS_SELECTOR, "#sandbox-container2 .input-daterange input")
    calendar = (By.CSS_SELECTOR, ".datepicker")
    selectable_days = (By.CSS_SELECTOR, ".datepicker-days td.day:not(.disabled):not(.old):not(.new)")

    def select_latest_available_date(self, field_locator):
        field = self.find_clickable(field_locator)
        field.click()
        calendar = self.find_visible(self.calendar)
        days = [day for day in calendar.find_elements(*self.selectable_days) if day.is_displayed()]
        if not days:
            raise AssertionError("Date picker did not expose a selectable date")
        days[-1].click()
        self.wait.until(lambda driver: bool(driver.find_element(*field_locator).get_attribute("value")))
        return self.driver.find_element(*field_locator).get_attribute("value")

    def select_single_date(self):
        return self.select_latest_available_date(self.single_date_field)

    def select_range_start(self):
        return self.select_latest_available_date(self.date_range_fields)

    def select_range_end(self):
        return self.select_latest_available_date((By.XPATH, "(//*[@id='sandbox-container2']//input)[2]"))

    def selected_range(self):
        return tuple(field.get_attribute("value") for field in self.driver.find_elements(*self.date_range_fields))

    def wait_for_calendar_to_close(self):
        self.wait.until(EC.invisibility_of_element_located(self.calendar))