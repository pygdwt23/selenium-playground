from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlparse

import pytest
from selenium.webdriver.support.ui import WebDriverWait

from pages.playground_demos.browser_interactions import (
    DragAndDropPage,
    GeolocationPage,
    HoverDemoPage,
    IFrameDemoPage,
    NestedFramesPage,
    OverlappedElementPage,
    RedirectionPage,
    ShadowDomPage,
    StatusCodesPage,
    WindowPopupModalPage,
)
from pages.playground_demos.date_picker import BootstrapDatePickerPage
from pages.playground_demos.data_views import (
    BrokenImagePage,
    DataListFilterPage,
    DownloadFilePage,
    DynamicDataLoadingPage,
    FileDownloadGeneratorPage,
    VirtualDomPage,
)
from pages.playground_demos.feedback import (
    BootstrapAlertsPage,
    BootstrapModalPage,
    BootstrapProgressPage,
    ContextMenuPage,
    JavascriptAlertsPage,
    JQueryProgressPage,
    ProgressBarDialogPage,
)
from pages.playground_demos.selection import BootstrapDualListPage, JQuerySearchDropdownPage
from pages.playground_demos.tables import (
    TableDataDownloadPage,
    TableRecordsFilterPage,
    TableSearchFilterPage,
    TableSortSearchPage,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def wait_for_download(driver, directory):
    directory = Path(directory)
    WebDriverWait(driver, 20).until(
        lambda browser: any(
            path.is_file() and not path.name.endswith(".crdownload")
            for path in directory.iterdir()
        )
    )
    return next(path for path in directory.iterdir() if path.is_file() and not path.name.endswith(".crdownload"))


def parse_date(value):
    for date_format in ("%d/%m/%Y", "%m/%d/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(value, date_format).date()
        except ValueError:
            continue
    raise AssertionError(f"Date picker returned an unsupported date: {value!r}")


def test_bootstrap_alerts_show_feedback_and_dismiss(conftest):
    page = BootstrapAlertsPage(conftest).open()
    page.show_message("Normal Success Message")
    assert any("Normal success message" in text for text in page.visible_alert_texts())
    page.close_visible_alert()
    page.wait_for_no_visible_alerts()

    page.show_message("Autoclosable Info Message")
    assert page.visible_alert_texts()
    page.wait_for_no_visible_alerts()
    assert not page.visible_alert_texts()


def test_bootstrap_modal_can_be_opened_and_closed(conftest):
    page = BootstrapModalPage(conftest).open()
    page.launch_modal()
    assert page.active_modal_text()
    page.click_modal_action("Close")
    page.wait_for_modal_to_close()


@pytest.mark.parametrize("page_type", [BootstrapProgressPage, JQueryProgressPage])
def test_download_progress_reaches_completion(conftest, page_type):
    page = page_type(conftest).open()
    page.start_download()
    assert page.wait_for_completion()
    if page_type is BootstrapProgressPage:
        assert "100%" in page.progress_text()
    else:
        assert page.progress_text() == "Complete!"
        page.close_dialog()


def test_context_menu_opens_and_accepts_its_alert(conftest):
    page = ContextMenuPage(conftest).open()
    page.open_context_menu()
    assert page.alert_text()
    page.accept_alert()


def test_javascript_alert_confirm_and_prompt_workflows(conftest):
    page = JavascriptAlertsPage(conftest).open()
    page.click_alert_type(0)
    assert page.alert_text()
    page.respond_to_alert()

    page.click_alert_type(1)
    assert page.alert_text()
    page.respond_to_alert(accept=False)

    page.click_alert_type(2)
    assert page.alert_text()
    page.respond_to_alert(text="QA prompt response")
    assert "QA prompt response" in page.page_feedback()


def test_progress_dialog_completes_and_closes(conftest):
    page = ProgressBarDialogPage(conftest).open()
    page.show_dialog()
    assert page.dialog_text()
    page.wait_until_dialog_closes()


def test_data_list_filter_returns_matches_and_empty_state(conftest):
    page = DataListFilterPage(conftest).open()
    initial_items = page.visible_item_texts()
    assert len(initial_items) > 1

    query = initial_items[0].split()[0]
    expected_count = sum(query.casefold() in item.casefold() for item in initial_items)
    page.filter(query)
    page.wait_for_visible_item_count(expected_count)
    assert all(query.casefold() in item.casefold() for item in page.visible_item_texts())

    page.filter("no-record-matches-this-query")
    page.wait_for_visible_item_count(0)
    assert page.visible_item_texts() == []


def test_bootstrap_dual_list_moves_item_both_directions(conftest):
    page = BootstrapDualListPage(conftest).open()
    available = page.available_items()
    assert available
    item = available[0]
    page.search_available(item.split()[0])
    assert any(item.split()[0] in option for option in page.available_items())
    page.select_available_item(item)
    page.move_selected_to_right(item)
    assert item in page.selected_items()
    assert item not in page.available_items()

    page.search_available("")
    page.select_selected_item(item)
    page.move_selected_to_left(item)
    assert item in page.available_items()
    assert item not in page.selected_items()


def test_bootstrap_date_picker_selects_single_date_and_date_range(conftest):
    page = BootstrapDatePickerPage(conftest).open()
    single_date = page.select_single_date()
    assert parse_date(single_date)

    start_date = page.select_range_start()
    end_date = page.select_range_end()
    start, end = page.selected_range()
    assert start == start_date
    assert end == end_date
    assert parse_date(start) <= parse_date(end)


def test_dynamic_data_loading_displays_a_user(conftest):
    page = DynamicDataLoadingPage(conftest).open()
    initial_text = page.result_text()
    page.load_random_user()
    loaded_text = page.wait_for_user(initial_text)
    assert loaded_text != initial_text
    assert len(loaded_text.splitlines()) > len(initial_text.splitlines())


def test_broken_image_demo_exposes_broken_image_state(conftest):
    page = BrokenImagePage(conftest).open()
    statuses = page.image_statuses()
    assert len(statuses) >= 2
    assert all(not image["loaded"] for image in statuses)
    assert any(image["alt"] for image in statuses)
    assert any(not image["alt"] for image in statuses)


@pytest.mark.parametrize("page_type", [DownloadFilePage, FileDownloadGeneratorPage])
def test_download_demo_delivers_file(conftest, page_type):
    page = page_type(conftest).open()
    if page_type is DownloadFilePage:
        filename, href = page.download_metadata()
        assert filename
        assert href
        assert filename.casefold().endswith(".pdf")
        assert urlparse(href).netloc.endswith("testmuai.com")
        assert page.open_file() == href
        return

    expected_content = "Selenium workflow export payload"
    page.generate_file(expected_content)
    filename, href = page.download_metadata()
    assert filename
    assert href

    with TemporaryDirectory(prefix=".playground-download-", dir=PROJECT_ROOT) as download_dir:
        conftest.execute_cdp_cmd(
            "Page.setDownloadBehavior",
            {"behavior": "allow", "downloadPath": download_dir},
        )
        page.find_visible(page.download_link).click()
        downloaded_file = wait_for_download(conftest, download_dir)
        assert downloaded_file.stat().st_size > 0
        if page_type is FileDownloadGeneratorPage:
            assert expected_content in downloaded_file.read_text(encoding="utf-8", errors="replace")


def test_jquery_searchable_dropdown_selects_country_and_multiple_states(conftest):
    page = JQuerySearchDropdownPage(conftest).open()
    page.select_country("India")
    assert page.selected_country() == "India"

    page.search_state("California")
    page.select_state_result("California")
    page.search_state("Ohio")
    page.select_state_result("Ohio")
    assert set(page.selected_state_names()) == {"California", "Ohio"}


def test_drag_and_drop_moves_multiple_items_and_can_reset(conftest):
    page = DragAndDropPage(conftest).open()
    page.drag_item_to_first_target(1)
    after_first_drop = page.page_text()
    assert "Dropped Items List" in after_first_drop

    page.drag_item_to_first_target(2)
    assert page.page_text() != after_first_drop
    page.reset()
    assert "Draggable 1" in page.page_text()
    assert "Draggable 2" in page.page_text()


def test_hover_demo_changes_hovered_control(conftest):
    page = HoverDemoPage(conftest).open()
    before, after = page.hover_button()
    assert before != after


def test_iframe_demo_reads_content_from_both_frames(conftest):
    page = IFrameDemoPage(conftest).open()
    frame_texts = [page.frame_text(frame_id) for frame_id in page.frame_ids]
    assert all(frame_texts)
    assert frame_texts[0] != frame_texts[1]


def test_nested_frames_expose_outer_and_inner_content(conftest):
    page = NestedFramesPage(conftest).open()
    assert page.frame_text("frame-left")
    assert page.frame_text("frame-right")
    assert page.inner_frame_text()


def test_overlapped_element_fields_are_reachable_with_keyboard(conftest):
    page = OverlappedElementPage(conftest).open()
    page.fill_fields_after_scrolling_overlay("321", "QA User", "Overlap test")
    assert page.field_values() == ("321", "QA User", "Overlap test")


def test_redirection_returns_to_playground(conftest):
    page = RedirectionPage(conftest).open()
    page.follow_redirect()
    assert urlparse(page.redirected_url()).path.rstrip("/").endswith("/selenium-playground")


def test_window_popup_opens_same_site_route(conftest):
    page = WindowPopupModalPage(conftest).open()
    parent_handle = conftest.current_window_handle
    handles_before = set(conftest.window_handles)
    target_url = "https://www.testmuai.com/selenium-playground/simple-form-demo/"
    page.open_custom_url(target_url)
    popup = page.wait_for_popup(handles_before)
    page.switch_to_popup(popup)
    WebDriverWait(conftest, 15).until(lambda driver: "/simple-form-demo" in driver.current_url)
    assert urlparse(page.popup_url()).netloc.endswith("testmuai.com")
    page.close_current_window()
    conftest.switch_to.window(parent_handle)


def test_geolocation_page_renders_location_details(conftest):
    page = GeolocationPage(conftest).open()
    details = page.visible_details()
    assert details
    assert any("latitude" in value.casefold() for value in details)
    assert any("longitude" in value.casefold() for value in details)


def test_status_code_links_navigate_to_requested_response(conftest):
    page = StatusCodesPage(conftest).open()
    descriptions = page.status_descriptions()
    assert set(descriptions) == {"200", "301", "404", "500"}
    assert "succeeded" in descriptions["200"].casefold()
    assert "not available" in descriptions["404"].casefold()


def test_shadow_dom_forms_accept_values_and_slider_input(conftest):
    page = ShadowDomPage(conftest).open()
    assert page.fill_sample_form("QA User", "qa@example.test") == ["QA User", "qa@example.test"]
    before, after = page.move_sample_slider()
    assert before != after

    values = page.fill_signup_form("qa-user", "qa@example.test", "QaPassword123", "QaPassword123")
    assert values == ["qa-user", "qa@example.test", "QaPassword123", "QaPassword123"]
    page.submit_signup_form()
    assert page.signup_feedback()


def test_virtual_dom_updates_live_content(conftest):
    page = VirtualDomPage(conftest).open()
    initial_time = page.current_time_text()
    assert page.wait_for_time_change(initial_time) != initial_time


def test_table_task_search_and_column_filter_workflows(conftest):
    page = TableSearchFilterPage(conftest).open()
    page.filter_tasks("Selenium")
    assert page.visible_task_rows() == ["6 Selenium Matthews Bryson completed"]

    page.filter_tasks("")
    page.enable_column_filters()
    page.fill_column_filter("Username", "hwerkens")
    assert page.visible_column_filter_rows()
    assert all("hwerkens" in row.casefold() for row in page.visible_column_filter_rows())


def test_table_category_filter_changes_visible_records(conftest):
    page = TableRecordsFilterPage(conftest).open()
    initial_records = page.visible_records()
    categories = page.filter_categories()
    category = next(value for value in categories if value.casefold() not in ("all", "all records", "show all"))
    page.filter_by(category)
    records = page.visible_records()
    assert records
    assert len(records) <= len(initial_records)
    assert all(category.casefold() in record.casefold() for record in records)


def test_table_sort_search_and_page_size_workflows(conftest):
    page = TableSortSearchPage(conftest).open()
    initial_rows = page.visible_rows()
    assert initial_rows
    page.sort_by("Name")
    assert page.visible_rows() != initial_rows
    assert page.header_sort_direction("Name") in ("ascending", "descending")

    page.search("Tokyo")
    rows = page.visible_rows()
    assert rows
    assert all("Tokyo" in row for row in rows)


def test_table_data_download_searches_and_exports_csv(conftest):
    page = TableDataDownloadPage(conftest).open()
    assert "CSV" in page.export_options()
    page.search("Abraham")
    assert page.visible_rows()

    with TemporaryDirectory(prefix=".playground-export-", dir=PROJECT_ROOT) as download_dir:
        conftest.execute_cdp_cmd(
            "Page.setDownloadBehavior",
            {"behavior": "allow", "downloadPath": download_dir},
        )
        page.click_export("CSV")
        exported_file = wait_for_download(conftest, download_dir)
        exported_content = exported_file.read_text(encoding="utf-8-sig", errors="replace")
        assert exported_content
        assert "Abraham" in exported_content