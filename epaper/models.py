from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
import os


class Category(models.Model):
    """Category model for organizing e-papers"""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('epaper:category_detail', kwargs={'slug': self.slug})


class EPaper(models.Model):
    """Main E-Paper model"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='epapers')
    description = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to='epaper_covers/%Y/%m/%d/', blank=True, null=True, help_text="Cover image for the e-paper")
    publication_date = models.DateField(default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='epapers')
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    views_count = models.PositiveIntegerField(default=0)
    
    # SEO fields
    meta_title = models.CharField(max_length=70, blank=True)
    meta_description = models.CharField(max_length=160, blank=True)
    
    class Meta:
        ordering = ['-publication_date', '-created_at']
        verbose_name = "E-Paper"
        verbose_name_plural = "E-Papers"

    def __str__(self):
        return f"{self.title} - {self.publication_date}"

    def get_absolute_url(self):
        return reverse('epaper:epaper_detail', kwargs={'slug': self.slug})

    def increment_views(self):
        self.views_count += 1
        self.save(update_fields=['views_count'])

    @property
    def view_count(self):
        """Alias for views_count for template compatibility"""
        return self.views_count


class EPaperPage(models.Model):
    """Individual pages of an e-paper"""
    epaper = models.ForeignKey(EPaper, on_delete=models.CASCADE, related_name='pages')
    page_number = models.PositiveIntegerField()
    title = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='epaper_pages/%Y/%m/%d/', help_text="Page image")
    thumbnail = models.ImageField(upload_to='epaper_thumbnails/%Y/%m/%d/', blank=True, help_text="Page thumbnail")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['page_number']
        unique_together = ['epaper', 'page_number']
        verbose_name = "E-Paper Page"
        verbose_name_plural = "E-Paper Pages"

    def __str__(self):
        return f"{self.epaper.title} - Page {self.page_number}"

    def get_absolute_url(self):
        return reverse('epaper:page_detail', kwargs={
            'slug': self.epaper.slug,
            'page_number': self.page_number
        })

    @property
    def page_image(self):
        """Alias for image field for template compatibility"""
        return self.image

    @property
    def view_count(self):
        """View count for this page - placeholder for future implementation"""
        return 0

    @property  
    def description(self):
        """Description for this page - placeholder for future implementation"""
        return self.title if self.title else f"Page {self.page_number}"


class EPaperPDF(models.Model):
    """PDF files for e-papers"""
    epaper = models.OneToOneField(EPaper, on_delete=models.CASCADE, related_name='pdf')
    pdf_file = models.FileField(upload_to='epaper_pdfs/%Y/%m/%d/', help_text="PDF file of the e-paper")
    file_size = models.PositiveIntegerField(blank=True, null=True, help_text="File size in bytes")
    download_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "E-Paper PDF"
        verbose_name_plural = "E-Paper PDFs"

    def __str__(self):
        return f"{self.epaper.title} - PDF"

    def save(self, *args, **kwargs):
        if self.pdf_file:
            self.file_size = self.pdf_file.size
        super().save(*args, **kwargs)

    def increment_downloads(self):
        self.download_count += 1
        self.save(update_fields=['download_count'])

    def get_file_size_display(self):
        """Return human readable file size"""
        if self.file_size:
            if self.file_size < 1024:
                return f"{self.file_size} bytes"
            elif self.file_size < 1024 * 1024:
                return f"{self.file_size / 1024:.1f} KB"
            else:
                return f"{self.file_size / (1024 * 1024):.1f} MB"
        return "Unknown"


class Advertisement(models.Model):
    """Advertisement model"""
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='advertisements/')
    link = models.URLField(blank=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    click_count = models.PositiveIntegerField(default=0)
    
    # Position choices
    POSITION_CHOICES = [
        ('header', 'Header'),
        ('sidebar', 'Sidebar'),
        ('footer', 'Footer'),
        ('content', 'Content Area'),
    ]
    position = models.CharField(max_length=20, choices=POSITION_CHOICES, default='sidebar')

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def increment_clicks(self):
        self.click_count += 1
        self.save(update_fields=['click_count'])


class Contact(models.Model):
    """Contact form submissions"""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    replied = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"


class SiteSettings(models.Model):
    """Site-wide settings"""
    site_name = models.CharField(max_length=100, default="Kalam Jyothi E-Paper")
    site_description = models.TextField(blank=True)
    site_logo = models.ImageField(upload_to='site/', blank=True)
    site_favicon = models.ImageField(upload_to='site/', blank=True)
    contact_email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    
    # Social media links
    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    
    # SEO settings
    meta_keywords = models.TextField(blank=True, help_text="Comma-separated keywords")
    google_analytics_id = models.CharField(max_length=50, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.site_name

    def save(self, *args, **kwargs):
        # Ensure only one instance exists
        if not self.pk and SiteSettings.objects.exists():
            raise ValueError('Only one SiteSettings instance is allowed')
        super().save(*args, **kwargs)
