
# API тесты для ApiMocker

![Python](https://img.shields.io/badge/python-3.12-blue.svg)
![pytest](https://img.shields.io/badge/pytest-9.0.3-brightgreen.svg)
![Allure](https://img.shields.io/badge/Allure-2.15.3-orange.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

**Автоматизированное тестирование REST API сервиса [apimocker.com](https://apimocker.com)**

Проект реализует **многослойную архитектуру** (Layered Architecture), паттерн **Page Object** для API, полное логирование, интеграцию с **Allure** и поддержку **параллельного запуска** тестов.

---

## Содержание

- [Технологии](#технологии)
- [Архитектура проекта](#архитектура-проекта)
- [Реализованные тесты](#реализованные-тесты)
- [Установка и запуск](#установка-и-запуск)
- [Запуск тестов](#запуск-тестов)
- [Allure отчет](#allure-отчет)
- [Параллельный запуск](#параллельный-запуск)
- [Структура проекта](#структура-проекта)
- [Примеры запросов](#примеры-запросов)

---

## Технологии

| Компонент       | Технология                          |
|----------------|-------------------------------------|
| Язык           | Python 3.12                         |
| HTTP клиент     | Requests 2.31.0                     |
| Тест-фреймворк | Pytest 9.0.3                        |
| Отчетность      | Allure Pytest 2.15.3                |
| Параллелизм    | Pytest Xdist 3.8.0                  |
| Логирование    | Loguru / стандартный logging        |
| Валидация      | Pydantic 2.0+                       |

---

## Архитектура проекта

Проект построен на **Layered Architecture Pattern**, что обеспечивает чистоту кода и простоту поддержки.

```text
apimocker-tests/
├── config/                 # Слой конфигурации
│   ├── __init__.py
│   └── settings.py         # BASE_URL, таймауты, лимиты
├── clients/                # Слой API-клиентов (Page Object для API)
│   ├── __init__.py
│   ├── base_client.py      # Базовый HTTP клиент (логирование, Allure)
│   ├── users_client.py     # Клиент для /users
│   ├── posts_client.py     # Клиент для /posts
│   └── error_client.py     # Клиент для /error
├── models/                 # Слой моделей (Pydantic схемы)
│   ├── __init__.py
│   └── schemas.py          # User, Post, Address и др.
├── tests/                  # Слой тестов
│   ├── __init__.py
│   ├── conftest.py         # Фикстуры, хуки для Allure
│   ├── test_users.py       # CRUD тесты пользователей
│   ├── test_posts.py       # Тесты постов
│   └── test_errors.py      # Тесты ошибок 404, 500
├── utils/                  # Вспомогательный слой
│   ├── __init__.py
│   ├── logger.py           # Настройка логирования (Loguru)
│   └── allure_attach.py    # Утилиты для Allure
├── logs/                   # Логи выполнения (создаются автоматически)
├── allure-results/         # Результаты Allure
├── pytest.ini              # Конфигурация pytest
├── requirements.txt        # Зависимости
└── README.md               # Документация
```

---

## Реализованные тесты

| № | Тест                          | Эндпоинт                     | Проверка |
|---|-------------------------------|------------------------------|----------|
| 1 | Получение всех пользователей  | `GET /users`                 | Статус 200, структура `data` |
| 2 | Получение пользователя по ID  | `GET /users/{id}`            | Статус 200, совпадение ID |
| 3 | Создание пользователя (POST)  | `POST /users`                | Статус 201, наличие `id` |
| 4 | Удаление пользователя         | `DELETE /users/{id}`         | Статус 204, затем 404 |
| 5 | Создание поста                | `POST /posts`                | Статус 201, проверка заголовка |
| 6 | Получение всех постов         | `GET /posts`                 | Статус 200, список в `data` |
| 7 | Симуляция ошибки 404          | `GET /error/404`             | Статус 404 |
| 8 | Симуляция ошибки 500          | `GET /error/500`             | Статус 500 |

> **Примечание:** Для создания пользователя используется уникальный `username` и `email` через `time.time()`, чтобы избежать конфликта дубликатов (код 409). При удалении ожидается статус `204 No Content`.

---

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/allkon14/apimocker.git
cd apimocker
```

### 2. Создание виртуального окружения и установка зависимостей

```bash
python -m venv venv
source venv/bin/activate      # Linux/macOS

.\venv\Scripts\activate    # Windows

pip install -r requirements.txt
```

### 3. Установка браузеров Playwright (только если нужно для GUI тестов — не обязательно)

```bash
playwright install
```

---

## Запуск тестов

### Все тесты (один поток)

```bash
pytest
```

### Конкретный файл

```bash
pytest tests/test_users.py
```

### С Allure отчётом

```bash
pytest --alluredir=allure-results
```

### Параллельный запуск (4 потока)

```bash
pytest -n 4
```

### Автоопределение количества потоков по CPU

```bash
pytest -n auto
```

---

## Allure отчёт

### Генерация и открытие отчёта

```bash
allure generate allure-results --clean -o allure-report
allure open allure-report
```

**Что содержит отчёт:**
- Пошаговое выполнение каждого теста (шаги обёрнуты в `@allure.step`)
- Прикреплённые тела запросов и ответов
- Логи (уровень INFO/DEBUG)
- Информацию о падениях (скриншоты в виде текста ошибки)
- Метрики и графики

---
![img.png](img.png)
## Параллельный запуск

Проект поддерживает `pytest-xdist`. Каждый worker использует свой экземпляр клиента, изоляция обеспечивается через фикстуры `scope="session"`.

**Маркеры для группировки тестов** (добавлены автоматически в `conftest.py`):
- `@pytest.mark.users` — тесты пользователей
- `@pytest.mark.posts` — тесты постов
- `@pytest.mark.errors` — тесты ошибок

---

## Структура логов

Логи пишутся в файл `logs/api_tests.log` с ротацией каждые 10 МБ. Одновременно выводятся в консоль.

**Пример лога:**
```text
2026-04-08 10:07:11 | INFO | base_client:request:19 --> POST https://apimocker.com/users
2026-04-08 10:07:11 | DEBUG | base_client:request:23 Body: {'name': 'John Doe', ...}
2026-04-08 10:07:11 | INFO | base_client:request:29 <-- 201 https://apimocker.com/users
```

---

## Примеры запросов

### Получить всех пользователей
```http
GET https://apimocker.com/users
```
Ответ:
```json
{
  "data": [
    {
      "id": 1,
      "name": "John Doe",
      "username": "johndoe",
      "email": "john.doe@example.com"
    }
  ],
  "pagination": { "page": 1, "limit": 10, "total": 10 }
}
```

### Создать пользователя
```http
POST https://apimocker.com/users
Content-Type: application/json

{
  "name": "Alice",
  "username": "alice123",
  "email": "alice@example.com",
  "phone": "5551234"
}
```
Ответ (201):
```json
{
  "data": {
    "id": 11,
    "name": "Alice",
    "username": "alice123",
    "email": "alice@example.com",
    "phone": "5551234",
    "createdAt": "2026-04-08T06:07:12.566Z"
  }
}
```

### Удалить пользователя
```http
DELETE https://apimocker.com/users/11
```
Ответ: `204 No Content`

---