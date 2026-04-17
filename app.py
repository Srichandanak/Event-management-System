from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# In-memory storage for registered users (for demonstration purposes)
users = []

@app.route('/')
def home():
    return render_template('registration.html')

@app.route('/registration', methods=['POST'])
def register():
    data = request.form
    username = data.get('username')
    password = data.get('password')
    mobile = data.get('mobile')
    dob = data.get('dob')
    email = data.get('email')
    city = data.get('city')
    state = data.get('state')

    # Check if username already exists
    if any(user['username'] == username for user in users):
        return jsonify({"success": False, "message": "Username already exists"})

    # Create a new user dictionary
    new_user = {
        "username": username,
        "password": password,  # Note: In a real application, hash the password!
        "mobile": mobile,
        "dob": dob,
        "email": email,
        "city": city,
        "state": state
    }

    # Add the new user to the in-memory list
    users.append(new_user)

    return jsonify({"success": True, "message": "Registration successful!"})

if __name__ == '__main__':
    app.run(debug=True)