# To Do Project

A simple Django To-Do application with user accounts, profile avatars, and basic task management.

## Features

- User registration, login, logout and password reset (accounts app)
- Create, view, update and delete tasks (todo app)
- User profile with avatar upload (saved to `media/avatars/`)
- Server-rendered UI using Django templates (`templates/` and app templates)
- SQLite for development; static files served from `static/`

## Project layout (top-level)

- `manage.py` — Django management script  
- `db.sqlite3` — Development SQLite database  
- `requirements.txt` — Python dependencies  
- `config/` — Django project settings, URLs, WSGI/ASGI  
- `accounts/` — Authentication, profiles and templates  
- `todo/` — Task models, views and templates  
- `static/` — Static assets  
- `media/` — Uploaded files (e.g., `media/avatars/`)

## Quick start (development)

1. Create and activate a virtual environment (PowerShell):
    ```
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    ```
    or (macOS / Linux):
    ```
    python3 -m venv .venv
    source .venv/bin/activate
    ```

2. Install dependencies:
    ```
    pip install -r requirements.txt
    ```

3. Apply migrations and create a superuser:
    ```
    python manage.py migrate
    python manage.py createsuperuser
    ```

3. Collect static files (optional for development):
    ```
    python manage.py collectstatic --noinput
    ```

4. Run the development server:
    ```
    python manage.py runserver
    ```

Open http://127.0.0.1:8000/ to use the app.
