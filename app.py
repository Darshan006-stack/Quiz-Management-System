import os
from flask import Flask, jsonify
from login import login_bp
from quiz import quiz_bp
from result import result_bp

app = Flask(__name__)

# Use an environment variable for the secret key.
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "development-secret-key-change-before-deployment"
)

app.register_blueprint(login_bp, url_prefix="/auth")
app.register_blueprint(quiz_bp, url_prefix="/quiz")
app.register_blueprint(result_bp, url_prefix="/result")


@app.get("/")
def home():
    return jsonify({
        "message": "Quiz Management System API",
        "endpoints": [
            "/auth/register",
            "/auth/login",
            "/auth/logout",
            "/quiz",
            "/result"
        ]
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)