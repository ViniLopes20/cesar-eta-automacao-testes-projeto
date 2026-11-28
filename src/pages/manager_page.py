from selenium.webdriver.common.by import By

from src.interface import (
    by_css,
    by_id,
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


