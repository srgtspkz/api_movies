# API фильмов

REST API для сервиса фильмов на Django REST Framework. Отдаёт список фильмов с поиском по названию и фильтром короткометражек.

**Сайт API:** https://api-movies.ddns.net/newfilms/

## Технологии

- Python 3.12
- Django 6.1
- Django REST Framework
- django-filter
- django-cors-headers
- django-import-export
- PostgreSQL 16
- Gunicorn
- Nginx
- Docker, Docker Compose
- GitHub Actions

## Возможности

- Список фильмов и отдельный фильм через API (только чтение)
- Поиск по названию без учёта регистра
- Фильтр короткометражек (до 40 минут включительно)
- Админка с постерами, ссылками на трейлеры, поиском и фильтром
- Импорт и экспорт фильмов в CSV
- Автоматический деплой на сервер после `git push`

## API

| Метод | Адрес                            | Описание                    |
| ----- | -------------------------------- | --------------------------- |
| GET   | `/newfilms/`                     | список фильмов              |
| GET   | `/newfilms/{id}/`                | один фильм                  |
| GET   | `/newfilms/?search=интер`        | поиск по названию           |
| GET   | `/newfilms/?short=true`          | только короткометражки      |
| GET   | `/newfilms/?search=п&short=true` | поиск среди короткометражек |

Пример ответа:

```json
[
  {
    "id": 1,
    "title": "Интерстеллар",
    "duration": 169,
    "image": "https://api-movies.ddns.net/media/movies/interstellar.jpg",
    "trailerLink": "https://www.youtube.com/watch?v=zSWdZVtXT7E"
  }
]
```

## Структура проекта

```
api_movies/
├── .github/workflows/main.yml       # GitHub Actions: проверка и деплой
├── api/                             # сериализаторы, представления, фильтры, маршруты
├── backend/                         # настройки Django-проекта
├── data/
│   └── movies.csv                   # фильмы для импорта в админке
├── newfilms/                        # модель Movie, админка, импорт и экспорт
├── utils/constants.py               # константы
├── nginx/
│   ├── Dockerfile
│   └── movies.conf
├── docker-compose.yml               # локальный запуск
├── docker-compose.production.yml    # запуск на сервере
├── Dockerfile
├── manage.py
└── requirements.txt
```

## Переменные окружения

Создайте файл .env в корне проекта:

```env
SECRET_KEY='ваш-секретный-ключ'
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
CSRF_TRUSTED_ORIGINS=http://localhost,http://127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:5173

POSTGRES_DB=api_movies
POSTGRES_USER=api_movies_user
POSTGRES_PASSWORD=ваш-пароль
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

Сгенерировать `SECRET_KEY`:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## Медиафайлы (постеры)

Папка `media/` с постерами фильмов не хранится в Git. Возьмите архив `media.zip`, распакуйте его и скопируйте папку `media` в корень проекта, рядом с `manage.py`:

```
api_movies/
├── media/
│   └── movies/
│       ├── interstellar.jpg
│       └── ...
└── manage.py
```

Распаковать архив в корень проекта:

```bash
unzip media.zip -d .
```

В Windows можно нажать на архив правой кнопкой мыши → **«Извлечь всё…»** и указать папку проекта.

## Локальный запуск без Docker

```bash
git clone https://github.com/<username>/api_movies.git
cd api_movies

python -m venv venv
source venv/Scripts/activate   # Windows (Git Bash)
# source venv/bin/activate     # Linux, macOS

python -m pip install --upgrade pip
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

API будет доступен по адресу http://127.0.0.1:8000/newfilms/

## Запуск в Docker

```bash
docker compose up -d --build
docker compose exec backend python manage.py createsuperuser
```

- API: http://localhost/newfilms/
- Админка: http://localhost/admin/

Полезные команды:

```bash
docker compose ps                # статус контейнеров
docker compose logs -f backend   # логи Django
docker compose down              # остановить
```

## Деплой

Деплой выполняется автоматически через GitHub Actions при `git push` в ветку `main`:

1. проверка кода Flake8;
2. сборка образов backend и nginx и загрузка на Docker Hub;
3. копирование `docker-compose.production.yml` на сервер;
4. обновление контейнеров на сервере.

Секреты репозитория (**Settings → Secrets and variables → Actions**):

| Имя               | Описание                       |
| ----------------- | ------------------------------ |
| `DOCKER_USERNAME` | логин Docker Hub               |
| `DOCKER_PASSWORD` | токен Docker Hub               |
| `HOST`            | IP сервера                     |
| `USER`            | пользователь на сервере        |
| `PASSWORD`        | пароль пользователя на сервере |

На сервере заранее должны быть установлены Docker, nginx и certbot, а в папке `~/api_movies/` должны лежать `.env` (с `DEBUG=False`) и `media/`.

Скопировать архив с постерами на сервер и распаковать его:

```bash
scp media.zip user@IP_сервера:~/api_movies/
ssh user@IP_сервера
cd ~/api_movies
apt install -y unzip
unzip media.zip -d .
```

## Автор

Сергей — [GitHub](https://github.com/srgtspkz)

✅ Проект завершён
