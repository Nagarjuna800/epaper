# Django E-Paper Project - Quick Start Guide

## 📋 Table of Contents
1. [Local Development Setup](#local-development-setup)
2. [Admin Panel Quick Start](#admin-panel-quick-start)
3. [Railway Deployment Quick Start](#railway-deployment-quick-start)
4. [Essential Files Overview](#essential-files-overview)

## 🚀 Local Development Setup

### Step 1: Install Dependencies
```bash
cd d:\project
pip install -r requirements.txt
```

### Step 2: Database Setup
```bash
python manage.py migrate
```

### Step 3: Create Admin User
```bash
python manage.py createsuperuser
```

### Step 4: Run Development Server
```bash
python manage.py runserver
```

### Step 5: Access Application
- **Website**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## 👤 Admin Panel Quick Start

### Essential First Steps:

1. **Login to Admin Panel**
   - URL: http://127.0.0.1:8000/admin/
   - Use superuser credentials

2. **Create Categories**
   - Go to: EPAPER → Categories → Add Category
   - Examples: "Daily News", "Sports", "Business"

3. **Add Site Settings**
   - Go to: EPAPER → Site Settings → Add Site Settings
   - Configure site name, logo, contact info

4. **Create Your First E-Paper**
   - Go to: EPAPER → E papers → Add E paper
   - Fill in title, select category, upload cover image

5. **Add Pages to E-Paper**
   - Go to: EPAPER → E paper pages → Add E paper page
   - Select e-paper, add page number and image

### Admin Panel Features:
- ✅ **Categories**: Organize e-papers by type
- ✅ **E-Papers**: Main e-paper management
- ✅ **Pages**: Individual page management
- ✅ **PDFs**: Upload complete PDF versions
- ✅ **Advertisements**: Manage ads and placement
- ✅ **Site Settings**: Configure site-wide settings
- ✅ **Contact Messages**: View user inquiries
- ✅ **Users**: Manage user accounts and permissions

## 🚂 Railway Deployment Quick Start

### Prerequisites:
- GitHub account
- Railway account (sign up at railway.app)
- Your code pushed to GitHub

### Step 1: Prepare for Deployment
Your project already includes:
- ✅ `requirements.txt` - All dependencies
- ✅ `Procfile` - Railway deployment configuration
- ✅ `runtime.txt` - Python version specification
- ✅ `settings_production.py` - Production settings
- ✅ Updated `wsgi.py` - Production WSGI configuration

### Step 2: Deploy to Railway

1. **Create Railway Project**
   - Go to railway.app
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

2. **Add PostgreSQL Database**
   - In Railway dashboard, click "New"
   - Select "Database" → "Add PostgreSQL"

3. **Configure Environment Variables**
   Add these variables in Railway:
   ```
   DATABASE_URL=<automatically provided by Railway PostgreSQL>
   DJANGO_SECRET_KEY=<generate a secure secret key>
   DJANGO_SETTINGS_MODULE=epaper_project.settings_production
   RAILWAY_ENVIRONMENT=production
   ```

4. **Deploy**
   - Railway will automatically build and deploy
   - Monitor deployment in "Deployments" tab

### Step 3: Post-Deployment Setup

1. **Create Superuser**
   ```bash
   railway run python manage.py createsuperuser
   ```

2. **Access Your Live Site**
   - Website: `https://your-app.railway.app/`
   - Admin: `https://your-app.railway.app/admin/`

## 📁 Essential Files Overview

### Core Django Files:
- `manage.py` - Django management commands
- `epaper_project/settings.py` - Development settings
- `epaper_project/settings_production.py` - Production settings
- `epaper_project/wsgi.py` - Web server configuration
- `epaper_project/urls.py` - URL routing

### Deployment Files:
- `requirements.txt` - Python dependencies
- `Procfile` - Railway deployment instructions
- `runtime.txt` - Python version for Railway
- `.gitignore` - Files to exclude from Git

### Application Files:
- `epaper/` - Main application directory
  - `models.py` - Database models
  - `views.py` - Application logic
  - `admin.py` - Admin panel configuration
  - `urls.py` - URL patterns
- `templates/` - HTML templates
- `static/` - CSS, JS, images
- `media/` - User uploaded files

### Documentation:
- `ADMIN_GUIDE.md` - Detailed admin panel guide
- `RAILWAY_DEPLOYMENT.md` - Comprehensive deployment guide
- `README.md` - Project overview

## 🔧 Development Workflow

### Adding New Content:
1. **Local Development**
   - Make changes locally
   - Test in development server
   - Add content via admin panel

2. **Version Control**
   ```bash
   git add .
   git commit -m "Description of changes"
   git push
   ```

3. **Automatic Deployment**
   - Railway automatically deploys on push
   - Monitor deployment status in Railway dashboard

### Common Tasks:

**Add New E-Paper:**
1. Login to admin panel
2. Create category (if new)
3. Add e-paper with details
4. Upload pages one by one
5. Upload PDF version (optional)

**Manage Users:**
1. Go to Users in admin
2. Add new users or edit existing
3. Assign appropriate permissions
4. Create groups for role-based access

**Configure Site Settings:**
1. Update site name and logo
2. Set contact information
3. Configure social media links
4. Update footer text

## 🆘 Quick Troubleshooting

### Common Issues:

**Local Development:**
- **Module not found**: Run `pip install -r requirements.txt`
- **Database error**: Run `python manage.py migrate`
- **Admin access denied**: Create superuser with `python manage.py createsuperuser`

**Railway Deployment:**
- **Build failure**: Check requirements.txt and build logs
- **Database connection**: Verify DATABASE_URL environment variable
- **Static files not loading**: Check Railway logs for collectstatic errors

### Getting Help:
- Check the detailed guides: `ADMIN_GUIDE.md` and `RAILWAY_DEPLOYMENT.md`
- Review Django documentation: https://docs.djangoproject.com/
- Check Railway documentation: https://docs.railway.app/

## 📞 Support

For technical support:
1. Check the comprehensive guides included in this project
2. Review error logs in Railway dashboard
3. Consult Django and Railway documentation
4. Contact your system administrator

---

**🎉 Congratulations!** Your Django E-Paper project is ready for development and deployment!
