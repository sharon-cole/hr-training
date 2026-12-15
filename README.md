# TSSL HR Training Application

## Project Overview
This is a Django-based HR training application developed for learning and practising employee management, forms and server-side validation.

The application allows users to view an employee directory, add new employees, edit existing employee records and access HR information pages.

All records used in this project are fictional. This is a local learning project, not a production HR system.

## How to Run the Project

1. Open the project folder in VS Code.
2. Open the terminal.
3. Activate the virtual environment:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. Install the required packages:

   ```powershell
   pip install -r requirements.txt
   ```

5. Apply database migrations:

   ```powershell
   python manage.py migrate
   ```

6. Load the fictional training records:

   ```powershell
   python manage.py seed_training
   ```

7. Start the development server:

   ```powershell
   python manage.py runserver 127.0.0.1:8000
   ```

8. Open http://127.0.0.1:8000/ in your browser.

## Database
The project uses SQLite as its default database engine.

## Problem Fixed
The employee database table did not exist because the migrations had not been applied. I fixed this by running the Django migration command, which created the required database tables.

## Current Limitation
The application does not yet include a complete authentication and permission system for different user roles.

## Question
How can authentication and role-based permissions be added to ensure that only authorised users can create or edit employee records?

## Important Notes
- Run the application locally only.
- Use fictional training records.
- Never commit credentials, environment files or database files to GitHub.
- Refer to the weekly workbook for the exact setup and exercises.