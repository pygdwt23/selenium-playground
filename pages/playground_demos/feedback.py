from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.playground_demos.base import DemoPage


class BootstrapAlertsPage(DemoPage):
    path = "bootstrap-alert-messages-demo"
    alerts = (By.CSS_SELECTOR, "main .alert")

    def show_message(self, message_type):
        button = (By.XPATH, f"//button[normalize-space()='{message_type}']")
        self.find_clickable(button).click()

    def visible_alert_texts(self):
        return [alert.text.strip() for alert in self.driver.find_elements(*self.alerts) if alert.is_displayed()]

    def close_visible_alert(self):
        alert = self.wait.until(lambda driver: next(
            (item for item in driver.find_elements(*self.alerts) if item.is_displayed()), False
        ))
        close_button = alert.find_element(By.CSS_SELECTOR, "button, .close, [data-dismiss='alert']")
        close_button.click()

    def wait_for_no_visible_alerts(self):
        self.wait.until(lambda driver: not any(
            alert.is_displayed() for alert in driver.find_elements(*self.alerts)
        ))


class BootstrapModalPage(DemoPage):
    path = "bootstrap-modal-demo"
    launch_buttons = (By.XPATH, "//main//button[normalize-space()='Launch Modal']")
    active_modal = (By.CSS_SELECTOR, ".modal.show")

    def launch_modal(self, index=0):
        buttons = self.wait.until(lambda driver: [
            button for button in driver.find_elements(*self.launch_buttons) if button.is_displayed()
        ])
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", buttons[index])
        ActionChains(self.driver).move_to_element(buttons[index]).click().perform()
        self.find_visible(self.active_modal)

    def active_modal_text(self):
        return self.find_visible(self.active_modal).text.strip()

    def click_modal_action(self, label):
        modal = self.find_visible(self.active_modal)
        button = modal.find_element(By.XPATH, f".//button[normalize-space()='{label}']")
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        button.click()

    def wait_for_modal_to_close(self):
        self.wait.until(EC.invisibility_of_element_located(self.active_modal))


class BootstrapProgressPage(DemoPage):
    path = "bootstrap-download-progress-demo"
    start_button = (By.ID, "dwnBtn")
    progress_bar = (By.CSS_SELECTOR, "main .sp__progress .counter")

    def start_download(self):
        self.find_clickable(self.start_button).click()

    def progress_text(self):
        return self.find_visible(self.progress_bar).text.strip()

    def wait_for_completion(self):
        return self.wait.until(lambda driver: "100%" in driver.find_element(*self.progress_bar).text)


class JQueryProgressPage(DemoPage):
    path = "jquery-download-progress-bar-demo"
    start_button = (By.ID, "downloadButton")
    dialog = (By.CSS_SELECTOR, ".ui-dialog[role='dialog']")
    progress_bar = (By.ID, "progressbar")
    progress_label = (By.CSS_SELECTOR, ".ui-dialog .progress-label")

    def start_download(self):
        self.find_clickable(self.start_button).click()

    def progress_text(self):
        return self.find_visible(self.progress_label).text.strip()

    def wait_for_completion(self):
        self.wait.until(EC.visibility_of_element_located(self.dialog))
        return self.wait.until(lambda driver: driver.find_element(*self.progress_bar).get_attribute("aria-valuenow") == "100")

    def close_dialog(self):
        close_button = (By.CSS_SELECTOR, ".ui-dialog-buttonpane button")
        self.find_clickable(close_button).click()
        self.wait.until(EC.invisibility_of_element_located(self.dialog))


class ContextMenuPage(DemoPage):
    path = "context-menu"
    context_target = (By.XPATH, "//main//*[normalize-space()='Right-click here']")

    def open_context_menu(self):
        target = self.find_visible(self.context_target)
        ActionChains(self.driver).context_click(target).perform()

    def alert_text(self):
        return self.wait.until(EC.alert_is_present()).text

    def accept_alert(self):
        self.driver.switch_to.alert.accept()


class JavascriptAlertsPage(DemoPage):
    path = "javascript-alert-box-demo"
    buttons = (By.CSS_SELECTOR, "main button")

    def click_alert_type(self, index):
        self.find_visible(self.buttons)
        self.driver.find_elements(*self.buttons)[index].click()

    def alert_text(self):
        return self.wait.until(EC.alert_is_present()).text

    def respond_to_alert(self, accept=True, text=None):
        alert = self.wait.until(EC.alert_is_present())
        if text is not None:
            alert.send_keys(text)
        if accept:
            alert.accept()
        else:
            alert.dismiss()

    def page_feedback(self):
        return self.driver.find_element(By.CSS_SELECTOR, "main").text


class ProgressBarDialogPage(DemoPage):
    path = "bootstrap-progress-bar-dialog-demo"
    dialog_buttons = (By.CSS_SELECTOR, "main button")
    active_dialog = (By.CSS_SELECTOR, ".modal")

    def show_dialog(self, index=0):
        buttons = self.driver.find_elements(*self.dialog_buttons)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", buttons[index])
        ActionChains(self.driver).move_to_element(buttons[index]).click().perform()

    def dialog_text(self):
        return self.find_visible(self.active_dialog).text.strip()

    def wait_until_dialog_closes(self):
        self.wait.until(EC.invisibility_of_element_located(self.active_dialog))