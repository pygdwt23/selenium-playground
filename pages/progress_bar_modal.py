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

class progressBarModal:
    def __init__(self, driver):
        self.driver = driver
        self.action = ActionChains(self.driver)

    def test_progress_bar_modal(self):
        wait = WebDriverWait(self.driver, 60)
        wait.until(EC.visibility_of_element_located((By.XPATH, '//h1[.="Selenium Playground"]')))
        wait.until(EC.element_to_be_clickable((By.XPATH, '//a[.="Progress Bar Modal"]'))).click()
        wait.until(EC.visibility_of_element_located((By.XPATH, '//h1[.="Bootstrap Progress Bar Dialog Demo"]')))

        first_dialog = (By.XPATH, '//h3[contains(text(),\'Loading\')]')
        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Show dialog (Autoclose after 2 seconds)')]"))).click()
        dialog_1 = wait.until(EC.visibility_of_element_located(first_dialog)).text
        allure.attach(self.driver.get_screenshot_as_png(), name="test_progress_bar_dialog1", attachment_type=AttachmentType.PNG)
        assert dialog_1 == "Loading", f"Expected 'Loading', got {dialog_1!r}"
        wait.until(EC.invisibility_of_element_located(first_dialog))

        second_dialog = (By.XPATH, '//div[@class="modal fade show"]//h3[contains(text(),\'Custom message\')]')
        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Show dialog (Autoclose after 3 seconds)')]"))).click()
        dialog_2 = wait.until(EC.visibility_of_element_located(second_dialog)).text
        allure.attach(self.driver.get_screenshot_as_png(), name="test_progress_bar_dialog2", attachment_type=AttachmentType.PNG)
        assert dialog_2 == "Custom message", f"Expected 'Custom message', got {dialog_2!r}"
        wait.until(EC.invisibility_of_element_located(second_dialog))

        third_dialog = (By.XPATH, '//div[@class="modal fade show"]//h3[contains(text(),\'Hello Mr. Alert !\')]')
        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Show dialog (Autoclose after 5 seconds)')]"))).click()
        dialog_3 = wait.until(EC.visibility_of_element_located(third_dialog)).text
        allure.attach(self.driver.get_screenshot_as_png(), name="test_progress_bar_dialog3", attachment_type=AttachmentType.PNG)
        assert dialog_3 == "Hello Mr. Alert !", f"Expected 'Hello Mr. Alert !', got {dialog_3!r}"

