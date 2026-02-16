import pytest
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_valid_credentials(setup_browser):
    driver=setup_browser

    login_page=LoginPage(driver)
    login_page.login("standard_user","secret_sauce")

    assert "inventory" in driver.current_url


# def test_invalid_credentials(setup_browser):
#     driver=setup_browser
#
#     login_page=LoginPage(driver)
#     login_page.login("standard_user","secret_sauce123")
#
#     assert "Epic sadface" in login_page.get_error_message()