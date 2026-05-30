"""
Main URL Configuration for Portfolio Backend
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from api import views

# Create router for API endpoints
router = DefaultRouter()
router.register(r'projects', views.ProjectViewSet, basename='project')
router.register(r'blog-posts', views.BlogPostViewSet, basename='blogpost')
router.register(r'analytics', views.AnalyticsViewSet, basename='analytics')

urlpatterns = [
    # Admin interface
    path('admin/', admin.site.urls),
    
    # API endpoints
    path('api/', include(router.urls)),
    path('api/contact/', views.ContactFormView.as_view(), name='contact-form'),
    path('api/statistics/', views.StatisticsView.as_view(), name='statistics'),
    path('api/visitor/', views.VisitorTrackingView.as_view(), name='visitor-tracking'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
