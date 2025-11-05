# Intervu.AI

A Django project for interview question AI features (local development setup and quick usage notes).

This repository contains a Django project named `interview_question_ai` and an app `question_ai`. The repository does not include a committed virtual environment; create one locally (instructions below). A local SQLite database `db.sqlite3` may be present for development.

## Quickstart (Windows / PowerShell)

1. Open PowerShell in the project root (where `manage.py` lives).

2. Create and activate a virtual environment (recommended). The `env/` folder is typically not tracked — create it locally before activating.

Option A — create a virtual environment named `env` and activate it:

```powershell
# Create venv (creates an `env` folder)
python -m venv env

# Activate the created venv
.\env\Scripts\Activate.ps1
```

Option B — use a `.venv` folder instead (personal preference):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies (if a `requirements.txt` or similar exists). If not present, skip or create one from your environment.

```powershell
pip install -r requirements.txt
```

4. Environment variables

The project may expect a `.env` file with secrets / settings. There is a `.env` in the workspace root (open it to review). If you prefer, create a `.env.example` with the minimal variables and copy it to `.env`.

Example (do not commit secrets):

```
SECRET_KEY=your-django-secret-key
DEBUG=True
# other app-specific keys
```
Important: this app requires two Gemini-related environment variables to function correctly when calling the model API:

- `GEMINI_API_KEY` — your Gemini API key or token.
- `GEMINI_MODEL` — the model identifier the app should use (set to the desired Gemini model name).

You can copy the provided `.env.example` to `.env` and fill these values before running the application.

5. Database migrations

```powershell
python manage.py migrate
```

6. Create a superuser (optional)

```powershell
python manage.py createsuperuser
```

7. Run the development server

```powershell
python manage.py runserver
```

Then open http://127.0.0.1:8000/ in your browser.

## Running tests

Run Django tests with:

```powershell
python manage.py test
```

## Project layout (important files)

- `manage.py` — Django management script
- `interview_question_ai/` — project settings and WSGI/ASGI
- `question_ai/` — app code (models, views, templates)
- `db.sqlite3` — local SQLite DB (for development)
- `env/` — optional local Python virtual environment (not committed). Create one locally using the commands above.

## Notes & troubleshooting

- If you get issues activating the provided `env` on PowerShell, ensure script execution policy allows running local scripts. You may need to run PowerShell as Administrator and temporarily set:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

- If `requirements.txt` is missing, you can export installed packages from the included venv using:

```powershell
pip freeze > requirements.txt
```

- Keep secrets (API keys, SECRET_KEY) out of version control. Use `.env` and .gitignore to avoid committing them.

## Contributing

Small contributions and documentation fixes are welcome. If you add or change environment variables, please update `.env.example` (if present).

## License

Add your license here or a short statement about usage.


---

If you'd like, I can also:
- add a `.env.example` file with the variables the project expects (I can inspect settings.py to list them),
- create a `requirements.txt` by freezing the included venv,
- or open/edit this README to include more project-specific details.
