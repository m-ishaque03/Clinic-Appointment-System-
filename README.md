# Clinic Appointment Management System

A Flask-based clinic appointment management system with a vanilla HTML/CSS/JavaScript frontend and JSON-only data storage. The project follows the requirements in `agent.md` and keeps the frontend, backend, and database separated.

## Project structure

```text
Website/
├── backend/
│   ├── app.py                 # Flask application and routes
│   ├── config.py              # Project paths and Flask secret configuration
│   ├── create_admin.py        # Interactive admin-account setup script
│   ├── requirements.txt       # Python dependencies
│   └── utils/json_storage.py  # Safe JSON read/write helpers
├── frontend/
│   ├── templates/             # Jinja HTML pages
│   └── static/
│       ├── css/style.css      # Responsive light/dark theme and components
│       └── js/main.js         # Theme switcher and shared browser behavior
├── database/                  # JSON files used as persistent storage
├── .env.example               # Environment-variable template
├── .gitignore                 # Files that must not be committed
└── README.md
```

## Requirements

- Python 3.10 or newer
- PowerShell on Windows, or an equivalent terminal
- Flask and the packages in `backend/requirements.txt`

The application does not use SQLite, MySQL, PostgreSQL, MongoDB, SQLAlchemy, Node.js, React, or another database server. JSON files in `database/` are the only storage system.

## First-time setup on Windows

Open PowerShell in the project root:

```powershell
cd "G:\My Drive\University Files\1st Semester\AICT_Lab\project_01\Website"
```

Create a virtual environment:

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can run the environment without activating it by using `.\.venv\Scripts\python.exe` in the commands below.

Install dependencies:

```powershell
pip install -r backend\requirements.txt
```

## Configure the secret key

Create a private `.env` file by copying `.env.example`. Generate a strong key with:

```powershell
py -c "import secrets; print(secrets.token_hex(32))"
```

Then put the result in `.env`:

```env
SECRET_KEY=your-generated-random-value
```

Never commit `.env` or share its value. `.env.example` is only a safe placeholder template.

## Create the first admin account

Run this once from the project root. It will ask for the admin name, email, and password, and stores only a password hash in `database/users.json`:

```powershell
$env:PYTHONPATH = (Get-Location).Path
python backend\create_admin.py
```

If you are not using the activated environment, use:

```powershell
$env:PYTHONPATH = (Get-Location).Path
.\.venv\Scripts\python.exe backend\create_admin.py
```

## Run the application

From the project root, set the Python import path and start Flask:

```powershell
$env:PYTHONPATH = (Get-Location).Path
python -m backend.app
```

Without activating the virtual environment:

```powershell
$env:PYTHONPATH = (Get-Location).Path
.\.venv\Scripts\python.exe -m backend.app
```

A successful start displays a local Flask address. Open this in your browser:

```text
http://127.0.0.1:5000
```

Keep the terminal open while using the website. Stop the server with **Ctrl+C**.

## How to use the website

### Patient

1. Open `/register` and create a patient account.
2. Open `/login` and sign in.
3. Browse doctors at `/doctors`.
4. Use the patient dashboard to view appointments.

### Administrator

1. Create the first admin account with `backend/create_admin.py`.
2. Sign in at `/login` using the admin email and password.
3. Select **Admin** in the navbar.
4. Use **Manage doctors** to add, edit, or deactivate doctors.
5. Use **Website settings** to update the clinic name, homepage tagline, phone, email, and address.

Inactive doctors are hidden from the public doctor directory and cannot receive new appointments. Existing JSON records are not deleted when a doctor is deactivated.

## Theme switching

The site uses dark mode by default. Use the sun/moon button in the navbar to switch themes. The selected theme is saved in browser `localStorage` and restored after refresh. The theme system uses CSS custom properties and does not require a frontend framework.

## Data files

The application initializes and uses these JSON files:

- `users.json`
- `doctors.json`
- `appointments.json`
- `prescriptions.json`
- `payments.json`
- `notifications.json`
- `settings.json`

Do not replace JSON files with a SQL database. Back up the `database/` folder before making major data changes.

## Common problems

### `ModuleNotFoundError: No module named 'backend'`

Run the command from the project root and set `PYTHONPATH`:

```powershell
$env:PYTHONPATH = (Get-Location).Path
python -m backend.app
```

### PowerShell refuses to activate `.venv`

Use the virtual-environment interpreter directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
.\.venv\Scripts\python.exe -m backend.app
```

### Port 5000 is already in use

Stop the other Flask process, or change the final line in `backend/app.py` to:

```python
if __name__ == "__main__": app.run(debug=True, port=5001)
```

Then open `http://127.0.0.1:5001`.

## Book an appointment

After a patient logs in:

1. Open **Doctors** from the navbar.
2. Click **Book appointment** on a doctor card, or click **Book an appointment** from the patient dashboard.
3. Select a future date and one of the doctor's configured time slots.
4. Enter the reason for the visit and click **Confirm booking request**.
5. The form sends a JSON `POST /appointments/book` request using `fetch`.
6. On success, the new appointment is saved in `database/appointments.json` with `Pending` status and appears on the patient dashboard.

The backend rejects past dates, inactive or unknown doctors, unavailable time slots, and double-booked slots.

## Doctor accounts and user administration

When an admin adds a doctor from **Admin → Manage doctors**, the form requires a doctor email and password. The application creates:

- A doctor profile in `database/doctors.json`
- A linked login account in `database/users.json` with role `doctor`
- A Werkzeug password hash instead of plain-text credentials

The doctor can then sign in at `/login` using the email and password provided by the admin. Successful doctor logins open `/doctor/dashboard`, where the doctor can see assigned appointments and confirm, reject, or complete them.

From **Admin → Manage users**, the admin can see patient, doctor, and admin accounts, reset any other user's password, and delete user accounts. Deleting a doctor from **Manage doctors** removes both the doctor profile and linked doctor login account. Deleting a doctor user from **Manage users** disables the linked doctor profile so it cannot accept new bookings. The currently logged-in admin account cannot delete itself.

## Deploy to Vercel

This project uses `backend.app:app` as its Flask entrypoint. The root `pyproject.toml` contains the Vercel configuration required to detect it.

In Vercel Project Settings:

1. Set **Root Directory** to the project root (`.`), not only `backend/`.
2. Add `SECRET_KEY` under **Environment Variables** for Production, Preview, and Development.
3. Deploy from the `main` branch or run `vercel --prod`.

Keep `.env` local. Vercel uses the environment variable configured in the dashboard.