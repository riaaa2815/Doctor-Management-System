from flask import Flask, render_template, request, redirect, jsonify
from pymongo import MongoClient

app = Flask(__name__)

# ✅ MongoDB Atlas Connection (PUT YOUR LINK HERE)
client = MongoClient("mongodb://localhost:27017/",
    
    tlsAllowInvalidCertificates=True
)

db = client["docter"]

users = db["users"]
appointments = db["appointments"]
doctors = db["doctors"]

# ---------------- ROUTES ---------------- #

@app.route("/")
def home():
    return render_template("index.html")

# -------- REGISTER -------- #
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        users.insert_one({
            "name": request.form["name"],
            "email": request.form["email"],
            "password": request.form["password"]
        })
        return redirect("/login")
    return render_template("register.html")

# -------- LOGIN -------- #
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = users.find_one({
            "email": request.form["email"],
            "password": request.form["password"]
        })
        if user:
            return redirect("/dashboard")
        else:
            return "Invalid Login ❌"
    return render_template("login.html")

# -------- DASHBOARD -------- #
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():

    if request.method == "POST":
        doctor = request.form["doctor"]
        date = request.form["date"]
        time = request.form["time"]

        appointments.insert_one({
            "doctor": doctor,
            "date": date,
            "time": time,
            "status": "Confirmed"
        })

        return redirect("/dashboard")   # ✅ important

    all_doctors = list(doctors.find())
    all_appointments = list(appointments.find({}, {"_id": 0}))

    return render_template("dashboard.html",
                           doctors=all_doctors,
                           appointments=all_appointments)

    all_doctors = list(doctors.find())
    all_appointments = list(appointments.find({}, {"_id": 0}))

    return render_template("dashboard.html", doctors=all_doctors, appointments=all_appointments)

# -------- VIEW APPOINTMENTS -------- #
@app.route("/appointments")
def get_appointments():
    data = list(appointments.find({}, {"_id": 0}))
    return jsonify(data)
@app.route("/add-doctors")
def add_doctors():
    doctors.insert_many([
        {"name": "Dr. Sharma", "specialization": "Cardiologist"},
        {"name": "Dr. Mehta", "specialization": "Dermatologist"},
        {"name": "Dr. Patel", "specialization": "Dentist"}
    ])
    return "Doctors Added ✅"
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")
@app.route("/delete/<doctor>/<date>/<time>")
def delete(doctor, date, time):
    doctor = doctor.replace("_", " ")   # fix name

    appointments.delete_one({
        "doctor": doctor,
        "date": date,
        "time": time
    })

    return redirect("/dashboard")
# ---------------- RUN ---------------- #
if __name__ == "__main__":
    app.run(debug=True)