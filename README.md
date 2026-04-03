# 🏥 Doctor Appointment System

A simple and realistic **Doctor Appointment Booking Web Application** built using **Flask, MongoDB, HTML, CSS**.

---

## 🚀 Features

* 👤 User Registration & Login
* 🩺 View Available Doctors
* 📅 Book Appointment (Date + Time)
* ⏰ Time Slot Selection
* ❌ Delete Appointment
* 📊 Dashboard with Appointments
* 🟢 Appointment Status (Confirmed)

---

## 🛠️ Tech Stack

* **Frontend:** HTML, CSS
* **Backend:** Python (Flask)
* **Database:** MongoDB (Atlas / Local)
* **Tools:** VS Code, GitHub

---

## 📂 Project Structure

doctor/
│── static/
│   ├── style.css
│   ├── script.js
│
│── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│
│── app.py
│── requirements.txt
│── README.md

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/doctor-appointment-system.git
cd doctor-appointment-system
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Setup MongoDB

#### 👉 Option A: MongoDB Atlas

* Create cluster on MongoDB Atlas
* Add IP: `0.0.0.0/0`
* Get connection string

Update in `app.py`:

```python
MongoClient("your_mongodb_connection_string")
```

#### 👉 Option B: Local MongoDB

```python
MongoClient("mongodb://localhost:27017/")
```

---

### 5️⃣ Run Project

```bash
python app.py
```

Open in browser:

```plaintext
http://127.0.0.1:5000
```

---

## 🧪 Add Sample Doctors

Run this once in browser:

```plaintext
http://127.0.0.1:5000/add-doctors
```

---

## 📸 Screenshots

* Login Page
* Dashboard
* Appointment Booking
* MongoDB
<img width="1920" height="1080" alt="Screenshot 2026-04-03 081659" src="https://github.com/user-attachments/assets/a61b02d1-3c80-4098-a2fc-f7d9491a2e90" />
<img width="1920" height="1080" alt="Screenshot 2026-04-03 081715" src="https://github.com/user-attachments/assets/2ca6be1f-2532-4be0-8b1d-6e60fc37797e" />
<img width="1920" height="1080" alt="Screenshot 2026-04-03 081727" src="https://github.com/user-attachments/assets/af318ea2-bff9-44aa-988c-b45b2692fd48" />
<img width="1920" height="1080" alt="Screenshot 2026-04-03 081801" src="https://github.com/user-attachments/assets/92c775dd-9276-455b-aaef-762b31964ef9" />
<img width="1920" height="1080" alt="Screenshot 2026-04-03 075330" src="https://github.com/user-attachments/assets/2754a8eb-f4cc-4941-9ee8-11122485853d" />


---

## 🔥 Future Improvements

* 🔐 Secure Authentication
* 📱 Mobile Responsive UI
* 📧 Email Notifications
* 🤖 AI-based Doctor Suggestion
* ⭐ Doctor Ratings & Reviews

---

## 🙌 Author

**Riya Patel**
Artificial Intelligence & Data Science Student

---

## ⭐ Support

If you like this project:
👉 Give it a ⭐ on GitHub
👉 Share with friends

---
