import logging
import pytest
import os
import sys
import json
import datetime
from pathlib import Path
from urllib.parse import quote
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service as FirefoxService

CONFIG_PATH = Path(__file__).resolve().parents[1] / 'config.json'
baseurl = "https://www.testmuai.com/selenium-playground/"

sys.path.append(os.path.abspath(os.path.dirname(__file__)))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

BROWSERSTACK_USERNAME = os.getenv('BROWSERSTACK_USERNAME')
BROWSERSTACK_ACCESS_KEY = os.getenv('BROWSERSTACK_ACCESS_KEY')

@pytest.fixture(scope='session')
def config():
    if not CONFIG_PATH.is_file():
        raise FileNotFoundError(f'Configuration file does not exist: {CONFIG_PATH}')
    with open(CONFIG_PATH) as config_file:
        config_data = json.load(config_file)

    if not isinstance(config_data, dict):
        raise ValueError('Configuration must be a JSON object')
    browser_name = config_data.get('browser')
    if not isinstance(browser_name, str) or browser_name.lower() not in {'chrome', 'edge', 'firefox', 'safari'}:
        raise ValueError(f'Unsupported or missing browser in configuration: {browser_name!r}')
    config_data['browser'] = browser_name.lower()
    return config_data

@pytest.fixture(scope='session')
def browser(config):
    return config['browser']

@pytest.fixture()
def conftest(request, browser):
    """Setup driver and yield for tests"""
    driver = None

    if browser == 'chrome':
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument('--incognito')
        # chrome_options.add_argument('--headless')
        chrome_options.add_argument('--test-type')
        chrome_options.add_argument('--ignore-ssl-errors=yes')
        chrome_options.add_experimental_option('excludeSwitches', ['enable-logging', 'enable-automation'])
        chrome_service= ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=chrome_service, options=chrome_options)

    elif browser == 'edge':
        edge_options = webdriver.EdgeOptions()
        edge_options.add_argument('--incognito')
        edge_options.add_argument('--test-type')
        edge_options.add_argument('--ignore-ssl-errors=yes')
        edge_options.add_experimental_option('excludeSwitches', ['enable-logging', 'enable-automation'])
        edge_service= EdgeService(EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(service=edge_service, options=edge_options)

    elif browser == 'firefox':
        firefox_options = webdriver.FirefoxOptions()
        firefox_options.add_argument('--incognito')
        firefox_options.add_argument('--test-type')
        firefox_service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=firefox_service, options=firefox_options)

    elif browser == 'safari':
        if not BROWSERSTACK_USERNAME or not BROWSERSTACK_ACCESS_KEY:
            raise pytest.UsageError('Set BROWSERSTACK_USERNAME and BROWSERSTACK_ACCESS_KEY to run Safari on BrowserStack')
        # BrowserStack capabilities
        options = webdriver.SafariOptions()
        test_name = request.node.name
        bstack_options = {
            "os": "OS X",
            "osVersion": "Golden Gate",
            "sessionName": test_name,
            "buildName": "Selenium Playground Builds",
            "buildIdentifier": f"#{os.getenv('BUILD_NUMBER', datetime.datetime.now().strftime('%Y/%m/%d-%H:%M:%S'))}",
            "userName": BROWSERSTACK_USERNAME,
            "accessKey": BROWSERSTACK_ACCESS_KEY,
            "debug": "true",
            "resolution": "2560x1440", # QHD
            # "resolution": "1920x1080", #FHD
            # "resolution": "3840x2160", # 4K
            "networkLogs": "true"
        }
        options.set_capability('bstack:options', bstack_options)

        driver = webdriver.Remote(
            command_executor=(
                f"https://{quote(BROWSERSTACK_USERNAME, safe='')}:{quote(BROWSERSTACK_ACCESS_KEY, safe='')}"
                "@hub.browserstack.com/wd/hub"
            ),
            options=options
        )

    try:
        driver.maximize_window()
        driver.get(baseurl)
        logging.info(f'Browser selected: {browser}')
        print('Run started at:' + str(datetime.datetime.today()))

        yield driver
    finally:
        if driver is not None:
            try:
                if browser == 'safari':
                    report = getattr(request.node, 'rep_call', None) or getattr(request.node, 'rep_setup', None)
                    outcome = getattr(report, 'outcome', 'failed')
                    status = 'passed' if outcome == 'passed' else 'failed'
                    reason = 'All assertions passed' if status == 'passed' else str(
                        getattr(report, 'longreprtext', 'Test did not complete successfully')
                    )
                    executor_command = json.dumps({
                        'action': 'setSessionStatus',
                        'arguments': {'status': status, 'reason': reason},
                    })
                    driver.execute_script(f'browserstack_executor: {executor_command}')
            except Exception:
                logging.exception('Unable to report test status to BrowserStack')
            finally:
                driver.quit()


# ------------------- HOOK -------------------
# Capture the test result after each test
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if "conftest" in item.fixturenames:
        setattr(item, "rep_" + report.when, report)
