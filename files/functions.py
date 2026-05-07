from db import patients_col, doctors_col, appointments_col, users_col
from bson.objectid import ObjectId
from datetime import datetime


# ─────────────────────────────────────────
#  AUTH
# ─────────────────────────────────────────
def check_login(username, password):
    user = users_col.find_one({"username": username, "password": password})
    return user is not None


def seed_admin():
    """Create a default admin user if none exists."""
    if users_col.count_documents({}) == 0:
        users_col.insert_one({"username": "admin", "password": "admin123"})


# ─────────────────────────────────────────
#  PATIENTS
# ─────────────────────────────────────────
def add_patient(name, age, gender, blood_group, phone, address, disease):
    patient = {
        "name":        name,
        "age":         int(age),
        "gender":      gender,
        "blood_group": blood_group,
        "phone":       phone,
        "address":     address,
        "disease":     disease,
        "added_on":    datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    result = patients_col.insert_one(patient)
    return str(result.inserted_id)


def get_all_patients():
    patients = list(patients_col.find())
    for p in patients:
        p["_id"] = str(p["_id"])
    return patients


def get_patient_by_id(patient_id):
    patient = patients_col.find_one({"_id": ObjectId(patient_id)})
    if patient:
        patient["_id"] = str(patient["_id"])
    return patient


def update_patient(patient_id, name, age, gender, blood_group, phone, address, disease):
    patients_col.update_one(
        {"_id": ObjectId(patient_id)},
        {"$set": {
            "name":        name,
            "age":         int(age),
            "gender":      gender,
            "blood_group": blood_group,
            "phone":       phone,
            "address":     address,
            "disease":     disease,
        }}
    )


def delete_patient(patient_id):
    patients_col.delete_one({"_id": ObjectId(patient_id)})


# ─────────────────────────────────────────
#  DOCTORS
# ─────────────────────────────────────────
def add_doctor(name, specialization, phone, email, experience, fee):
    doctor = {
        "name":           name,
        "specialization": specialization,
        "phone":          phone,
        "email":          email,
        "experience":     int(experience),
        "fee":            float(fee),
        "added_on":       datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    result = doctors_col.insert_one(doctor)
    return str(result.inserted_id)


def get_all_doctors():
    doctors = list(doctors_col.find())
    for d in doctors:
        d["_id"] = str(d["_id"])
    return doctors


def get_doctor_by_id(doctor_id):
    doctor = doctors_col.find_one({"_id": ObjectId(doctor_id)})
    if doctor:
        doctor["_id"] = str(doctor["_id"])
    return doctor


def delete_doctor(doctor_id):
    doctors_col.delete_one({"_id": ObjectId(doctor_id)})


# ─────────────────────────────────────────
#  APPOINTMENTS
# ─────────────────────────────────────────
def book_appointment(patient_id, doctor_id, date, time, reason):
    patient = get_patient_by_id(patient_id)
    doctor  = get_doctor_by_id(doctor_id)

    appointment = {
        "patient_id":   patient_id,
        "patient_name": patient["name"] if patient else "Unknown",
        "doctor_id":    doctor_id,
        "doctor_name":  doctor["name"] if doctor else "Unknown",
        "specialization": doctor["specialization"] if doctor else "",
        "date":         date,
        "time":         time,
        "reason":       reason,
        "status":       "Scheduled",
        "booked_on":    datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    result = appointments_col.insert_one(appointment)
    return str(result.inserted_id)


def get_all_appointments():
    appointments = list(appointments_col.find().sort("date", 1))
    for a in appointments:
        a["_id"] = str(a["_id"])
    return appointments


def cancel_appointment(appointment_id):
    appointments_col.update_one(
        {"_id": ObjectId(appointment_id)},
        {"$set": {"status": "Cancelled"}}
    )
