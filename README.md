# Django E-Paper Website

A complete Django-based e-paper (electronic newspaper) website inspired by Kalam Jyothi E-Paper. This project provides a full-featured platform for publishing and reading digital newspapers online.

## Features

### 🗞️ E-Paper Management
- **Digital Newspaper Publishing**: Upload and manage e-paper editions
- **Page-by-Page Viewing**: Navigate through newspaper pages easily
- **PDF Downloads**: Download complete e-papers as PDF files
- **Archive System**: Organized archive by year and category
- **Search Functionality**: Search through e-papers and content

### 📱 User Experience
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **Fast Loading**: Optimized for quick page loads
- **Easy Navigation**: Intuitive navigation with keyboard shortcuts
- **Mobile Gestures**: Swipe navigation on mobile devices
- **Print Support**: Print-friendly pages

### 🎨 Modern Interface
- **Bootstrap 5**: Modern and responsive UI framework
- **Font Awesome Icons**: Beautiful iconography
- **Google Fonts**: Professional typography
- **Dark Mode Support**: Automatic dark mode detection
- **Accessibility**: WCAG compliant design

### 🔧 Admin Features
- **Enhanced Admin Panel**: Customized Django admin interface
- **Bulk Operations**: Manage multiple items at once
- **Image Previews**: Preview images directly in admin
- **Statistics**: View download counts, views, and more
- **SEO Tools**: Meta titles, descriptions, and keywords

### 📊 Content Management
- **Categories**: Organize e-papers by categories
- **Featured Content**: Highlight important e-papers
- **Advertisements**: Manage and track ad performance
- **Newsletter**: Subscriber management system
- **Contact Forms**: Handle user inquiries

## Technology Stack

- **Backend**: Django 5.0.7
- **Database**: SQLite (default, easily changeable)
- **Frontend**: Bootstrap 5, jQuery, Font Awesome
- **File Processing**: Pillow for images, PyPDF2 for PDFs
- **Rich Text**: CKEditor for content editing
- **Authentication**: Django Allauth
- **API**: Django REST Framework (for future extensions)

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Git (optional)

### Quick Setup

1. **Clone or download the project**
   ```bash
   # If using Git
   git clone <repository-url>
   cd epaper-project
   
   # Or extract the downloaded ZIP file
   ```

2. **Set up virtual environment** (Recommended)
   ```bash
   python -m venv .venv
   
   # Activate virtual environment
   # On Windows:
   .venv\Scripts\activate
   
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the setup script**
   ```bash
   python setup_project.py
   ```
   
   This will:
   - Create database migrations
   - Set up the database
   - Create a superuser account
   - Add sample data
   - Collect static files

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```

6. **Access the website**
   - Main website: http://127.0.0.1:8000
   - Admin panel: http://127.0.0.1:8000/admin

### Manual Setup (Alternative)

If you prefer manual setup:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create migrations
python manage.py makemigrations

# 3. Apply migrations
python manage.py migrate

# 4. Create superuser
python manage.py createsuperuser

# 5. Collect static files
python manage.py collectstatic

# 6. Run server
python manage.py runserver
```

## Project Structure

```
epaper_project/
├── epaper/                 # Main application
│   ├── models.py          # Database models
│   ├── views.py           # View functions
│   ├── admin.py           # Admin configuration
│   ├── forms.py           # Form definitions
│   └── urls.py            # URL patterns
├── epaper_project/        # Project settings
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI configuration
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   └── epaper/            # App-specific templates
├── static/                # Static files
│   ├── css/               # Stylesheets
│   ├── js/                # JavaScript files
│   └── images/            # Images
├── media/                 # User uploaded files
├── requirements.txt       # Python dependencies
├── setup_project.py       # Setup script
└── manage.py              # Django management script
```

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-email-password
EMAIL_USE_TLS=True
```

### Database Configuration

The project uses SQLite by default. To use other databases:

