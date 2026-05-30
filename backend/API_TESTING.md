# Backend API Testing Guide

## Quick Start

### 1. Installation Quick Reference
```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env

# Run migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Start server
python manage.py runserver
```

### 2. Admin Dashboard
- URL: http://localhost:8000/admin/
- Login with superuser credentials
- Manage projects, blog posts, and contact messages

## API Testing with cURL or Postman

### Base URL
```
http://localhost:8000/api/
```

### Testing Endpoints

#### Get All Projects
```bash
curl -X GET http://localhost:8000/api/projects/
```

#### Get Featured Projects
```bash
curl -X GET http://localhost:8000/api/projects/featured/
```

#### Get Project by Slug
```bash
curl -X GET http://localhost:8000/api/projects/e-commerce-platform/
```

#### Create Project (Admin Only)
```bash
curl -X POST http://localhost:8000/api/projects/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "New Project",
    "slug": "new-project",
    "description": "Project description",
    "short_description": "Short desc",
    "category": "web",
    "status": "published",
    "technologies": ["React", "Node.js"],
    "features": ["Feature 1", "Feature 2"]
  }'
```

#### Submit Contact Form
```bash
curl -X POST http://localhost:8000/api/contact/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "subject": "Portfolio Inquiry",
    "message": "I am interested in your services."
  }'
```

#### Get Statistics
```bash
curl -X GET http://localhost:8000/api/statistics/
```

#### Log Visitor Analytics
```bash
curl -X POST http://localhost:8000/api/visitor/ \
  -H "Content-Type: application/json" \
  -d '{
    "ip_address": "192.168.1.1",
    "user_agent": "Mozilla/5.0...",
    "page_url": "http://example.com/projects",
    "page_title": "Projects",
    "session_duration": 300,
    "scroll_depth": 75,
    "device_type": "desktop"
  }'
```

## Frontend Integration

### 1. Contact Form Submission
```javascript
// JavaScript fetch example
const contactForm = document.querySelector('.contact-form');

contactForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const formData = {
        name: document.querySelector('input[name="name"]').value,
        email: document.querySelector('input[name="email"]').value,
        subject: 'Contact Form',
        message: document.querySelector('textarea[name="message"]').value
    };
    
    try {
        const response = await fetch('/api/contact/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        if (data.success) {
            alert('Message sent successfully!');
            contactForm.reset();
        }
    } catch (error) {
        console.error('Error:', error);
    }
});
```

### 2. Track Visitor Analytics
```javascript
// Log visitor when page loads
async function trackVisitor() {
    const analyticsData = {
        ip_address: '0.0.0.0', // Backend will get real IP
        user_agent: navigator.userAgent,
        page_url: window.location.href,
        page_title: document.title,
        session_duration: 0,
        scroll_depth: 0,
        device_type: /Mobile|Android|iPhone/.test(navigator.userAgent) ? 'mobile' : 'desktop'
    };
    
    try {
        const response = await fetch('/api/visitor/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(analyticsData)
        });
    } catch (error) {
        console.error('Analytics error:', error);
    }
}

// Call on page load
window.addEventListener('load', trackVisitor);
```

### 3. Fetch Projects
```javascript
async function getProjects() {
    try {
        const response = await fetch('/api/projects/');
        const projects = await response.json();
        displayProjects(projects.results);
    } catch (error) {
        console.error('Error fetching projects:', error);
    }
}

function displayProjects(projects) {
    const container = document.querySelector('.projects-container');
    projects.forEach(project => {
        const html = `
            <div class="project">
                <h3>${project.title}</h3>
                <p>${project.short_description}</p>
                <a href="/api/projects/${project.slug}/increment_views/" method="post">View Project</a>
            </div>
        `;
        container.innerHTML += html;
    });
}

getProjects();
```

## Common Issues & Solutions

### Issue: MongoDB Connection Refused
**Solution:**
```bash
# Start MongoDB
mongod

# Or use MongoDB Atlas
# Update MONGO_HOST in .env to your connection string
```

### Issue: CORS Errors
**Solution:**
```python
# In settings.py, ensure frontend URL is in:
CORS_ALLOWED_ORIGINS = ['http://localhost:3000']
```

### Issue: Email Not Sending
**Solution:**
```bash
# Use console backend for testing
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend

# Or configure real SMTP in production
```

## Production Deployment Checklist

- [ ] Change SECRET_KEY
- [ ] Set DEBUG = False
- [ ] Update ALLOWED_HOSTS
- [ ] Configure MongoDB Atlas
- [ ] Set up email service (SendGrid, AWS SES, etc.)
- [ ] Enable HTTPS
- [ ] Set up backups
- [ ] Configure monitoring
- [ ] Set up CDN
- [ ] Enable caching
- [ ] Run security checks

## Useful Django Commands

```bash
# Create new admin user
python manage.py createsuperuser

# Export data
python manage.py dumpdata > backup.json

# Import data
python manage.py loaddata backup.json

# Check for issues
python manage.py check

# Database shell
python manage.py dbshell

# Interactive shell
python manage.py shell
```

## Performance Monitoring

### Check Slow Queries
```python
# In Django shell
from django.db import connections
from django.test.utils import CaptureQueriesContext

with CaptureQueriesContext(connections['default']) as ctx:
    # Your code here
    pass

print(len(ctx.captured_queries), 'queries')
```

### Monitor with Django Extensions
```bash
pip install django-extensions
python manage.py runserver_plus  # Debug toolbar
```
