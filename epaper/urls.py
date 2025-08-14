from django.urls import path
from . import views

app_name = 'epaper'

urlpatterns = [
    # Home page
    path('', views.home, name='home'),
    
    # E-paper related URLs
    path('epapers/', views.epaper_list, name='epaper_list'),
    path('epaper/<slug:slug>/', views.epaper_detail, name='epaper_detail'),
    path('epaper/<slug:slug>/page/<int:page_number>/', views.page_detail, name='page_detail'),
    path('epaper/<slug:slug>/download/', views.download_pdf, name='download_pdf'),
    
    # Category URLs
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
    
    # Static pages
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('privacy-policy/', views.privacy_policy, name='privacy_policy'),
    
    # Utility URLs
    path('search/', views.search, name='search'),
    path('ad-click/<int:ad_id>/', views.ad_click, name='ad_click'),
]
