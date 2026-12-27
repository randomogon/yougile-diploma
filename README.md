# YouGile — дипломный проект QA

Проверка проектов, досок и задач YouGile: 5 UI-автотестов и 5 API-автотестов.

UI-тесты запускают чистый Chrome, авторизуются через форму входа и используют отдельный временный проект для каждого сценария. Тестовые данные создаются через API и удаляются после теста. API-тесты проверяют списки и ошибки авторизации.

## Подготовка

Требуются Python 3.12, Chrome, Java и Allure CLI (для просмотра отчёта).

```powershell
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Заполните локальный `.env`: `YOUGILE_API_KEY` — ключ API тестовой компании; `YOUGILE_LOGIN` и `YOUGILE_PASSWORD` — данные тестового пользователя; `YOUGILE_TEAM_URL` — базовый URL его компании (без названия проекта). Пользователь должен иметь доступ к компании, а ключ — права на создание и удаление тестовых сущностей. При необходимости укажите `YOUGILE_CHROMEDRIVER` — путь к совместимому ChromeDriver. Не публикуйте `.env` или действительный токен.

## Запуск

```powershell
python -m pytest -m ui -v --alluredir=allure-results --clean-alluredir
python -m pytest -m api -v --alluredir=allure-results --clean-alluredir
python -m pytest -v --alluredir=allure-results --clean-alluredir
```

Последняя команда выполняет все тесты. Параметр `--clean-alluredir` очищает предыдущие результаты.

## Отчёт, стиль кода и производительность

```powershell
allure serve allure-results
python -m pip install flake8
python -m flake8 config.py conftest.py data_factory.py performance_check.py pages tests --count
python performance_check.py
```

Проверка времени ответа API выполняет девять последовательных запросов с контрольным пределом 2000 мс (не нагрузочный тест и не SLA).

## Материалы

- [Тест-план](docs/test-plan.md)
- [UI-тест-кейсы (XLS)](docs/attachments/YouGile_UI_test_cases.xls) · [текст](docs/ui-test-cases.md)
- [API-тест-кейсы (XLS)](docs/attachments/YouGile_API_test_cases.xls) · [текст](docs/api-test-cases.md)
- [Чек-лист (XLS)](docs/attachments/YouGile_checklist.xls) · [текст](docs/checklist.md)
- [BUG-01: наблюдение и скриншоты (PDF)](docs/attachments/YouGile_BUG-01.pdf)
- [Результаты ручного UI](docs/manual-ui-results.md)
- [Результаты ручного API](docs/manual-api-results.md)
- [Результаты нефункциональных проверок](docs/nonfunctional-results.md)
- [Итоговый отчёт и повторная проверка 27.12.2026](docs/final-report.md)
- [Контрольный прогон 23.12.2026](docs/control-run-23-12.md)
- [Коллекция Postman](postman/YouGile.postman_collection.json)
- [Документация API](https://ru.yougile.com/api/)

[Страница дипломной работы в Yonote](https://8961-1681.yonote.ru/share/a1c645e6-8154-4f50-a2ce-a312fe0f49ae).

## Postman

Импортируйте JSON из папки postman, задайте локальное значение переменной token и запустите запросы. Не сохраняйте действительный ключ в экспортируемом JSON.
