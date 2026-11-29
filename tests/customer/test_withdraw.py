import time

from src.pages import customer_page
from src.interface import verify_url



def test_withdraw_ct08(customer_with_balance_500):
    driver = customer_with_balance_500
    time.sleep(5)
    customer_page.withdraw(driver, "800")

    customer_page.verify_message(
        driver,
        "Transaction Failed. You can not withdraw amount more than the balance."
    )

    customer_page.verify_account_info(
        driver,
        "Account Number : 1004 , Balance : 500 , Currency : Dollar"
    )

    customer_page.click_transactions_tab(driver)

    customer_page.verify_no_debit_transaction(driver, 800)

    verify_url(driver, "/account")