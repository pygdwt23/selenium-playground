# Author: Prayogo Dewantoro
# Created Date: 2023-08-11
# Description: This script demonstrates the implementation of a Selenium playground using the Page Object Model (POM) design pattern.
# The script includes various test cases and configurations for web automation, along with generating Allure reports for better test visualization.


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from faker import Faker
import allure
from allure_commons.types import AttachmentType
import pytest
import logging
import os

LOGGER = logging.getLogger(__name__)

fake = Faker()

class inputFormSubmit:
    def __init__(self, driver):
        self.driver = driver
        self.action = ActionChains(self.driver)

    def test_input_form_validations(self):
        WebDriverWait(self.driver, 60).until(EC.visibility_of_element_located((By.XPATH, '//h1[.="Selenium Playground"]')))
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, '//a[.="Input Form Submit"]'))).click()
        WebDriverWait(self.driver, 60).until(EC.visibility_of_element_located((By.XPATH, '//h1[.="Form Demo"]')))
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Submit']"))).click()

        name_input = WebDriverWait(self.driver, 60).until(EC.presence_of_element_located((By.ID, 'name')))
        error_message = name_input.get_attribute('validationMessage')
        allure.attach(self.driver.get_screenshot_as_png(), name="test_input_form_validation_negative", attachment_type=AttachmentType.PNG)
        assert error_message, "Expected browser validation for the required name field"

        name_input.send_keys(fake.name())
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[placeholder='Email']"))).send_keys(fake.ascii_safe_email())
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, "//input[@name='password']"))).send_keys("LambdaTest@2023")
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, "//input[@id='company']"))).send_keys(fake.company())
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, "//input[@id='websitename']"))).send_keys(fake.url())

        country_select = Select(self.driver.find_element(By.XPATH, "//select[@name='country']"))
        valid_countries = [option for option in country_select.options if option.get_attribute('value') and option.is_enabled()]
        assert valid_countries, "Country dropdown does not contain a selectable country"
        country_select.select_by_value(valid_countries[0].get_attribute('value'))
        logging.info('Selected Country: %s', valid_countries[0].text)

        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, "//input[@id='inputCity']"))).send_keys(fake.city())
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[placeholder='Address 1']"))).send_keys(fake.address())
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[placeholder='Address 2']"))).send_keys(fake.address())
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, "//input[@id='inputState']"))).send_keys(fake.country())
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, "//input[@id='inputZip']"))).send_keys(fake.postcode())
        allure.attach(self.driver.get_screenshot_as_png(), name="test_input_form_validation_positive_summary", attachment_type=AttachmentType.PNG)
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Submit']"))).click()

        success_message = WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, 'p.success-msg'))
        ).text
        expected_message = "Thanks for contacting us, we will get back to you shortly."
        allure.attach(self.driver.get_screenshot_as_png(), name="test_input_form_validation_positive", attachment_type=AttachmentType.PNG)
        assert success_message == expected_message, f"Expected {expected_message!r}, got {success_message!r}"
