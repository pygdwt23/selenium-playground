# Author: Prayogo Dewantoro
# Created Date: 2023-08-11
# Description: This script demonstrates the implementation of a Selenium playground using the Page Object Model (POM) design pattern.
# The script includes various test cases and configurations for web automation, along with generating Allure reports for better test visualization.

import allure
from allure_commons.types import AttachmentType
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from faker import Faker
import pytest
import logging
import os

LOGGER = logging.getLogger(__name__)

fake = Faker()

picpath = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets", "pytest.png"))

class uploadFileDemo:
    def __init__(self, driver):
        self.driver = driver
        self.action = ActionChains(self.driver)

    def test_upload_file_demo(self):
        wait = WebDriverWait(self.driver, 60)
        wait.until(EC.visibility_of_element_located((By.XPATH, '//h1[.="Selenium Playground"]')))
        self.driver.execute_script("arguments[0].click();", self.driver.find_element(By.XPATH, '//a[.="Upload File Demo"]'))
        wait.until(EC.visibility_of_element_located((By.XPATH, '//h1[.="Upload File Demo"]')))
        file_input = wait.until(EC.element_to_be_clickable((By.XPATH, '//input[@id="file"]')))
        file_input.send_keys(picpath)
        success_msg = wait.until(EC.visibility_of_element_located((By.XPATH, '//div[@id="error"]'))).text
        logging.info("Image uploaded successfully and success message captured from UI: [%s]" % success_msg)
        allure.attach(self.driver.get_screenshot_as_png(), name="test_upload_file", attachment_type=AttachmentType.PNG)
        assert success_msg == 'File Successfully Uploaded', f"Unexpected upload result: {success_msg!r}"
