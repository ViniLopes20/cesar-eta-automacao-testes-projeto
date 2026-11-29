import time

from src.pages import customer_page, home_page
from src.interface import verify_url


def test_deposit_ct06(driver):
    home_page.open_home_page(driver)
    home_page.login_as_customer(driver, "Harry Potter")

    customer_page.select_account(driver, "1004")
    customer_page.deposit(driver, "500")

    customer_page.verify_message(driver, "Deposit Successful")

    customer_page.verify_account_info(
        driver,
        "Account Number : 1004 , Balance : 500 , Currency : Dollar"
    )
    time.sleep(5)
    customer_page.verify_amount_empty(driver)

    verify_url(driver, "/account")