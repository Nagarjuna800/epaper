@echo off
echo Setting up Django E-Paper Project...
echo.

cd /d d:\project

echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo.
echo Checking Django setup...
python manage.py check

echo.
echo Creating migrations...
python manage.py makemigrations epaper

echo.
echo Applying migrations...
python manage.py migrate

echo.
echo Creating superuser (optional)...
python manage.py createsuperuser --noinput --username admin --email admin@example.com || echo Superuser creation skipped

echo.
echo Collecting static files...
python manage.py collectstatic --noinput

echo.
echo Setup complete! Starting development server...
echo Visit: http://127.0.0.1:8000
echo Admin: http://127.0.0.1:8000/admin
echo.
python manage.py runserver

pause
