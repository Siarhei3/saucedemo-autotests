# SauceDemo Autotests
 
Автотесты для учебного сайта https://www.saucedemo.com/
 
## Стек
- Python 3.12
- Selenium WebDriver
- pytest
- Faker
- Page Object Model
- Allure Report
 
## Что покрыто тестами
- Успешный логин
- Негативные сценарии логина (параметризация): заблокированный пользователь, неверный пароль, пустые поля
- E2E: покупка товара от логина до подтверждения заказа
 
## Структура
- `pages/` — Page Object классы
- `tests/` — тесты
- `conftest.py` — фикстура браузера и скриншот в Allure при падении теста
 
## Запуск
```bash
pip install -r requirements.txt
pytest
```
 
## Allure-отчёт
Для отчёта нужен Node.js и Allure Report 3:
```bash
npm install -g allure
```
 
Запуск тестов и открытие отчёта:
```bash
pytest --alluredir=allure-results --clean-alluredir
allure generate allure-results --clean
allure open
```