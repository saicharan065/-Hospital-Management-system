"""
main.py
-------
Entry point for the Hospital Management System.
Run this file to start the Flask web application.

Requirements:
    pip install flask pymongo

MongoDB must be running locally on port 27017.
To start MongoDB:  mongod  (or  net start MongoDB  on Windows)

Usage:
    python main.py
Then open http://127.0.0.1:5000 in your browser.
Default login → username: admin  |  password: admin123
"""

from app import app
from functions import seed_admin


if __name__ == "__main__":
    # Insert default admin credentials if the users collection is empty
    seed_admin()
    print("=" * 55)
    print("  Hospital Management System")
    print("  MongoDB Database: hospital_db")
    print("  URL : http://127.0.0.1:5000")
    print("  Login → admin / admin123")
    print("=" * 55)
    app.run(debug=True)
