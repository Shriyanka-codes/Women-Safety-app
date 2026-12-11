from django.urls import path
from . import views
from django.shortcuts import render

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Emergency Contacts
    path('contacts/', views.manage_contacts, name='manage_contacts'),
    path('contacts/delete/<int:id>/', views.delete_contact, name='delete_contact'),

    # SOS Alert — main feature
    path('sos/', views.trigger_sos, name='trigger_sos'),

    # Legacy redirect
    path('report/', views.report_view, name='report'),

    # Notifications
    path('notifications/', views.notifications_view, name='notifications'),

    # Map
    path('map/', views.map_view, name='map'),

    # Profile
    path('profile/', views.profile_view, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),

    # Static pages
    path('about/', lambda request: render(request, 'about.html'), name='about'),
    path('blog-legal-info/', views.blog_legal_info, name='blog_legal_info'),
]
