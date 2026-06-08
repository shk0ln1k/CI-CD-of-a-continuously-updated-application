# Docker Compose: Локальный стек веб-приложения

Этот проект демонстрирует запуск полноценного веб-приложения с базой данных, кешем и reverse-proxy через Docker Compose.

## Структура репозитория
```
CI-CD-of-a-continuously-updated-application/
├── .gitignore
├── .env.example
├── docker-compose.yml
├── Makefile
├── README.md
├── app/
│   ├── Dockerfile
│   ├── requirements.txt (для Python)
│   ├── app.py (простое веб-приложение)
├── nginx/
│   └── default.conf
└── db/
    └── init.sql
```
## Быстрый старт

1. Склонируйте репозиторий и переключитесь на ветку `docker`:
   ```bash
   git clone <url>
   cd CI-CD-of-a-continuously-updated-application
   git checkout docker