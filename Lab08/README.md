# Лабораторная работа 8: Nginx и безопасность

## Описание
Настройка Production-ready окружения: Nginx как reverse proxy, HTTPS, статические файлы, CORS и защита API.

## Реализовано
* **Nginx Reverse Proxy**: Nginx принимает внешние запросы и проксирует их на внутренний API (порт 8000).
* **HTTPS**: Настроен SSL-сертификат (самоподписанный для dev). HTTP запросы автоматически редиректятся на HTTPS.
* **Статика**: Nginx раздает файлы из папки `/static`.
* **CORS**: Настроен `CORSMiddleware` в FastAPI.
* **Безопасность**: 
  * SQL-инъекции исключены благодаря ORM SQLAlchemy.
  * Авторизация защищена JWT-токенами (из Лабы 6).

## Запуск
1. `docker compose up -d --build`
2. Swagger: `https://localhost/docs` (примите сертификат в браузере)