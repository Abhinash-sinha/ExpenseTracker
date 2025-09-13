# Expense Tracker (Django)

## Quick start (run locally)

1. Create a virtualenv (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # mac/linux
   venv\Scripts\activate    # windows
   ```

2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```

3. Apply migrations and create superuser:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

4. Run development server:
   ```bash
   python manage.py runserver
   ```

5. Open `http://127.0.0.1:8000/` in your browser.

## Notes
- This project uses SQLite by default. To switch to PostgreSQL, update `DATABASES` in `expense_tracker/settings.py`.
- Admin site available at `/admin/` after creating superuser.
