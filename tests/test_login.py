import pytest
from pages.login_page import LoginPage


def test_login_success(driver):
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url, "Вход не выполнен"


@pytest.mark.parametrize("username, password, expected", [
    ("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
    ("standard_user", "wrong_password", "Epic sadface: Username and password do not match any user in this service"),
    ("", "secret_sauce", "Epic sadface: Username is required"),
    ("standard_user", "", "Epic sadface: Password is required"),], 
    ids=["locked_user", "wrong_password", "empty_username", "empty_password"])
def test_login_negative(driver, username, password, expected):
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login(username, password)

    error = login_page.get_error()
    assert error == expected, f"Ожидали '{expected}', получили '{error}'"
    assert "inventory.html" not in driver.current_url, "Вход выполнен, хотя не должен"