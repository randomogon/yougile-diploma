# YouGile — дипломный проект QA

Тестирование проектов, досок и задач YouGile (UI и REST API v2).
В проекте 5 UI-автотестов и 5 API-автотестов. Проверки не изменяют
данные тестового проекта.

## Подготовка

Требуются Python 3.12, Chrome, Java и Allure CLI.

```powershell
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

В локальном `.env` укажите API-ключ и URL тестового проекта
«Пример проекта». Если Selenium Manager не может загрузить драйвер,
укажите путь к совместимому ChromeDriver в `YOUGILE_CHROMEDRIVER`.
Не публикуйте ключ и профиль браузера.

Для UI выполните `python login_ui.py`, авторизуйтесь вручную в отдельном
профиле и нажмите Enter в терминале. Закройте другие окна этого профиля
перед запуском тестов. Если сессия истекла, повторите авторизацию.

## Запуск всех автотестов

```powershell
python -m pytest -v --alluredir=allure-results --clean-alluredir
```

## Запуск только API или UI

```powershell
python -m pytest -m api -v --alluredir=allure-results --clean-alluredir
python -m pytest -m ui -v --alluredir=allure-results --clean-alluredir
```

Каждая команда с `--clean-alluredir` очищает предыдущие результаты.

## Просмотр отчета

```powershell
allure serve allure-results
```

## Проверка стиля

```powershell
python -m flake8 config.py conftest.py login_ui.py pages tests
```

## Материалы

- [Тест-план](docs/test-plan.md)
- [Тест-кейсы](docs/test-cases.md)
- [Чек-лист нефункционального тестирования](docs/checklist.md)
- [Коллекция Postman](postman/YouGile.postman_collection.json)
- [Документация API](https://ru.yougile.com/api/)

Ручной прогон и итоговые материалы диплома оформляются отдельно.
