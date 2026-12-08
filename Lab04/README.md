# Лабораторная работа 4: Архитектура с разделением слоёв

## Описание
Рефакторинг API: переход от монолитного `main.py` к слоистой архитектуре (Handler -> Service -> Repository). Настроена работа с базой данных SQLite через ORM SQLAlchemy.

## Реализовано
* **Handler (`app/api`)**: Роутеры FastAPI.
* **Service (`app/services`)**: Бизнес-логика (проверка дубликатов email).
* **Repository (`app/repositories`)**: Слой работы с БД (SQLAlchemy).
* **Models (`app/models`)**: Модели БД.
* **Schemas (`app/schemas`)**: Валидация Pydantic.
* **Core (`app/core`)**: Конфигурация (`.env`) и подключение к БД.
* **Dependency Injection**: Использование `Depends` для передачи сессий БД и сервисов в роутеры.

## Запуск
1. `docker compose up --build`
2. Swagger: `http://127.0.0.1:8004/docs`
3. База данных создается автоматически в файле `test.db`.