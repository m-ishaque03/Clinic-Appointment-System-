from datetime import datetime, timezone
from flask import Flask, flash, jsonify, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash
from backend.config import BACKEND_DIR, PAKISTAN_TIMEZONE, SECRET_KEY
from backend.utils.json_storage import add_record, delete_record, get_record_by_id, read_json, update_record

app = Flask(__name__, template_folder=str(BACKEND_DIR / "templates"), static_folder=str(BACKEND_DIR / "static"))
app.config["SECRET_KEY"] = SECRET_KEY

@app.context_processor
def inject_clinic_settings():
    return {
        "clinic_settings": get_record_by_id("settings.json", "clinic-settings") or {"clinic_name": "ClinicCare", "tagline": "Healthcare that fits your schedule."},
        "pakistan_today": datetime.now(PAKISTAN_TIMEZONE).date().isoformat(),
    }

@app.template_filter("pakistan_datetime")
def pakistan_datetime(value):
    try:
        timestamp = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return value
    if timestamp.tzinfo is None:
        timestamp = timestamp.replace(tzinfo=timezone.utc)
    return timestamp.astimezone(PAKISTAN_TIMEZONE).strftime("%d %b %Y, %I:%M %p PKT")

def protected(role=None):
    if "user_id" not in session: return redirect(url_for("login"))
    if role and session.get("role") != role: return jsonify(error="Forbidden"), 403
    return None

def doctor_form_data(source):
    return {"name": source.get("name", "").strip(), "email": source.get("email", "").strip().lower(), "phone": source.get("phone", "").strip(), "specialization": source.get("specialization", "").strip(), "qualifications": source.get("qualifications", "").strip(), "experience": source.get("experience", "").strip(), "consultation_fee": source.get("consultation_fee", "").strip(), "available_days": [day.strip() for day in source.get("available_days", "").split(",") if day.strip()], "available_time_slots": [slot.strip() for slot in source.get("available_time_slots", "").split(",") if slot.strip()], "is_active": source.get("is_active", "on") in {"on", "true", "1", True}}

def email_taken(email, ignore_user_id=None):
    return any(user.get("email", "").lower() == email.lower() and user.get("id") != ignore_user_id for user in read_json("users.json"))

@app.get("/")
def index(): return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        users = read_json("users.json"); email = request.form.get("email", "").lower()
        if email_taken(email): flash("Email already registered.", "error")
        else:
            add_record("users.json", {"name": request.form.get("name", ""), "email": email, "role": "patient", "password_hash": generate_password_hash(request.form.get("password", "")), "created_at": datetime.now(PAKISTAN_TIMEZONE).date().isoformat()})
            flash("Registration successful. Please log in.", "success"); return redirect(url_for("login"))
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = next((u for u in read_json("users.json") if u.get("email") == request.form.get("email", "").lower()), None)
        if user and check_password_hash(user.get("password_hash", ""), request.form.get("password", "")):
            session.update(user_id=user["id"], role=user.get("role", "patient"), name=user.get("name", "")); return redirect(url_for("dashboard"))
        flash("Invalid email or password.", "error")
    return render_template("login.html")

@app.get("/logout")
def logout(): session.clear(); return redirect(url_for("index"))

@app.get("/dashboard")
def dashboard():
    denied = protected()
    if denied: return denied
    if session["role"] == "patient": return redirect(url_for("patient_dashboard"))
    if session["role"] == "admin": return redirect(url_for("admin_dashboard"))
    if session["role"] == "doctor": return redirect(url_for("doctor_dashboard"))
    return jsonify(message="Unknown account role"), 403

@app.get("/patient/dashboard")
def patient_dashboard():
    denied = protected("patient")
    if denied: return denied
    doctors = {doctor.get("id"): doctor for doctor in read_json("doctors.json")}
    appointments = []
    for appointment in read_json("appointments.json"):
        if appointment.get("patient_id") == session["user_id"]:
            appointment = dict(appointment)
            appointment["doctor_name"] = doctors.get(appointment.get("doctor_id"), {}).get("name", "Clinic doctor")
            appointments.append(appointment)
    appointments.sort(key=lambda item: (item.get("date", "9999-12-31"), item.get("time", "")))
    return render_template("patient_dashboard.html", appointments=appointments)

@app.get("/doctor/dashboard")
def doctor_dashboard():
    denied = protected("doctor")
    if denied: return denied
    doctor_user = get_record_by_id("users.json", session["user_id"])
    doctor_id = doctor_user.get("doctor_id") if doctor_user else None
    appointments = [a for a in read_json("appointments.json") if a.get("doctor_id") == doctor_id]
    return render_template("doctor_dashboard.html", appointments=appointments, doctor=get_record_by_id("doctors.json", doctor_id) or {}, active_page="dashboard")

