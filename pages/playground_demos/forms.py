from selenium.webdriver.common.by import By

from pages.playground_demos.base import DemoPage


class AjaxFormSubmitPage(DemoPage):
    path = "ajax-form-submit-demo"
    name_field = (By.ID, "title")
    message_field = (By.ID, "description")
    submit_button = (By.ID, "btn-submit")
    validation_message = (By.CSS_SELECTOR, ".title-validation")
    success_message = (By.XPATH, "//*[normalize-space()='Form submitted Successfully!']")

    def submit_empty_form(self):
        self.find_clickable(self.submit_button).click()

    def submit_form(self, name, message):
        name_field = self.find(self.name_field)
        name_field.clear()
        name_field.send_keys(name)
        message_field = self.find(self.message_field)
        message_field.clear()
        message_field.send_keys(message)
        self.find_clickable(self.submit_button).click()

    def wait_for_success(self):
        return self.find_visible(self.success_message).text.strip()

    def name_value(self):
        return self.find(self.name_field).get_attribute("value")

    def message_value(self):
        return self.find(self.message_field).get_attribute("value")

    def validation_text(self):
        self.wait.until(lambda driver: driver.find_element(*self.validation_message).text.strip() == "*")
        return self.find(self.validation_message).text.strip()


class AutoHealingPage(DemoPage):
    path = "auto-healing"
    username_field = (By.ID, "username")
    username_by_name = (By.CSS_SELECTOR, "input[name='name']")
    password_field = (By.ID, "password")
    change_id_button = (By.CSS_SELECTOR, "main .flex.items-center p")
    submit_button = (By.XPATH, "//button[normalize-space()='Submit']")

    def enter_username(self, username):
        field = self.find(self.username_by_name)
        field.clear()
        field.send_keys(username)

    def enter_username_by_original_id(self, username):
        field = self.find(self.username_field)
        field.clear()
        field.send_keys(username)

    def change_username_id(self):
        self.find_clickable(self.change_id_button).click()
        self.wait.until(lambda driver: driver.find_element(*self.username_by_name).get_attribute("id") != "username")

    def username_value(self):
        return self.find(self.username_by_name).get_attribute("value")

    def username_id(self):
        return self.find(self.username_by_name).get_attribute("id")

    def submit_credentials(self, username, password):
        self.enter_username(username)
        password_field = self.find(self.password_field)
        password_field.clear()
        password_field.send_keys(password)
        self.find_clickable(self.submit_button).click()


class SimpleFormPage(DemoPage):
    path = "simple-form-demo"
    message_field = (By.ID, "user-message")
    show_message_button = (By.ID, "showInput")
    message_output = (By.ID, "message")
    first_number = (By.ID, "sum1")
    second_number = (By.ID, "sum2")
    sum_button = (By.XPATH, "//button[normalize-space()='Get Sum']")
    sum_output = (By.ID, "addmessage")

    def show_message(self, message):
        field = self.find(self.message_field)
        field.clear()
        field.send_keys(message)
        self.find_clickable(self.show_message_button).click()

    def message_result(self):
        return self.find_visible(self.message_output).text.strip()

    def add_numbers(self, first, second):
        first_field = self.find(self.first_number)
        first_field.clear()
        first_field.send_keys(str(first))
        second_field = self.find(self.second_number)
        second_field.clear()
        second_field.send_keys(str(second))
        self.find_clickable(self.sum_button).click()

    def sum_result(self):
        return self.find_visible(self.sum_output).text.strip()


class KeyPressPage(DemoPage):
    path = "key-press"
    key_field = (By.ID, "my_field")
    result = (By.ID, "result")

    def enter_key(self, key):
        field = self.find_clickable(self.key_field)
        field.clear()
        field.send_keys(key)

    def entered_value(self):
        return self.find(self.key_field).get_attribute("value")

    def wait_for_key_feedback(self, key):
        self.wait.until(lambda driver: key in driver.find_element(*self.result).text)
        return self.find(self.result).text.strip()