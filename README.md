# Sudoku (Flask)

Simple Sudoku web app using Flask. Provides endpoints to generate puzzles and solve submitted puzzles.

Quick start (local):

1. Create a virtualenv and install dependencies:

```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

2. Run locally:

```bash
set FLASK_APP=app.py
flask run
```

Or with gunicorn for production simulation:

```bash
gunicorn app:app
```

Deploy to Render:

- Push this repository to GitHub or GitLab.
- Create a new Web Service on Render and connect your repo.
- Set the build command to `pip install -r requirements.txt` and the start command to `gunicorn app:app` (or use the included Procfile).
