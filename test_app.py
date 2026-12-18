import pytest
from app import app
from login import _users


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    _users.clear()

    with app.test_client() as client:
        yield client


# ---------------- HOME TEST ----------------

def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Quiz Management System API" in response.data


# ---------------- LOGIN TESTS ----------------

def test_register_and_login(client):
    response = client.post(
        "/auth/register",
        json={"username": "student1", "password": "pass123"}
    )

    assert response.status_code == 201

    response = client.post(
        "/auth/login",
        json={"username": "student1", "password": "pass123"}
    )

    assert response.status_code == 200


def test_login_invalid_password(client):
    client.post(
        "/auth/register",
        json={"username": "student1", "password": "pass123"}
    )

    response = client.post(
        "/auth/login",
        json={"username": "student1", "password": "wrong"}
    )

    assert response.status_code == 401


# ---------------- QUIZ TESTS ----------------

def test_list_quizzes(client):
    response = client.get("/quiz/", follow_redirects=True)

    assert response.status_code == 200

    data = response.get_json()

    assert data is not None
    assert len(data["quizzes"]) >= 1


def test_quiz_not_found(client):
    response = client.get("/quiz/999", follow_redirects=True)

    assert response.status_code == 404


# ---------------- RESULT TESTS ----------------

def test_result(client):
    response = client.post(
        "/result",
        json={
            "answers": ["A", "B", "C"],
            "correct_answers": ["A", "C", "C"]
        }
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["score"] == 2
    assert data["total"] == 3


def test_result_invalid_payload(client):
    response = client.post(
        "/result",
        json={"answers": ["A"]}
    )

    assert response.status_code == 400