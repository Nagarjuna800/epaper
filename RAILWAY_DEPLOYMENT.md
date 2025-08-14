# Django E-Paper Project - Railway Deployment Guide

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Project Preparation](#project-preparation)
3. [Railway Account Setup](#railway-account-setup)
4. [Database Configuration](#database-configuration)
5. [Environment Variables](#environment-variables)
6. [Deployment Process](#deployment-process)
7. [Post-Deployment Setup](#post-deployment-setup)
8. [Domain Configuration](#domain-configuration)
9. [Monitoring and Maintenance](#monitoring-and-maintenance)
10. [Troubleshooting](#troubleshooting)

## Prerequisites

### Required Accounts
- **GitHub Account**: For version control and automatic deployments
- **Railway Account**: For hosting the application
- **Email Service** (optional): For contact form functionality

### Local Development Requirements
- Python 3.8+
- Git installed and configured
- Your Django project working locally

## Project Preparation

### Step 1: Update Settings for Production

Create a new file `settings_production.py` in your project directory:

```python
# settings_production.py
import os
import dj_database_url
from .settings import *

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = False

# Allow Railway's domains
ALLOWED_HOSTS = [
    '.railway.app',
    'localhost',
    '127.0.0.1',
]

# Add your custom domain when you have one
# ALLOWED_HOSTS.append('yourdomain.com')

# Database configuration for Railway PostgreSQL
DATABASES = {
    'default': dj_database_url.parse(os.environ.get('DATABASE_URL'))
}

# Static files configuration
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Media files configuration
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Use WhiteNoise for static files
MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')

# WhiteNoise configuration
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Security settings for production
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# Email configuration (optional)
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = os.environ.get('EMAIL_HOST', 'smtp.gmail.com')
EMAIL_PORT = int(os.environ.get('EMAIL_PORT', '587'))
EMAIL_USE_TLS = True
EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER')
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD')
DEFAULT_FROM_EMAIL = os.environ.get('DEFAULT_FROM_EMAIL', EMAIL_HOST_USER)

# Logging configuration
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
    },
    'loggers': {
        'django': {
            'handlers': ['console'],
            'level': os.getenv('DJANGO_LOG_LEVEL', 'INFO'),
        },
    },
}
```

### Step 2: Create Procfile

Create a `Procfile` in your project root:

```
web: gunicorn project.wsgi --log-file -
release: python manage.py migrate --settings=project.settings_production
```

### Step 3: Create runtime.txt

Create `runtime.txt` in your project root:

```
python-3.11.9
```

### Step 4: Update WSGI Configuration

Update your `wsgi.py` file:

```python
import os
from django.core.wsgi import get_wsgi_application

# Use production settings on Railway
if 'RAILWAY_ENVIRONMENT' in os.environ:
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings_production')
else:
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')

application = get_wsgi_application()
```

### Step 5: Create .gitignore

Ensure your `.gitignore` includes:

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
env.bak/
venv.bak/

# Django
*.log
local_settings.py
db.sqlite3
db.sqlite3-journal

# Media files (you may want to commit some for initial content)
media/

# Static files
staticfiles/
static/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Environment variables
.env
```

### Step 6: Commit Your Code to GitHub

```bash
git init
git add .
git commit -m "Initial commit for Railway deployment"
git branch -M main
git remote add origin https://github.com/yourusername/your-repo-name.git
git push -u origin main
```

## Railway Account Setup

### Step 1: Create Railway Account

1. Go to [Railway.app](https://railway.app)
2. Click "Sign Up"
3. Sign up with GitHub (recommended for easy integration)
4. Verify your email address

### Step 2: Connect GitHub Repository

1. In Railway dashboard, click "New Project"
2. Select "Deploy from GitHub repo"
3. Choose your repository
4. Click "Deploy Now"

## Database Configuration

### Step 1: Add PostgreSQL Database

1. In your Railway project dashboard
2. Click "New" → "Database" → "Add PostgreSQL"
3. Wait for the database to be provisioned
4. Note the database connection details

### Step 2: Get Database URL

1. Click on your PostgreSQL service
2. Go to "Variables" tab
3. Copy the `DATABASE_URL` value

## Environment Variables

### Step 1: Configure Environment Variables

In your Railway project dashboard, go to your web service and add these variables:

#### Required Variables:
```
DATABASE_URL=postgresql://username:password@host:port/database
DJANGO_SECRET_KEY=your-secret-key-here
DJANGO_SETTINGS_MODULE=project.settings_production
RAILWAY_ENVIRONMENT=production
```

#### Optional Variables (for email functionality):
```
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=your-email@gmail.com
```

### Step 2: Generate Django Secret Key

Use this Python command to generate a secret key:

```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

## Deployment Process

### Step 1: Initial Deployment

1. Railway will automatically detect your Django app
2. It will install dependencies from `requirements.txt`
3. Run the release command (migrations)
4. Start the web server

### Step 2: Monitor Deployment

1. Go to "Deployments" tab in Railway
2. Watch the build logs
3. Check for any errors

### Step 3: Verify Deployment

1. Once deployed, click on your domain URL
2. Your Django app should be running
3. Check that static files are loading correctly

## Post-Deployment Setup

### Step 1: Create Superuser

1. In Railway dashboard, go to your web service
2. Click on "Settings" → "Environment"
3. Add a new variable: `DJANGO_SUPERUSER_PASSWORD=your-secure-password`
4. In the Railway CLI or using the web interface, run:

```bash
railway run python manage.py createsuperuser --noinput --username admin --email admin@yoursite.com
```

Or use the Railway web terminal:
1. Go to your project
2. Click on the web service
3. Go to "Settings" → "Environment"
4. Use the web terminal to run commands

### Step 2: Collect Static Files

Static files should be collected automatically, but if needed:

```bash
railway run python manage.py collectstatic --noinput
```

### Step 3: Load Initial Data (Optional)

If you have initial data or sample content:

```bash
railway run python manage.py loaddata initial_data.json
```

### Step 4: Test Admin Panel

1. Navigate to `https://your-app.railway.app/admin/`
2. Login with your superuser credentials
3. Test adding content through the admin panel

## Domain Configuration

### Step 1: Custom Domain (Optional)

1. In Railway dashboard, go to your web service
2. Click "Settings" → "Domains"
3. Click "Custom Domain"
4. Enter your domain name
5. Update your DNS records as instructed

### Step 2: Update ALLOWED_HOSTS

Add your custom domain to the ALLOWED_HOSTS in your environment variables:

```
ALLOWED_HOSTS=.railway.app,yourdomain.com,www.yourdomain.com
```

## Monitoring and Maintenance

### Step 1: Monitor Application Health

1. Check Railway dashboard regularly
2. Monitor resource usage
3. Check deployment logs for errors

### Step 2: Database Backups

Railway automatically backs up PostgreSQL databases, but you can also create manual backups:

```bash
railway run python manage.py dumpdata > backup_$(date +%Y%m%d).json
```

### Step 3: Update Dependencies

Regularly update your requirements.txt and redeploy:

```bash
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Update dependencies"
git push
```

### Step 4: Monitor Performance

1. Check response times in Railway dashboard
2. Monitor database performance
3. Watch for memory and CPU usage spikes

## Troubleshooting

### Common Issues and Solutions

#### 1. Build Failures

**Problem**: Deployment fails during build
**Solutions**:
- Check requirements.txt for invalid packages
- Ensure Python version compatibility
- Check build logs for specific errors

#### 2. Database Connection Errors

**Problem**: Can't connect to database
**Solutions**:
- Verify DATABASE_URL environment variable
- Check PostgreSQL service status
- Ensure database credentials are correct

#### 3. Static Files Not Loading

**Problem**: CSS/JS files not loading
**Solutions**:
- Run `collectstatic` command
- Check STATIC_URL and STATIC_ROOT settings
- Verify WhiteNoise configuration

#### 4. 500 Internal Server Error

**Problem**: Server errors in production
**Solutions**:
- Check Railway logs for detailed errors
- Verify all environment variables are set
- Check Django settings for production

#### 5. Admin Panel Not Accessible

**Problem**: Can't access /admin/
**Solutions**:
- Verify superuser was created
- Check URL patterns in urls.py
- Ensure admin is enabled in INSTALLED_APPS

### Debugging Commands

Use Railway CLI for debugging:

```bash
# Install Railway CLI
npm install -g @railway/cli

# Login to Railway
railway login

# Connect to your project
railway link

# Run Django shell
railway run python manage.py shell

# Check logs
railway logs

# Run custom commands
railway run python manage.py your_custom_command
```

### Performance Optimization

#### 1. Database Optimization

```python
# Add to settings_production.py
DATABASES['default']['CONN_MAX_AGE'] = 60

# Optimize queries
# Use select_related and prefetch_related in views
```

#### 2. Static Files Optimization

```python
# Add to settings_production.py
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Enable compression
WHITENOISE_USE_FINDERS = True
WHITENOISE_AUTOREFRESH = True
```

#### 3. Caching (Optional)

```python
# Add Redis caching
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': os.environ.get('REDIS_URL'),
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        }
    }
}
```

## Cost Management

### Railway Pricing Tiers

1. **Hobby Plan**: $5/month
   - Suitable for small to medium projects
   - 512MB RAM, 1GB storage
   - Custom domains included

2. **Pro Plan**: $20/month
   - More resources and features
   - Priority support
   - Advanced metrics

### Cost Optimization Tips

1. **Resource Monitoring**
   - Monitor RAM and CPU usage
   - Optimize database queries
   - Use efficient image formats

2. **Database Optimization**
   - Regular cleanup of old data
   - Optimize database indexes
   - Monitor database size

3. **Static Files**
   - Compress images before upload
   - Use CDN for large media files
   - Minimize CSS/JS files

## Backup and Recovery

### Automated Backups

Railway provides automatic PostgreSQL backups, but implement additional backup strategies:

#### 1. Database Backup Script

Create `backup_db.py`:

```python
import os
import subprocess
from datetime import datetime

def backup_database():
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_filename = f'backup_{timestamp}.sql'
    
    db_url = os.environ.get('DATABASE_URL')
    cmd = f'pg_dump {db_url} > {backup_filename}'
    
    subprocess.run(cmd, shell=True)
    print(f'Backup created: {backup_filename}')

if __name__ == '__main__':
    backup_database()
```

#### 2. Media Files Backup

Consider using cloud storage services like AWS S3 or Google Cloud Storage for media files in production.

### Recovery Procedures

#### 1. Database Recovery

```bash
# Restore from backup
railway run psql $DATABASE_URL < backup_file.sql
```

#### 2. Application Recovery

```bash
# Rollback to previous deployment
railway rollback
```

## Security Checklist

### Pre-Deployment Security

- [ ] DEBUG = False in production
- [ ] Strong SECRET_KEY
- [ ] ALLOWED_HOSTS properly configured
- [ ] Database credentials secure
- [ ] No sensitive data in repository

### Post-Deployment Security

- [ ] HTTPS enabled (automatic with Railway)
- [ ] Admin panel accessible only to authorized users
- [ ] Regular dependency updates
- [ ] Monitor for security vulnerabilities
- [ ] Backup strategy in place

## Final Checklist

Before going live:

- [ ] All environment variables set
- [ ] Database migrations applied
- [ ] Static files collected
- [ ] Superuser created
- [ ] Admin panel tested
- [ ] Contact forms working
- [ ] All pages loading correctly
- [ ] Mobile responsiveness verified
- [ ] Performance tested
- [ ] Backup strategy implemented

---

**Support Resources:**
- Railway Documentation: https://docs.railway.app/
- Django Deployment Guide: https://docs.djangoproject.com/en/5.0/howto/deployment/
- Railway Community: https://help.railway.app/
