from src.interface import verify_url
from src.pages import  manager_page, customer_page

def test_delete_client_ct05(cliente_aluno_qa):
    driver = cliente_aluno_qa

    manager_page.open_customers_page(driver)

    customer_page.search_customer(driver, "Aluno")
    customer_page.verify_customer_search_result(driver, "Aluno", "QA")

    customer_page.delete_customer(driver)
    customer_page.verify_customer_list_empty(driver)

    verify_url(driver, "/manager/list")