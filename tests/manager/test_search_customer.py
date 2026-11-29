import pytest

from src.interface import verify_url
from src.pages import home_page, manager_page

SEARCH_TEXT = "E55"
FILTERED_FIRST_NAMES = ["Ron", "Albus"]
FILTERED_POST_CODES = ["E55555", "E55656"]
TOTAL_CUSTOMERS = 5


@pytest.mark.gerente
@pytest.mark.positivo
@pytest.mark.media
def test_ct03_pesquisar_clientes_na_lista(driver):
    home_page.open_home_page(driver)

    home_page.login_as_manager(driver)
    verify_url(driver, "/manager")

    manager_page.click_customers_tab(driver)
    verify_url(driver, "/manager/list")

    manager_page.search_customer(driver, SEARCH_TEXT)
    manager_page.verify_customer_count(driver, len(FILTERED_FIRST_NAMES))
    manager_page.verify_first_names(driver, FILTERED_FIRST_NAMES)
    manager_page.verify_post_codes(driver, FILTERED_POST_CODES)

    manager_page.clear_search(driver)
    manager_page.verify_customer_count(driver, TOTAL_CUSTOMERS)
