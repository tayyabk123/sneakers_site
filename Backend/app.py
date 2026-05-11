import sqlite3
from flask_bcrypt import Bcrypt
from flask import Flask, request, jsonify
from flask_cors import CORS
from recommender import recommend_products
from flask import session

# create Flask app
app = Flask(__name__)
app.secret_key = "secretkeysdjfgbkwjdgbjkl"  
# set up bcrypt for password hashing
bcrypt = Bcrypt(app)

# allows the frontend to talk to backend
CORS(app)

# simple route to check if backend running
@app.route('/')
def home():
    return "Tayyabs streetwear recommender backend is working"

# route that handles reccomendation logic
@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json()

    results = recommend_products(data)

    return jsonify(results)
# route that handles user registration
@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")
    hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

    if not username or not email or not password:
        return jsonify({"error": "All fields are required"}), 400

    try:
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, hashed_password)
        )

        conn.commit()
        conn.close()

        return jsonify({"message": "Registration successful"}), 201

    except sqlite3.IntegrityError:
        return jsonify({"error": "Username or email already exists"}), 400
    

# route that handles user login
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )

    user = cursor.fetchone()
    conn.close()

    if user and bcrypt.check_password_hash(user[3], password):
        session["user"] = user[1]  # username
        return jsonify({"message": "Login successful"}), 200

    return jsonify({"error": "Invalid username or password"}), 401

# route that handles user logout
@app.route("/logout", methods=["POST"])
def logout():
    session.pop("user", None)
    return jsonify({"message": "Logged out"})

# run the app
if __name__ == "__main__":
    app.run(debug=True)