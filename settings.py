"""
Настройки проекта «Аптечный склад».

Учебный проект: SQLite, шаблоны Django, Bootstrap 5 через CDN.
"""
from pathlib import Path

from django.contrib.messages import constants as message_constants

# Корень проекта: папка, в которой лежит manage.py
BASE_DIR = Path(__file__).resolve().parent.parent

# ВНИМАНИЕ: ключ только для разработки. В реальной эксплуатации
# его нужно хранить в переменной окружения и не публиковать.
SECRET_KEY = 'django-insecure-pharmacy-warehouse-coursework-change-me'

DEBUG = True

ALLOWED_HOSTS = ['127.0.0.1', 'localhost']


# Приложения

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'warehouse.apps.WarehouseConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Все шаблоны проекта лежат в папке templates в корне проекта
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                # Добавляет в шаблоны переменные is_manager и user_role
                'warehouse.roles.roles_context',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'


# База данных: SQLite (файл db.sqlite3 в корне проекта)

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Проверка паролей

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# Авторизация

LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'dashboard'
LOGOUT_REDIRECT_URL = 'login'


# Язык и время

LANGUAGE_CODE = 'ru-ru'
TIME_ZONE = 'Europe/Moscow'
USE_I18N = True
USE_TZ = True


# Статика нужна только встроенной админке Django.
# Собственных CSS/JS в проекте нет: Bootstrap подключается через CDN.

STATIC_URL = 'static/'


# Тип первичного ключа по умолчанию

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# Сообщения: у Bootstrap класс ошибки называется alert-danger, а не alert-error

MESSAGE_TAGS = {
    message_constants.ERROR: 'danger',
}


# Количество записей на одной странице списков

PAGINATE_BY = 15
