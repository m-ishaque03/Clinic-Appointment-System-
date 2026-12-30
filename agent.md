# PROJECT: CLINIC APPOINTMENT MANAGEMENT SYSTEM

## 1. Project Overview

Build a complete, modern, responsive and functional Clinic Appointment Management System using HTML, CSS, JavaScript, Python Flask and JSON files for data storage.

The purpose of this system is to digitize clinic operations, allowing patients to book appointments, doctors to manage their schedules, and administrators to control the complete clinic management process.

This must be a fully working web application, not just a static frontend design.

## 2. Strict Technology Requirements

### Frontend
- HTML5
- CSS3
- Vanilla JavaScript
- Fetch API for backend communication
- Responsive design

### Backend
- Python 3
- Flask
- Flask sessions
- Python JSON module

### Database / Storage
Use JSON files as the ONLY data storage system.

Create these files:
- data/users.json
- data/doctors.json
- data/appointments.json
- data/prescriptions.json
- data/payments.json
- data/notifications.json
- data/settings.json

IMPORTANT:
- Do NOT use SQLite.
- Do NOT use MySQL.
- Do NOT use PostgreSQL.
- Do NOT use MongoDB.
- Do NOT use SQLAlchemy.
- Do NOT introduce any database server.
- Read and write records using Python's built-in JSON module.
- Implement reusable JSON read/write functions.
- Handle missing files and empty JSON files safely.
- Use unique IDs for every record.
- Prevent data corruption when updating JSON files. Use safe file-writing techniques and locking where appropriate.

## 3. User Roles and Permissions

Implement three main user roles:

### A. Admin
Admin has complete control over the system.

Features:
1. Admin login and logout.
2. View dashboard statistics.
3. Add new doctors.
4. Edit doctor information.
5. Delete or deactivate doctors.
6. View all registered patients.
7. View all appointments.
8. Approve appointments.
9. Reject appointments.
10. Cancel appointments.
11. Manage payment records.
12. View clinic revenue.
13. View reports.
14. Search and filter records.
15. Manage clinic information.

### B. Doctor
Doctor can manage their own appointments.

Features:
1. Doctor login and logout.
2. Doctor dashboard.
3. View personal profile.
4. View today's appointments.
5. View upcoming appointments.
6. View completed appointments.
7. Accept or reject appointment requests.
8. View patient details relevant to appointments.
9. Mark appointments as completed.
10. Create patient prescriptions.
11. View previous prescriptions.
12. Update available days.
13. Update available time slots.
14. Change profile information.

### C. Patient
Patients can use the system to book and manage appointments.

Features:
1. Patient registration.
2. Patient login and logout.
3. Patient dashboard.
4. Update personal profile.
5. Browse available doctors.
6. Search doctors by name.
7. Filter doctors by specialization.
8. View doctor profiles.
9. View consultation fees.
10. Check available dates and time slots.
11. Book appointments.
12. View appointment status.
13. Cancel appointments.
14. View appointment history.
15. View prescriptions.
16. View payment history.
17. Print appointment receipts.

## 4. Appointment Management Module

This is the most important module.

Implement the following workflow:

1. Patient logs into the system.
2. Patient selects a doctor.
3. Patient selects an available date.
4. System displays available time slots.
5. Patient selects a time slot.
6. Patient enters appointment reason.
7. Patient confirms booking.
8. System saves the appointment in appointments.json.
9. Doctor sees the appointment request.
10. Doctor or admin approves or rejects it.
11. Patient can see the updated appointment status.

Appointment statuses:
- Pending
- Confirmed
- Rejected
- Completed
- Cancelled

Important validation:
- Prevent double booking.
- Do not allow booking in the past.
- Do not allow booking when the doctor is unavailable.
- Prevent patients from booking the same slot twice.
- Do not allow cancelled appointments to occupy a slot.
- Only authorized users can modify appointments.

## 5. Doctor Management

Each doctor should have:

