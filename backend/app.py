from datetime import date
from flask import Flask, flash, jsonify, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash
from backend.config import FRONTEND_DIR, SECRET_KEY
from backend.utils.json_storage import add_record, get_record_by_id, read_json, update_record

app = Flask(__name__, template_folder=str(FRONTEND_DIR / "templates"), static_folder=str(FRONTEND_DIR / "static"))
app.config["SECRET_KEY"] = SECRET_KEY
@app.context_processor
def inject_clinic_settings():
    return {"clinic_settings": get_record_by_id("settings.json", "clinic-settings") or {"clinic_name": "ClinicCare", "tagline": "Healthcare that fits your schedule."}}

def protected(role=None):
    if "user_id" not in session: return redirect(url_for("login"))
    if role and session.get("role") != role: return jsonify(error="Forbidden"), 403
    return None

def doctor_form_data(source):
    return {"name": source.get("name", "").strip(), "email": source.get("email", "").strip().lower(), "phone": source.get("phone", "").strip(), "specialization": source.get("specialization", "").strip(), "qualifications": source.get("qualifications", "").strip(), "experience": source.get("experience", "").strip(), "consultation_fee": source.get("consultation_fee", "").strip(), "available_days": [day.strip() for day in source.get("available_days", "").split(",") if day.strip()], "available_time_slots": [slot.strip() for slot in source.get("available_time_slots", "").split(",") if slot.strip()], "is_active": source.get("is_active", "on") in {"on", "true", "1", True}}

@app.get("/")
def index(): return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        users = read_json("users.json"); email = request.form.get("email", "").lower()
        if any(u.get("email", "").lower() == email for u in users): flash("Email already registered.", "error")
        else:
            add_record("users.json", {"name": request.form.get("name", ""), "email": email, "role": "patient", "password_hash": generate_password_hash(request.form.get("password", "")), "created_at": date.today().isoformat()})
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
    return jsonify(message=f"{session['role']} dashboard placeholder")

@app.get("/patient/dashboard")
def patient_dashboard():
    denied = protected("patient")
    if denied: return denied
    appointments = [a for a in read_json("appointments.json") if a.get("patient_id") == session["user_id"]]
    return render_template("patient_dashboard.html", appointments=appointments)

@app.get("/doctors")
def doctors(): return render_template("doctors.html", doctors=[d for d in read_json("doctors.json") if d.get("is_active", True)])

@app.post("/appointments/book")
def book_appointment():
    denied = protected("patient")
    if denied: return denied
    payload = request.get_json(silent=True) or request.form; doctor_id = payload.get("doctor_id"); appointment_date = payload.get("date"); slot = payload.get("time")
    if not doctor_id or not appointment_date or not slot or appointment_date < date.today().isoformat(): return jsonify(error="Choose a valid future date, doctor, and time."), 400
    doctor = get_record_by_id("doctors.json", doctor_id)
    if not doctor or not doctor.get("is_active", True): return jsonify(error="Doctor not found or inactive."), 404
    if any(a.get("doctor_id") == doctor_id and a.get("date") == appointment_date and a.get("time") == slot and a.get("status") not in {"Cancelled", "Rejected"} for a in read_json("appointments.json")): return jsonify(error="That slot is already booked."), 409
    return jsonify(add_record("appointments.json", {"patient_id": session["user_id"], "doctor_id": doctor_id, "date": appointment_date, "time": slot, "reason": payload.get("reason", ""), "status": "Pending"})), 201

@app.get("/admin/dashboard")
def admin_dashboard():
    denied = protected("admin")
    if denied: return denied
    appointments = read_json("appointments.json")
    return render_template("admin_dashboard.html", doctors=read_json("doctors.json"), patients=[u for u in read_json("users.json") if u.get("role") == "patient"], appointments=appointments, active_page="dashboard")

@app.route("/admin/doctors", methods=["GET", "POST"])
def admin_doctors():
    denied = protected("admin")
    if denied: return denied
    if request.method == "POST":
        data = doctor_form_data(request.form)
        if not data["name"] or not data["specialization"]: flash("Doctor name and specialization are required.", "error")
        else:
            add_record("doctors.json", data); flash("Doctor added successfully.", "success"); return redirect(url_for("admin_doctors"))
    return render_template("admin_doctors.html", doctors=read_json("doctors.json"), active_page="doctors")

@app.route("/admin/doctors/<doctor_id>/edit", methods=["GET", "POST"])
def edit_doctor(doctor_id):
    denied = protected("admin")
    if denied: return denied
    doctor = get_record_by_id("doctors.json", doctor_id)
    if not doctor: flash("Doctor not found.", "error"); return redirect(url_for("admin_doctors"))
    if request.method == "POST":
        update_record("doctors.json", doctor_id, doctor_form_data(request.form)); flash("Doctor details updated.", "success"); return redirect(url_for("admin_doctors"))
    return render_template("edit_doctor.html", doctor=doctor, active_page="doctors")

@app.post("/admin/doctors/<doctor_id>/deactivate")
def deactivate_doctor(doctor_id):
    denied = protected("admin")
    if denied: return denied
    if update_record("doctors.json", doctor_id, {"is_active": False}): flash("Doctor deactivated.", "success")
    else: flash("Doctor not found.", "error")
    return redirect(url_for("admin_doctors"))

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


