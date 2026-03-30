# 🔐 SecureAuth-API (Flask)

---

## 📖 Project Overview

SecureAuth-API ek professional backend system hai jo users ki registration aur security ko handle karta hai.

Is project mein modern security standards jaise **JWT (JSON Web Tokens)** aur **Bcrypt** password hashing ka istemal kiya gaya hai taake user data hamesha mehfooz rahe.

Har modern application (Web ya Mobile) ko ek secure login system ki zaroorat hoti hai. Ye API wahi functionality provide karti hai.

Is mein **RESTful Endpoints** banaye gaye hain jinko aap kisi bhi frontend (React, Vue, Flutter) ke saath connect kar sakte hain.

---

## 🏷️ Badges

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![Framework](https://img.shields.io/badge/Framework-Flask-lightgrey.svg)
![Security](https://img.shields.io/badge/Auth-JWT--Bcrypt-brightgreen.svg)

---

## 🚀 Key Features

* 👤 **User Registration**
  New users ko database (SQLAlchemy) mein save karta hai.

* 🔐 **Secure Authentication**
  Passwords ko plain text ki jagah hashed format mein store karta hai.

* 🎟️ **Token-Based Security**
  Login hone par JWT generate karta hai jo protected routes ke liye authorize hota hai.

* 🧩 **Modular Structure**
  `models.py`, `routes.py`, aur `services.py` mein code ko clean tarike se divide kiya gaya hai.

* 🧪 **Postman Testing**
  API endpoints ko asani se test kiya ja sakta hai.

---

## 📂 Project Structure

flask_auth_api/
│
├── app.py              # Application Entry Point
├── models.py           # Database Schemas (User Model)
├── routes.py           # API Endpoints (Login/Signup)
├── services.py         # Business Logic & Helper Functions
├── requirements.txt    # Required Libraries
├── .gitignore          # Ignored files (venv, db, cache)
└── README.md           # Documentation

---

## 🛠️ Tech Stack

* Python
* Flask
* Flask-SQLAlchemy
* Flask-Bcrypt
* Flask-JWT-Extended

---

## ⚙️ Installation & Setup

### 1️⃣ Install Dependencies

pip install flask flask-sqlalchemy flask-bcrypt flask-jwt-extended

### 2️⃣ Clone Repository

git clone https://github.com/CodeWithTania/SecureAuth-API-Flask.git

### 3️⃣ Run the API

python app.py

### 4️⃣ Test API

Open Postman and hit:
http://127.0.0.1:5000/signup

---

## 📈 Roadmap

* [ ] Implement Role-Based Access Control (RBAC)
* [ ] Add Email Verification using Flask-Mail
* [ ] Integration with PostgreSQL for production

---

## 👩‍💻 Developed By

**Tania Munawar**
AI Engineering Student
Backend & Security Enthusiast

---

## ⭐ Support

Give me start ⭐ if you like my project 
