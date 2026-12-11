import allure
import pytest

from pages.login_page import LoginPage


@allure.title("Успешный логин под standard_user")
@allure.severity(allure.severity_level.BLOCKER)
def test_login_success(driver):
    login_page = LoginPage(driver)

    with allure.step("Открыть страницу логина"):
        login_page.open()

    with allure.step("Войти под standard_user"):
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Проверить переход на страницу товаров"):
        assert "inventory.html" in driver.current_url, "Вход не выполнен"


@allure.title("Негативный логин: '{username}' / '{password}'")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize("username, password, expected", [
    ("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
    ("standard_user", "wrong_password", "Epic sadface: Username and password do not match any user in this service"),
    ("", "secret_sauce", "Epic sadface: Username is required"),
    ("standard_user", "", "Epic sadface: Password is required"),
], ids=["locked_user", "wrong_password", "empty_username", "empty_password"])
def test_login_negative(driver, username, password, expected):
    login_page = LoginPage(driver)

    with allure.step("Открыть страницу логина"):
        login_page.open()

    with allure.step(f"Ввести логин '{username}' и пароль '{password}'"):
        login_page.login(username, password)

    with allure.step("Проверить сообщение об ошибке"):
        error = login_page.get_error()
        assert error == expected, f"Ожидали '{expected}', получили '{error}'"
        assert "inventory.html" not in driver.current_url, "Вход выполнен, хотя не должен"