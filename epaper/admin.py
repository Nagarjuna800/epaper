from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from django.urls import reverse
from django.db.models import Count
from .models import (
    Category, EPaper, EPaperPage, EPaperPDF, 
    Advertisement, Contact, SiteSettings
)


class EPaperPageInline(admin.TabularInline):
    model = EPaperPage
    extra = 1
    fields = ('page_number', 'title', 'image', 'thumbnail')
    readonly_fields = ('created_at', 'updated_at')


class EPaperPDFInline(admin.StackedInline):
    model = EPaperPDF
    extra = 0
    fields = ('pdf_file', 'file_size', 'download_count')
    readonly_fields = ('file_size', 'download_count', 'created_at', 'updated_at')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'epaper_count', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at')
    
    def epaper_count(self, obj):
        count = obj.epapers.count()
        url = reverse('admin:epaper_epaper_changelist') + f'?category__id__exact={obj.id}'
        return format_html('<a href="{}">{} E-Papers</a>', url, count)
    epaper_count.short_description = 'E-Papers'


@admin.register(EPaper)
class EPaperAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'publication_date', 'is_featured', 'is_active', 'views_count', 'page_count', 'has_pdf')
    list_filter = ('category', 'is_featured', 'is_active', 'publication_date', 'created_at')
    search_fields = ('title', 'description', 'meta_title', 'meta_description')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('views_count', 'created_at', 'updated_at', 'created_by')
    date_hierarchy = 'publication_date'
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'category', 'description', 'publication_date')
        }),
        ('Status', {
            'fields': ('is_featured', 'is_active', 'views_count')
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [EPaperPageInline, EPaperPDFInline]
    
    def save_model(self, request, obj, form, change):
        if not change:  # If creating new object
            obj.created_by = request.user
        super().save_model(request, obj, form, change)
    
    def page_count(self, obj):
        count = obj.pages.count()
        if count > 0:
            url = reverse('admin:epaper_epaperpage_changelist') + f'?epaper__id__exact={obj.id}'
            return format_html('<a href="{}">{} Pages</a>', url, count)
        return '0 Pages'
    page_count.short_description = 'Pages'
    
    def has_pdf(self, obj):
        has_pdf = hasattr(obj, 'pdf') and obj.pdf.pdf_file
        if has_pdf:
            return format_html('<span style="color: green;">✓ Yes</span>')
        return format_html('<span style="color: red;">✗ No</span>')
    has_pdf.short_description = 'PDF Available'
    has_pdf.boolean = True


@admin.register(EPaperPage)
class EPaperPageAdmin(admin.ModelAdmin):
    list_display = ('epaper', 'page_number', 'title', 'image_preview', 'created_at')
    list_filter = ('epaper__category', 'epaper', 'created_at')
    search_fields = ('epaper__title', 'title')
    readonly_fields = ('image_preview', 'thumbnail_preview', 'created_at', 'updated_at')
    
    fieldsets = (
        ('Page Information', {
            'fields': ('epaper', 'page_number', 'title')
        }),
        ('Images', {
            'fields': ('image', 'image_preview', 'thumbnail', 'thumbnail_preview')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="100" height="auto" style="border: 1px solid #ccc;"/>',
                obj.image.url
            )
        return 'No image'
    image_preview.short_description = 'Image Preview'
    
    def thumbnail_preview(self, obj):
        if obj.thumbnail:
            return format_html(
                '<img src="{}" width="80" height="auto" style="border: 1px solid #ccc;"/>',
                obj.thumbnail.url
            )
        return 'No thumbnail'
    thumbnail_preview.short_description = 'Thumbnail Preview'


@admin.register(EPaperPDF)
class EPaperPDFAdmin(admin.ModelAdmin):
    list_display = ('epaper', 'file_size_display', 'download_count', 'created_at')
    list_filter = ('created_at', 'epaper__category')
    search_fields = ('epaper__title',)
    readonly_fields = ('file_size', 'download_count', 'file_size_display', 'created_at', 'updated_at')
    
    def file_size_display(self, obj):
        return obj.get_file_size_display()
    file_size_display.short_description = 'File Size'


@admin.register(Advertisement)
class AdvertisementAdmin(admin.ModelAdmin):
    list_display = ('title', 'position', 'is_active', 'click_count', 'image_preview', 'created_at')
    list_filter = ('position', 'is_active', 'created_at')
    search_fields = ('title', 'description')
    readonly_fields = ('click_count', 'image_preview', 'created_at', 'updated_at')
    
    fieldsets = (
        ('Advertisement Information', {
            'fields': ('title', 'description', 'position', 'link', 'is_active')
        }),
        ('Image', {
            'fields': ('image', 'image_preview')
        }),
        ('Statistics', {
            'fields': ('click_count',),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="100" height="auto" style="border: 1px solid #ccc;"/>',
                obj.image.url
            )
        return 'No image'
    image_preview.short_description = 'Image Preview'


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'is_read', 'replied', 'created_at')
    list_filter = ('is_read', 'replied', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at',)
    actions = ['mark_as_read', 'mark_as_replied']
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'subject')
        }),
        ('Message', {
            'fields': ('message',)
        }),
        ('Status', {
            'fields': ('is_read', 'replied')
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
    mark_as_read.short_description = "Mark selected contacts as read"
    
    def mark_as_replied(self, request, queryset):
        queryset.update(replied=True)
    mark_as_replied.short_description = "Mark selected contacts as replied"


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Basic Site Information', {
            'fields': ('site_name', 'site_description')
        }),
        ('Branding', {
            'fields': ('site_logo', 'site_favicon')
        }),
        ('Contact Information', {
            'fields': ('contact_email', 'contact_phone', 'address')
        }),
        ('Social Media', {
            'fields': ('facebook_url', 'twitter_url', 'instagram_url', 'youtube_url'),
            'classes': ('collapse',)
        }),
        ('SEO Settings', {
            'fields': ('meta_keywords', 'google_analytics_id'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    
    def has_add_permission(self, request):
        # Allow only one instance
        if SiteSettings.objects.exists():
            return False
        return super().has_add_permission(request)
    
    def has_delete_permission(self, request, obj=None):
        # Prevent deletion of site settings
        return False


# Customize the admin site
admin.site.site_header = 'Kalam Jyothi E-Paper Administration'
admin.site.site_title = 'E-Paper Admin'
admin.site.index_title = 'Welcome to E-Paper Administration'