```python
# In settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'epaper_db',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## Usage

### Adding E-Papers

1. **Access Admin Panel**
   - Go to http://127.0.0.1:8000/admin
   - Log in with your superuser credentials

2. **Create Categories** (Optional)
   - Navigate to Categories
   - Add new categories like "Main Edition", "Sports", etc.

3. **Add E-Paper**
   - Navigate to E-Papers → Add E-Paper
   - Fill in title, category, publication date
   - Add description and SEO information

4. **Upload Pages**
   - In the E-Paper form, use the "E-Paper Pages" section
   - Upload page images (JPEG, PNG)
   - Add page numbers and titles

5. **Upload PDF** (Optional)
   - In the E-Paper form, use the "E-Paper PDF" section
   - Upload the complete PDF file

### Managing Content

- **Categories**: Organize e-papers by type or section
- **Featured E-Papers**: Mark important e-papers as featured
- **Advertisements**: Add and manage advertisements
- **Subscribers**: View and manage newsletter subscribers
- **Contact Messages**: Handle user inquiries
- **Site Settings**: Configure site-wide settings

## Customization

### Styling

Edit `static/css/style.css` to customize the appearance:

```css
/* Change primary color */
:root {
    --primary-color: #your-color;
}

/* Customize navigation */
.navbar {
    background: linear-gradient(135deg, #color1, #color2);
}
```

### Templates

Modify templates in the `templates/` directory:

- `base.html`: Main layout template
- `epaper/home.html`: Homepage template
- `epaper/epaper_list.html`: E-paper listing page
- Add new templates for custom pages

### Adding Features

1. **Create new models** in `epaper/models.py`
2. **Add views** in `epaper/views.py`
3. **Create templates** in `templates/epaper/`
4. **Add URL patterns** in `epaper/urls.py`
5. **Run migrations**: `python manage.py makemigrations && python manage.py migrate`

## Deployment

### Production Settings

1. **Set DEBUG=False** in production
2. **Configure ALLOWED_HOSTS**
3. **Set up proper database** (PostgreSQL recommended)
4. **Configure email settings**
5. **Set up static file serving**
6. **Use environment variables** for sensitive data

### Example Production Setup

```python
# Production settings
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME'),
        'USER': os.environ.get('DB_USER'),
        'PASSWORD': os.environ.get('DB_PASSWORD'),
        'HOST': os.environ.get('DB_HOST'),
        'PORT': os.environ.get('DB_PORT'),
    }
}

# Static files
STATIC_ROOT = '/path/to/static/files/'
MEDIA_ROOT = '/path/to/media/files/'
```

## Security

- **Secret Key**: Use a strong, unique secret key
- **HTTPS**: Use HTTPS in production
- **Database**: Secure database credentials
- **File Uploads**: Validate uploaded files
- **User Input**: All forms are protected against CSRF
- **SQL Injection**: Using Django ORM prevents SQL injection

## Performance

- **Database Optimization**: Queries are optimized with select_related()
- **Image Optimization**: Images are compressed and resized
- **Caching**: Redis caching configured (optional)
- **Static Files**: Use CDN for static files in production
- **Pagination**: Large lists are paginated

## Troubleshooting

### Common Issues

1. **Migration Errors**
   ```bash
   python manage.py makemigrations --empty epaper
   python manage.py migrate --fake-initial
   ```

2. **Static Files Not Loading**
   ```bash
   python manage.py collectstatic --clear
   ```

3. **Permission Errors**
   - Check file permissions for media/ directory
   - Ensure database file is writable

4. **Import Errors**
   - Activate virtual environment
   - Install requirements: `pip install -r requirements.txt`

### Debug Mode

Enable debug mode for development:

```python
# In settings.py
DEBUG = True
INTERNAL_IPS = ['127.0.0.1']
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License. See LICENSE file for details.

## Support

For support and questions:

- Create an issue on GitHub
- Check the documentation
- Review the code comments

## Acknowledgments

- Inspired by Kalam Jyothi E-Paper website
- Built with Django and Bootstrap
- Uses various open-source libraries

---

**Happy Publishing! 📰**
