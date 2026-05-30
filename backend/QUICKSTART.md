# 🚀 Backend Setup - Quick Start

Your professional Django backend is ready! Follow these steps to get started.

## ✅ What's Included

- ✨ **Django 4.2 REST API** - Professional API framework
- 📊 **MongoDB Integration** - NoSQL database with Djongo
- 🗄️ **5 Complete Models**:
  - Projects (with views/likes tracking)
  - Blog Posts (with author & tags)
  - Contact Messages (with reply system)
  - Analytics (visitor tracking)
  - Statistics (metrics aggregation)
- 🔐 **Admin Dashboard** - Full CRUD management
- 📧 **Email System** - Contact form notifications
- 📈 **Analytics Tracking** - Visitor data collection
- 🔗 **CORS Support** - Frontend integration ready
- 🐳 **Docker Support** - Easy containerization

## 🚀 Get Started in 5 Minutes

### 1. Install Dependencies
```bash
cd backend
python -m venv venv
# Activate venv (Windows: venv\Scripts\activate)
pip install -r requirements.txt
```

### 2. Configure Environment
```bash
cp .env.example .env
# Edit .env with your settings
```

### 3. Setup Database
```bash
python manage.py migrate
```

### 4. Create Admin User
```bash
python manage.py createsuperuser
```

### 5. Run Server
```bash
python manage.py runserver
```

✅ Server ready at: **http://localhost:8000**
✅ Admin at: **http://localhost:8000/admin/**
✅ API at: **http://localhost:8000/api/**

## 📚 Documentation

- **[SETUP.md](SETUP.md)** - Complete setup guide
- **[README.md](README.md)** - Full documentation
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Technical architecture
- **[API_TESTING.md](API_TESTING.md)** - API testing guide

## 🔑 Key Endpoints

```
# Projects
GET  /api/projects/              - List all
POST /api/projects/              - Create (Admin)
GET  /api/projects/{slug}/       - Get details
GET  /api/projects/featured/     - Featured
GET  /api/projects/trending/     - Trending

# Blog
GET  /api/blog-posts/            - List all
POST /api/blog-posts/            - Create (Auth)
GET  /api/blog-posts/{slug}/     - Get details
GET  /api/blog-posts/latest/     - Latest

# Contact & Analytics
POST /api/contact/               - Submit form
POST /api/visitor/               - Log analytics
GET  /api/statistics/            - Get stats
```

## ⚙️ Configuration Tips

### MongoDB
```bash
# Local: Start MongoDB
mongod

# Cloud: Use MongoDB Atlas
# https://www.mongodb.com/cloud/atlas
```

### Email (Gmail Example)
1. Enable 2-Factor Auth on Gmail
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Add to `.env`:
   ```
   EMAIL_HOST_USER=your-email@gmail.com
   EMAIL_HOST_PASSWORD=your-app-password
   ```

### CORS (Frontend URL)
Update `.env`:
```
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

## 🧪 Test the API

### Using cURL
```bash
# Get all projects
curl http://localhost:8000/api/projects/

# Submit contact form
curl -X POST http://localhost:8000/api/contact/ \
  -H "Content-Type: application/json" \
  -d '{"name":"John","email":"john@example.com","subject":"Test","message":"Hello"}'
```

### Using Python
```python
import requests

# Get projects
response = requests.get('http://localhost:8000/api/projects/')
print(response.json())

# Submit contact
response = requests.post('http://localhost:8000/api/contact/', json={
    'name': 'John',
    'email': 'john@example.com',
    'subject': 'Test',
    'message': 'Hello'
})
print(response.json())
```

## 🐳 Docker Setup

```bash
# Run with Docker
docker-compose up

# Only MongoDB in Docker
docker-compose up mongodb
```

## 📱 Frontend Integration

### Update API URL
In `javascript/functions.js`:
```javascript
const API_BASE_URL = 'http://localhost:8000/api';
```

### Test Connection
```javascript
fetch('http://localhost:8000/api/projects/')
  .then(r => r.json())
  .then(d => console.log(d))
```

## 🛠️ Useful Commands

```bash
# Create project via CLI
python manage.py shell

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic

# Backup database
mongodump --out ./backup

# View logs
tail -f logs/debug.log

# Check system
python manage.py check
```

## 🚨 Troubleshooting

### MongoDB Connection Error
```bash
# Make sure MongoDB is running
mongod
```

### CORS Error
Update `CORS_ALLOWED_ORIGINS` in `.env`

### Email Not Sending
- Check credentials in `.env`
- Use console backend for testing
- Check logs: `logs/debug.log`

## 📦 Project Structure

```
backend/
├── portfolio/          # Django project
│   ├── settings.py    # Configuration
│   ├── urls.py        # Routes
│   └── wsgi.py        # WSGI
├── api/               # Main app
│   ├── models.py      # Database
│   ├── views.py       # Logic
│   ├── serializers.py # Serialization
│   └── admin.py       # Admin
├── manage.py          # CLI
├── requirements.txt   # Dependencies
└── README.md          # Docs
```

## 🔒 Production Checklist

Before deploying:
- [ ] Change SECRET_KEY
- [ ] Set DEBUG = False
- [ ] Update ALLOWED_HOSTS
- [ ] Use MongoDB Atlas
- [ ] Configure email service
- [ ] Enable HTTPS
- [ ] Set environment variables
- [ ] Run security checks
- [ ] Set up monitoring
- [ ] Configure backups

## 🎓 Next Steps

1. ✅ Backend running locally
2. ✅ Admin dashboard accessible
3. 📝 Create initial content
4. 🔗 Connect frontend
5. 🧪 Test API endpoints
6. 🚀 Deploy to production

## 📞 Support

Need help?
- Check **SETUP.md** for detailed setup
- See **ARCHITECTURE.md** for technical details
- Review **API_TESTING.md** for examples
- Check logs: `logs/debug.log`

## 🎉 You're All Set!

Your backend is ready to power your portfolio website!

**Happy coding! 🚀**

---

**Admin Dashboard**: http://localhost:8000/admin/
**API Documentation**: http://localhost:8000/api/
**Setup Guide**: SETUP.md
