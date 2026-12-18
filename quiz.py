from flask import Blueprint, jsonify, request

quiz_bp = Blueprint("quiz", __name__)


# ---------------- QUIZ DATA ----------------

QUIZZES = {
    1: {
        "title": "Python Basics",
        "questions": [
            {
                "id": 1,
                "question": "Which keyword defines a function in Python?",
                "options": ["function", "def", "fun", "define"],
                "answer": "def"
            },
            {
                "id": 2,
                "question": "Which data type stores True or False?",
                "options": ["int", "str", "bool", "float"],
                "answer": "bool"
            },
            {
                "id": 3,
                "question": "Which symbol is used for comments in Python?",
                "options": ["//", "#", "/*", "--"],
                "answer": "#"
            },
            {
                "id": 4,
                "question": "Which function displays output in Python?",
                "options": ["input()", "print()", "display()", "show()"],
                "answer": "print()"
            },
            {
                "id": 5,
                "question": "Which collection stores key-value pairs?",
                "options": ["List", "Tuple", "Dictionary", "Set"],
                "answer": "Dictionary"
            }
        ]
    }
}


# ---------------- GET ALL QUIZZES ----------------

@quiz_bp.route("/", methods=["GET"])
def get_quizzes():
    result = []

    for quiz_id, quiz in QUIZZES.items():
        result.append({
            "quiz_id": quiz_id,
            "title": quiz["title"],
            "total_questions": len(quiz["questions"])
        })

    # Return quizzes inside a dictionary
    return jsonify({"quizzes": result}), 200


# ---------------- GET PARTICULAR QUIZ ----------------

@quiz_bp.route("/<int:quiz_id>", methods=["GET"])
def get_quiz(quiz_id):
    quiz = QUIZZES.get(quiz_id)

    if quiz is None:
        return jsonify({"error": "Quiz not found"}), 404

    questions = []

    for question in quiz["questions"]:
        questions.append({
            "id": question["id"],
            "question": question["question"],
            "options": question["options"]
        })

    return jsonify({
        "quiz_id": quiz_id,
        "title": quiz["title"],
        "questions": questions
    }), 200


# ---------------- SUBMIT QUIZ ANSWERS ----------------

@quiz_bp.route("/<int:quiz_id>/submit", methods=["POST"])
def submit_quiz(quiz_id):
    quiz = QUIZZES.get(quiz_id)

    if quiz is None:
        return jsonify({"error": "Quiz not found"}), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request data"}), 400

    answers = data.get("answers")

    if not isinstance(answers, dict) or not answers:
        return jsonify({"error": "Answers are required"}), 400

    valid_questions = {
        str(question["id"]): question
        for question in quiz["questions"]
    }

    for question_id, answer in answers.items():

        question = valid_questions.get(str(question_id))

        if question is None:
            return jsonify({"error": "Invalid question ID"}), 400

        if not isinstance(answer, str) or answer not in question["options"]:
            return jsonify({"error": "Invalid answer option"}), 400

    return jsonify({
        "message": "Answers submitted successfully",
        "quiz_id": quiz_id,
        "answers": answers
    }), 200


# ---------------- ANSWER KEY FOR RESULT MODULE ----------------

def get_answer_key(quiz_id):
    quiz = QUIZZES.get(quiz_id)

    if quiz is None:
        return None

    return {
        str(question["id"]): question["answer"]
        for question in quiz["questions"]
    }