# Clinic Appointment Management System

This project follows `agent.md` and separates the application into:

- `frontend/`: Jinja templates, CSS, JavaScript, and images.
- `backend/`: Flask app, configuration, routes, and JSON utilities.
- `database/`: JSON-only persistent storage.

## Run

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
$env:PYTHONPATH = (Get-Location).Path
py -m backend.app
```

Open `http://127.0.0.1:5000`.
