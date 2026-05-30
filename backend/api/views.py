"""
API Views for Portfolio Backend
Handles all API endpoints and logic
"""

from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import Count, Q, Sum
from django.utils.timezone import now, timedelta
from django.core.mail import send_mail
from django.conf import settings
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Project, BlogPost, ContactMessage, Analytics, Statistics
from .serializers import (
    ProjectSerializer, ProjectDetailSerializer, BlogPostSerializer,
    ContactMessageSerializer, AnalyticsSerializer, StatisticsSerializer,
    ContactFormResponseSerializer
)


class ProjectViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Project model
    Provides CRUD operations and custom actions
    """
    
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'status', 'is_featured']
    search_fields = ['title', 'description', 'technologies']
    ordering_fields = ['created_at', 'views_count', 'likes_count', 'display_order']
    ordering = ['-is_featured', '-display_order', '-created_at']
    
    def get_serializer_class(self):
        """Use detail serializer for retrieve action"""
        if self.action == 'retrieve':
            return ProjectDetailSerializer
        return ProjectSerializer
    
    def get_permissions(self):
        """Set permissions based on action"""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]
    
    @action(detail=True, methods=['post'])
    def increment_views(self, request, slug=None):
        """Increment view count for a project"""
        project = self.get_object()
        project.mark_as_viewed()
        return Response({
            'success': True,
            'message': 'Views incremented',
            'views_count': project.views_count
        })
    
    @action(detail=True, methods=['post'])
    def like(self, request, slug=None):
        """Like a project"""
        project = self.get_object()
        project.toggle_like()
        return Response({
            'success': True,
            'message': 'Project liked',
            'likes_count': project.likes_count
        })
    
    @action(detail=False)
    def featured(self, request):
        """Get featured projects"""
        projects = self.queryset.filter(is_featured=True, status='published')
        serializer = self.get_serializer(projects, many=True)
        return Response(serializer.data)
    
    @action(detail=False)
    def trending(self, request):
        """Get trending projects by views"""
        projects = self.queryset.filter(status='published').order_by('-views_count')[:6]
        serializer = self.get_serializer(projects, many=True)
        return Response(serializer.data)
    
    @action(detail=False)
    def by_category(self, request):
        """Get projects grouped by category"""
        categories = {}
        for choice_id, choice_name in Project.CATEGORY_CHOICES:
            projects = self.queryset.filter(category=choice_id, status='published')
            categories[choice_id] = {
                'name': choice_name,
                'projects': ProjectSerializer(projects, many=True).data
            }
        return Response(categories)


class BlogPostViewSet(viewsets.ModelViewSet):
    """
    ViewSet for BlogPost model
    Provides CRUD operations for blog posts
    """
    
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'status', 'author']
    search_fields = ['title', 'content', 'excerpt', 'tags']
    ordering_fields = ['created_at', 'published_at', 'views_count', 'likes_count']
    ordering = ['-published_at', '-created_at']
    
    def get_permissions(self):
        """Set permissions based on action"""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]
    
    @action(detail=True, methods=['post'])
    def increment_views(self, request, slug=None):
        """Increment view count for a blog post"""
        post = self.get_object()
        post.views_count += 1
        post.save(update_fields=['views_count'])
        return Response({
            'success': True,
            'message': 'Views incremented',
            'views_count': post.views_count
        })
    
    @action(detail=True, methods=['post'])
    def like(self, request, slug=None):
        """Like a blog post"""
        post = self.get_object()
        post.likes_count += 1
        post.save(update_fields=['likes_count'])
        return Response({
            'success': True,
            'message': 'Post liked',
            'likes_count': post.likes_count
        })
    
    @action(detail=False)
    def latest(self, request):
        """Get latest blog posts"""
        posts = self.queryset.filter(status='published')[:5]
        serializer = self.get_serializer(posts, many=True)
        return Response(serializer.data)
    
    @action(detail=False)
    def trending(self, request):
        """Get trending blog posts"""
        posts = self.queryset.filter(status='published').order_by('-views_count')[:5]
        serializer = self.get_serializer(posts, many=True)
        return Response(serializer.data)
    
    @action(detail=False)
    def by_category(self, request):
        """Get blog posts grouped by category"""
        categories = {}
        category_list = self.queryset.filter(status='published').values_list('category', flat=True).distinct()
        for category in category_list:
            posts = self.queryset.filter(category=category, status='published')
            categories[category] = BlogPostSerializer(posts, many=True).data
        return Response(categories)


class AnalyticsViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Analytics model
    Handles analytics data collection and retrieval
    """
    
    queryset = Analytics.objects.all()
    serializer_class = AnalyticsSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['date', 'page_url', 'device_type', 'browser']
    ordering = ['-timestamp']
    
    def get_permissions(self):
        """Only admins can view analytics"""
        if self.action == 'create':
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]


