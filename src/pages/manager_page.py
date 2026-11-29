import re
from selenium.webdriver.common.by import By

from src.interface import (
    by_css,
    by_id,
    by_xpath,
    click,
    get_alert_text_and_accept,
    select_option,
    set_input_value,
    type_text,
    verify_count,
    verify_matches,
    verify_text,
    verify_texts,
    verify_value,
)

ADD_CUSTOMER_TAB = by_css("button[ng-click='addCust()']")
OPEN_ACCOUNT_TAB = by_css("button[ng-click='openAccount()']")
CUSTOMERS_TAB = by_css("button[ng-click='showCust()']")

FIRST_NAME_INPUT = by_css("input[ng-model='fName']")
LAST_NAME_INPUT = by_css("input[ng-model='lName']")
POST_CODE_INPUT = by_css("input[ng-model='postCd']")
SUBMIT_FORM_BUTTON = by_css("form button[type='submit']")

CUSTOMER_SELECT = by_id("userSelect")
CURRENCY_SELECT = by_id("currency")

SEARCH_CUSTOMER_INPUT = by_css("input[ng-model='searchCustomer']")
CUSTOMER_ROWS = by_css("table tbody tr")
FIRST_NAME_CELLS = by_css("table tbody tr td:nth-child(1)")
POST_CODE_CELLS = by_css("table tbody tr td:nth-child(3)")

CUSTOMER_ADDED_PATTERN = r"Customer added successfully with customer id :(\d+)"
ACCOUNT_CREATED_PATTERN = r"Account created successfully with account Number :(\d+)"


def customer_cell(first_name, last_name, column):
    return by_xpath(
        f"//table/tbody/tr[td[1][normalize-space()='{first_name}']"
        f" and td[2][normalize-space()='{last_name}']]/td[{column}]"
    )


def click_add_customer_tab(driver):
    click(driver, ADD_CUSTOMER_TAB)


def click_open_account_tab(driver):
    click(driver, OPEN_ACCOUNT_TAB)


def click_customers_tab(driver):
    click(driver, CUSTOMERS_TAB)


def add_customer(driver, first_name, last_name, post_code):
    type_text(driver, FIRST_NAME_INPUT, first_name)
    type_text(driver, LAST_NAME_INPUT, last_name)
    type_text(driver, POST_CODE_INPUT, post_code)
    click(driver, SUBMIT_FORM_BUTTON)
    return get_alert_text_and_accept(driver)


def open_account(driver, customer, currency):
    select_option(driver, CUSTOMER_SELECT, customer)
    select_option(driver, CURRENCY_SELECT, currency)
    click(driver, SUBMIT_FORM_BUTTON)
    return get_alert_text_and_accept(driver)


def get_account_number(alert_text):
    return re.fullmatch(ACCOUNT_CREATED_PATTERN, alert_text).group(1)


def search_customer(driver, text):
    type_text(driver, SEARCH_CUSTOMER_INPUT, text)


def clear_search(driver):
    set_input_value(driver, SEARCH_CUSTOMER_INPUT, "")


def verify_customer_added_alert(alert_text):
    verify_matches(alert_text, CUSTOMER_ADDED_PATTERN)


def verify_account_created_alert(alert_text):
    verify_matches(alert_text, ACCOUNT_CREATED_PATTERN)


def verify_customer_form_empty(driver):
    verify_value(driver, FIRST_NAME_INPUT, "")
    verify_value(driver, LAST_NAME_INPUT, "")
    verify_value(driver, POST_CODE_INPUT, "")


def verify_customer_post_code(driver, first_name, last_name, post_code):
    verify_text(driver, customer_cell(first_name, last_name, 3), post_code)


def verify_customer_accounts(driver, first_name, last_name, accounts):
    verify_text(driver, customer_cell(first_name, last_name, 4), accounts)


def verify_customer_count(driver, expected):
    verify_count(driver, CUSTOMER_ROWS, expected)


def verify_first_names(driver, expected_names):
    verify_texts(driver, FIRST_NAME_CELLS, expected_names)


def verify_post_codes(driver, expected_post_codes):
    verify_texts(driver, POST_CODE_CELLS, expected_post_codes)
    click,
    select_option,
    type_text,
    get_alert_text_and_accept
)

manager_login = by_css("button[ng-click='manager()']")
manager_name = by_id("userSelect")
submit_login = by_css("form button[type='submit']")
open_account_button = by_css("button[ng-click='addCust()']")
first_name_input = (By.XPATH, "//input[@placeholder='First Name']")
last_name_input = (By.XPATH, "//input[@placeholder='Last Name']")
post_code_input = (By.XPATH, "//input[@placeholder='Post Code']")
add_customer_button = (By.XPATH,"//button[@type='submit' and normalize-space()='Add Customer']")
customers_button = by_css("button[ng-click='showCust()']")


def add_client(driver):
    click(driver, manager_login)
    click(driver, open_account_button)

    type_text(driver, first_name_input, "Aluno")
    type_text(driver, last_name_input, "QA")
    type_text(driver, post_code_input, "50000")

    click(driver, add_customer_button)

    message = get_alert_text_and_accept(driver)

    return message


def login_manager(driver, name):
    click(driver, manager_login)
    select_option(driver, manager_name, name)
    click(driver, submit_login)

def open_customers_page(driver):
    click(driver, customers_button)


