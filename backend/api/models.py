"""
API Models for Portfolio Backend
Includes Project, BlogPost, ContactMessage, and Analytics models
"""

from django.db import models
from django.contrib.auth.models import User
from django.core.validators import URLValidator
from django.utils.timezone import now
import uuid

class Project(models.Model):
    """Project model for portfolio projects"""
    
    CATEGORY_CHOICES = [
        ('web', 'Web Development'),
        ('mobile', 'Mobile App'),
        ('desktop', 'Desktop Application'),
        ('data', 'Data Science'),
        ('other', 'Other'),
    ]
    
    STATUS_CHOICES = [
        ('planning', 'Planning'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('published', 'Published'),
    ]
    
    id = models.CharField(max_length=36, primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    short_description = models.CharField(max_length=500)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='web')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='completed')
    
    # Project details
    technologies = models.JSONField(default=list, help_text="List of technologies used: ['React', 'Node.js', 'MongoDB']")
    features = models.JSONField(default=list, help_text="List of project features")
    
    # Media
    image = models.ImageField(upload_to='projects/', null=True, blank=True)
    image_url = models.URLField(null=True, blank=True, validators=[URLValidator()])
    
    # Links
    github_url = models.URLField(null=True, blank=True)
    live_url = models.URLField(null=True, blank=True)
    
    # Metrics
    views_count = models.IntegerField(default=0)
    likes_count = models.IntegerField(default=0)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    display_order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-is_featured', '-display_order', '-created_at']
        verbose_name_plural = 'Projects'
        indexes = [
            models.Index(fields=['status', '-created_at']),
            models.Index(fields=['category', '-views_count']),
        ]
    
    def __str__(self):
        return self.title
    
    def mark_as_viewed(self):
        """Increment view count"""
        self.views_count += 1
        self.save(update_fields=['views_count'])
    
    def toggle_like(self):
        """Toggle like status"""
        self.likes_count += 1
        self.save(update_fields=['likes_count'])


class BlogPost(models.Model):
    """Blog post model for portfolio blog"""
    
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]
    
    id = models.CharField(max_length=36, primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(unique=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blog_posts')
    
    content = models.TextField()
    excerpt = models.CharField(max_length=500)
    featured_image = models.ImageField(upload_to='blog/', null=True, blank=True)
    featured_image_url = models.URLField(null=True, blank=True)
    
    category = models.CharField(max_length=100)
    tags = models.JSONField(default=list, help_text="List of tags for the blog post")
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    
    # Engagement metrics
    views_count = models.IntegerField(default=0)
    likes_count = models.IntegerField(default=0)
    comments_count = models.IntegerField(default=0)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(null=True, blank=True)
    estimated_read_time = models.IntegerField(default=5, help_text="Estimated read time in minutes")
    
    class Meta:
        ordering = ['-published_at', '-created_at']
        verbose_name_plural = 'Blog Posts'
        indexes = [
            models.Index(fields=['status', '-published_at']),
            models.Index(fields=['author', 'status']),
        ]
    
    def __str__(self):
        return self.title
    
    def get_read_time(self):
        """Calculate estimated read time"""
        word_count = len(self.content.split())
        read_time = max(1, word_count // 200)
        return read_time


class ContactMessage(models.Model):
    """Contact form submissions"""
    
    STATUS_CHOICES = [
        ('new', 'New'),
        ('read', 'Read'),
        ('replied', 'Replied'),
        ('spam', 'Spam'),
    ]
    
    id = models.CharField(max_length=36, primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=300)
    message = models.TextField()
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    
    replied_at = models.DateTimeField(null=True, blank=True)
    reply_message = models.TextField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Contact Messages'
        indexes = [
            models.Index(fields=['status', '-created_at']),
            models.Index(fields=['email']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.subject}"
    
    def mark_as_read(self):
        """Mark message as read"""
        self.status = 'read'
        self.save(update_fields=['status'])
    
    def mark_as_replied(self):
        """Mark message as replied"""
        self.status = 'replied'
        self.replied_at = now()
        self.save(update_fields=['status', 'replied_at'])


class Analytics(models.Model):
    """Visitor analytics and tracking"""
    
    id = models.CharField(max_length=36, primary_key=True, default=uuid.uuid4, editable=False)
    
    # Visitor information
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField()
    referrer = models.URLField(null=True, blank=True)
    
    # Page information
    page_url = models.URLField()
    page_title = models.CharField(max_length=200, null=True, blank=True)
    
    # Engagement
    session_duration = models.IntegerField(default=0, help_text="Duration in seconds")
    scroll_depth = models.IntegerField(default=0, help_text="Scroll depth percentage")
    
    # Metadata
    timestamp = models.DateTimeField(auto_now_add=True)
    date = models.DateField(auto_now_add=True)
    country = models.CharField(max_length=100, null=True, blank=True)
    city = models.CharField(max_length=100, null=True, blank=True)
    browser = models.CharField(max_length=100, null=True, blank=True)
    os = models.CharField(max_length=100, null=True, blank=True)
    device_type = models.CharField(max_length=50, null=True, blank=True)
    
    class Meta:
        ordering = ['-timestamp']
        verbose_name_plural = 'Analytics'
        indexes = [
            models.Index(fields=['date']),
            models.Index(fields=['ip_address', 'date']),
        ]
    
    def __str__(self):
        return f"{self.ip_address} - {self.page_url} - {self.timestamp}"


class Statistics(models.Model):
    """Portfolio statistics and metrics"""
    
    id = models.CharField(max_length=36, primary_key=True, default=uuid.uuid4, editable=False)
    
    total_projects = models.IntegerField(default=0)
    total_blog_posts = models.IntegerField(default=0)
    total_visitors = models.IntegerField(default=0)
    total_page_views = models.IntegerField(default=0)
    
    projects_views = models.IntegerField(default=0)
    blog_views = models.IntegerField(default=0)
    contact_submissions = models.IntegerField(default=0)
    
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = 'Statistics'
    
    def __str__(self):
        return f"Statistics - Updated: {self.updated_at}"
    
    @classmethod
    def get_or_create_default(cls):
        """Get or create default statistics instance"""
        obj, created = cls.objects.get_or_create(pk='default')
        return obj