@app.post("/doctor/appointments/<appointment_id>/status")
def doctor_appointment_status(appointment_id):
    denied = protected("doctor")
    if denied: return denied
    doctor_user = get_record_by_id("users.json", session["user_id"]); doctor_id = doctor_user.get("doctor_id") if doctor_user else None
    appointment = get_record_by_id("appointments.json", appointment_id)
    status = request.form.get("status", "")
    if not appointment or appointment.get("doctor_id") != doctor_id: flash("Appointment not found.", "error")
    elif status not in {"Confirmed", "Rejected", "Completed"}: flash("Invalid appointment status.", "error")
    else: update_record("appointments.json", appointment_id, {"status": status}); flash(f"Appointment marked {status.lower()}.", "success")
    return redirect(url_for("doctor_dashboard"))

@app.post("/admin/appointments/<appointment_id>/status")
def admin_appointment_status(appointment_id):
    denied = protected("admin")
    if denied: return denied
    status = request.form.get("status", "")
    if status not in {"Confirmed", "Rejected", "Cancelled", "Completed"}:
        flash("Invalid appointment status.", "error")
    elif update_record("appointments.json", appointment_id, {"status": status}):
        flash(f"Appointment marked {status.lower()}.", "success")
    else:
        flash("Appointment not found.", "error")
    return redirect(url_for("admin_dashboard"))

@app.get("/doctors")
def doctors(): return render_template("doctors.html", doctors=[d for d in read_json("doctors.json") if d.get("is_active", True)])

