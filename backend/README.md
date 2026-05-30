# Portfolio Backend - Django REST API

A comprehensive Django REST API backend for a professional portfolio website. Features contact form management, project showcase, blog system, visitor analytics, and admin dashboard.

## Features

- **Project Management**: CRUD operations for portfolio projects
- **Blog System**: Create and manage blog posts
- **Contact Form**: Handle contact submissions with email notifications
- **Visitor Analytics**: Track and analyze visitor data
- **Admin Dashboard**: Comprehensive Django admin interface
- **RESTful API**: Fully documented REST endpoints
- **MongoDB Integration**: NoSQL database using Djongo
- **CORS Support**: Cross-origin requests for frontend integration
- **Email Notifications**: Automatic email sending for contact forms

## Tech Stack

- **Framework**: Django 4.2
- **API**: Django REST Framework 3.14
- **Database**: MongoDB + Djongo
- **Caching**: Redis (optional)
- **Email**: SMTP (Gmail supported)
- **Server**: Gunicorn + Whitenoise
- **CORS**: django-cors-headers

## Project Structure

```
backend/
├── portfolio/              # Main Django project
│   ├── settings.py        # Configuration
│   ├── urls.py            # URL routing
│   └── wsgi.py            # WSGI application
├── api/                   # Main API app
│   ├── models.py          # Database models
│   ├── serializers.py     # DRF serializers
│   ├── views.py           # API views
│   ├── admin.py           # Admin configuration
│   └── apps.py            # App configuration
├── manage.py              # Django management
├── requirements.txt       # Python dependencies
└── .env.example          # Environment variables template
```

## Installation

### Prerequisites

- Python 3.8+
- MongoDB 4.4+
- pip (Python package manager)
- Virtual environment (recommended)

### Setup Steps

1. **Clone the repository**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Activate virtual environment
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Make migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   # Follow prompts to create admin account
   ```

7. **Collect static files**
   ```bash
   python manage.py collectstatic --noinput
   ```

8. **Run development server**
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://localhost:8000`

## API Endpoints

### Projects
- `GET /api/projects/` - List all projects
- `POST /api/projects/` - Create new project (Admin only)
- `GET /api/projects/{slug}/` - Get project details
- `PUT /api/projects/{slug}/` - Update project (Admin only)
- `DELETE /api/projects/{slug}/` - Delete project (Admin only)
- `POST /api/projects/{slug}/increment_views/` - Increment view count
- `POST /api/projects/{slug}/like/` - Like a project
- `GET /api/projects/featured/` - Get featured projects
- `GET /api/projects/trending/` - Get trending projects
- `GET /api/projects/by_category/` - Get projects by category

### Blog Posts
- `GET /api/blog-posts/` - List all blog posts
- `POST /api/blog-posts/` - Create new blog post (Auth required)
- `GET /api/blog-posts/{slug}/` - Get blog post details
- `PUT /api/blog-posts/{slug}/` - Update blog post (Auth required)
- `DELETE /api/blog-posts/{slug}/` - Delete blog post (Auth required)
- `POST /api/blog-posts/{slug}/increment_views/` - Increment view count
- `POST /api/blog-posts/{slug}/like/` - Like a blog post
- `GET /api/blog-posts/latest/` - Get latest blog posts
- `GET /api/blog-posts/trending/` - Get trending blog posts
- `GET /api/blog-posts/by_category/` - Get blog posts by category

### Contact Form
- `POST /api/contact/` - Submit contact form
  - Fields: name, email, subject, message
  - Returns: success message and contact data

### Analytics
- `POST /api/visitor/` - Log visitor analytics
  - Fields: ip_address, user_agent, referrer, page_url, etc.
- `GET /api/analytics/` - Get analytics data (Admin only)
- `GET /api/statistics/` - Get portfolio statistics

## Database Models

### Project
- Title, slug, description
- Category, status, technologies
- Features, images, links
- View/like counters
- Featured flag, display order

