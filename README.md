# Expense Tracker

A production-ready Expense Tracker with Analytics web application built using Django, Bootstrap 5, and Chart.js.

## Features
- **User Authentication**: Secure registration and login workflow.
- **Expense Management**: Add, edit, delete, and list expenses with pagination and filtering by category and date.
- **Analytics Dashboard**: View an overview of current month expenses, total budget usage, and visual trend analysis for the past 6 months using Chart.js.
- **Clean UI**: Beautiful and responsive design crafted with Bootstrap 5.

## Tech Stack
- Backend: Python, Django
- Database: SQLite (local development), configurable to PostgreSQL (production) via `.env`.
- Frontend: HTML/CSS, Bootstrap 5, Chart.js

## Project Overview

### Architecture Explanation
- **base**: Serves the main pages like the Dashboard and base routing.
- **accounts**: Handles everything related to authentication (`login`, `register`, `logout`).
- **expenses**: Contains the models (`Category`, `Expense`, `Budget`) and CRUD logic.

### Request-Response Lifecycle
1. User requests a page (e.g. `/expenses/add/`).
2. The `urls.py` in the main app routes this request to the `expenses` app.
3. The view in `expenses/views.py` processes the request using forms (`ExpenseForm`), interacting with the DB models.
4. Business logic runs, validation succeeds, and context variables are passed to the template (`expenses/expense_form.html`).
5. A combined HTML page is sent back as the HTTP response.

## Setup Instructions

### Local Development Setup

1. **Clone the repository and enter the directory**
   ```bash
   cd expense_tracker
   ```

2. **Set up virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**
   The project requires a `.env` file in the base directory with the following values:
   ```env
   SECRET_KEY=your_secret_key_here
   DEBUG=True
   ALLOWED_HOSTS=127.0.0.1,localhost
   ```

5. **Apply Migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create Superuser (Optional)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the local server**
   ```bash
   python manage.py runserver
   ```
   Access the server at `http://127.0.0.1:8000`.

### Production Deployment Steps (PostgreSQL & Gunicorn)
1. Set `DEBUG=False` in `.env`.
2. Configure your `DATABASE_URL` in `.env` connecting to your Postgres instance (e.g., AWS RDS, Heroku, Render).
   ```env
   DATABASE_URL=postgres://user:password@host:port/dbname
   ```
3. Run `python manage.py collectstatic` to bundle all static assets into `staticfiles/`.
4. The project is configured to use `whitenoise` to safely serve static files in production.
5. Deploy using `gunicorn`:
   ```bash
   gunicorn expense_tracker.wsgi:application --bind 0.0.0.0:8000
   ```
