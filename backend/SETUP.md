# Portfolio Backend Setup Guide

Complete guide to set up the Django backend for your portfolio website.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [Running the Backend](#running-the-backend)
5. [Creating Admin User](#creating-admin-user)
6. [Frontend Integration](#frontend-integration)
7. [Troubleshooting](#troubleshooting)

## Prerequisites

Before starting, ensure you have:

- **Python 3.8+** installed ([Download](https://www.python.org/downloads/))
- **MongoDB 4.4+** installed ([Download](https://www.mongodb.com/try/download/community))
- **Git** installed ([Download](https://git-scm.com/))
- **pip** (comes with Python)
- **Virtual Environment** support (built-in Python module)

### Check Installation

```bash
# Check Python version
python --version

# Check pip
pip --version

# Check MongoDB (if installed locally)
mongod --version
```

## Installation

### Step 1: Navigate to Backend Directory

```bash
cd backend
```

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Django 4.2
- Django REST Framework
- Django CORS Headers
- Djongo (MongoDB adapter)
- And other required packages

### Step 4: Setup Environment Variables

```bash
# Copy the example .env file
cp .env.example .env
```

Then edit `.env` file with your configuration:

```
# Django Settings
SECRET_KEY=your-secret-key-change-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# MongoDB Connection
MONGO_HOST=mongodb://localhost:27017

# CORS (Frontend URL)
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000

# Email (Gmail Example)
EMAIL_HOST=smtp.gmail.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### Step 5: Run Migrations

```bash
python manage.py migrate
```

This creates the database schema.

### Step 6: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

## Configuration

### MongoDB Configuration

**Option 1: Local MongoDB**

1. Download and install MongoDB Community Edition
2. Start MongoDB service:
   - Windows: `mongod`
   - macOS: `brew services start mongodb-community`
   - Linux: `sudo systemctl start mongod`

**Option 2: MongoDB Atlas (Cloud)**

1. Create account at https://www.mongodb.com/cloud/atlas
2. Create a free cluster
3. Get connection string
4. Update `.env`:
   ```
   MONGO_HOST=mongodb+srv://username:password@cluster.mongodb.net/portfolio_db
   ```

### Email Configuration

**Gmail Setup:**

1. Enable 2-Factor Authentication
2. Generate App Password:
   - Go to https://myaccount.google.com/apppasswords
   - Select Mail and Windows Computer
   - Copy the password
3. Update `.env`:
   ```
   EMAIL_HOST_USER=your-email@gmail.com
   EMAIL_HOST_PASSWORD=xxxxxxxxxxxxxxxx
   ```

**Other Email Services:**
- SendGrid
- AWS SES
- MailChimp
- Mailgun

### CORS Configuration

Update `CORS_ALLOWED_ORIGINS` in `.env` to include your frontend URL:

```
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://yourdomain.com
```

## Running the Backend

### Development Server

```bash
python manage.py runserver
```

Server will run at: `http://localhost:8000`

API will be available at: `http://localhost:8000/api/`

### With Docker

```bash
# Build and run with docker-compose
docker-compose up

# Or just MongoDB in Docker
docker-compose up mongodb
```

## Creating Admin User

### Option 1: Interactive Command

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account:
- Username: (your username)
- Email: (your email)
- Password: (secure password)
- Confirm Password: (repeat password)

### Option 2: Non-Interactive

```bash
python manage.py createsuperuser --noinput --username admin --email admin@example.com
```

Then set password:
```bash
python manage.py changepassword admin
```

### Access Admin Dashboard

1. Start the server: `python manage.py runserver`
2. Go to: `http://localhost:8000/admin/`
3. Login with your admin credentials

## Frontend Integration

### Update API URL

In `javascript/functions.js`, update the API URL:

```javascript
const API_BASE_URL = 'http://localhost:8000/api';
```

For production:
```javascript
const API_BASE_URL = 'https://yourdomain.com/api';
```

### Test Backend Connection

Open browser console and run:
```javascript
fetch('http://localhost:8000/api/projects/')
  .then(r => r.json())
  .then(d => console.log(d))
```

## Common Tasks

### Create a Project via CLI

```bash
python manage.py shell
```

Then in Python shell:
```python
from api.models import Project

project = Project.objects.create(
    title="My Awesome Project",
    slug="my-awesome-project",
    description="Detailed description",
    short_description="Short description",
    category="web",
    status="published",
    technologies=["React", "Node.js"],
    features=["Feature 1", "Feature 2"]
)
print(project)
```

### Backup Database

```bash
# MongoDB
mongodump --out ./backup

# Restore
mongorestore ./backup
```

### View Logs

```bash
# Latest 50 lines
tail -n 50 logs/debug.log

# Real-time monitoring
tail -f logs/debug.log
```

### Check Database

```bash
python manage.py dbshell
```

## Troubleshooting

### Issue: "Connection refused" to MongoDB

**Solution:**
```bash
# Check if MongoDB is running
mongod

# Or use MongoDB Atlas cloud service
# Update MONGO_HOST in .env
```

### Issue: Module not found errors

**Solution:**
```bash
# Ensure virtual environment is activated
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: CORS errors from frontend

**Solution:**
```
# Update .env with frontend URL
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

### Issue: Email not sending

**Solution:**
1. Check email credentials in `.env`
2. Enable "Less secure apps" for Gmail
3. Use Gmail App Password instead
4. Check Django logs

### Issue: Static files not found

**Solution:**
```bash
# Collect static files
python manage.py collectstatic --noinput

# Clear cache
python manage.py collectstatic --clear --noinput
```

### Issue: Port 8000 already in use

**Solution:**
```bash
# Use different port
python manage.py runserver 8001

# Or kill the process using port 8000
# Windows: netstat -ano | findstr :8000
# macOS/Linux: lsof -ti:8000 | xargs kill -9
```

## Environment Variables Reference

```bash
# Core
SECRET_KEY              # Django secret key (change in production!)
DEBUG                   # Debug mode (False in production)
ALLOWED_HOSTS          # Allowed domains

# Database
MONGO_HOST             # MongoDB connection string

# CORS
CORS_ALLOWED_ORIGINS   # Allowed frontend domains

# Email
EMAIL_HOST             # SMTP server
EMAIL_HOST_USER        # Email address
EMAIL_HOST_PASSWORD    # Email password
DEFAULT_FROM_EMAIL     # From address
```

## Performance Tips

1. **Enable Caching:**
   - Install Redis
   - Configure in settings.py
   - Cache API responses

2. **Database Optimization:**
   - Create indexes
   - Use select_related() and prefetch_related()
   - Monitor slow queries

3. **API Optimization:**
   - Enable gzip compression
   - Use pagination
   - Implement filtering

4. **Production:**
   - Use Gunicorn with multiple workers
   - Set up Nginx reverse proxy
   - Enable CloudFlare CDN
   - Use MongoDB Atlas for database

## Next Steps

1. ✅ Backend running on `http://localhost:8000`
2. ✅ Admin dashboard at `http://localhost:8000/admin/`
3. ✅ API ready at `http://localhost:8000/api/`
4. 📝 Create initial content (projects, blog posts)
5. 🔗 Integrate with frontend
6. 🚀 Deploy to production

## Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [MongoDB Documentation](https://docs.mongodb.com/)
- [Djongo Documentation](https://www.djongomapper.com/)

## Support

For issues or questions:
- Check logs: `logs/debug.log`
- Django shell: `python manage.py shell`
- Console: Check browser developer console
- Email: nathanielamevor63@gmail.com

---

**Happy coding! 🚀**
