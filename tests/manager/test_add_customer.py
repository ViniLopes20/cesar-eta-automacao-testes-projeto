import pytest

from src.interface import verify_url
from src.pages import home_page, manager_page

FIRST_NAME = "Aluno"
LAST_NAME = "QA"
POST_CODE = "50000"


@pytest.mark.gerente
@pytest.mark.positivo
@pytest.mark.alta
def test_ct01_cadastrar_novo_cliente(driver):
    home_page.open_home_page(driver)

    home_page.login_as_manager(driver)
    verify_url(driver, "/manager")

    manager_page.click_add_customer_tab(driver)
    verify_url(driver, "/manager/addCust")

    alert_text = manager_page.add_customer(driver, FIRST_NAME, LAST_NAME, POST_CODE)
    manager_page.verify_customer_added_alert(alert_text)
    manager_page.verify_customer_form_empty(driver)

    manager_page.click_customers_tab(driver)
    verify_url(driver, "/manager/list")

    manager_page.verify_customer_post_code(driver, FIRST_NAME, LAST_NAME, POST_CODE)
