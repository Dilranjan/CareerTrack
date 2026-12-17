# CareerTrack – Job & Internship Application Manager

Responsive capstone project built with Python, FastAPI, SQLAlchemy, Jinja2, HTML and CSS.

## Features
- Add company, role, location, job type, application date, link and notes.
- Track status: Saved, Applied, Assessment, Interview, Offer or Rejected.
- Update status, delete records and search the list.
- Dashboard with total and status-wise counts.
- Health endpoint at `/health`.
- SQLite by default; optional MySQL using `DATABASE_URL`.

## Run
1. Install Python 3.10+.
2. `pip install -r requirements.txt`
3. `uvicorn app.main:app --reload`
4. Open `http://127.0.0.1:8000`.

Run tests with `pytest -q`. Tests are included but are not claimed as passed until executed.

For MySQL, set `DATABASE_URL` to `mysql+pymysql://username:password@localhost:3306/careertrack`. Never upload real `.env` credentials.

## Structure
`app/` contains routes, database model, templates and CSS. `tests/` contains health and dashboard tests. `PROJECT_PLAN.md` and `TESTING_GUIDE.md` describe planning and verification.
