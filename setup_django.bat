@echo off
cd /d d:\project
D:\project\.venv\Scripts\python.exe manage.py makemigrations epaper
D:\project\.venv\Scripts\python.exe manage.py migrate
D:\project\.venv\Scripts\python.exe manage.py collectstatic --noinput
D:\project\.venv\Scripts\python.exe manage.py createsuperuser
pause
