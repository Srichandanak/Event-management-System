from flask import Flask, render_template, request, flash, session, redirect, url_for
from flask_mail import Mail, Message
from itsdangerous import URLSafeTimedSerializer
import random
import datetime
import requests
import uuid
import pymysql
pymysql.install_as_MySQLdb()
import os
import logging
import razorpay
import hmac
import hashlib
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "fallback-secret")

# ── Database ──────────────────────────────────────────────────────────────────
def create_connection():
    try:
        connection = mysql.connector.connect(
            host=os.environ.get("DB_HOST"),
            port=int(os.environ.get("DB_PORT", 3306)),
            user=os.environ.get("DB_USER"),
            password=os.environ.get("DB_PASSWORD"),
            database=os.environ.get("DB_NAME")
        )
        return connection
    except Exception as e:
        print("Database connection error:", e)
        return None

# ── Mail Config ───────────────────────────────────────────────────────────────
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = os.environ.get("MAIL_USERNAME")
app.config['MAIL_PASSWORD'] = os.environ.get("MAIL_PASSWORD")
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True

mail = Mail(app)
s = URLSafeTimedSerializer(os.environ.get("SECRET_KEY", "fallback-secret"))

# ── Home / About ──────────────────────────────────────────────────────────────
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

# ── Register ──────────────────────────────────────────────────────────────────
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        mobile   = request.form['mobile']
        dob      = request.form['dob']
        email    = request.form['email']
        city     = request.form['city']
        state    = request.form['state']
        role     = request.form['role']

        connection = create_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)
                cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
                if cursor.fetchone():
                    flash("Username already exists.", "error")
                    return redirect(url_for('register'))

                cursor.execute(
                    """INSERT INTO users (username, password, mobile, dob, email, city, state, role)
                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""",
                    (username, password, mobile, dob, email, city, state, role)
                )
                connection.commit()

                cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
                user_id = cursor.fetchone()['id']

                cursor.execute(
                    """INSERT INTO customers (name, email, user_id) VALUES (%s, %s, %s)
                       ON DUPLICATE KEY UPDATE user_id=%s""",
                    (username, email, user_id, user_id)
                )
                cursor.execute(
                    """INSERT INTO events (organizer_name, user_id) VALUES (%s, %s)
                       ON DUPLICATE KEY UPDATE user_id=%s""",
                    (username, user_id, user_id)
                )
                connection.commit()
                flash("Registration successful! Please log in.", "success")
                return redirect(url_for('login'))

            except Exception as e:
                flash(f"An error occurred: {str(e)}", "error")
            finally:
                cursor.close()
                connection.close()

    return render_template('register.html')

# ── Login ─────────────────────────────────────────────────────────────────────
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        connection = create_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)
                cursor.execute(
                    "SELECT * FROM users WHERE username = %s AND password = %s",
                    (username, password)
                )
                user = cursor.fetchone()

                if user:
                    session['username'] = user['username']
                    session['role']     = user['role']
                    flash("Login successful!", "success")
                    return redirect(url_for('admin_dashboard') if user['role'] == 'admin' else url_for('user_dashboard'))

                flash("Invalid username or password.", "error")

            except Exception as e:
                flash(f"An error occurred: {str(e)}", "error")
            finally:
                cursor.close()
                connection.close()

    return render_template('login.html')

# ── Dashboards ────────────────────────────────────────────────────────────────
@app.route('/user-dashboard')
def user_dashboard():
    return render_template('user_dashboard.html')

@app.route('/admin_dashboard')
def admin_dashboard():
    return render_template('admin_dashboard.html')

# ── Event Handling ────────────────────────────────────────────────────────────
@app.route('/event-handling')
def event_handling():
    if 'username' not in session:
        flash("You are not authorized to access this page.", "error")
        return redirect(url_for('login'))

    connection = create_connection()
    events_data = []
    if connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM events")
        events_data = cursor.fetchall()
        cursor.close()
        connection.close()

    return render_template('event_handling.html', events=events_data)

# ── Customers ─────────────────────────────────────────────────────────────────
@app.route('/customers', methods=['GET', 'POST'])
def customers():
    if request.method == 'POST':
        name    = request.form['name']
        email   = request.form['email']
        phone   = request.form['phone']
        address = request.form['address']

        connection = create_connection()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute(
                    "INSERT INTO customers (name, email, phone, address) VALUES (%s,%s,%s,%s)",
                    (name, email, phone, address)
                )
                connection.commit()
                flash("Customer added successfully!", "success")
            except Exception as e:
                flash(f"An error occurred: {str(e)}", "error")
            finally:
                cursor.close()
                connection.close()

    customers_data = []
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM customers")
            customers_data = cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    return render_template('customers.html', customers=customers_data)

