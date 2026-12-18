from flask import Blueprint, jsonify

quiz_bp = Blueprint("quiz", __name__)

_QUIZZES = [
    {"id": 1, "title": "Python Basics", "questions": 5},
    {"id": 2, "title": "Web Development", "questions": 8},
]

@quiz_bp.get("")
def list_quizzes():
    return jsonify({"quizzes": _QUIZZES}), 200

@quiz_bp.get("/<int:quiz_id>")
def get_quiz(quiz_id):
    quiz = next((item for item in _QUIZZES if item["id"] == quiz_id), None)
    if quiz is None:
        return jsonify({"error": "Quiz not found"}), 404
    return jsonify(quiz), 200