class ContactFormView(APIView):
    """
    Handle contact form submissions
    """
    
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        """Process contact form submission"""
        serializer = ContactMessageSerializer(data=request.data, context={'request': request})
        
        if serializer.is_valid():
            contact_message = serializer.save()
            
            # Send email to admin
            try:
                self.send_contact_email(contact_message)
            except Exception as e:
                print(f"Error sending email: {e}")
            
            # Send confirmation email to user
            try:
                self.send_confirmation_email(contact_message)
            except Exception as e:
                print(f"Error sending confirmation email: {e}")
            
            # Update statistics
            stats = Statistics.get_or_create_default()
            stats.contact_submissions += 1
            stats.save(update_fields=['contact_submissions'])
            
            return Response({
                'success': True,
                'message': 'Message sent successfully! I will get back to you soon.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            'success': False,
            'message': 'Error processing form',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    @staticmethod
    def send_contact_email(contact_message):
        """Send email to admin about new contact"""
        subject = f'New Portfolio Contact: {contact_message.subject}'
        message = f"""
        New contact form submission:
        
        Name: {contact_message.name}
        Email: {contact_message.email}
        Subject: {contact_message.subject}
        
        Message:
        {contact_message.message}
        
        ---
        IP Address: {contact_message.ip_address}
        Date: {contact_message.created_at}
        """
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [settings.EMAIL_HOST_USER],
            fail_silently=False,
        )
    
    @staticmethod
    def send_confirmation_email(contact_message):
        """Send confirmation email to user"""
        subject = 'Portfolio Contact Confirmation'
        message = f"""
        Hi {contact_message.name},
        
        Thank you for reaching out! I received your message and will get back to you as soon as possible.
        
        Your Message:
        {contact_message.message}
        
        Best regards,
        Nathaniel
        Portfolio Owner
        """
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [contact_message.email],
            fail_silently=False,
        )


class VisitorTrackingView(APIView):
    """
    Track visitor analytics
    """
    
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        """Log visitor information"""
        serializer = AnalyticsSerializer(data=request.data, context={'request': request})
        
        if serializer.is_valid():
            serializer.save()
            
            # Update statistics
            stats = Statistics.get_or_create_default()
            stats.total_page_views += 1
            stats.save(update_fields=['total_page_views'])
            
            return Response({
                'success': True,
                'message': 'Analytics recorded'
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            'success': False,
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class StatisticsView(APIView):
    """
    Get portfolio statistics and metrics
    """
    
    permission_classes = [permissions.AllowAny]
    
    def get(self, request):
        """Get aggregated statistics"""
        stats = Statistics.get_or_create_default()
        
        # Calculate metrics
        total_projects = Project.objects.filter(status='published').count()
        total_blog_posts = BlogPost.objects.filter(status='published').count()
        total_visitors = Analytics.objects.values('ip_address').distinct().count()
        total_page_views = Analytics.objects.count()
        
        # Monthly visitors
        last_30_days = now() - timedelta(days=30)
        monthly_visitors = Analytics.objects.filter(
            timestamp__gte=last_30_days
        ).extra(select={'date': 'date(timestamp)'}).values('date').annotate(count=Count('id')).order_by('date')
        
        # Top pages
        top_pages = Analytics.objects.values('page_url', 'page_title').annotate(
            views=Count('id')
        ).order_by('-views')[:5]
        
        # Visitor demographics
        visitor_demographics = {
            'browsers': dict(Analytics.objects.values('browser').annotate(count=Count('id')).values_list('browser', 'count')),
            'devices': dict(Analytics.objects.values('device_type').annotate(count=Count('id')).values_list('device_type', 'count')),
            'os': dict(Analytics.objects.values('os').annotate(count=Count('id')).values_list('os', 'count')),
        }
        
        data = {
            'total_projects': total_projects,
            'total_blog_posts': total_blog_posts,
            'total_visitors': total_visitors,
            'total_page_views': total_page_views,
            'monthly_visitors': list(monthly_visitors),
            'top_pages': list(top_pages),
            'visitor_demographics': visitor_demographics,
        }
        
        serializer = StatisticsSerializer(stats)
        return Response({
            'statistics': serializer.data,
            'metrics': data
        })
