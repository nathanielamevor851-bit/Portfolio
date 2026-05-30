"""
API Serializers for Portfolio Backend
Handles serialization/deserialization of models
"""

from rest_framework import serializers
from .models import Project, BlogPost, ContactMessage, Analytics, Statistics
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model"""
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class ProjectSerializer(serializers.ModelSerializer):
    """Serializer for Project model"""
    
    class Meta:
        model = Project
        fields = [
            'id', 'title', 'slug', 'description', 'short_description',
            'category', 'status', 'technologies', 'features',
            'image', 'image_url', 'github_url', 'live_url',
            'views_count', 'likes_count', 'created_at', 'updated_at',
            'published_at', 'is_featured', 'display_order'
        ]
        read_only_fields = ['id', 'views_count', 'likes_count', 'created_at', 'updated_at']
        lookup_field = 'slug'


class ProjectDetailSerializer(ProjectSerializer):
    """Extended serializer for project detail view"""
    
    related_projects = serializers.SerializerMethodField()
    
    class Meta(ProjectSerializer.Meta):
        fields = ProjectSerializer.Meta.fields + ['related_projects']
    
    def get_related_projects(self, obj):
        """Get related projects from same category"""
        related = Project.objects.filter(
            category=obj.category,
            status='published'
        ).exclude(id=obj.id)[:3]
        return ProjectSerializer(related, many=True).data


class BlogPostSerializer(serializers.ModelSerializer):
    """Serializer for BlogPost model"""
    
    author_details = UserSerializer(source='author', read_only=True)
    
    class Meta:
        model = BlogPost
        fields = [
            'id', 'title', 'slug', 'author', 'author_details', 'content', 'excerpt',
            'featured_image', 'featured_image_url', 'category', 'tags', 'status',
            'views_count', 'likes_count', 'comments_count', 'created_at',
            'updated_at', 'published_at', 'estimated_read_time'
        ]
        read_only_fields = ['id', 'views_count', 'likes_count', 'comments_count', 'created_at', 'updated_at']
        lookup_field = 'slug'


class ContactMessageSerializer(serializers.ModelSerializer):
    """Serializer for ContactMessage model"""
    
    class Meta:
        model = ContactMessage
        fields = [
            'id', 'name', 'email', 'subject', 'message', 'status',
            'ip_address', 'user_agent', 'created_at', 'updated_at',
            'replied_at', 'reply_message'
        ]
        read_only_fields = ['id', 'status', 'ip_address', 'user_agent', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        """Add IP address and user agent on creation"""
        request = self.context.get('request')
        if request:
            validated_data['ip_address'] = self.get_client_ip(request)
            validated_data['user_agent'] = request.META.get('HTTP_USER_AGENT', '')
        return super().create(validated_data)
    
    @staticmethod
    def get_client_ip(request):
        """Get client IP address from request"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip


class AnalyticsSerializer(serializers.ModelSerializer):
    """Serializer for Analytics model"""
    
    class Meta:
        model = Analytics
        fields = [
            'id', 'ip_address', 'user_agent', 'referrer', 'page_url',
            'page_title', 'session_duration', 'scroll_depth', 'timestamp',
            'date', 'country', 'city', 'browser', 'os', 'device_type'
        ]
        read_only_fields = ['id', 'timestamp', 'date']


class StatisticsSerializer(serializers.ModelSerializer):
    """Serializer for Statistics model"""
    
    class Meta:
        model = Statistics
        fields = [
            'id', 'total_projects', 'total_blog_posts', 'total_visitors',
            'total_page_views', 'projects_views', 'blog_views',
            'contact_submissions', 'updated_at'
        ]
        read_only_fields = ['id', 'updated_at']


class ContactFormResponseSerializer(serializers.Serializer):
    """Response serializer for contact form submission"""
    
    success = serializers.BooleanField()
    message = serializers.CharField()
    data = ContactMessageSerializer(required=False)


class StatisticsResponseSerializer(serializers.Serializer):
    """Response serializer for statistics endpoint"""
    
    total_projects = serializers.IntegerField()
    total_blog_posts = serializers.IntegerField()
    total_visitors = serializers.IntegerField()
    total_page_views = serializers.IntegerField()
    monthly_visitors = serializers.ListField(child=serializers.DictField())
    top_pages = serializers.ListField(child=serializers.DictField())
    visitor_demographics = serializers.DictField()
