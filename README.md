# Intervu.AI

A Django project for interview question AI features (local development setup and quick usage notes).

This repository contains a Django project named `interview_question_ai` and an app `question_ai`. The repository does not include a committed virtual environment; create one locally (instructions below). A local SQLite database `db.sqlite3` may be present for development.

## Quickstart (Windows / PowerShell)

1. Open PowerShell in the project file.

2. Create and activate a virtual environment (recommended). The `env/` folder is typically not tracked — create it locally before activating.

Option A — create a virtual environment named `env` and activate it:

```powershell
# Create venv (creates an `env` folder)
python -m venv env

# Activate the created venv
env\Scripts\Activate
```

3. Install required Python packages

If you don't have a `requirements.txt`, install the minimal packages used by this app:

```powershell
pip install python-decouple google-genai django
```
4. Environment variables

The project may expect a `.env` file with secrets / settings. create ne file with .env then add below code.

Important: this app requires two Gemini-related environment variables to function correctly when calling the model API:

- `GEMINI_API_KEY` — your Gemini API key or token.
- `GEMINI_MODEL` — the model identifier the app should use (set to the desired Gemini model name).

entries (do NOT commit secrets to version control)

5. Change directory to the project package and run migrations

The Django project package is `interview_question_ai`. You can run migrations from the repository root (where `manage.py` lives), or from inside the package using the parent path to `manage.py` as shown below.

run from repo root (recommended):

```powershell
# From the repository root (where manage.py stays)
python manage.py makemigrations
python manage.py migrate
```

6. Run the development server

```powershell
python manage.py runserver
```

Then open http://127.0.0.1:8000/ in your browser.


## Project layout (important files)

- `manage.py` — Django management script
- `interview_question_ai/` — project settings and WSGI/ASGI
- `question_ai/` — app code (models, views, templates)
- `db.sqlite3` — local SQLite DB (for development)
- `env/` — optional local Python virtual environment (not committed). Create one locally using the commands above.

