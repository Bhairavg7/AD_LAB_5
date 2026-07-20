from flask import Flask, jsonify, request

from auth import authenticate_user, get_current_user, login_user, logout_user

app = Flask(__name__)
app.secret_key = "super-secret-key"


@app.route("/")
def home():
    return jsonify({"message": "Backend is running"})


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    password = (data.get("password") or "").strip()

    if not username or not password:
        return jsonify({"success": False, "message": "Username and password are required"}), 400

    if authenticate_user(username, password):
        login_user(username)
        return jsonify({"success": True, "message": "Login successful", "user": username})

    return jsonify({"success": False, "message": "Invalid username or password"}), 401


@app.route("/logout", methods=["POST"])
def logout():
    logout_user()
    return jsonify({"success": True, "message": "Logged out"})


@app.route("/profile")
def profile():
    user = get_current_user()
    if not user:
        return jsonify({"success": False, "message": "Not authenticated"}), 401

    return jsonify({"success": True, "user": user})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
