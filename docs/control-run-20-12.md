# Контрольный прогон 20.12.2026

Windows, Python 3.12. После уточнения Allure story, конфигурации и списка
зависимостей выполнены все три режима запуска. Тестовые сценарии не изменены.

| Команда | Результат | Время |
| --- | --- | ---: |
| `python -m pytest -q -m api` | 5 passed, 5 deselected | 2,26 с |
| `python -m pytest -q -m ui` | 5 passed, 5 deselected | 24,02 с |
| `python -m pytest -q` | 10 passed | 24,82 с |

Команда `python -m flake8 config.py conftest.py login_ui.py performance_check.py pages tests --count` завершилась с кодом 0, результат — 0 замечаний.

Контрольный прогон не прибавляется к числу сценариев основного отчета.
