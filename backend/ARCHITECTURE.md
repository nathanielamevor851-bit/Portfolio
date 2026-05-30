# Portfolio Backend - Architecture & Documentation

## Overview

The Portfolio Backend is a comprehensive Django REST API built with:
- **Django 4.2** - Web framework
- **Django REST Framework** - REST API
- **MongoDB** - Database (via Djongo)
- **Redis** - Caching (optional)

## Project Structure

```
backend/
├── portfolio/                 # Main Django project
│   ├── __init__.py
│   ├── settings.py           # Configuration
│   ├── urls.py               # URL routing
│   └── wsgi.py               # WSGI application
│
├── api/                      # Main API app
│   ├── models.py             # Database models
│   ├── serializers.py        # DRF serializers
│   ├── views.py              # API views
│   ├── admin.py              # Admin configuration
│   ├── apps.py               # App config
│   └── __init__.py
│
├── manage.py                 # Django CLI tool
├── requirements.txt          # Python dependencies
├── .env.example              # Environment template
├── Dockerfile                # Docker configuration
├── docker-compose.yml        # Docker compose
├── README.md                 # Main documentation
├── SETUP.md                  # Setup guide
├── API_TESTING.md            # Testing guide
└── .gitignore               # Git ignore rules
```

## Database Models

### 1. Project Model
Stores portfolio projects with full CRUD operations.

**Fields:**
- `id` - UUID primary key
- `title` - Project title (unique)
- `slug` - URL-friendly identifier
- `description` - Full project description
- `short_description` - Brief summary
- `category` - Project type (web, mobile, desktop, data, other)
- `status` - Project state (planning, in_progress, completed, published)
- `technologies` - JSON list of tech stack
- `features` - JSON list of features
- `image` - Project image upload
- `image_url` - Alternative image URL
- `github_url` - GitHub repository link
- `live_url` - Live project URL
- `views_count` - Number of views
- `likes_count` - Number of likes
- `is_featured` - Featured flag
- `display_order` - Sorting order
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp
- `published_at` - Publication date

**Methods:**
- `mark_as_viewed()` - Increment view count
- `toggle_like()` - Increment like count

### 2. BlogPost Model
Manages blog articles with author information.

**Fields:**
- `id` - UUID primary key
- `title` - Post title (unique)
- `slug` - URL-friendly identifier
- `author` - Foreign key to User
- `content` - Full article content
- `excerpt` - Short preview
- `featured_image` - Article image
- `featured_image_url` - Alternative image URL
- `category` - Topic category
- `tags` - JSON list of tags
- `status` - Post state (draft, published, archived)
- `views_count` - Number of views
- `likes_count` - Number of likes
- `comments_count` - Number of comments
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp
- `published_at` - Publication date
- `estimated_read_time` - Minutes to read

**Methods:**
- `get_read_time()` - Calculate reading time

### 3. ContactMessage Model
Handles contact form submissions.

**Fields:**
- `id` - UUID primary key
- `name` - Visitor name
- `email` - Visitor email
- `subject` - Message subject
- `message` - Message content
- `status` - Message state (new, read, replied, spam)
- `ip_address` - Visitor IP address
- `user_agent` - Browser info
- `replied_at` - Reply timestamp
- `reply_message` - Admin response
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

**Methods:**
- `mark_as_read()` - Mark as read
- `mark_as_replied()` - Mark as replied

### 4. Analytics Model
Tracks visitor data and engagement.

**Fields:**
- `id` - UUID primary key
- `ip_address` - Visitor IP
- `user_agent` - Browser string
- `referrer` - Referrer URL
- `page_url` - Visited page URL
- `page_title` - Page title
- `session_duration` - Time spent (seconds)
- `scroll_depth` - Scroll percentage
- `timestamp` - Visit time
- `date` - Visit date
- `country` - Visitor country
- `city` - Visitor city
- `browser` - Browser name
- `os` - Operating system
- `device_type` - Device type

### 5. Statistics Model
Aggregated portfolio metrics.

**Fields:**
- `total_projects` - Total projects count
- `total_blog_posts` - Total blog posts
- `total_visitors` - Unique visitors
- `total_page_views` - Total page views
- `projects_views` - Project section views
- `blog_views` - Blog section views
- `contact_submissions` - Contact form submissions
- `updated_at` - Last update time

**Methods:**
- `get_or_create_default()` - Get or create default instance

## API Endpoints

### Projects Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/api/projects/` | - | List all projects |
| POST | `/api/projects/` | Admin | Create project |
| GET | `/api/projects/{slug}/` | - | Get project details |
| PUT | `/api/projects/{slug}/` | Admin | Update project |
| DELETE | `/api/projects/{slug}/` | Admin | Delete project |
| POST | `/api/projects/{slug}/increment_views/` | - | Increment views |
| POST | `/api/projects/{slug}/like/` | - | Like project |
| GET | `/api/projects/featured/` | - | Featured projects |
| GET | `/api/projects/trending/` | - | Trending projects |
| GET | `/api/projects/by_category/` | - | Projects by category |

### Blog Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/api/blog-posts/` | - | List blog posts |
| POST | `/api/blog-posts/` | Auth | Create post |
| GET | `/api/blog-posts/{slug}/` | - | Get post details |
| PUT | `/api/blog-posts/{slug}/` | Auth | Update post |
| DELETE | `/api/blog-posts/{slug}/` | Auth | Delete post |
| POST | `/api/blog-posts/{slug}/increment_views/` | - | Increment views |
| POST | `/api/blog-posts/{slug}/like/` | - | Like post |
| GET | `/api/blog-posts/latest/` | - | Latest posts |
| GET | `/api/blog-posts/trending/` | - | Trending posts |
| GET | `/api/blog-posts/by_category/` | - | Posts by category |

