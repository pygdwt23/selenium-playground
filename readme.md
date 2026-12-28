# Selenium Playground UI Automation

Automated UI tests for the public [TestMu AI Selenium Playground](https://www.testmuai.com/selenium-playground/), built with Python, Selenium WebDriver, pytest, and the Page Object Model (POM). The tests exercise demo pages on the live site; this repository does not contain or control the application under test.

## Test coverage

- `tests/test_playground_catalog.py` checks that the demo pages listed in the catalog open and display a page heading.
- `tests/test_playground_interactions.py` covers end-to-end interactions for selected forms, checkboxes, radio buttons, dropdowns, lists, tables, the to-do app, and key input.
- `tests/test_playground_workflows.py` covers additional workflows such as alerts and modals, progress indicators, date pickers, downloads, frames, tables, and browser interactions.
- `tests/test_selenium_playground.py` contains the original demo scenarios, including parameterized slider and date-picker cases.

The catalog suite is a page-load smoke check; dedicated interaction tests provide deeper behavioral coverage for selected demos.

## Requirements and installation

- Python and pip
- A supported browser installed locally for local runs (Chrome, Edge, or Firefox)
- Network access to the TestMu AI Selenium Playground

Create and activate a virtual environment, then install the project dependencies. In PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The browser selection is read from the root `config.json`; it defaults to Chrome. The fixture uses `webdriver-manager` to provision local browser drivers. Local browsers run headed by default.

To run Safari, set `browser` to `safari` in `config.json` and provide BrowserStack credentials as environment variables. In PowerShell, for the current terminal session:

```powershell
$env:BROWSERSTACK_USERNAME = "your-username"
$env:BROWSERSTACK_ACCESS_KEY = "your-access-key"
```

Never commit real BrowserStack credentials or put them in tracked files. Safari runs use BrowserStack; the local fixture does not launch Safari directly.

## Running tests

Run the complete test suite:

```powershell
python -m pytest -q
```

Run an individual suite:

```powershell
python -m pytest -q tests/test_playground_catalog.py
python -m pytest -q tests/test_playground_interactions.py
python -m pytest -q tests/test_playground_workflows.py
python -m pytest -q tests/test_selenium_playground.py
```

Run a subset by test name with pytest's `-k` expression, for example:

```powershell
python -m pytest -q tests/test_playground_workflows.py -k modal
```

List collected tests without starting a browser:

```powershell
python -m pytest --collect-only -q
```

Tests interact with a live third-party site, so results can be affected by site changes, network availability, browser versions, and the site's own asynchronous behavior. Investigate such failures against the current page behavior; do not make a test pass by removing meaningful assertions.

## Allure reports

`allure-pytest` is included in `requirements.txt`. Generate results with:

```powershell
python -m pytest --alluredir=allure-results
```

To view them interactively, install the Allure command-line tool separately and run:

```powershell
allure serve allure-results
```

## Project layout

```text
pages/                      Legacy page objects and playground catalog
pages/playground_demos/     Page objects for individual demo workflows
tests/                      pytest suites and shared browser fixture
test_data/                  Input data used by the legacy date-picker tests
config.json                 Browser selection for local/BrowserStack runs
requirements.txt            Python test dependencies
```