### BlogPost
- Title, slug, content
- Author, category, tags
- Featured image, excerpt
- View/like/comment counters
- Estimated read time

### ContactMessage
- Name, email, subject, message
- Status (new, read, replied, spam)
- IP address, user agent
- Reply functionality

### Analytics
- Visitor IP, user agent, referrer
- Page information
- Engagement metrics
- Location, browser, OS, device type

### Statistics
- Total projects, blog posts
- Total visitors, page views
- Engagement metrics

## Admin Dashboard

Access the admin dashboard at `/admin/`

### Features
- Manage projects with bulk actions
- Manage blog posts with author assignment
- Handle contact messages with reply system
- View visitor analytics
- Manage portfolio statistics

## Email Configuration

### Gmail Setup
1. Enable 2-Factor Authentication on Gmail
2. Generate App Password at: https://myaccount.google.com/apppasswords
3. Add to `.env`:
   ```
   EMAIL_HOST_USER=your-email@gmail.com
   EMAIL_HOST_PASSWORD=your-app-password
   ```

### Other Email Providers
Update `EMAIL_HOST`, `EMAIL_PORT`, and credentials in `.env`

## Deployment

### Production Setup

1. **Update settings**
   ```python
   DEBUG = False
   ALLOWED_HOSTS = ['yourdomain.com']
   SECRET_KEY = 'your-secure-secret-key'
   ```

2. **Use Gunicorn**
   ```bash
   pip install gunicorn
   gunicorn portfolio.wsgi:application --bind 0.0.0.0:8000
   ```

3. **Set up Nginx** as reverse proxy
4. **Enable HTTPS** with SSL certificate
5. **Use environment variables** for sensitive data

### Deployment Platforms
- Heroku
- DigitalOcean
- AWS
- PythonAnywhere
- Render

## API Documentation

### Response Format

**Success Response**
```json
{
    "success": true,
    "message": "Operation completed",
    "data": {}
}
```

**Error Response**
```json
{
    "success": false,
    "message": "Error description",
    "errors": {}
}
```

### Pagination

Projects and blog posts use pagination:
- Default: 10 items per page
- Use `?page=2` to get next page

### Filtering

Projects: `?category=web&status=published`
Blog posts: `?category=technology&status=published`

### Search

Projects: `?search=react`
Blog posts: `?search=tutorial`

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Fixtures
```bash
python manage.py dumpdata > fixtures.json
python manage.py loaddata fixtures.json
```

### Monitoring
```bash
# Shell access
python manage.py shell

# Database inspection
python manage.py dbshell
```

## Troubleshooting

### MongoDB Connection Issues
- Ensure MongoDB is running: `mongod`
- Check connection string in `.env`
- Verify network access if remote MongoDB

### CORS Issues
- Add frontend URL to `CORS_ALLOWED_ORIGINS` in `.env`
- Restart Django server after changes

### Email Not Sending
- Check email credentials in `.env`
- Enable "Less secure apps" for Gmail or use App Password
- Check Django logs for error messages

### Static Files Issues
```bash
python manage.py collectstatic --clear --noinput
```

## Security

- Change `SECRET_KEY` in production
- Use environment variables for sensitive data
- Enable CSRF protection
- Use HTTPS in production
- Set `DEBUG=False` in production
- Configure secure cookies
- Use strong database password

## Performance Optimization

- Enable caching with Redis
- Use database indexes
- Implement pagination
- Optimize images
- Use CDN for static files
- Monitor with Django Debug Toolbar (dev only)

## Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## License

This project is part of a professional portfolio website.

## Support

For issues and questions:
- Email: nathanielamevor63@gmail.com
- GitHub Issues: [Create an issue]

## Changelog

### v1.0.0 (Initial Release)
- Project management system
- Blog post management
- Contact form with email
- Visitor analytics
- Admin dashboard
- REST API
- MongoDB integration
