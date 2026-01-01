import pytest
from pages.login_page import LoginPage

@pytest.mark.login
def test_locked_out_user(driver):
    login = LoginPage(driver)

    login.login("locked_out_user", "secret_sauce")

    assert "banned" in login.get_error_text().lower()
