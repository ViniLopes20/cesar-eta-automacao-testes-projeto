import time

from selenium.webdriver.support import expected_conditions as EC
from src.interface import by_css, by_id, by_xpath, click, select_option, type_text, verify_text
from selenium.common.exceptions import StaleElementReferenceException
from src.interface.actions_interface import wait_for
from src.interface import by_css, by_id, click, select_option, find

CUSTOMER_NAME = by_css("span.fontBig")
ACCOUNT_SELECT = by_id("accountSelect")
ACCOUNT_INFO = by_xpath(
    "//div[@ng-hide='noAccount' and contains(normalize-space(), 'Account Number')]"
)
TRANSACTIONS_TAB = by_css("button[ng-click='transactions()']")
DEPOSIT_TAB = by_css("button[ng-click='deposit()']")
AMOUNT_INPUT = by_css("input[ng-model='amount']")
SUBMIT_AMOUNT_BUTTON = by_css("form button[type='submit']")
MESSAGE = by_css("span.error")
HOME_BUTTON = by_css("button[ng-click='home()']")
SEARCH_CUSTOMER_INPUT = by_css("input[placeholder='Search Customer']")
CUSTOMER_ROWS = by_css("tbody tr")
DELETE_CUSTOMER_BUTTON = by_css("button[ng-click='deleteCust(cust)']")
WITHDRAW_TAB = by_css("button[ng-click='withdrawl()']")
TRANSACTION_ROWS = by_css("table tbody tr")
DEPOSIT_SUBMIT_BUTTON = by_xpath("//button[@type='submit' and normalize-space()='Deposit']")
WITHDRAW_SUBMIT_BUTTON = by_xpath("//button[@type='submit' and normalize-space()='Withdraw']")


def select_account(driver, account):
    select_option(driver, ACCOUNT_SELECT, account)


def click_transactions_tab(driver):
    click(driver, TRANSACTIONS_TAB)


def click_home_button(driver):
    click(driver, HOME_BUTTON)


def deposit(driver, amount):
    click(driver, DEPOSIT_TAB)
    type_text(driver, AMOUNT_INPUT, amount)
    click(driver, SUBMIT_AMOUNT_BUTTON)


def verify_customer_name(driver, name):
    verify_text(driver, CUSTOMER_NAME, name)


def verify_message(driver, expected):
    verify_text(driver, MESSAGE, expected)


def verify_account_info(driver, expected):
    verify_text(driver, ACCOUNT_INFO, expected)

def search_customer(driver, name):
    type_text(driver, SEARCH_CUSTOMER_INPUT, name)

def verify_customer_search_result(driver, first_name, last_name):
    rows = driver.find_elements(*CUSTOMER_ROWS)

    assert len(rows) == 1, (
        f"Esperado apenas 1 cliente, mas foram encontrados {len(rows)}"
    )

    assert first_name in rows[0].text
    assert last_name in rows[0].text

def delete_customer(driver):
    click(driver, DELETE_CUSTOMER_BUTTON)

def verify_customer_list_empty(driver):
    wait_for(driver, lambda d: len(d.find_elements(*CUSTOMER_ROWS)) == 0)

    rows = driver.find_elements(*CUSTOMER_ROWS)

    assert len(rows) == 0, (
        f"Esperado lista vazia, mas foram encontrados {len(rows)} clientes."
    )

def verify_amount_empty(driver):
    from src.interface.actions_interface import wait_for

    wait_for(driver, lambda d: d.find_element(*AMOUNT_INPUT).get_attribute("value") == "")

    assert driver.find_element(*AMOUNT_INPUT).get_attribute("value") == ""

def deposit(driver, amount):
    click(driver, DEPOSIT_TAB)
    type_text(driver, AMOUNT_INPUT, amount)
    click(driver, DEPOSIT_SUBMIT_BUTTON)

WITHDRAW_SUBMIT_BUTTON = by_css("button[type='submit']")

def withdraw(driver, amount):
    click(driver, WITHDRAW_TAB)

    def preencher_campo(d):
        try:
            campo = d.find_element(*AMOUNT_INPUT)

            if not campo.is_displayed():
                return False
            time.sleep(5)
            campo.clear()
            campo.send_keys(amount)

            return campo.get_attribute("value") == str(amount)

        except StaleElementReferenceException:
            return False

    wait_for(driver, preencher_campo)

    print("Valor preenchido:", amount)

    click(driver, WITHDRAW_SUBMIT_BUTTON)

def verify_no_debit_transaction(driver, amount):
    rows = driver.find_elements(*TRANSACTION_ROWS)

    for row in rows:
        assert not (
            str(amount) in row.text and "Debit" in row.text
        ), f"Foi encontrada uma transação Debit de {amount}: {row.text}"