# Django E-Paper Admin Panel Guide

## Table of Contents
1. [Initial Setup](#initial-setup)
2. [Creating Superuser](#creating-superuser)
3. [Accessing Admin Panel](#accessing-admin-panel)
4. [Managing Categories](#managing-categories)
5. [Managing E-Papers](#managing-e-papers)
6. [Managing E-Paper Pages](#managing-e-paper-pages)
7. [Managing E-Paper PDFs](#managing-e-paper-pdfs)
8. [Managing Advertisements](#managing-advertisements)
9. [Managing Site Settings](#managing-site-settings)
10. [Managing Contact Messages](#managing-contact-messages)
11. [User Management](#user-management)
12. [Best Practices](#best-practices)

## Initial Setup

### 1. Install Dependencies
```bash
cd d:\project
pip install -r requirements.txt
```

### 2. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Collect Static Files
```bash
python manage.py collectstatic --noinput
```

## Creating Superuser

### Step 1: Run the createsuperuser command
```bash
python manage.py createsuperuser
```

### Step 2: Provide required information
- **Username**: Enter your desired admin username (e.g., `admin`)
- **Email address**: Enter your email (e.g., `admin@example.com`)
- **Password**: Enter a strong password
- **Password (again)**: Confirm your password

Example:
```
Username: admin
Email address: admin@yoursite.com
Password: ********
Password (again): ********
Superuser created successfully.
```

## Accessing Admin Panel

### Step 1: Start the Development Server
```bash
python manage.py runserver
```

### Step 2: Open Admin Panel
Navigate to: `http://127.0.0.1:8000/admin/`

### Step 3: Login
Use the superuser credentials you created earlier.

## Managing Categories

### Adding a New Category

1. **Navigate to Categories**
   - Click on "Categories" under the "EPAPER" section
   - Click "Add Category" button

2. **Fill in Category Details**
   - **Name**: Enter category name (e.g., "Daily News", "Sports", "Business")
   - **Slug**: Auto-generated from name (can be customized)
   - **Description**: Optional description of the category
   - **Is Active**: Check to make category visible on frontend

3. **Save Category**
   - Click "Save" to create the category
   - Click "Save and add another" to create multiple categories
   - Click "Save and continue editing" to save and stay on the same page

### Editing Existing Categories

1. Click on "Categories" in admin panel
2. Click on the category name you want to edit
3. Modify the fields as needed
4. Click "Save"

### Deleting Categories

1. Go to Categories list
2. Check the checkbox next to categories you want to delete
3. Select "Delete selected categories" from the action dropdown
4. Click "Go"
5. Confirm deletion

## Managing E-Papers

### Adding a New E-Paper

1. **Navigate to E-Papers**
   - Click on "E papers" under the "EPAPER" section
   - Click "Add E paper" button

2. **Fill in E-Paper Details**
   - **Title**: Enter e-paper title (e.g., "Daily Herald - March 15, 2024")
   - **Slug**: Auto-generated from title (can be customized)
   - **Category**: Select from dropdown (must create categories first)
   - **Description**: Brief description of the e-paper
   - **Publication Date**: Select the publication date
   - **Cover Image**: Upload cover image (optional but recommended)
   - **Is Published**: Check to make e-paper visible on frontend
   - **Is Featured**: Check to feature on homepage

3. **Save E-Paper**
   - Click "Save" to create the e-paper

### Viewing E-Paper Statistics

In the E-Paper list view, you can see:
- Total number of pages
- View count
- Publication status
- Featured status

### Bulk Operations on E-Papers

1. Go to E-Papers list
2. Check multiple e-papers
3. Choose action from dropdown:
   - "Delete selected e papers"
   - "Mark as published"
   - "Mark as unpublished"
   - "Mark as featured"
   - "Mark as not featured"

## Managing E-Paper Pages

### Adding Pages to an E-Paper

1. **Navigate to E paper pages**
   - Click on "E paper pages" under "EPAPER" section
   - Click "Add E paper page" button

2. **Fill in Page Details**
   - **E-Paper**: Select the e-paper this page belongs to
   - **Page Number**: Enter page number (must be unique within the e-paper)
   - **Page Image**: Upload the page image (required)
   - **Description**: Optional description of page content

3. **Save Page**
   - Click "Save" to add the page
   - Click "Save and add another" to add multiple pages quickly

### Bulk Adding Pages

For adding multiple pages efficiently:

1. Create the e-paper first
2. Use "Save and add another" when adding pages
3. Upload pages in sequential order for better organization

### Reordering Pages

1. Go to E paper pages list
2. Filter by specific e-paper using the filter sidebar
3. Edit individual pages to change page numbers if needed

## Managing E-Paper PDFs

### Adding PDF Version

1. **Navigate to E paper pdfs**
   - Click on "E paper pdfs" under "EPAPER" section
   - Click "Add E paper pdf" button

2. **Fill in PDF Details**
   - **E-Paper**: Select the e-paper
   - **PDF File**: Upload the complete PDF file
   - **File Size**: Auto-calculated when file is uploaded
   - **Page Count**: Enter total number of pages

3. **Save PDF**
   - Click "Save" to add the PDF

### PDF Best Practices

- Upload high-quality PDFs for better user experience
- Ensure PDF page count matches the number of page images
- Use compressed PDFs to reduce download time

## Managing Advertisements

### Adding Advertisements

1. **Navigate to Advertisements**
   - Click on "Advertisements" under "EPAPER" section
   - Click "Add Advertisement" button

2. **Fill in Advertisement Details**
   - **Title**: Advertisement title for admin reference
   - **Image**: Upload advertisement image
   - **Link**: URL where ad should redirect (optional)
   - **Content**: Additional text content (optional)
   - **Position**: Choose where ad appears:
     - `header`: Top of pages
     - `sidebar`: Right sidebar
     - `footer`: Bottom of pages
     - `between_content`: Between content sections
   - **Start Date**: When ad should start showing
   - **End Date**: When ad should stop showing
   - **Is Active**: Enable/disable the advertisement
   - **Click Count**: View how many times ad was clicked

3. **Save Advertisement**
   - Click "Save" to create the advertisement

### Managing Ad Performance

- Monitor click counts in the admin panel
- Adjust start/end dates for seasonal campaigns
- Use different positions to test ad effectiveness

## Managing Site Settings

### Configuring Site-Wide Settings

1. **Navigate to Site Settings**
   - Click on "Site settingss" under "EPAPER" section
   - Click on existing settings or "Add Site settings"

2. **Configure Settings**
   - **Site Name**: Your website name
   - **Site Logo**: Upload your logo
   - **Site Description**: Brief description for SEO
   - **Contact Email**: Main contact email
   - **Contact Phone**: Contact phone number
   - **Address**: Physical address
   - **Facebook URL**: Social media links
   - **Twitter URL**: Social media links
   - **Instagram URL**: Social media links
   - **Footer Text**: Custom footer content
   - **Is Maintenance Mode**: Enable to show maintenance page

3. **Save Settings**
   - Click "Save" to update settings

### Important Notes on Site Settings

- Only create one Site Settings record
- Changes take effect immediately on the frontend
- Use maintenance mode during major updates

## Managing Contact Messages

### Viewing Contact Messages

1. **Navigate to Contacts**
   - Click on "Contacts" under "EPAPER" section

2. **Review Messages**
   - View all submitted contact form messages
   - See submission date and time
   - Check if message has been read

3. **Managing Messages**
   - Click on individual messages to view full content
   - Mark messages as read/unread
   - Delete spam or irrelevant messages

### Contact Message Features

- All messages are automatically timestamped
- Email addresses are captured for follow-up
- Messages can be filtered by date range

## User Management

### Managing User Accounts

1. **Navigate to Users**
   - Click on "Users" under "AUTHENTICATION AND AUTHORIZATION"

2. **User Operations**
   - View all registered users
   - Edit user permissions
   - Activate/deactivate accounts
   - Reset passwords
   - Assign staff status

### Creating Staff Users

1. Click "Add User" 
2. Fill in username and password
3. Click "Save and continue editing"
4. In the Permissions section:
   - Check "Staff status" to allow admin access
   - Check "Superuser status" for full admin access
   - Or assign specific permissions in "User permissions"

### User Groups and Permissions

1. **Navigate to Groups**
   - Create groups like "Editors", "Content Managers"
   - Assign specific permissions to groups
   - Add users to groups for easier management

2. **Common Permission Groups**
   - **Content Editors**: Can add/edit e-papers and pages
   - **Advertisement Managers**: Can manage advertisements
   - **Site Administrators**: Full access except user management

## Best Practices

### Content Management

1. **Consistent Naming**
   - Use clear, descriptive titles for e-papers
   - Follow consistent date formats
   - Use meaningful category names

2. **Image Optimization**
   - Compress images before uploading
   - Use consistent image dimensions
   - Add descriptive alt text

3. **Regular Maintenance**
   - Archive old e-papers periodically
   - Clean up unused categories
   - Monitor and respond to contact messages

### Security

1. **Password Management**
   - Use strong passwords for all admin accounts
   - Change passwords regularly
   - Don't share admin credentials

2. **User Permissions**
   - Give users minimum necessary permissions
   - Regularly review user access
   - Remove access for former staff

3. **Backup Strategy**
   - Regular database backups
   - Backup uploaded media files
   - Test restore procedures

### Performance

1. **Image Management**
   - Optimize image sizes
   - Use appropriate file formats (JPEG for photos, PNG for graphics)
   - Consider using image CDN for large sites

2. **Database Maintenance**
   - Monitor database size
   - Clean up old log entries
   - Optimize database queries

### SEO and User Experience

1. **Content Quality**
   - Write descriptive e-paper titles
   - Use relevant categories
   - Add meta descriptions

2. **Site Settings**
   - Keep contact information updated
   - Maintain active social media links
   - Update site description for search engines

## Troubleshooting Common Issues

### 1. Images Not Displaying
- Check if files were uploaded correctly
- Verify media URL settings
- Ensure proper file permissions

### 2. Slow Admin Panel
- Check for large image files
- Monitor database query performance
- Consider using database optimization

### 3. Permission Errors
- Verify user has necessary permissions
- Check group memberships
- Confirm staff status is enabled

### 4. Upload Failures
- Check file size limits
- Verify supported file formats
- Ensure sufficient disk space

## Quick Reference Commands

```bash
# Create superuser
python manage.py createsuperuser

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic

# Start development server
python manage.py runserver

# Create database backup
python manage.py dumpdata > backup.json

# Load database backup
python manage.py loaddata backup.json
```

---

**Need Help?**
- Check Django admin documentation: https://docs.djangoproject.com/en/5.0/ref/contrib/admin/
- Contact your system administrator
- Review error logs in Django debug mode
