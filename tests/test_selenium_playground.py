# Author: Prayogo Dewantoro
# Created Date: 2023-08-11
# Description: This script demonstrates the implementation of a Selenium playground using the Page Object Model (POM) design pattern.
# The script includes various test cases and configurations for web automation, along with generating Allure reports for better test visualization.

import csv
import allure
import pytest
from pathlib import Path
from pages.simple_form_demo import simpleFormDemo
from pages.input_form_submit import inputFormSubmit
from pages.upload_file_demo import uploadFileDemo
from pages.drag_and_drop_sliders import dragAndDropSliders
from pages.progress_bar_modal import progressBarModal
from pages.date_picker_demo import datePickerDemo

testdata_path = Path(__file__).resolve().parents[1] / 'test_data' / 'datepicker.csv'

def read_test_data_from_csv():
    if not testdata_path.is_file():
        raise FileNotFoundError(f'Test data file does not exist: {testdata_path}')

    with open(testdata_path, newline='', encoding='utf-8-sig') as csvfile:
        data = csv.DictReader(csvfile)
        required_columns = {'from_date', 'to_date'}
        if not data.fieldnames or not required_columns.issubset(data.fieldnames):
            raise ValueError(f'CSV must contain columns: {", ".join(sorted(required_columns))}')
        testdata = [(row['from_date'], row['to_date']) for row in data if row.get('from_date') and row.get('to_date')]

    if not testdata:
        raise ValueError(f'No valid date ranges found in {testdata_path}')
    return testdata

@allure.title("TC001 - Single Input Field")
@allure.severity(allure.severity_level.NORMAL)
def test_TC001(conftest):
    tc001 = simpleFormDemo(conftest)
    tc001.test_single_input_field()

@allure.title("TC002 - Two Input Field")
@allure.severity(allure.severity_level.NORMAL)
def test_TC002(conftest):
    tc002 = simpleFormDemo(conftest)
    tc002.test_two_input_field()

@allure.title("TC003 - Input Form Validations")
@allure.severity(allure.severity_level.NORMAL)
def test_TC003(conftest):
    tc003 = inputFormSubmit(conftest)
    tc003.test_input_form_validations()

@allure.title("TC004 - Upload File Demo")
@allure.severity(allure.severity_level.NORMAL)
def test_TC004(conftest):
    tc004 = uploadFileDemo(conftest)
    tc004.test_upload_file_demo()

@allure.title("TC005 - Drag and Drop Sliders Demo")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize("slider_number", range(1, 9))
def test_TC005(conftest, slider_number):
    tc005 = dragAndDropSliders(conftest)
    tc005.test_drag_and_drop_slider(slider_number)

@allure.title("TC006 - Progress Bar Modal Demo")
@allure.severity(allure.severity_level.NORMAL)
def test_TC006(conftest):
    tc006 = progressBarModal(conftest)
    tc006.test_progress_bar_modal()

@allure.title("TC007 - JQuery Date Picker Demo")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize("from_date,to_date", read_test_data_from_csv())
def test_TC007(conftest, from_date, to_date):
    tc007 = datePickerDemo(conftest)
    tc007.test_date_picker_by_send_keys(from_date, to_date)
