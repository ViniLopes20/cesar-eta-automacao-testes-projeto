import pytest

from src.interface import verify_url
from src.pages import home_page, manager_page

FIRST_NAME = "Harry"
LAST_NAME = "Potter"
CURRENCY = "Dollar"
EXISTING_ACCOUNTS = "1004 1005 1006"


@pytest.mark.gerente
@pytest.mark.positivo
@pytest.mark.alta
def test_ct02_abrir_conta_para_um_cliente(driver):
    home_page.open_home_page(driver)

    home_page.login_as_manager(driver)
    verify_url(driver, "/manager")

    manager_page.click_open_account_tab(driver)
    verify_url(driver, "/manager/openAccount")

    alert_text = manager_page.open_account(driver, f"{FIRST_NAME} {LAST_NAME}", CURRENCY)
    manager_page.verify_account_created_alert(alert_text)
    new_account = manager_page.get_account_number(alert_text)

    manager_page.click_customers_tab(driver)
    verify_url(driver, "/manager/list")

    manager_page.verify_customer_accounts(
        driver, FIRST_NAME, LAST_NAME, f"{EXISTING_ACCOUNTS} {new_account}"
    )
