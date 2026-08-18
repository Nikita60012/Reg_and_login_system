# Reg & Login System
Сервис аутентификации и управления доступом (RBAC) на базе FastAPI, SQLAlchemy (Async) и PostgreSQL.
Реализует регистрацию, вход/выход, управление профилем, мягкое удаление аккаунтов и гибкую систему разграничения прав доступа с возможностью администрирования.
## Технологический стек
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- JWT
## Запуск
1. Настройка переменных окружения

    Создайте файл .env в корне проекта по образцу .env.example:

2. Применение миграций

    alembic upgrade head

3. Загрузка тестовых данных (фикстур)

    python scripts/load_fixtures.py

Тестовые пользователи:
- Администратор: admin@test.com / Admin123!
- Менеджер: manager@test.com / Admin123!
- Гость: guest@test.com / Admin123!

4. Запуск сервера

python main.py

После запуска сервер будет доступен по адресу: http://HOST:PORT (HOST, PORT - указаны в .env)

## Документация API
После запуска документация доступна по адресам:

Swagger UI: http://HOST:PORT/docs

ReDoc: http://HOST:PORT/redoc

## Система прав доступа (RBAC)
### Модель данных
User – пользователь (связь с Role).

Role – роль (связь многие-ко-многим с Permission).

Permission – разрешение с полями: resource, action.

RolePermission – связующая таблица (many-to-many).