### Contact & Analytics

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/contact/` | - | Submit contact form |
| POST | `/api/visitor/` | - | Log analytics |
| GET | `/api/statistics/` | - | Get statistics |
| GET | `/api/analytics/` | Admin | View all analytics |

## Request/Response Format

### Success Response
```json
{
    "success": true,
    "message": "Operation completed",
    "data": {
        "id": "...",
        "title": "..."
    }
}
```

### Error Response
```json
{
    "success": false,
    "message": "Error description",
    "errors": {
        "field": ["error message"]
    }
}
```

### Paginated Response
```json
{
    "count": 50,
    "next": "http://api.example.com/api/projects/?page=2",
    "previous": null,
    "results": [...]
}
```

## Authentication

- **Public Endpoints**: No authentication required
- **Admin Endpoints**: Requires `IsAdminUser` permission
- **Authenticated Endpoints**: Requires `IsAuthenticated` permission

## Filtering & Searching

### Projects Filtering
```
GET /api/projects/?category=web&status=published
```

### Projects Search
```
GET /api/projects/?search=react
```

### Blog Posts Filtering
```
GET /api/blog-posts/?category=technology&status=published
```

## Pagination

Default page size: 10 items

```
GET /api/projects/?page=2
```

## Admin Dashboard Features

### Project Admin
- View all projects with bulk actions
- Edit/delete projects
- Filter by category and status
- Mark as featured
- Manage display order

### Blog Admin
- Manage blog posts
- Auto-assign author
- Filter by status and category
- Track engagement metrics

### Contact Admin
- View contact submissions
- Mark as read/replied/spam
- Reply to messages
- Export contact data

### Analytics Admin
- View visitor analytics
- Filter by date and device
- Track page visits
- Monitor engagement

## Email Integration

### Contact Form Emails
1. **Admin Notification** - Notifies admin of new contact
2. **User Confirmation** - Confirms message received

### Email Template Variables
```python
{contact_message.name}
{contact_message.email}
{contact_message.subject}
{contact_message.message}
{contact_message.created_at}
```

## Security Features

1. **CSRF Protection** - Django CSRF middleware
2. **CORS Validation** - Allowed origins configuration
3. **Input Validation** - Serializer validation
4. **SQL Injection Prevention** - ORM usage
5. **XSS Prevention** - Template escaping
6. **Rate Limiting** - Can be added via middleware
7. **HTTPS Support** - Production-ready

## Performance Optimization

### Database Indexes
- Project: `status`, `created_at`
- BlogPost: `status`, `published_at`
- ContactMessage: `status`, `email`
- Analytics: `date`, `ip_address`

### Query Optimization
- Use `select_related()` for foreign keys
- Use `prefetch_related()` for relationships
- Implement pagination
- Cache frequently accessed data

### Caching Strategies
- Cache project lists
- Cache blog post lists
- Cache statistics
- Use Redis for session caching

## Deployment Checklist

- [ ] Change SECRET_KEY
- [ ] Set DEBUG = False
- [ ] Update ALLOWED_HOSTS
- [ ] Configure MongoDB Atlas
- [ ] Setup email service
- [ ] Enable HTTPS/SSL
- [ ] Set up backups
- [ ] Configure monitoring
- [ ] Set up CDN
- [ ] Enable caching
- [ ] Run security checks
- [ ] Set up logging
- [ ] Configure rate limiting

## Monitoring & Logging

### Log Files
- Location: `logs/debug.log`
- Format: Verbose with timestamps
- Handlers: Console and file

### Monitoring Metrics
- Request count
- Response times
- Error rates
- Database queries
- Cache hit rate

## API Rate Limiting

Recommended for production:
```python
from rest_framework.throttling import UserRateThrottle

class UserRateThrottle(UserRateThrottle):
    scope = 'user'
    THROTTLE_RATES = {
        'user': '1000/hour'
    }
```

## CORS Configuration

Update for your domain:
```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "https://yourdomain.com"
]
```

## Environment Variables

All sensitive data should use environment variables:
- SECRET_KEY
- DATABASE_URL
- EMAIL credentials
- API keys
- Debug mode

Never commit `.env` file to version control.

## Backup Strategy

### MongoDB Backups
```bash
# Full backup
mongodump --out ./backups

# Restore
mongorestore ./backups

# Atlas automated backups
# Enable in MongoDB Atlas dashboard
```

### Regular Schedule
- Daily backups
- Weekly snapshots
- Monthly archives
- Off-site storage

## Monitoring Stack

Recommended tools:
- **Logging**: Django logging + Sentry
- **Monitoring**: New Relic or Datadog
- **Alerts**: Email or Slack notifications
- **Metrics**: Prometheus + Grafana

## Scaling Considerations

### Horizontal Scaling
- Load balancer (Nginx)
- Multiple Django instances
- Separate database server
- Redis cache cluster

### Database Optimization
- Connection pooling
- Read replicas
- Sharding strategy
- Query caching

## Development Best Practices

1. **Code Style**: Follow PEP 8
2. **Type Hints**: Use type annotations
3. **Testing**: Write unit and integration tests
4. **Documentation**: Keep docs updated
5. **Version Control**: Meaningful commits
6. **Code Review**: Review before merge
7. **CI/CD**: Automate deployments

## Contributing Guidelines

1. Create feature branch
2. Make changes
3. Write tests
4. Update documentation
5. Submit pull request
6. Code review
7. Merge and deploy

## License

This project is part of a professional portfolio.

## Contact

For support or questions:
- Email: nathanielamevor63@gmail.com
- GitHub: [Your GitHub]
- LinkedIn: [Your LinkedIn]

---

**Last Updated**: April 2026
**Version**: 1.0.0
