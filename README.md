# SauceDemo Autotests
 
Автотесты для учебного сайта https://www.saucedemo.com/
 
## Стек
- Python 3.12
- Selenium WebDriver
- pytest
- Faker
- Page Object Model
 
## Что покрыто тестами
- Успешный логин
- Негативные сценарии логина (параметризация): заблокированный пользователь, неверный пароль, пустые поля
- E2E: покупка товара от логина до подтверждения заказа
 
## Структура
- `pages/` — Page Object классы
- `tests/` — тесты
- `conftest.py` — фикстура браузера
 
## Запуск
```bash
pip install -r requirements.txt
pytest
```