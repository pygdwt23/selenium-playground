from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.playground_demos.base import DemoPage


class CheckboxDemoPage(DemoPage):
    path = "checkbox-demo"
    single_checkbox = (By.CSS_SELECTOR, "main input[type='checkbox']")
    options = (
        (By.CSS_SELECTOR, "input[name='option1']"),
        (By.CSS_SELECTOR, "input[name='option2']"),
        (By.CSS_SELECTOR, "input[name='option3']"),
        (By.CSS_SELECTOR, "input[name='option4']"),
    )
    check_all_button = (By.XPATH, "//button[normalize-space()='Check All']")

    def set_option(self, index, checked):
        checkbox = self.find(self.options[index - 1])
        if checkbox.is_selected() != checked:
            checkbox.click()

    def set_single_checkbox(self, checked):
        checkbox = self.find(self.single_checkbox)
        if checkbox.is_selected() != checked:
            checkbox.click()

    def single_checkbox_selected(self):
        return self.find(self.single_checkbox).is_selected()

    def option_states(self):
        return [self.find(locator).is_selected() for locator in self.options]

    def check_all(self):
        self.find_clickable(self.check_all_button).click()


class RadioButtonsPage(DemoPage):
    path = "radiobutton-demo"
    option_group = "optradio"

    def select_gender(self, gender):
        option = (By.CSS_SELECTOR, f"input[name='{self.option_group}'][value='{gender}']")
        self.find_clickable(option).click()

    def selected_gender(self):
        selected = self.driver.find_elements(By.CSS_SELECTOR, f"input[name='{self.option_group}']:checked")
        return selected[0].get_attribute("value") if selected else None

    def select_radio_value(self, group, value):
        option = (By.CSS_SELECTOR, f"input[name='{group}'][value='{value}']")
        self.find_clickable(option).click()

    def selected_radio_value(self, group):
        selected = self.driver.find_elements(By.CSS_SELECTOR, f"input[name='{group}']:checked")
        return selected[0].get_attribute("value") if selected else None

    def show_radio_values(self):
        self.find_clickable((By.XPATH, "//main//button[normalize-space()='Get values']")).click()

    def radio_summary(self, expected_gender, expected_age):
        gender_output = (By.CSS_SELECTOR, "main span.genderbutton")
        age_output = (By.CSS_SELECTOR, "main span.groupradiobutton")
        self.wait.until(EC.text_to_be_present_in_element(gender_output, expected_gender))
        self.wait.until(EC.text_to_be_present_in_element(age_output, expected_age))
        return (
            self.find(gender_output).text.strip(),
            self.find(age_output).text.strip(),
        )

    def disabled_radio_enabled(self):
        return self.find((By.CSS_SELECTOR, "input[name='prop'][value='RadioButton3']")).is_enabled()


class DropdownDemoPage(DemoPage):
    path = "select-dropdown-demo"
    day_dropdown = (By.ID, "select-demo")
    state_dropdown = (By.ID, "multi-select")
    show_first_button = (By.ID, "printMe")
    show_last_button = (By.ID, "printAll")
    day_selection_output = (By.CSS_SELECTOR, "main .selected-value")
    first_selection_output = (By.CSS_SELECTOR, "main span.genderbutton")
    last_selection_output = (By.CSS_SELECTOR, "main span.groupradiobutton")

    def select_day(self, day):
        Select(self.find(self.day_dropdown)).select_by_visible_text(day)

    def select_states(self, states):
        dropdown = Select(self.find(self.state_dropdown))
        for state in states:
            dropdown.select_by_visible_text(state)

    def selected_day(self):
        return Select(self.find(self.day_dropdown)).first_selected_option.text

    def selected_states(self):
        return {option.text for option in Select(self.find(self.state_dropdown)).all_selected_options}

    def show_first_selection(self):
        self.find_clickable(self.show_first_button).click()

    def show_last_selection(self):
        self.find_clickable(self.show_last_button).click()

    def day_selection_message(self, expected_text):
        self.wait.until(EC.text_to_be_present_in_element(self.day_selection_output, expected_text))
        return self.find(self.day_selection_output).text.strip()

    def first_selection_message(self, expected_text):
        self.wait.until(EC.text_to_be_present_in_element(self.first_selection_output, expected_text))
        return self.find(self.first_selection_output).text.strip()

    def last_selection_message(self, expected_text):
        self.wait.until(EC.text_to_be_present_in_element(self.last_selection_output, expected_text))
        return self.find(self.last_selection_output).text.strip()