- Unique doctor ID
- Full name
- Email
- Phone number
- Specialization
- Qualifications
- Experience
- Consultation fee
- Profile image
- Available days
- Available time slots
- Account status

Admin should be able to create, update, deactivate and manage doctors.

## 6. Patient Management

Each patient should have:

- Unique patient ID
- Full name
- Email
- Phone number
- Gender
- Date of birth
- Address
- Blood group (optional)
- Emergency contact (optional)
- Registration date

Patients should only be able to view and update their own information.

## 7. Prescription Management

Doctors can create prescriptions for completed or eligible appointments.

Prescription fields:
- Prescription ID
- Patient ID
- Doctor ID
- Appointment ID
- Diagnosis
- Medicine name
- Dosage
- Frequency
- Duration
- Instructions
- Prescription date

Patients can view and print their prescriptions.

## 8. Payment Management

Implement a simple payment tracking module.

Features:
- Consultation fee
- Payment method
- Payment status
- Transaction ID
- Payment date
- Generate payment receipt
- Admin revenue dashboard

Payment methods:
- Cash
- Bank transfer
- Online (record only; no real gateway required)

Payment statuses:
- Pending
- Paid
- Refunded

Do not pretend to process real online payments without an actual payment gateway.

## 9. Notification System

Create an in-app notification system.

Notifications should be generated when:
- Patient books an appointment.
- Doctor confirms an appointment.
- Doctor rejects an appointment.
- Appointment is cancelled.
- Prescription is created.
- Payment status changes.

Each notification should contain:
- Notification ID
- User ID
- Message
- Date and time
- Read/unread status

## 10. Dashboard Design

### Admin Dashboard

Display:
- Total doctors
- Total patients
- Total appointments
- Today's appointments
- Pending appointments
- Completed appointments
- Total collected revenue

Include:
- Recent appointments table
- Appointment status chart
- Monthly appointment statistics
- Doctor management section
- Patient management section

### Doctor Dashboard

Display:
- Today's appointments
- Upcoming appointments
- Pending requests
- Completed appointments
- Total patients

Include:
- Appointment calendar
- Patient information
- Prescription management

### Patient Dashboard

Display:
- Welcome message
- Total appointments
- Upcoming appointments
- Completed appointments
- Pending appointments

Include:
- Book appointment button
- Recent appointments
- Doctor recommendations
- Recent prescriptions

## 11. Website Pages

Create these pages:

### Public Pages
- index.html
- about.html
- doctors.html
- doctor_details.html
- login.html
- register.html
- contact.html

### Admin Pages
- admin_dashboard.html
- manage_doctors.html
- manage_patients.html
- manage_appointments.html
- manage_payments.html
- admin_reports.html
- clinic_settings.html

### Doctor Pages
- doctor_dashboard.html
- doctor_appointments.html
- doctor_schedule.html
- doctor_prescriptions.html
- doctor_profile.html

### Patient Pages
- patient_dashboard.html
- book_appointment.html
- my_appointments.html
- my_prescriptions.html
- my_payments.html
- patient_profile.html

## 12. UI/UX Design Requirements

Build a professional healthcare management interface.

Design direction:
- Modern medical clinic design.
- Clean and minimal interface.
- Professional typography.
- White backgrounds.
- Light blue and teal accent colors.
- Soft shadows.
- Rounded cards.
- Consistent spacing.
- Clear navigation.
- Responsive sidebar.
- Mobile-friendly layouts.

Suggested colors:
- Primary: #2563EB
- Secondary: #0D9488
- Background: #F8FAFC
- Text: #1E293B
- Border: #E2E8F0
- Success: #16A34A
- Danger: #DC2626

Use:
- Professional dashboard cards.
- Tables with search and filters.
- Modal dialogs for confirmations.
- Toast notifications.
- Loading indicators.
- Empty states.
- Form validation messages.

Avoid:
- Excessive animations.
- Overly colorful interfaces.
- Unnecessary gradients.
- Cluttered layouts.
- Inconsistent buttons and typography.

