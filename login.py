from flask import Blueprint, jsonify, request, session
from werkzeug.security import generate_password_hash, check_password_hash

login_bp = Blueprint("login", __name__)


_users = {}


@login_bp.post("/register")
def register():
    data = request.get_json(silent=True) or {}

    username = (data.get("username") or "").strip()
    password = data.get("password") or ""

    if not username or not password:
        return jsonify({
            "error": "Username and password are required"
        }), 400

    if username in _users:
        return jsonify({
            "error": "Username already exists"
        }), 409

    # Store a securely hashed password, never the original password.
    _users[username] = generate_password_hash(password)

    return jsonify({
        "message": "Registration successful",
        "username": username
    }), 201


@login_bp.post("/login")
def login():
    data = request.get_json(silent=True) or {}

    username = (data.get("username") or "").strip()
    password = data.get("password") or ""

    stored_hash = _users.get(username)

    if not stored_hash or not check_password_hash(stored_hash, password):
        return jsonify({
            "error": "Invalid username or password"
        }), 401

    # Create a user session after successful authentication.
    session.clear()
    session["username"] = username

    return jsonify({
        "message": "Login successful",
        "username": username
    }), 200


@login_bp.post("/logout")
def logout():
    session.clear()

    return jsonify({
        "message": "Logout successful"
    }), 200