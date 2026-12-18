from flask import Blueprint, jsonify, request

result_bp = Blueprint("result", __name__)

@result_bp.post("")
def calculate_result():
    data = request.get_json(silent=True) or {}
    answers = data.get("answers")
    correct_answers = data.get("correct_answers")
    if not isinstance(answers, list) or not isinstance(correct_answers, list):
        return jsonify({"error": "answers and correct_answers must be lists"}), 400
    if len(answers) != len(correct_answers):
        return jsonify({"error": "Both lists must have the same length"}), 400
    score = sum(1 for given, correct in zip(answers, correct_answers) if given == correct)
    total = len(correct_answers)
    percentage = round((score / total) * 100, 2) if total else 0
    return jsonify({"score": score, "total": total, "percentage": percentage}), 200
