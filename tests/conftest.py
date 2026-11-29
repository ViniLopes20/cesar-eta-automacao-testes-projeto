import pytest

from src.pages import customer_page, home_page, manager_page
from src.core.driver_factory import create_driver


@pytest.fixture
def driver():
    driver = create_driver()
    yield driver
    driver.quit()

@pytest.fixture
def cliente_aluno_qa(driver):
    home_page.open_home_page(driver)

    manager_page.add_client(driver)

    return driver

@pytest.fixture
def customer_with_balance_500(driver):
    home_page.open_home_page(driver)
    home_page.login_as_customer(driver, "Harry Potter")

    customer_page.select_account(driver, "1004")
    customer_page.deposit(driver, "500")

    customer_page.verify_account_info(
        driver,
        "Account Number : 1004 , Balance : 500 , Currency : Dollar"
    )

    yield driver