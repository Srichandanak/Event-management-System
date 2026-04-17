# 🎟️ Event Management System

A full-stack web application for managing events, ticket bookings, and payments — built with **Flask**, **MySQL (Aiven)**, and **Razorpay**.

---

## 📌 Overview

The Event Management System allows users to register for events, book tickets, and complete payments through a secure Razorpay payment gateway. Admins can manage events, send notifications to users, and oversee customer data through a dedicated control room.

---

## ✨ Features

- 🔐 **User Authentication** — Register, login, logout with role-based access (Admin / User)
- 📅 **Event Management** — Create, view, and manage events with full details
- 🎫 **Ticket Booking** — Browse events and book tickets with ease
- 💳 **Razorpay Payment Gateway** — Secure payments with HMAC-SHA256 signature verification
- 🔔 **Notifications** — Admins can send event reminders and appointment alerts to users
- 📧 **Email OTP** — Forgot password flow with OTP verification via Gmail SMTP
- 🏛️ **Hall Management** — Configure venue, attendees, food, AV, and parking requirements
- 🧑‍💼 **Admin Control Room** — View customers, halls, and send manual reminders
- 📊 **Transaction Logging** — All successful payments are stored in the database

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Database | MySQL (hosted on Aiven Cloud) |
| ORM / Driver | `mysql-connector-python` |
| Payment Gateway | Razorpay |
| Email | Flask-Mail (Gmail SMTP) |
| Auth Tokens | itsdangerous (URLSafeTimedSerializer) |
| Environment | python-dotenv |
| Deployment | Render |

---

## 📁 Project Structure

```
project/
├── app.py                  # Main Flask application
├── .env                    # Environment variables (not committed)
├── .env.example            # Template for environment setup
├── requirements.txt        # Python dependencies
├── templates/              # Jinja2 HTML templates
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── user_dashboard.html
│   ├── admin_dashboard.html
│   ├── event_details.html
│   ├── event_handling.html
│   ├── ticket_booking1.html
│   ├── payment.html
│   ├── payment_success.html
│   ├── payment_failed.html
│   ├── notifications.html
│   ├── customers.html
│   ├── halls.html
│   ├── controlroom.html
│   ├── forgot_password.html
│   ├── verify_otp.html
│   └── reset_password.html
└── static/                 # CSS, JS, images
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/Srichandanak/Event-management-System.git
cd Event-management-System/project
```

### 2. Create a virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

```env
# Database (Aiven MySQL)
DB_HOST=your-aiven-host.aivencloud.com
DB_PORT=24928
DB_USER=avnadmin
DB_PASSWORD=your_db_password
DB_NAME=event_management

# Razorpay
RAZORPAY_KEY_ID=your_razorpay_key_id
RAZORPAY_KEY_SECRET=your_razorpay_key_secret

# Flask
SECRET_KEY=your_flask_secret_key
FLASK_ENV=development

# Gmail SMTP
MAIL_USERNAME=your_email@gmail.com
MAIL_PASSWORD=your_gmail_app_password
```

> ⚠️ **Never commit your `.env` file.** It is listed in `.gitignore`.

### 5. Run the application

```bash
python app.py
```

Visit `http://localhost:5000` in your browser.

---

## 🔑 Environment Variables Reference

| Variable | Description |
|---|---|
| `DB_HOST` | Aiven MySQL host URL |
| `DB_PORT` | Aiven MySQL port |
| `DB_USER` | Database username |
| `DB_PASSWORD` | Database password |
| `DB_NAME` | Database name |
| `RAZORPAY_KEY_ID` | Razorpay API Key ID |
| `RAZORPAY_KEY_SECRET` | Razorpay API Key Secret |
| `SECRET_KEY` | Flask session secret key |
| `MAIL_USERNAME` | Gmail address for sending emails |
| `MAIL_PASSWORD` | Gmail App Password (not your login password) |

---

## 💳 Payment Flow

```
User selects event → Enters amount → Razorpay order created (server-side)
        ↓
Razorpay JS modal opens → User completes payment
        ↓
POST /payment_success → HMAC-SHA256 signature verified
        ↓
Transaction saved to DB → Success page shown
```

---

## 🗄️ Database Schema (Key Tables)

| Table | Description |
|---|---|
| `users` | Registered users with roles (admin/user) |
| `events` | Event details including organizer, location, time |
| `customers` | Customer records linked to users and events |
| `halls` | Venue/hall booking configurations |
| `notifications` | Admin-to-user notifications |
| `transactions` | Razorpay payment transaction logs |

---

## 🚀 Deployment (Render)

1. Push your code to GitHub (ensure `.env` is in `.gitignore`)
2. Create a new **Web Service** on [Render](https://render.com)
3. Connect your GitHub repository
4. Set **Build Command**: `pip install -r requirements.txt`
5. Set **Start Command**: `python app.py`
6. Add all environment variables from `.env` in Render's **Environment** tab
7. Deploy 🎉

---

## 🔒 Security Notes

- All secrets are stored in environment variables — never hardcoded
- Razorpay payments verified using **HMAC-SHA256** signature
- Passwords are stored as-is currently — consider adding **bcrypt** hashing for production
- OTP-based password reset with session-stored tokens
- `.env` is excluded from version control via `.gitignore`

---

## 📄 .env.example

```env
DB_HOST=
DB_PORT=
DB_USER=
DB_PASSWORD=
DB_NAME=

RAZORPAY_KEY_ID=
RAZORPAY_KEY_SECRET=

SECRET_KEY=

MAIL_USERNAME=
MAIL_PASSWORD=
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "feat: add your feature"`
4. Push to your branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 👨‍💻 Author

**Srichandanak**  
[GitHub](https://github.com/Srichandanak) · Built with Flask & ☕

---

## 📝 License

This project is for educational and portfolio purposes.