@app.get("/about")
def about(): return render_template("about.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        if not name or not email or not message:
            flash("Please complete your name, email, and message.", "error")
        elif len(name) > 120 or len(email) > 254 or len(message) > 5000:
            flash("Please shorten your name, email, or message and try again.", "error")
        else:
            add_record("feedbacks.json", {
                "name": name,
                "email": email,
                "message": message,
                "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            })
            flash("Thanks for reaching out. The clinic team will get back to you soon.", "success")
        return redirect(url_for("contact"))
    return render_template("contact.html")

@app.route("/appointments/book", methods=["GET", "POST"])
def book_appointment():
    if "user_id" not in session:
        return redirect(url_for("login"))
    if session.get("role") != "patient":
        message = "Only patient accounts can book appointments. Admin and doctor accounts cannot book a doctor."
        if request.is_json:
            return jsonify(error=message), 403
        flash(message, "booking-denied")
        return redirect(url_for("doctors"))
    active_doctors = [doctor for doctor in read_json("doctors.json") if doctor.get("is_active", True)]
    if request.method == "GET":
        selected_doctor = get_record_by_id("doctors.json", request.args.get("doctor_id", ""))
        if selected_doctor and not selected_doctor.get("is_active", True): selected_doctor = None
        return render_template("book_appointment.html", doctors=active_doctors, selected_doctor=selected_doctor)
    payload = request.get_json(silent=True) or request.form; doctor_id = payload.get("doctor_id"); appointment_date = payload.get("date"); slot = payload.get("time")
    if not doctor_id or not appointment_date or not slot or appointment_date < datetime.now(PAKISTAN_TIMEZONE).date().isoformat(): return jsonify(error="Choose a valid future date, doctor, and time."), 400
    doctor = get_record_by_id("doctors.json", doctor_id)
    if not doctor or not doctor.get("is_active", True): return jsonify(error="Doctor not found or inactive."), 404
    allowed_slots = doctor.get("available_time_slots", [])
    if allowed_slots and slot not in allowed_slots: return jsonify(error="That time is not available for this doctor."), 400
    if any(a.get("doctor_id") == doctor_id and a.get("date") == appointment_date and a.get("time") == slot and a.get("status") not in {"Cancelled", "Rejected"} for a in read_json("appointments.json")): return jsonify(error="That slot is already booked."), 409
    return jsonify(add_record("appointments.json", {"patient_id": session["user_id"], "doctor_id": doctor_id, "date": appointment_date, "time": slot, "reason": payload.get("reason", ""), "status": "Pending"})), 201

@app.get("/admin/dashboard")
def admin_dashboard():
    denied = protected("admin")
    if denied: return denied
    appointments = read_json("appointments.json")
    users = read_json("users.json")
    return render_template("admin_dashboard.html", doctors=read_json("doctors.json"), patients=[u for u in users if u.get("role") == "patient"], appointments=appointments, active_page="dashboard")

@app.route("/admin/doctors", methods=["GET", "POST"])
def admin_doctors():
    denied = protected("admin")
    if denied: return denied
    if request.method == "POST":
        data = doctor_form_data(request.form); email = data["email"]; password = request.form.get("password", "")
        if not data["name"] or not data["specialization"] or not email or not password: flash("Doctor name, email, and password are required.", "error")
        elif email_taken(email): flash("That email is already used by another account.", "error")
        else:
            doctor = add_record("doctors.json", data)
            add_record("users.json", {"name": data["name"], "email": email, "role": "doctor", "doctor_id": doctor["id"], "password_hash": generate_password_hash(password), "created_at": datetime.now(PAKISTAN_TIMEZONE).date().isoformat()})
            flash("Doctor profile and login account created successfully.", "success"); return redirect(url_for("admin_doctors"))
    return render_template("admin_doctors.html", doctors=read_json("doctors.json"), active_page="doctors")

@app.route("/admin/doctors/<doctor_id>/edit", methods=["GET", "POST"])
def edit_doctor(doctor_id):
    denied = protected("admin")
    if denied: return denied
    doctor = get_record_by_id("doctors.json", doctor_id)
    account = next((user for user in read_json("users.json") if user.get("doctor_id") == doctor_id), None)
    if not doctor: flash("Doctor not found.", "error"); return redirect(url_for("admin_doctors"))
    if request.method == "POST":
        data = doctor_form_data(request.form); email = data["email"]; password = request.form.get("password", "")
        if not data["name"] or not data["specialization"] or not email: flash("Doctor name, email, and specialization are required.", "error")
        elif account and email_taken(email, account["id"]): flash("That email is already used by another account.", "error")
        elif not account and email_taken(email): flash("That email is already used by another account.", "error")
        else:
            update_record("doctors.json", doctor_id, data)
            if account:
                account_updates = {"name": data["name"], "email": email}
                if password: account_updates["password_hash"] = generate_password_hash(password)
                update_record("users.json", account["id"], account_updates)
            else:
                new_account = {"name": data["name"], "email": email, "role": "doctor", "doctor_id": doctor_id}
                if password: new_account["password_hash"] = generate_password_hash(password)
                add_record("users.json", new_account)
            flash("Doctor details and login account updated.", "success"); return redirect(url_for("admin_doctors"))
    return render_template("edit_doctor.html", doctor=doctor, account=account, active_page="doctors")

@app.post("/admin/doctors/<doctor_id>/deactivate")
def deactivate_doctor(doctor_id):
    denied = protected("admin")
    if denied: return denied
    if update_record("doctors.json", doctor_id, {"is_active": False}): flash("Doctor deactivated. Their login account remains available but they cannot receive new bookings.", "success")
    else: flash("Doctor not found.", "error")
    return redirect(url_for("admin_doctors"))

@app.post("/admin/doctors/<doctor_id>/delete")
def delete_doctor(doctor_id):
    denied = protected("admin")
    if denied: return denied
    doctor_account = next((user for user in read_json("users.json") if user.get("doctor_id") == doctor_id), None)
    removed = delete_record("doctors.json", doctor_id)
    if doctor_account: delete_record("users.json", doctor_account["id"])
    flash("Doctor profile and login account deleted." if removed else "Doctor not found.", "success" if removed else "error")
    return redirect(url_for("admin_doctors"))

@app.get("/admin/users")
def admin_users():
    denied = protected("admin")
    if denied: return denied
    return render_template("admin_users.html", users=read_json("users.json"), active_page="users")

@app.get("/admin/feedbacks")
def admin_feedbacks():
    denied = protected("admin")
    if denied: return denied
    feedbacks = sorted(read_json("feedbacks.json"), key=lambda item: item.get("created_at", ""), reverse=True)
    return render_template("admin_feedbacks.html", feedbacks=feedbacks, active_page="feedbacks")

@app.post("/admin/users/<user_id>/password")
def admin_change_password(user_id):
    denied = protected("admin")
    if denied: return denied
    password = request.form.get("password", "")
    if len(password) < 8: flash("Password must be at least 8 characters.", "error")
    elif update_record("users.json", user_id, {"password_hash": generate_password_hash(password)}): flash("Password changed successfully.", "success")
    else: flash("User not found.", "error")
    return redirect(url_for("admin_users"))

@app.post("/admin/users/<user_id>/delete")
def admin_delete_user(user_id):
    denied = protected("admin")
    if denied: return denied
    if user_id == session.get("user_id"): flash("You cannot delete the account you are currently using.", "error")
    else:
        user = get_record_by_id("users.json", user_id)
        if user and user.get("role") == "doctor" and user.get("doctor_id"): update_record("doctors.json", user["doctor_id"], {"is_active": False})
        flash("User account deleted." if delete_record("users.json", user_id) else "User not found.", "success" if user else "error")
    return redirect(url_for("admin_users"))

@app.route("/admin/settings", methods=["GET", "POST"])
def admin_settings():
    denied = protected("admin")
    if denied: return denied
    settings = get_record_by_id("settings.json", "clinic-settings") or {"id": "clinic-settings", "clinic_name": "ClinicCare", "tagline": "Healthcare that fits your schedule.", "phone": "", "email": "", "address": ""}
    if request.method == "POST":
        settings.update({"clinic_name": request.form.get("clinic_name", "").strip(), "tagline": request.form.get("tagline", "").strip(), "phone": request.form.get("phone", "").strip(), "email": request.form.get("email", "").strip(), "address": request.form.get("address", "").strip()})
        if get_record_by_id("settings.json", "clinic-settings"): update_record("settings.json", "clinic-settings", settings)
        else: add_record("settings.json", settings)
        flash("Website settings updated.", "success"); return redirect(url_for("admin_settings"))
    return render_template("admin_settings.html", settings=settings, active_page="settings")

if __name__ == "__main__": app.run(debug=True)
