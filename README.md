# Calorie Counter

A Django app for logging food and tracking calories. Add food entries with their
calorie counts, view the full entry list and today's total, remove individual
entries, or reset today's log.

The app uses PostgreSQL by default. Daily totals and resets use Django's
configured timezone, which is currently UTC.

## Requirements

- Python
- PostgreSQL, if using the default database configuration

## Setup

Run these commands in PowerShell from the project directory:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set your Django secret key and PostgreSQL connection details:

```dotenv
SECRET_KEY=your-generated-secret-key
DEBUG=True
DATABASE_ENGINE=django.db.backends.postgresql
DATABASE_NAME=food_calories_db
DATABASE_USER=your-database-user
DATABASE_PASSWORD=your-database-password
DATABASE_HOST=localhost
DATABASE_PORT=5432
```

Keep `.env` private and do not commit it. The PostgreSQL server, database, and
user must already exist, and the user must be allowed to connect to that
database. The database owner or administrator can provide these details.

Apply migrations and start the development server:

```powershell
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in a browser. Stop the server with `Ctrl+C`.

## Run locally with SQLite

For a local run without PostgreSQL, set temporary database overrides in the
same PowerShell window before migrating and starting the server:

```powershell
$env:DATABASE_ENGINE = "django.db.backends.sqlite3"
$env:DATABASE_NAME = "db.sqlite3"
python manage.py migrate
python manage.py runserver
```

These environment-variable overrides apply only to the current PowerShell
session.

## Features and routes

- `GET /` — view today's total and all logged food entries.
- `POST /` — add a food entry. Calories must be zero or greater.
- `POST /foods/<id>/delete/` — remove one entry.
- `POST /reset/` — remove entries logged today; older entries remain visible.
- `GET /home/` — legacy route for the same page as `/`.

## Tests

Run the app tests with:

```powershell
python manage.py test calorie_tracker
```

Tests use Django's configured database settings. If using PostgreSQL, ensure
the configured database user can create a test database, or use the SQLite
overrides above in the same PowerShell window.

## Security note

This project is configured for local development. Do not deploy it publicly
with `DEBUG=True` or without adding appropriate user authentication and
production security settings.