## 13. Backend Architecture

Organize Flask routes logically.

Implement routes for:

Authentication:
- /register
- /login
- /logout

Doctors:
- /doctors
- /doctors/<doctor_id>

Appointments:
- /appointments
- /appointments/book
- /appointments/<appointment_id>
- /appointments/<appointment_id>/status
- /appointments/<appointment_id>/cancel

Prescriptions:
- /prescriptions
- /prescriptions/create

Payments:
- /payments
- /payments/<payment_id>

Dashboards:
- /admin/dashboard
- /doctor/dashboard
- /patient/dashboard

Use appropriate GET, POST, PUT and DELETE methods where needed.

Implement role-based access control for all protected routes.

## 14. JSON Data Management

Create a reusable JSON storage utility.

Functions should include:
- read_json(filename)
- write_json(filename, data)
- get_record_by_id(filename, record_id)
- add_record(filename, record)
- update_record(filename, record_id, updated_data)
- delete_record(filename, record_id)

Requirements:
- Initialize JSON files automatically.
- Handle invalid JSON safely.
- Validate records before writing.
- Use unique IDs.
- Prevent accidental data loss.
- Keep JSON structure consistent.

## 15. Security Requirements

- Hash passwords using Werkzeug security utilities.
- Never store plain-text passwords.
- Use Flask sessions for authentication.
- Use role-based authorization.
- Validate all backend inputs.
- Prevent unauthorized record access.
- Use CSRF protection for forms.
- Do not expose sensitive patient data publicly.
- Never trust frontend validation alone.
- Store secrets in environment variables.

## 16. Project Folder Structure

Create a clean and maintainable structure:

Clinic-Appointment-System/
│
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── README.md
│
├── data/
│   ├── users.json
│   ├── doctors.json
│   ├── appointments.json
│   ├── prescriptions.json
│   ├── payments.json
│   ├── notifications.json
│   └── settings.json
│
├── utils/
│   ├── json_storage.py
│   ├── auth.py
│   └── helpers.py
│
├── routes/
│   ├── auth_routes.py
│   ├── admin_routes.py
│   ├── doctor_routes.py
│   ├── patient_routes.py
│   ├── appointment_routes.py
│   └── prescription_routes.py
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── admin/
│   ├── doctor/
│   └── patient/
│
└── static/
    ├── css/
    │   ├── style.css
    │   ├── dashboard.css
    │   └── responsive.css
    ├── js/
    │   ├── main.js
    │   ├── appointments.js
    │   └── dashboard.js
    └── images/

## 17. Development Instructions

Follow these instructions strictly:

1. First inspect the existing project directory.
2. Do not delete or overwrite existing work without permission.
3. Create the complete project structure.
4. Develop the backend and frontend together.
5. Connect every form and button to actual functionality.
6. Use JSON files for persistent storage.
7. Do not use fake dashboard statistics.
8. Add realistic sample data for demonstration.
9. Implement proper error handling.
10. Test all user roles.
11. Test appointment booking and double-booking prevention.
12. Test login, logout and permissions.
13. Ensure responsive design.
14. Fix all console and backend errors.
15. Provide clear setup and execution instructions.

## 18. Final Deliverables

The completed project must include:

- Fully functional Flask application.
- Responsive frontend.
- Working admin dashboard.
- Working doctor dashboard.
- Working patient dashboard.
- JSON-based data storage.
- Complete appointment booking workflow.
- Prescription management.
- Payment tracking.
- Authentication and authorization.
- Sample JSON data.
- README with installation instructions.
- requirements.txt.

## FINAL IMPORTANT INSTRUCTION

Do not build this as a static demo or UI-only project.

Build a real working Clinic Appointment Management System where frontend, Flask backend and JSON storage are properly connected.

Use ONLY HTML, CSS, JavaScript, Python Flask and JSON storage.

Do not introduce React, Node.js, MongoDB, SQL, SQLite or any other database.

Prioritize correct functionality, clean code, security, simple architecture and a professional user experience.