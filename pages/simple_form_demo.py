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

class simpleFormDemo:
    def __init__(self, driver):
        self.driver = driver
        self.action = ActionChains(self.driver)

    def test_single_input_field(self):
        WebDriverWait(self.driver, 60).until(EC.visibility_of_element_located((By.XPATH, '//h1[.="Selenium Playground"]')))
        logging.info("Selenium Playground Heading is displayed")
        self.driver.execute_script("arguments[0].click();", self.driver.find_element(By.XPATH, '//a[.="Simple Form Demo"]'))
        logging.info("Clicked on Simple Form Demo Link")
        WebDriverWait(self.driver, 60).until(EC.visibility_of_element_located((By.XPATH, '//h1[.="Simple Form Demo"]')))
        logging.info("Redirected to Simple Form Demo Page")
        message = "Hello! " + fake.name() + ", Welcome to the LambdaTest Selenium Playground."
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, '//input[@id="user-message"]'))).send_keys(message)
        logging.info("Entered message [%s]" % message)
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, '//button[.="Get Checked Value"]'))).click()
        logging.info("Clicked on [Get Checked Value] button")
        actual_msg = WebDriverWait(self.driver, 60).until(EC.visibility_of_element_located((By.XPATH, '//p[@id="message"]'))).text
        logging.info("Actual message captured from UI: [%s]" % actual_msg)
        allure.attach(self.driver.get_screenshot_as_png(), name="test_single_input_field", attachment_type=AttachmentType.PNG)
        assert message in actual_msg, f"Expected message {message!r}, got {actual_msg!r}"

    def test_two_input_field(self):
        WebDriverWait(self.driver, 60).until(EC.visibility_of_element_located((By.XPATH, '//h1[.="Selenium Playground"]')))
        logging.info("Selenium Playground Heading is displayed")
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, '//a[.="Simple Form Demo"]'))).click()
        logging.info("Clicked on Simple Form Demo Link")
        WebDriverWait(self.driver, 60).until(EC.visibility_of_element_located((By.XPATH, '//h1[.="Simple Form Demo"]')))
        logging.info("Redirected to Simple Form Demo Page")
        val_one = fake.pyint()
        val_two = fake.pyint()
        total_sum = val_one + val_two
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, '//input[@id="sum1"]'))).send_keys(val_one)
        logging.info("Entered first value = [%s]" % val_one)
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, '//input[@id="sum2"]'))).send_keys(val_two)
        logging.info("Entered second value = [%s]" % val_two)
        WebDriverWait(self.driver, 60).until(EC.element_to_be_clickable((By.XPATH, '//button[.="Get Sum"]'))).click()
        logging.info("Clicked on [Get Sum] button")
        sum_output = (By.ID, 'addmessage')
        WebDriverWait(self.driver, 30).until(
            lambda driver: driver.find_element(*sum_output).text.strip() == str(total_sum)
        )
        actual_sum = self.driver.find_element(*sum_output).text.strip()
        logging.info("Expected total: [%s]; actual total: [%s]" % (total_sum, actual_sum))
        allure.attach(self.driver.get_screenshot_as_png(), name="test_two_input_field", attachment_type=AttachmentType.PNG)
        assert int(actual_sum) == total_sum, f"Expected sum {total_sum}, got {actual_sum!r}"




