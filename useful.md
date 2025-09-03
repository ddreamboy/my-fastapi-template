# Генерация SECRET_KEY
Python
```python
import secrets
print(secrets.token_urlsafe(64))
```

OpenSSL
```sh
openssl rand -base64 64
```

# Docker
Полная очистка и пересоздание
```bash
docker-compose down -v
docker volume prune -f
docker-compose up -d
```

Проверка статуса
```bash
docker-compose ps
docker-compose logs db
```

# Migrations
Инициализация Alembic (только один раз)
```
alembic init app/migration
```

Создание новой миграции
```
alembic revision --autogenerate -m "Initial migration"
```

Применение миграций
```
alembic upgrade head
```

Откат миграции
```
alembic downgrade -1  # на одну версию назад
alembic downgrade base  # к самому началу
```

Просмотр истории миграций
```
alembic history
alembic current
```

Проверка БД в PostgreSQL
```bash
docker-compose exec db psql -U dbuser -d crowd_sport_db
\dt  # показать таблицы
\d users  # описание таблицы users
```

Work pipeline
1) Изменили модели → Создаете миграцию
2) Создали миграцию → Проверяете сгенерированный файл  
3) Применяете миграцию → alembic upgrade head
4) Проверяете в БД → docker-compose exec db psql


# Тесты
Окружение для тестов создается из зависимостей в `requirements-dev.txt`
Запуск тестов (из корня проекта)
```
pytest
```

Запуск тестов на покрытие
```
coverage run -m pytest
```

Вывод результатов тестов на покрытие
```
coverage report -m  # В консоль

coverage html  # В .html в браузере
```
