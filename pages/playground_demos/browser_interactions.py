from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from pages.playground_demos.base import DemoPage


class DragAndDropPage(DemoPage):
    path = "drag-and-drop-demo"
    first_item = (By.XPATH, "//main//*[normalize-space()='Draggable 1']")
    second_item = (By.XPATH, "//main//*[normalize-space()='Draggable 2']")
    first_drop_area = (By.XPATH, "//main//*[normalize-space()='Drop here'][1]")
    reset_button = (By.XPATH, "//main//button[normalize-space()='Reset']")

    def drag_item_to_first_target(self, item_number=1):
        item = self.find_visible(self.first_item if item_number == 1 else self.second_item)
        target = self.find_visible(self.first_drop_area)
        ActionChains(self.driver).drag_and_drop(item, target).perform()

    def reset(self):
        self.find_clickable(self.reset_button).click()

    def page_text(self):
        return self.driver.find_element(By.CSS_SELECTOR, "main").text


class HoverDemoPage(DemoPage):
    path = "hover-demo"
    hover_buttons = (By.XPATH, "//main//div[normalize-space()='Hover Me']")

    def hover_button(self, index=0):
        buttons = [button for button in self.driver.find_elements(*self.hover_buttons) if button.is_displayed()]
        button = buttons[index]
        before = button.value_of_css_property("background-color")
        ActionChains(self.driver).move_to_element(button).perform()
        self.wait.until(lambda driver: button.value_of_css_property("background-color") != before)
        return before, button.value_of_css_property("background-color")


class IFrameDemoPage(DemoPage):
    path = "iframe-demo"
    frame_ids = ("iFrame1", "iFrame2")

    def frame_text(self, frame_id):
        self.driver.switch_to.frame(frame_id)
        try:
            return self.driver.find_element(By.TAG_NAME, "body").text.strip()
        finally:
            self.driver.switch_to.default_content()

    def editor_value(self):
        self.driver.switch_to.frame("iFrame1")
        try:
            editors = self.driver.find_elements(By.CSS_SELECTOR, "textarea, [contenteditable='true']")
            return editors[0].get_attribute("value") or editors[0].text if editors else ""
        finally:
            self.driver.switch_to.default_content()


class NestedFramesPage(DemoPage):
    path = "nested-frames"

    def frame_text(self, frame_id):
        self.driver.switch_to.frame(frame_id)
        try:
            return self.driver.find_element(By.TAG_NAME, "body").text.strip()
        finally:
            self.driver.switch_to.default_content()

    def inner_frame_text(self):
        self.driver.switch_to.frame("frame-right")
        try:
            self.driver.switch_to.frame("frame-inner")
            return self.driver.find_element(By.TAG_NAME, "body").text.strip()
        finally:
            self.driver.switch_to.default_content()


class OverlappedElementPage(DemoPage):
    path = "overlapped-element"
    id_field = (By.ID, "id")
    name_field = (By.ID, "name")
    subject_field = (By.ID, "subject")

    def fill_fields_after_scrolling_overlay(self, identifier, name, subject):
        first = self.find_clickable(self.id_field)
        first.clear()
        first.send_keys(identifier)
        scroll_area = self.find((By.CSS_SELECTOR, "main .overflow-y-scroll"))
        ActionChains(self.driver).move_to_element(scroll_area).scroll_by_amount(0, 50).perform()
        name_field = self.find_clickable(self.name_field)
        name_field.click()
        name_field.send_keys(name, Keys.TAB, subject)

    def field_values(self):
        return tuple(self.find(locator).get_attribute("value") for locator in (
            self.id_field,
            self.name_field,
            self.subject_field,
        ))


class RedirectionPage(DemoPage):
    path = "redirection"
    redirect_link = (By.XPATH, "//main//a[contains(., 'here')]")

    def follow_redirect(self):
        previous_url = self.driver.current_url
        self.find_clickable(self.redirect_link).click()
        self.wait.until(EC.url_changes(previous_url))

    def redirected_url(self):
        return self.driver.current_url


class WindowPopupModalPage(DemoPage):
    path = "window-popup-modal-demo"
    url_field = (By.CSS_SELECTOR, "main input[type='url']")
    open_url_button = (By.XPATH, "//main//a[@title='Open URL']")

    def open_custom_url(self, url):
        field = self.find(self.url_field)
        field.clear()
        field.send_keys(url)
        self.find_clickable(self.open_url_button).click()

    def wait_for_popup(self, previous_handles):
        self.wait.until(lambda driver: len(driver.window_handles) > len(previous_handles))
        return [handle for handle in self.driver.window_handles if handle not in previous_handles][0]

    def switch_to_popup(self, handle):
        self.driver.switch_to.window(handle)

    def popup_url(self):
        return self.driver.current_url

    def close_current_window(self):
        self.driver.close()


class GeolocationPage(DemoPage):
    path = "geolocation-testing"
    labels = (By.CSS_SELECTOR, "main p")

    def visible_details(self):
        return [label.text.strip() for label in self.driver.find_elements(*self.labels) if label.is_displayed()]


class StatusCodesPage(DemoPage):
    path = "status-code"

    def status_descriptions(self):
        return {
            code.text.strip(): code.find_element(By.XPATH, "following-sibling::p[1]").text.strip()
            for code in self.driver.find_elements(By.CSS_SELECTOR, "main p.font-semibold")
        }


class ShadowDomPage(DemoPage):
    path = "shadow-dom"
    sample_host = (By.ID, "shadow_host")
    signup_host = (By.CSS_SELECTOR, "shadow-signup-form")

    def fill_sample_form(self, name, email):
        root = self.find(self.sample_host).shadow_root
        fields = root.find_elements(By.CSS_SELECTOR, "input[type='text'], input[type='email']")
        fields[0].clear()
        fields[0].send_keys(name)
        fields[1].clear()
        fields[1].send_keys(email)
        return [field.get_attribute("value") for field in fields]

    def move_sample_slider(self):
        root = self.find(self.sample_host).shadow_root
        slider = root.find_element(By.CSS_SELECTOR, "input[type='range']")
        before = slider.get_attribute("value")
        slider.send_keys(Keys.ARROW_DOWN)
        return before, slider.get_attribute("value")

    def fill_signup_form(self, username, email, password, confirmation):
        root = self.find(self.signup_host).shadow_root
        text_fields = root.find_elements(By.CSS_SELECTOR, "input[type='text'], input[type='email']")
        password_fields = root.find_elements(By.CSS_SELECTOR, "input[type='password']")
        for field, value in zip(text_fields, (username, email)):
            field.clear()
            field.send_keys(value)
        for field, value in zip(password_fields, (password, confirmation)):
            field.clear()
            field.send_keys(value)
        return [field.get_attribute("value") for field in text_fields + password_fields]

    def submit_signup_form(self):
        root = self.find(self.signup_host).shadow_root
        root.find_element(By.CSS_SELECTOR, "button").click()

    def signup_feedback(self):
        return self.find(self.signup_host).shadow_root.find_element(By.CSS_SELECTOR, "form").text.strip()