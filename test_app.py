import pytest
from app import app
from login import _users

@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    _users.clear()
    with app.test_client() as client:
        yield client

def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Quiz Management System API" in response.data

def test_register_and_login(client):
    response = client.post("/auth/register", json={"username": "student1", "password": "pass123"})
    assert response.status_code == 201
    response = client.post("/auth/login", json={"username": "student1", "password": "pass123"})
    assert response.status_code == 200

def test_login_invalid_password(client):
    client.post("/auth/register", json={"username": "student1", "password": "pass123"})
    response = client.post("/auth/login", json={"username": "student1", "password": "wrong"})
    assert response.status_code == 401

def test_list_quizzes(client):
    response = client.get("/quiz")
    assert response.status_code == 200
    assert len(response.get_json()["quizzes"]) >= 1

def test_quiz_not_found(client):
    assert client.get("/quiz/999").status_code == 404

def test_result(client):
    response = client.post("/result", json={
        "answers": ["A", "B", "C"],
        "correct_answers": ["A", "C", "C"]
    })
    assert response.status_code == 200
    assert response.get_json()["score"] == 2
    assert response.get_json()["total"] == 3

def test_result_invalid_payload(client):
    response = client.post("/result", json={"answers": ["A"]})
    assert response.status_code == 400
