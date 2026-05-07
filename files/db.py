from pymongo import MongoClient

# Connect to MongoDB (local instance)
client = MongoClient("mongodb://localhost:27017/")

# Database
db = client["hospital_db"]

# Collections
patients_col    = db["patients"]
doctors_col     = db["doctors"]
appointments_col = db["appointments"]
users_col       = db["users"]