class JQueryDualListPage(DemoPage):
    path = "jquery-dual-list-box-demo"
    source = (By.CSS_SELECTOR, "select.pickData")
    destination = (By.CSS_SELECTOR, "select.pickListResult")
    add_button = (By.CSS_SELECTOR, "button.pAdd")
    remove_button = (By.CSS_SELECTOR, "button.pRemove")

    def move_to_selected(self, item):
        Select(self.find(self.source)).select_by_visible_text(item)
        self.find_clickable(self.add_button).click()

    def move_to_available(self, item):
        Select(self.find(self.destination)).select_by_visible_text(item)
        self.find_clickable(self.remove_button).click()

    def available_items(self):
        return [option.text for option in Select(self.find(self.source)).options]

    def selected_items(self):
        return [option.text for option in Select(self.find(self.destination)).options]


class BootstrapDualListPage(DemoPage):
    path = "bootstrap-dual-list-box-demo"
    available_items_locator = (By.CSS_SELECTOR, "main .list-left .list-group-item")
    selected_items_locator = (By.CSS_SELECTOR, "main .list-right .list-group-item")
    available_search = (By.CSS_SELECTOR, "main .list-left input[name='SearchDualList']")
    selected_search = (By.CSS_SELECTOR, "main .list-right input[name='SearchDualList']")
    move_to_selected_button = (By.CSS_SELECTOR, "main .move-right")
    move_to_available_button = (By.CSS_SELECTOR, "main .move-left")

    def search_available(self, query):
        field = self.find(self.available_search)
        field.send_keys(Keys.CONTROL, "a", Keys.BACKSPACE)
        if query:
            field.send_keys(query)
        if query:
            self.wait.until(lambda driver: any(
                query.casefold() in item.text.casefold()
                for item in driver.find_elements(*self.available_items_locator)
                if item.is_displayed()
            ))
        else:
            self.wait.until(lambda driver: any(
                item.is_displayed() for item in driver.find_elements(*self.available_items_locator)
            ))

    def select_available_item(self, item):
        locator = (By.XPATH, f"//main//div[contains(@class,'list-left')]//li[normalize-space()='{item}']")
        element = self.find_clickable(locator)
        element.click()
        self.wait.until(lambda driver: "active" in element.get_attribute("class").split())

    def move_selected_to_right(self, item):
        self.find_clickable(self.move_to_selected_button).click()
        self.wait.until(lambda driver: item in [
            option.text.strip() for option in driver.find_elements(*self.selected_items_locator)
        ])

    def select_selected_item(self, item):
        locator = (By.XPATH, f"//main//div[contains(@class,'list-right')]//li[normalize-space()='{item}']")
        element = self.find_clickable(locator)
        if "active" not in element.get_attribute("class").split():
            element.click()
            self.wait.until(lambda driver: "active" in element.get_attribute("class").split())

    def move_selected_to_left(self, item):
        self.find_clickable(self.move_to_available_button).click()
        self.wait.until(lambda driver: item in [
            option.text.strip() for option in driver.find_elements(*self.available_items_locator)
        ])

    def available_items(self):
        return [item.text.strip() for item in self.driver.find_elements(*self.available_items_locator) if item.is_displayed()]

    def selected_items(self):
        return [item.text.strip() for item in self.driver.find_elements(*self.selected_items_locator) if item.is_displayed()]


class JQuerySearchDropdownPage(DemoPage):
    path = "jquery-dropdown-search-demo"
    country_dropdown = (By.ID, "country")
    state_container = (By.CSS_SELECTOR, "main .select2-selection--multiple")
    state_search = (By.CSS_SELECTOR, "body .select2-search__field")
    state_results = (By.CSS_SELECTOR, "body .select2-results__option")
    selected_states = (By.CSS_SELECTOR, "main .select2-selection__choice")

    def select_country(self, country):
        Select(self.find(self.country_dropdown)).select_by_visible_text(country)

    def selected_country(self):
        return Select(self.find(self.country_dropdown)).first_selected_option.text

    def search_state(self, state):
        self.find_clickable(self.state_container).click()
        search = self.find_clickable(self.state_search)
        search.clear()
        search.send_keys(state)

    def select_state_result(self, state):
        result = (By.XPATH, f"//body//*[contains(@class,'select2-results__option') and normalize-space()='{state}']")
        self.find_clickable(result).click()

    def selected_state_names(self):
        return [item.get_attribute("title") or item.text.strip() for item in self.driver.find_elements(*self.selected_states)]