import allure
from faker import Faker

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

fake = Faker()


@allure.title("Покупка рюкзака от логина до подтверждения заказа")
@allure.severity(allure.severity_level.CRITICAL)
def test_purchase_backpack(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    with allure.step("Войти под standard_user"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Добавить рюкзак в корзину"):
        assert inventory_page.get_title() == "Products", "Не та страница"
        inventory_page.add_backpack_to_cart()
        assert inventory_page.get_cart_count() == "1", "Товар не добавился"
        inventory_page.open_cart()

    with allure.step("Проверить товар в корзине и перейти к оформлению"):
        assert cart_page.get_item_name() == "Sauce Labs Backpack", "Не тот товар в корзине"
        cart_page.checkout()

    with allure.step("Заполнить данные покупателя"):
        checkout_page.fill_info(fake.first_name(), fake.last_name(), fake.postcode())
        checkout_page.continue_checkout()

    with allure.step("Проверить сумму и завершить заказ"):
        assert checkout_page.get_subtotal() == "Item total: $29.99", "Неверная сумма"
        checkout_page.finish()

    with allure.step("Проверить подтверждение заказа"):
        assert checkout_page.get_complete_header() == "Thank you for your order!", "Заказ не оформлен"