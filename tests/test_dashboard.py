import pytest
from pages.login_page import LoginPage
from pages.dashboard import InventoryPage
@pytest.mark.smoke
def test_add_to_cart_functionality(setup_browser):
    driver=setup_browser

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    dashboard_page=InventoryPage(driver)
    dashboard_page.dashboard("anshika","malik","12345")

    assert "inventory" in driver.current_url