# ── Event Details ─────────────────────────────────────────────────────────────
@app.route('/event_details', methods=['GET', 'POST'])
def event_details():
    if request.method == 'POST':
        fields = ['event_name', 'organizer_name', 'address', 'event_description',
                  'location', 'start_time', 'end_time', 'event_type']
        data = {f: request.form.get(f) for f in fields}

        if not all(data.values()):
            flash("All fields are required.", "error")
            return render_template('event_details.html')

        connection = create_connection()
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)
                cursor.execute(
                    """INSERT INTO events (event_name, organizer_name, address, event_description,
                       location, start_time, end_time, event_type)
                       VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
                    tuple(data.values())
                )
                connection.commit()
                event_id = cursor.lastrowid

                cursor.execute("SELECT id FROM users WHERE username=%s", (data['organizer_name'],))
                user_row = cursor.fetchone()

                if user_row:
                    user_id = user_row['id']
                    cursor.execute("SELECT email FROM users WHERE username=%s", (session['username'],))
                    email_row = cursor.fetchone()

                    if email_row:
                        cursor.execute(
                            """INSERT INTO customers (name,email,event_id,user_id) VALUES (%s,%s,%s,%s)
                               ON DUPLICATE KEY UPDATE name=%s, email=%s, event_id=%s, user_id=%s""",
                            (session['username'], email_row['email'], event_id, user_id,
                             session['username'], email_row['email'], event_id, user_id)
                        )
                        connection.commit()

                    flash("Event registered successfully!", "success")
                    return redirect(url_for('ticket_booking1'))
                else:
                    flash("Organizer not found.", "error")

            except Exception as e:
                flash(f"An error occurred: {str(e)}", "error")
            finally:
                cursor.close()
                connection.close()

    return render_template('event_details.html')

# ── Control Room ──────────────────────────────────────────────────────────────
@app.route('/control-room')
def controlroom():
    connection = create_connection()
    cur = connection.cursor(dictionary=True)
    cur.execute("SELECT * FROM customers")
    customers = cur.fetchall()
    cur.execute("SELECT * FROM halls")
    halls = cur.fetchall()
    cur.close()
    connection.close()
    return render_template('controlroom.html', customers=customers, halls=halls)

# ── Send Reminder ─────────────────────────────────────────────────────────────
@app.route('/send-reminder', methods=['POST'])
def send_reminder():
    try:
        customer_id = request.form.get('id')
        message     = request.form.get('message')

        if not customer_id or not message:
            flash("Customer ID and message are required.", "error")
            return redirect(url_for('controlroom'))

        try:
            customer_id = int(customer_id)
            if customer_id <= 0:
                raise ValueError("Customer ID must be a positive integer.")
        except ValueError as ve:
            flash(str(ve), "error")
            return redirect(url_for('controlroom'))

        with create_connection() as connection:
            if not connection:
                flash("Database connection failed.", "error")
                return redirect(url_for('controlroom'))

            with connection.cursor() as cursor:
                cursor.execute("SELECT user_id, event_id FROM customers WHERE id = %s", (customer_id,))
                customer_data = cursor.fetchone()

                if not customer_data:
                    flash(f"Customer '{customer_id}' not found.", "error")
                    return redirect(url_for('controlroom'))

                user_id, event_id = customer_data

                if event_id is None:
                    flash(f"No associated event found for customer '{customer_id}'.", "error")
                    return redirect(url_for('controlroom'))

                cursor.execute(
                    """INSERT INTO notifications(user_id, event_id, message, timestamp)
                       VALUES (%s, %s, %s, %s)""",
                    (user_id, event_id, message, datetime.datetime.now())
                )
            connection.commit()
            flash("Notification sent successfully!", "success")

    except Exception as e:
        logging.error(f"Error sending notification: {e}")
        flash(f"Error sending notification: {str(e)}", "error")

    return redirect(url_for('controlroom'))

# ── Send Notification ─────────────────────────────────────────────────────────
@app.route('/send_notification/<string:event_name>', methods=['POST'])
def send_notification(event_name):
    connection = create_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        try:
            target_username = request.form.get('username')
            if not target_username:
                flash("Recipient username is required.", "error")
                return redirect(url_for('admin_dashboard'))

            cursor.execute("SELECT id FROM users WHERE username = %s", (target_username,))
            recipient_user = cursor.fetchone()
            if not recipient_user:
                flash(f"User '{target_username}' not found.", "error")
                return redirect(url_for('admin_dashboard'))

            cursor.execute("SELECT id FROM events WHERE event_name = %s", (event_name,))
            event = cursor.fetchone()
            if not event:
                flash(f"Event '{event_name}' not found.", "error")
                return redirect(url_for('admin_dashboard'))

            message = (f"Dear {target_username}, Subject: Setting an Appointment - "
                       f"I kindly request you to contact 1234567891 by 5:00 PM tomorrow "
                       f"to discuss regarding {event_name}. Thank you for your co-operation!")

            cursor.execute(
                "INSERT INTO notifications (user_id, message, event_id) VALUES (%s, %s, %s)",
                (recipient_user['id'], message, event['id'])
            )
            cursor.execute(
                "UPDATE events SET status = 'Confirmed' WHERE id = %s", (event['id'],)
            )
            connection.commit()
            flash(f"Notification sent to {target_username} for Event: {event_name}.", "success")

        except Exception as e:
            app.logger.error(f"Error in send_notification: {e}")
            flash(f"An error occurred: {e}", "error")
        finally:
            cursor.close()
            connection.close()

    return redirect(url_for('admin_dashboard'))

# ── Notifications ─────────────────────────────────────────────────────────────
@app.route('/notifications', endpoint='notifications')
def notifications():
    if 'username' not in session or session.get('username') == 'admin':
        flash("You are not authorized to access this page.", "error")
        return redirect(url_for('login'))

    connection = create_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT id FROM users WHERE username = %s", (session['username'],))
        user = cursor.fetchone()

        if not user:
            flash("User not found.", "error")
            return redirect(url_for('login'))

        cursor.execute("""
            SELECT n.message, e.event_name, n.timestamp,
                   n.notification_type, n.is_read, n.acknowledged
            FROM notifications n
            JOIN events e ON n.event_id = e.id
            WHERE n.user_id = %s
            ORDER BY n.timestamp DESC
        """, (user['id'],))
        notifs = cursor.fetchall()
        return render_template('notifications.html', notifications=notifs)

    except Exception as e:
        flash(f"An error occurred: {e}", "error")
    finally:
        if cursor:  cursor.close()
        if connection: connection.close()

    return render_template('notifications.html', notifications=[])

# ── Email ─────────────────────────────────────────────────────────────────────
@app.route('/send-email', methods=['POST'])
def send_email():
    subject   = request.form.get('subject')
    recipient = request.form.get('recipient')
    body      = request.form.get('body')

    if not (subject and recipient and body):
        return "Invalid request. Please provide subject, recipient, and body parameters."

    msg = Message(subject=subject, sender=app.config['MAIL_USERNAME'], recipients=[recipient])
    msg.body = body
    try:
        mail.send(msg)
        return "Email sent successfully!"
    except Exception as e:
        return f"Failed to send email: {str(e)}"

# ── Logout ────────────────────────────────────────────────────────────────────
@app.route('/logout')
def logout():
    session.pop('username', None)
    flash("You have been logged out.", "success")
    return redirect(url_for('login'))

# ── Forgot / Reset Password ───────────────────────────────────────────────────
@app.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        email = request.form.get('email')
        connection = create_connection()
        if connection:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
            user = cursor.fetchone()

            if user:
                otp = random.randint(100000, 999999)
                session['otp']       = otp
                session['otp_email'] = email
                msg = Message('Password Reset Request',
                              sender=app.config['MAIL_USERNAME'],
                              recipients=[email])
                msg.body = f'Your OTP for password reset is {otp}'
                mail.send(msg)
                flash('Check your email for the OTP to reset your password.', 'info')
                return redirect(url_for('verify_otp'))
            else:
                flash('Email not found.', 'error')

            cursor.close()
            connection.close()

    return render_template('forgot_password.html')

@app.route('/verify-otp', methods=['GET', 'POST'])
def verify_otp():
    if request.method == 'POST':
        entered_otp = request.form.get('otp')
        if entered_otp and int(entered_otp) == session.get('otp'):
            return redirect(url_for('reset_password'))
        flash('Invalid OTP. Please try again.', 'error')
    return render_template('verify_otp.html')

@app.route('/reset-password', methods=['GET', 'POST'])
def reset_password():
    if request.method == 'POST':
        new_password = request.form.get('new_password')
        email        = session.get('otp_email')
        connection   = create_connection()
        if connection:
            cursor = connection.cursor()
            cursor.execute("UPDATE users SET password = %s WHERE email = %s", (new_password, email))
            connection.commit()
            cursor.close()
            connection.close()
            flash('Your password has been updated!', 'success')
            return redirect(url_for('login'))
    return render_template('reset_password.html')

# ── Halls ─────────────────────────────────────────────────────────────────────
@app.route('/halls', methods=['GET', 'POST'])
def halls():
    if request.method == 'POST':
        hall      = request.form.get('hall')
        attendees = request.form.get('attendees')
        food      = request.form.get('food')
        tech      = request.form.getlist('tech[]')
        setup     = request.form.getlist('setup[]')
        av        = request.form.getlist('av[]')
        parking   = request.form.get('parking')
        artistic  = request.form.get('artistic')

        if not hall or not attendees or not food:
            flash("Please fill in all required fields.", "error")
            return redirect(url_for('halls'))

        connection = create_connection()
        if connection:
            cursor = connection.cursor()
            cursor.execute(
                """INSERT INTO halls (hall, attendees, food, tech, setup, av, parking, artistic, created_at)
                   VALUES (%s,%s,%s,%s,%s,%s,%s,%s,NOW())""",
                (hall, attendees, food, ','.join(tech), ','.join(setup), ','.join(av), parking, artistic)
            )
            connection.commit()
            cursor.close()
            connection.close()
            flash("Ticket booked successfully!", "success")
            return redirect(url_for('user_dashboard'))

    return render_template('halls.html')

# ── Ticket Booking ────────────────────────────────────────────────────────────
@app.route('/ticket_booking1')
def ticket_booking1():
    connection  = create_connection()
    events_data = []
    if connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM events")
        events_data = cursor.fetchall()
        cursor.close()
        connection.close()
    return render_template('ticket_booking1.html', events=events_data)

@app.route('/ticket_booking', methods=['POST'])
def ticket_booking():
    event_id = request.form.get('event_id')
    amount   = request.form.get('amount')

    if not event_id or not amount:
        flash("Missing event or amount.", "error")
        return redirect(url_for('ticket_booking1'))

    try:
        amount_float = float(amount)
        if amount_float <= 0:
            raise ValueError("Amount must be positive")
    except ValueError:
        flash("Invalid amount entered.", "error")
        return redirect(url_for('ticket_booking1'))

    try:
        key_id     = os.environ.get("RAZORPAY_KEY_ID")
        key_secret = os.environ.get("RAZORPAY_KEY_SECRET")

        if not key_id or not key_secret:
            raise Exception("Razorpay keys are missing")

        client = razorpay.Client(auth=(key_id, key_secret))
        order  = client.order.create({
            "amount":          int(amount_float * 100),
            "currency":        "INR",
            "payment_capture": 1,
            "notes":           {"event_id": event_id}
        })

        return render_template(
            'payment.html',
            order_id = order['id'],
            amount   = amount_float,
            key_id   = key_id,
            event_id = event_id,
        )

    except Exception as e:
        print("RAZORPAY ERROR:", e)
        flash(f"Payment initiation failed: {e}", "error")
        return redirect(url_for('ticket_booking1'))

# ── Payment Success ───────────────────────────────────────────────────────────
@app.route('/payment_success', methods=['POST'])
def payment_success():
    payment_id = request.form.get('razorpay_payment_id', '')
    order_id   = request.form.get('razorpay_order_id', '')
    signature  = request.form.get('razorpay_signature', '')
    amount     = request.form.get('amount', '')

    key_secret = os.environ.get("RAZORPAY_KEY_SECRET", '').encode()
    msg        = f"{order_id}|{payment_id}".encode()
    expected   = hmac.new(key_secret, msg, hashlib.sha256).hexdigest()

    if not hmac.compare_digest(expected, signature):
        flash("Payment verification failed. Contact support.", "error")
        return redirect(url_for('payment_failed'))

    try:
        connection = create_connection()
        if connection:
            cursor = connection.cursor()
            cursor.execute(
                """INSERT INTO transactions (payment_id, order_id, amount, status, created_at)
                   VALUES (%s, %s, %s, 'success', NOW())""",
                (payment_id, order_id, float(amount) if amount else 0)
            )
            connection.commit()
            cursor.close()
            connection.close()
    except Exception as e:
        app.logger.error(f"DB error saving transaction: {e}")

    return render_template('payment_success.html',
                           payment_id=payment_id, order_id=order_id, amount=amount)

# ── Payment Failed ────────────────────────────────────────────────────────────
@app.route('/payment_failed')
def payment_failed():
    error = request.args.get('error', 'The payment could not be completed.')
    return render_template('payment_failed.html', error=error)

# ── Run ───────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)