import os
from flask import Flask, render_template, request, redirect, url_for, session, flash

from functions import (
    check_login,
    add_patient, get_all_patients, get_patient_by_id, update_patient, delete_patient,
    add_doctor, get_all_doctors, get_doctor_by_id, delete_doctor,
    book_appointment, get_all_appointments, cancel_appointment,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

app.secret_key = "hospital_secret_2025"


# ──────────────────────────────────────────
#  HELPERS
# ──────────────────────────────────────────
def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user" not in session:
            flash("Please log in first.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated


# ──────────────────────────────────────────
#  AUTH
# ──────────────────────────────────────────
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        if check_login(username, password):
            session["user"] = username
            flash("Welcome back, " + username + "!", "success")
            return redirect(url_for("index"))
        else:
            flash("Invalid username or password.", "danger")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("Logged out successfully.", "info")
    return redirect(url_for("login"))


# ──────────────────────────────────────────
#  DASHBOARD
# ──────────────────────────────────────────
@app.route("/dashboard")
@login_required
def index():
    total_patients     = len(get_all_patients())
    total_doctors      = len(get_all_doctors())
    total_appointments = len(get_all_appointments())
    scheduled = sum(1 for a in get_all_appointments() if a["status"] == "Scheduled")
    return render_template(
        "index.html",
        total_patients=total_patients,
        total_doctors=total_doctors,
        total_appointments=total_appointments,
        scheduled=scheduled,
    )


# ──────────────────────────────────────────
#  PATIENTS
# ──────────────────────────────────────────
@app.route("/add_patient", methods=["GET", "POST"])
@login_required
def add_patient_route():
    if request.method == "POST":
        add_patient(
            request.form["name"],
            request.form["age"],
            request.form["gender"],
            request.form["blood_group"],
            request.form["phone"],
            request.form["address"],
            request.form["disease"],
        )
        flash("Patient added successfully!", "success")
        return redirect(url_for("view_patient_route"))
    return render_template("add_patient.html")


@app.route("/view_patient")
@login_required
def view_patient_route():
    patients = get_all_patients()
    return render_template("view_patient.html", patients=patients)


@app.route("/edit_patient/<patient_id>", methods=["GET", "POST"])
@login_required
def edit_patient_route(patient_id):
    patient = get_patient_by_id(patient_id)
    if request.method == "POST":
        update_patient(
            patient_id,
            request.form["name"],
            request.form["age"],
            request.form["gender"],
            request.form["blood_group"],
            request.form["phone"],
            request.form["address"],
            request.form["disease"],
        )
        flash("Patient updated successfully!", "success")
        return redirect(url_for("view_patient_route"))
    return render_template("edit_patient.html", patient=patient)


@app.route("/delete_patient/<patient_id>")
@login_required
def delete_patient_route(patient_id):
    delete_patient(patient_id)
    flash("Patient deleted.", "warning")
    return redirect(url_for("view_patient_route"))


# ──────────────────────────────────────────
#  DOCTORS
# ──────────────────────────────────────────
@app.route("/add_doctor", methods=["GET", "POST"])
@login_required
def add_doctor_route():
    if request.method == "POST":
        add_doctor(
            request.form["name"],
            request.form["specialization"],
            request.form["phone"],
            request.form["email"],
            request.form["experience"],
            request.form["fee"],
        )
        flash("Doctor added successfully!", "success")
        return redirect(url_for("view_doctor_route"))
    return render_template("add_doctor.html")


@app.route("/view_doctor")
@login_required
def view_doctor_route():
    doctors = get_all_doctors()
    return render_template("view_doctor.html", doctors=doctors)


@app.route("/delete_doctor/<doctor_id>")
@login_required
def delete_doctor_route(doctor_id):
    delete_doctor(doctor_id)
    flash("Doctor removed.", "warning")
    return redirect(url_for("view_doctor_route"))


# ──────────────────────────────────────────
#  APPOINTMENTS
# ──────────────────────────────────────────
@app.route("/book", methods=["GET", "POST"])
@login_required
def book_route():
    patients = get_all_patients()
    doctors  = get_all_doctors()
    if request.method == "POST":
        book_appointment(
            request.form["patient_id"],
            request.form["doctor_id"],
            request.form["date"],
            request.form["time"],
            request.form["reason"],
        )
        flash("Appointment booked successfully!", "success")
        return redirect(url_for("view_appointments_route"))
    return render_template("book.html", patients=patients, doctors=doctors)


@app.route("/view_appointments")
@login_required
def view_appointments_route():
    appointments = get_all_appointments()
    return render_template("view_appointments.html", appointments=appointments)


@app.route("/cancel_appointment/<appt_id>")
@login_required
def cancel_appointment_route(appt_id):
    cancel_appointment(appt_id)
    flash("Appointment cancelled.", "warning")
    return redirect(url_for("view_appointments_route"))
