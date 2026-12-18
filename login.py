from flask import Blueprint, jsonify, request

login_bp = Blueprint("login", __name__)
# Demo-only in-memory store. Replace with a database and password hashing for production.
_users = {}

@login_bp.post("/register")
def register():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    password = data.get("password") or ""
    if not username or not password:
        return jsonify({"error": "Username and password are required"}), 400
    if username in _users:
        return jsonify({"error": "Username already exists"}), 409
    _users[username] = password
    return jsonify({"message": "Registration successful", "username": username}), 201

@login_bp.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    password = data.get("password") or ""
    if _users.get(username) != password:
        return jsonify({"error": "Invalid username or password"}), 401
    return jsonify({"message": "Login successful", "username": username}), 200

@login_bp.post("/logout")
def logout():
    return jsonify({"message": "Logout successful"}), 200
