# Clinic Appointment Management System

A clinic appointment web application built with Flask, Jinja templates, vanilla CSS and JavaScript, and JSON files for data storage. The Flask app, pages, and static assets are together in `backend/`; persistent data stays in `database/`.

## Features

- Patient registration, login, and an appointment dashboard
- Doctor directory with profiles, availability, and booking
- Appointment requests with slot availability and duplicate-booking checks
- Doctor portal for reviewing requests and changing appointment status
- Admin portal for managing doctors, users, feedback, appointments, and clinic settings
- Contact form submissions saved as admin-visible feedback
- Responsive layout, theme switching, and mobile navigation
- Appointment and doctor availability times displayed in Pakistan Standard Time (PKT)

## Project structure

```text
Website/
├── backend/
│   ├── app.py                  # Flask application and routes
│   ├── config.py               # Project paths, PKT timezone, and secret key
│   ├── create_admin.py         # Interactive first-admin setup
│   ├── requirements.txt        # Python dependencies
│   ├── static/
│   │   ├── css/style.css
│   │   ├── images/
│   │   ├── js/main.js
│   │   └── videos/
│   ├── templates/              # Jinja pages
│   └── utils/json_storage.py   # JSON persistence helpers
├── database/                   # Persistent JSON records
├── .gitignore
├── agent.md
└── README.md
```

## Requirements

- Python 3.10 or newer
- PowerShell on Windows, or a terminal with equivalent commands
- Packages listed in `backend/requirements.txt`

No separate frontend build, Node.js runtime, or database server is required.

## Setup on Windows

Run these commands from the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
```

If PowerShell prevents environment activation, call the virtual environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

## Configure the secret key

Set a strong random `SECRET_KEY` before starting the app. Generate a value with:

```powershell
py -c "import secrets; print(secrets.token_hex(32))"
```

Copy the generated value and set it in the current PowerShell session:

```powershell
$env:SECRET_KEY = "paste-your-generated-value-here"
```

Keep the key private and stable between runs. Changing it signs users out. The app reads `SECRET_KEY` from the process environment; it does not automatically load a `.env` file. Do not use the development fallback secret for a deployed app.

## Create an administrator

Create the first admin account from the repository root:

```powershell
python -m backend.create_admin
```

The script asks for an email, name, and password, then stores the account in `database/users.json` with a password hash. Use the same `SECRET_KEY` environment setup when running the app.

## Start the application

From the repository root, with the virtual environment active and `SECRET_KEY` set:

```powershell
python -m backend.app
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). Keep the terminal open while using the app and press **Ctrl+C** to stop the local server.

The built-in server runs with Flask debug mode and is intended for local development, not public production hosting.

## Using the application

### Patients

1. Register at `/register` and sign in at `/login`.
2. Browse active doctors at `/doctors`.
3. Choose a doctor, date, and available time to submit an appointment request.
4. Review the request and its status in the patient dashboard.

Only patient accounts can book appointments. Admin and doctor accounts that visit a booking page are returned to the doctor directory with a notice. The booking endpoint also checks the submitted date, doctor, availability, and whether the selected slot is already booked.

### Doctors

An admin creates a doctor profile and its linked login account from **Admin → Manage doctors**. The doctor signs in at `/login` and uses `/doctor/dashboard` to review assigned requests and mark them confirmed, rejected, or completed.

Doctor availability times are entered and shown in PKT. Deactivating a doctor prevents new appointments without deleting their existing records.

### Administrators

Sign in with the account created by `backend.create_admin`, then open **Admin** in the navigation. The admin pages support:

- Reviewing appointment requests and updating their statuses
- Adding, editing, deactivating, and deleting doctor profiles
- Viewing user accounts, changing passwords, and deleting accounts
- Reading contact submissions in **Feedbacks**
- Updating public clinic details in **Website settings**

Deleting a doctor from **Manage doctors** also removes that doctor's linked account. Deleting a doctor account from **Manage users** deactivates the associated doctor profile. The currently signed-in admin cannot delete their own account.

### Contact and feedback

Submissions from `/contact` are saved in `database/feedbacks.json` and displayed in the admin **Feedbacks** page. Feedback timestamps are stored in UTC and displayed in PKT.

## Routes

| Route | Purpose | Access |
|---|---|---|
| `/` | Home page | Public |
| `/doctors` | Active doctor directory | Public |
| `/about` | About page | Public |
| `/contact` | Contact form | Public |
| `/register` | Patient registration | Public |
| `/login` | Sign in | Public |
| `/logout` | Sign out | Signed in |
| `/dashboard` | Redirect to role-specific dashboard | Signed in |
| `/patient/dashboard` | Patient appointments | Patient |
| `/doctor/dashboard` | Doctor appointments | Doctor |
| `/appointments/book` | View or submit an appointment request | Patient |
| `/admin/dashboard` | Admin overview | Admin |
| `/admin/doctors` | Manage doctor profiles | Admin |
| `/admin/users` | Manage user accounts | Admin |
| `/admin/feedbacks` | Read contact submissions | Admin |
| `/admin/settings` | Update clinic website settings | Admin |

## Data and backups

The app reads and writes these JSON files in `database/`:

- `users.json`
- `doctors.json`
- `appointments.json`
- `feedbacks.json`
- `settings.json`

Passwords are stored as hashes, not plain text. Back up the entire `database/` directory before making manual data changes or moving the app. Keep this data folder private; it contains account and contact information.

This JSON storage is intended for this app's simple local setup. It is not a substitute for a managed database or a shared persistent data store when deploying a multi-worker or serverless service.

## Time zone

Appointment dates and doctor availability times use Pakistan Standard Time, UTC+05:00. Feedback is recorded in UTC and converted to PKT for display.

## Common issues

### `ModuleNotFoundError: No module named 'backend'`

Run Python commands from the repository root, for example:

```powershell
python -m backend.app
```

### Flask is missing

Activate `.venv` and install the dependencies again:

```powershell
python -m pip install -r backend\requirements.txt
```

### Port 5000 is already in use

Stop the other local server, or start this app on another port:

```powershell
python -c "from backend.app import app; app.run(port=5001)"
```

Then open [http://127.0.0.1:5001](http://127.0.0.1:5001).
