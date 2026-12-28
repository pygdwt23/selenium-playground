from pages.playground_demos.forms import (
    AjaxFormSubmitPage,
    AutoHealingPage,
    KeyPressPage,
    SimpleFormPage,
)
from pages.playground_demos.selection import (
    CheckboxDemoPage,
    DropdownDemoPage,
    JQueryDualListPage,
    RadioButtonsPage,
)
from pages.playground_demos.tables import TablePaginationPage
from pages.playground_demos.todo import TodoAppPage


def test_checkbox_demo_updates_checked_state(conftest):
    page = CheckboxDemoPage(conftest).open()
    page.set_single_checkbox(True)
    assert page.single_checkbox_selected()
    page.set_single_checkbox(False)
    assert not page.single_checkbox_selected()

    page.set_option(1, True)
    page.set_option(3, True)
    assert page.option_states() == [True, False, True, False]

    page.check_all()
    assert page.option_states() == [True, True, True, True]

    page.set_option(2, False)
    assert page.option_states() == [True, False, True, True]


def test_radio_demo_selects_option(conftest):
    page = RadioButtonsPage(conftest).open()
    page.select_gender("Male")
    assert page.selected_gender() == "Male"

    page.select_gender("Female")
    assert page.selected_gender() == "Female"

    page.select_radio_value("gender", "Other")
    page.select_radio_value("ageGroup", "15 - 50")
    assert page.selected_radio_value("gender") == "Other"
    assert page.selected_radio_value("ageGroup") == "15 - 50"
    page.show_radio_values()
    gender, age_group = page.radio_summary("Other", "15 - 50")
    assert "Other" in gender
    assert "15 - 50" in age_group
    assert not page.disabled_radio_enabled()


def test_dropdown_demo_updates_single_and_multi_selection(conftest):
    page = DropdownDemoPage(conftest).open()
    page.select_day("Monday")
    assert page.selected_day() == "Monday"
    assert "Monday" in page.day_selection_message("Monday")

    page.select_states(["California", "Ohio"])
    assert page.selected_states() == {"California", "Ohio"}
    page.show_first_selection()
    assert "California" in page.first_selection_message("California")
    page.show_last_selection()
    assert "Ohio" in page.last_selection_message("Ohio")


def test_jquery_dual_list_moves_selected_item(conftest):
    page = JQueryDualListPage(conftest).open()
    page.move_to_selected("Andrea")
    assert "Andrea" in page.selected_items()
    assert "Andrea" not in page.available_items()

    page.move_to_available("Andrea")
    assert "Andrea" in page.available_items()
    assert "Andrea" not in page.selected_items()


def test_table_pagination_can_select_page_size(conftest):
    page = TablePaginationPage(conftest).open()
    page.set_page_size(10)
    assert page.selected_page_size() == "10"
    assert 0 < len(page.visible_rows()) <= 10

    page.set_page_size(5)
    assert page.selected_page_size() == "5"
    assert 0 < len(page.visible_rows()) <= 5


def test_todo_app_marks_task_complete(conftest):
    page = TodoAppPage(conftest).open()
    starting_count = len(page.task_names())
    page.add_task("QA end-to-end workflow")
    assert len(page.task_names()) == starting_count + 1
    assert "QA end-to-end workflow" in page.task_names()
    assert "6 of 6" in page.remaining_text()

    assert page.complete_task("QA end-to-end workflow")
    assert "5 of 6" in page.remaining_text()


def test_key_press_demo_accepts_key_input(conftest):
    page = KeyPressPage(conftest).open()
    page.enter_key("K")
    assert page.entered_value() == "K"
    assert "K" in page.wait_for_key_feedback("K")


def test_ajax_form_rejects_empty_data_then_submits_valid_form(conftest):
    page = AjaxFormSubmitPage(conftest).open()
    page.submit_empty_form()
    assert page.validation_text() == "*"

    page.submit_form("QA review", "Verify complete form submission")
    assert page.wait_for_success() == "Form submitted Successfully!"


def test_auto_healing_demo_changes_locator_without_losing_field_value(conftest):
    page = AutoHealingPage(conftest).open()
    page.enter_username_by_original_id("qa-user")
    page.change_username_id()

    assert page.username_id() == "lambdatest"
    assert page.username_value() == "qa-user"


def test_simple_form_echoes_message_and_calculates_sum(conftest):
    page = SimpleFormPage(conftest).open()
    page.show_message("Selenium workflow check")
    assert page.message_result() == "Selenium workflow check"

    page.add_numbers(37, 58)
    assert page.sum_result() == "95"