#!/usr/bin/env python
"""
Setup script for Django E-Paper Project
Run this script to set up the initial database and admin user
"""

import os
import sys
import subprocess

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n{description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ {description} completed successfully")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error during {description}")
        print(f"Error: {e}")
        if e.stdout:
            print(f"Output: {e.stdout}")
        if e.stderr:
            print(f"Error output: {e.stderr}")
        return False

def main():
    """Main setup function"""
    print("=== Django E-Paper Project Setup ===")
    
    # Change to project directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Use virtual environment Python if available
    python_cmd = "python"
    venv_python = os.path.join(".venv", "Scripts", "python.exe")
    if os.path.exists(venv_python):
        python_cmd = venv_python
        print(f"Using virtual environment: {venv_python}")
    
    # Commands to run
    commands = [
        (f"{python_cmd} manage.py check", "Checking Django configuration"),
        (f"{python_cmd} manage.py makemigrations epaper", "Creating database migrations"),
        (f"{python_cmd} manage.py migrate", "Applying database migrations"),
        (f"{python_cmd} manage.py collectstatic --noinput", "Collecting static files"),
    ]
    
    # Run each command
    for command, description in commands:
        if not run_command(command, description):
            print(f"\nSetup failed at: {description}")
            print("Please check the error messages above and try again.")
            return False
    
    # Try to create superuser
    print("\n" + "="*50)
    print("Creating superuser account...")
    print("Default credentials: admin/admin123")
    print("You can change these later in the admin panel.")
    
    superuser_cmd = f'{python_cmd} manage.py shell -c "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.filter(username=\'admin\').exists() or User.objects.create_superuser(\'admin\', \'admin@example.com\', \'admin123\')"'
    
    if run_command(superuser_cmd, "Creating superuser"):
        print("✓ Superuser 'admin' created with password 'admin123'")
    else:
        print("⚠ Superuser creation failed, but this is optional")
    
    print("\n" + "="*50)
    print("Setup Complete!")
    print("\nNext steps:")
    print(f"1. Run: {python_cmd} manage.py runserver")
    print("2. Visit: http://127.0.0.1:8000")
    print("3. Admin: http://127.0.0.1:8000/admin (admin/admin123)")
    print("\nTo start the server now, run:")
    print(f"{python_cmd} manage.py runserver")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
