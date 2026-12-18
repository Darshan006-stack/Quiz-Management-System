# Quiz Management System

A small Flask API project for a team-based GitHub workflow and CI/CD demonstration.

## Team branch plan

- `main` — team lead integrates and releases the project.
- `feature/login` — Member 1: registration, login and logout (`login.py`).
- `feature/quiz` — Member 2: quiz listing and lookup (`quiz.py`).
- `feature/result` — Member 3: answer validation and score calculation (`result.py`).

Each member should create their feature branch from the latest `main`, commit only their work, push the branch, and open a pull request into `main`. Do not push directly to `main`.

## Run locally (Windows PowerShell)

```powershell
cd path\to\Quiz-Management-System
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open `http://localhost:5000/`.

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## API examples

Register:
```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:5000/auth/register -ContentType "application/json" -Body '{"username":"student1","password":"pass123"}'
```

Login:
```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:5000/auth/login -ContentType "application/json" -Body '{"username":"student1","password":"pass123"}'
```

List quizzes:
```powershell
Invoke-RestMethod http://localhost:5000/quiz
```

Calculate a result:
```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:5000/result -ContentType "application/json" -Body '{"answers":["A","B","C"],"correct_answers":["A","C","C"]}'
```

## Run tests

```powershell
pytest -q
```

## Build and run with Docker

```powershell
docker build -t quiz-management-system .
docker run --rm -p 5000:5000 quiz-management-system
```

## GitHub Actions and Docker Hub

The workflow at `.github/workflows/ci-cd.yml` runs tests for pull requests to `main`. After a successful push/merge to `main`, it builds and pushes the Docker image.

In GitHub repository **Settings → Secrets and variables → Actions**, add:
- `DOCKER_USERNAME` — your Docker Hub username
- `DOCKER_PASSWORD` — Docker Hub access token (recommended, rather than account password)

Create a Docker Hub repository named `quiz-management-system`. The workflow publishes:
`YOUR-DOCKERHUB-USERNAME/quiz-management-system:latest`

## Important demo limitation

This is an educational starter project. Login users are stored in memory and passwords are not hashed; data resets when the app restarts. Do not use this implementation for real users. A production version should use a database, secure password hashing, authentication sessions/tokens, and proper authorization.
