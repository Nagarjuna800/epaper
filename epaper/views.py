from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, Http404, FileResponse
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.views.generic import ListView, DetailView
from django.utils import timezone
from django.conf import settings
from .models import (
    EPaper, Category, EPaperPage, EPaperPDF, 
    Advertisement, Contact, SiteSettings
)
from .forms import ContactForm
import mimetypes
import os


def get_site_context():
    """Common context for all views"""
    try:
        site_settings = SiteSettings.objects.first()
    except SiteSettings.DoesNotExist:
        site_settings = None
    
    return {
        'site_settings': site_settings,
        'categories': Category.objects.filter(is_active=True).annotate(epaper_count=Count('epapers')),
        'recent_epapers': EPaper.objects.filter(is_active=True).select_related('category').prefetch_related('pages')[:5],
        'advertisements': Advertisement.objects.filter(is_active=True),
    }


def home(request):
    """Home page view"""
    context = get_site_context()
    
    # Featured e-papers
    featured_epapers = EPaper.objects.filter(
        is_active=True, 
        is_featured=True
    ).select_related('category').prefetch_related('pages', 'pdf')[:6]
    
    # Latest e-papers
    latest_epapers = EPaper.objects.filter(
        is_active=True
    ).select_related('category').prefetch_related('pages', 'pdf').order_by('-publication_date')[:8]
    
    # Categories with e-paper count
    categories_with_count = Category.objects.filter(
        is_active=True
    ).annotate(epaper_count=Count('epapers')).order_by('name')
    
    context.update({
        'featured_epapers': featured_epapers,
        'latest_epapers': latest_epapers,
        'categories_with_count': categories_with_count,
        'page_title': 'Home',
    })
    
    return render(request, 'epaper/home.html', context)


def epaper_list(request):
    """List all e-papers with pagination and filtering"""
    context = get_site_context()
    
    epapers = EPaper.objects.filter(is_active=True).select_related('category').prefetch_related('pages', 'pdf')
    
    # Category filter
    category_slug = request.GET.get('category')
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug, is_active=True)
        epapers = epapers.filter(category=category)
        context['selected_category'] = category
    
    # Search filter
    search_query = request.GET.get('search')
    if search_query:
        epapers = epapers.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )
        context['search_query'] = search_query
    
    # Year filter
    year = request.GET.get('year')
    if year:
        try:
            year = int(year)
            epapers = epapers.filter(publication_date__year=year)
            context['selected_year'] = year
        except ValueError:
            pass
    
    # Pagination
    paginator = Paginator(epapers, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Available years for filter
    available_years = EPaper.objects.filter(
        is_active=True
    ).dates('publication_date', 'year', order='DESC')
    
    context.update({
        'page_obj': page_obj,
        'available_years': available_years,
        'page_title': 'E-Papers',
    })
    
    return render(request, 'epaper/epaper_list.html', context)


def epaper_detail(request, slug):
    """Detail view for a specific e-paper"""
    context = get_site_context()
    
    epaper = get_object_or_404(
        EPaper.objects.select_related('category').prefetch_related('pages'),
        slug=slug,
        is_active=True
    )
    
    # Increment view count
    epaper.increment_views()
    
    # Get related e-papers
    related_epapers = EPaper.objects.filter(
        category=epaper.category,
        is_active=True
    ).exclude(id=epaper.id)[:4]
    
    context.update({
        'epaper': epaper,
        'related_epapers': related_epapers,
        'page_title': epaper.title,
    })
    
    return render(request, 'epaper/epaper_detail.html', context)


def page_detail(request, slug, page_number):
    """View for a specific page of an e-paper"""
    context = get_site_context()
    
    epaper = get_object_or_404(EPaper, slug=slug, is_active=True)
    page = get_object_or_404(
        EPaperPage,
        epaper=epaper,
        page_number=page_number
    )
    
    # Get all pages for navigation
    all_pages = epaper.pages.all().order_by('page_number')
    
    # Find previous and next pages
    previous_page = all_pages.filter(page_number__lt=page_number).last()
    next_page = all_pages.filter(page_number__gt=page_number).first()
    
    context.update({
        'epaper': epaper,
        'page': page,
        'all_pages': all_pages,
        'previous_page': previous_page,
        'next_page': next_page,
        'page_title': f"{epaper.title} - Page {page_number}",
    })
    
    return render(request, 'epaper/page_detail.html', context)


def category_detail(request, slug):
    """View for a specific category"""
    context = get_site_context()
    
    category = get_object_or_404(Category, slug=slug, is_active=True)
    epapers = EPaper.objects.filter(
        category=category,
        is_active=True
    ).select_related('category').prefetch_related('pages', 'pdf').order_by('-publication_date')
    
    # Pagination
    paginator = Paginator(epapers, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context.update({
        'category': category,
        'page_obj': page_obj,
        'page_title': f"Category: {category.name}",
    })
    
    return render(request, 'epaper/category_detail.html', context)


def download_pdf(request, slug):
    """Download PDF file for an e-paper"""
    epaper = get_object_or_404(EPaper, slug=slug, is_active=True)
    
    try:
        pdf = epaper.pdf
        if pdf.pdf_file:
            # Increment download count
            pdf.increment_downloads()
            
            # Serve file
            response = FileResponse(
                pdf.pdf_file.open('rb'),
                content_type='application/pdf'
            )
            response['Content-Disposition'] = f'attachment; filename="{epaper.title}.pdf"'
            return response
        else:
            raise Http404("PDF file not found")
    except EPaperPDF.DoesNotExist:
        raise Http404("PDF not available for this e-paper")


def about(request):
    """About page"""
    context = get_site_context()
    context['page_title'] = 'About Us'
    return render(request, 'epaper/about.html', context)


def privacy_policy(request):
    """Privacy policy page"""
    context = get_site_context()
    context['page_title'] = 'Privacy Policy'
    return render(request, 'epaper/privacy_policy.html', context)


def contact(request):
    """Contact page"""
    context = get_site_context()
    
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_obj = form.save()
            messages.success(
                request, 
                'Thank you for your message. We will get back to you soon!'
            )
            return redirect('epaper:contact')
    else:
        form = ContactForm()
    
    context.update({
        'form': form,
        'page_title': 'Contact Us',
    })
    
    return render(request, 'epaper/contact.html', context)


def search(request):
    """Search functionality"""
    context = get_site_context()
    
    query = request.GET.get('q', '').strip()
    results = []
    
    if query:
        results = EPaper.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query),
            is_active=True
        ).select_related('category').prefetch_related('pages', 'pdf').distinct()
        
        # Pagination
        paginator = Paginator(results, 10)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
    else:
        page_obj = None
    
    context.update({
        'query': query,
        'page_obj': page_obj,
        'page_title': f'Search Results for "{query}"' if query else 'Search',
    })
    
    return render(request, 'epaper/search.html', context)


def ad_click(request, ad_id):
    """Track advertisement clicks"""
    try:
        ad = Advertisement.objects.get(id=ad_id, is_active=True)
        ad.increment_clicks()
        
        if ad.link:
            return redirect(ad.link)
        else:
            return redirect('epaper:home')
    except Advertisement.DoesNotExist:
        return redirect('epaper:home')
