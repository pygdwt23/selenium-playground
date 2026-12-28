from urllib.parse import urlparse

import pytest

from pages.playground_catalog import playgroundCatalog


DEMO_PAGES = (
    ("Ajax Form Submit", "ajax-form-submit-demo"),
    ("Auto Healing", "auto-healing"),
    ("Bootstrap Alerts", "bootstrap-alert-messages-demo"),
    ("Bootstrap Date Picker", "bootstrap-date-picker-demo"),
    ("Bootstrap List Box", "bootstrap-dual-list-box-demo"),
    ("Bootstrap Modals", "bootstrap-modal-demo"),
    ("Bootstrap Progress bar", "bootstrap-download-progress-demo"),
    ("Broken Image", "broken-image"),
    ("Checkbox Demo", "checkbox-demo"),
    ("Context Menu", "context-menu"),
    ("Data List Filter", "data-list-filter-demo"),
    ("Download File Demo", "download-file-demo"),
    ("Drag & Drop Sliders", "drag-drop-range-sliders-demo"),
    ("Drag and Drop", "drag-and-drop-demo"),
    ("Dynamic Data Loading", "dynamic-data-loading-demo"),
    ("File Download", "generate-file-to-download-demo"),
    ("Geolocation Testing", "geolocation-testing"),
    ("Hover Demo", "hover-demo"),
    ("iFrame Demo", "iframe-demo"),
    ("Input Form Submit", "input-form-demo"),
    ("Javascript Alerts", "javascript-alert-box-demo"),
    ("JQuery Date Picker", "jquery-date-picker-demo"),
    ("JQuery Download Progress bars", "jquery-download-progress-bar-demo"),
    ("JQuery List Box", "jquery-dual-list-box-demo"),
    ("JQuery Select dropdown", "jquery-dropdown-search-demo"),
    ("Key Press", "key-press"),
    ("Nested Frames", "nested-frames"),
    ("Overlapped Element", "overlapped-element"),
    ("Progress Bar Modal", "bootstrap-progress-bar-dialog-demo"),
    ("Radio Buttons Demo", "radiobutton-demo"),
    ("Redirection", "redirection"),
    ("Select Dropdown List", "select-dropdown-demo"),
    ("Shadow DOM", "shadow-dom"),
    ("Simple Form Demo", "simple-form-demo"),
    ("Status Codes", "status-code"),
    ("Table Data Download", "table-data-download-demo"),
    ("Table Data Search", "table-search-filter-demo"),
    ("Table Filter", "table-records-filter-demo"),
    ("Table Pagination", "table-pagination-demo"),
    ("Table Sort & Search", "table-sort-search-demo"),
    ("To-Do App", "todo-app"),
    ("Upload File Demo", "upload-file-demo"),
    ("Virtual DOM", "virtual-dom"),
    ("Window Popup Modal", "window-popup-modal-demo"),
)


@pytest.mark.parametrize(("demo_name", "demo_path"), DEMO_PAGES, ids=[name for name, _ in DEMO_PAGES])
def test_playground_demo_page_loads(conftest, demo_name, demo_path):
    catalog = playgroundCatalog(conftest)
    link_text, heading_text = catalog.open_demo(demo_path)
    current_path = urlparse(conftest.current_url).path.rstrip("/")

    assert link_text == demo_name
    assert heading_text and heading_text.casefold() != "selenium playground"
    assert current_path.endswith(f"/selenium-playground/{demo_path}")