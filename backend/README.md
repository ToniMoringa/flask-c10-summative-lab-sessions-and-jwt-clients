# Track Fitness API 🏋️‍♀️

Inclusive workout tracking backend with JWT authentication and user-owned resources. Built for the Summative Lab: Full Auth Flask Backend.

## Features
-  JWT-based authentication (stateless, secure)
-  Inclusive gender preferences (`fem`, `masc`, `non-binary`, `prefer-not-to-say`)
-  Row-level security: Users can ONLY access their own workouts
-  Paginated workout listings (`?page=1&per_page=10`)
-  Password hashing with Flask-Bcrypt
-  Faker-powered seed data for testing

## Tech Stack
- Python 3.12+ | Flask 2.2.2 | SQLAlchemy 3.0.3
- Flask-JWT-Extended 4.6.0 | Marshmallow 3.20.1
- SQLite (dev) / PostgreSQL (production)

## Setup Instructions

### 1. Clone & Install

bash
git clone https://github.com/ToniMoringa/flask-c10-summative-lab-sessions-and-jwt-clients.git
cd flask-c10-summative-lab-sessions-and-jwt-clients/backend
pipenv install

```
### 2. Environment Variables
Create `.env` file:
```env
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here
SQLALCHEMY_DATABASE_URI=sqlite:///workouts.db
FLASK_APP=app.py
```
Database Setup
```
pipenv run flask db upgrade
pipenv run python seed.py
```
Run Server
```
pipenv run python app.py
# Server runs at http://127.0.0.1:5000
```

