# Burger King - Minimal Django (No DB) Demo

This project builds a minimal Django backend + frontend using in-memory data structures (no database). It's intended for local testing and demo purposes.

Setup

1. Create a virtual environment and activate it.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Run

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

Notes

- The app uses in-memory lists/dicts in `core.views` — data is lost on restart.
- No database or migrations are required.
