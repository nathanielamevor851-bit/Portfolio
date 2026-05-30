"""
Django Admin Configuration for Portfolio API
"""

from django.contrib import admin
from django.utils.html import format_html
from .models import Project, BlogPost, ContactMessage, Analytics, Statistics


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Admin interface for Project model"""
    
    list_display = ['title', 'category', 'status', 'is_featured', 'views_count', 'likes_count', 'created_at']
    list_filter = ['category', 'status', 'is_featured', 'created_at']
    search_fields = ['title', 'description', 'technologies']
    prepopulated_fields = {'slug': ('title',)}
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'description', 'short_description')
        }),
        ('Project Details', {
            'fields': ('category', 'status', 'technologies', 'features')
        }),
        ('Media', {
            'fields': ('image', 'image_url')
        }),
        ('Links', {
            'fields': ('github_url', 'live_url')
        }),
        ('Engagement', {
            'fields': ('views_count', 'likes_count'),
            'classes': ('collapse',)
        }),
        ('Publishing', {
            'fields': ('is_featured', 'display_order', 'published_at'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at', 'views_count', 'likes_count']
    list_editable = ['is_featured', 'status']


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    """Admin interface for BlogPost model"""
    
    list_display = ['title', 'author', 'category', 'status', 'views_count', 'published_at']
    list_filter = ['status', 'category', 'author', 'created_at', 'published_at']
    search_fields = ['title', 'content', 'excerpt', 'tags']
    prepopulated_fields = {'slug': ('title',)}
    
    fieldsets = (
        ('Content', {
            'fields': ('title', 'slug', 'author', 'excerpt', 'content')
        }),
        ('Media', {
            'fields': ('featured_image', 'featured_image_url')
        }),
        ('Metadata', {
            'fields': ('category', 'tags', 'estimated_read_time')
        }),
        ('Publishing', {
            'fields': ('status', 'published_at')
        }),
        ('Engagement', {
            'fields': ('views_count', 'likes_count', 'comments_count'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at', 'views_count', 'likes_count', 'comments_count']
    
    def save_model(self, request, obj, form, change):
        """Set author to current user when creating"""
        if not change:
            obj.author = request.user
        super().save_model(request, obj, form, change)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    """Admin interface for ContactMessage model"""
    
    list_display = ['name', 'email', 'subject', 'status_badge', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['created_at', 'updated_at', 'ip_address', 'user_agent']
    
    fieldsets = (
        ('Message Information', {
            'fields': ('name', 'email', 'subject', 'message')
        }),
        ('Response', {
            'fields': ('status', 'reply_message', 'replied_at'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('ip_address', 'user_agent', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    list_editable = ['status']
    
    def status_badge(self, obj):
        """Display status as colored badge"""
        colors = {
            'new': '#FF6B6B',
            'read': '#4ECDC4',
            'replied': '#45B7D1',
            'spam': '#95A5A6',
        }
        color = colors.get(obj.status, '#95A5A6')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 3px;">{}</span>',
            color,
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    
    actions = ['mark_as_read', 'mark_as_replied', 'mark_as_spam']
    
    def mark_as_read(self, request, queryset):
        """Action to mark messages as read"""
        updated = queryset.update(status='read')
        self.message_user(request, f'{updated} message(s) marked as read.')
    mark_as_read.short_description = 'Mark selected as read'
    
    def mark_as_replied(self, request, queryset):
        """Action to mark messages as replied"""
        from django.utils.timezone import now
        updated = queryset.update(status='replied', replied_at=now())
        self.message_user(request, f'{updated} message(s) marked as replied.')
    mark_as_replied.short_description = 'Mark selected as replied'
    
    def mark_as_spam(self, request, queryset):
        """Action to mark messages as spam"""
        updated = queryset.update(status='spam')
        self.message_user(request, f'{updated} message(s) marked as spam.')
    mark_as_spam.short_description = 'Mark selected as spam'


@admin.register(Analytics)
class AnalyticsAdmin(admin.ModelAdmin):
    """Admin interface for Analytics model"""
    
    list_display = ['ip_address', 'page_url', 'device_type', 'session_duration', 'timestamp']
    list_filter = ['date', 'device_type', 'browser', 'os']
    search_fields = ['ip_address', 'page_url', 'country', 'city']
    readonly_fields = ['timestamp', 'date']
    
    fieldsets = (
        ('Visitor Information', {
            'fields': ('ip_address', 'user_agent', 'referrer')
        }),
        ('Location', {
            'fields': ('country', 'city'),
            'classes': ('collapse',)
        }),
        ('Device Information', {
            'fields': ('browser', 'os', 'device_type'),
            'classes': ('collapse',)
        }),
        ('Engagement', {
            'fields': ('page_url', 'page_title', 'session_duration', 'scroll_depth')
        }),
        ('Timestamps', {
            'fields': ('timestamp', 'date'),
            'classes': ('collapse',)
        }),
    )
    
    list_per_page = 50
    
    def has_add_permission(self, request):
        """Disable manual adding of analytics"""
        return False


@admin.register(Statistics)
class StatisticsAdmin(admin.ModelAdmin):
    """Admin interface for Statistics model"""
    
    list_display = ['total_projects', 'total_blog_posts', 'total_visitors', 'total_page_views', 'updated_at']
    readonly_fields = ['updated_at']
    
    fieldsets = (
        ('Portfolio Metrics', {
            'fields': ('total_projects', 'total_blog_posts')
        }),
        ('Visitor Metrics', {
            'fields': ('total_visitors', 'total_page_views')
        }),
        ('Engagement Metrics', {
            'fields': ('projects_views', 'blog_views', 'contact_submissions')
        }),
        ('Metadata', {
            'fields': ('updated_at',),
            'classes': ('collapse',)
        }),
    )
    
    def has_add_permission(self, request):
        """Disable adding new statistics"""
        return True
    
    def has_delete_permission(self, request, obj=None):
        """Disable deleting statistics"""
        return False


# Customize admin site
admin.site.site_header = "Portfolio Administration"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Welcome to Portfolio Backend"
