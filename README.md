# Django Student Registration Project

A beginner-friendly Django website with five pages: Home, Register, Student List, About, and Contact. It uses a shared navigation template, common CSS, and SQLite database.

## Setup

```bash
python -m venv venv
# Windows: venv\\Scripts\\activate
# macOS/Linux: source venv/bin/activate
pip install django
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Pages
- Home
- Student Registration
- Registered Students
- About
- Contact

## Note
This is a learning/demo project. Use appropriate access controls before deploying student data publicly.
