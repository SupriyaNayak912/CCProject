# AWS Deployment Summary

## Project: AI-Powered Assignment Grading System

**Date**: October 16, 2025
**Student**: Shambhavi Patil

---

## AWS Services Used

### 1. Amazon EC2 (Backend)
- **Service**: Elastic Compute Cloud
- **Purpose**: Running Django REST API
- **Instance Type**: t2.micro (Free tier)
- **OS**: Ubuntu 22.04 LTS
- **Public IP**: 34.227.195.19
- **API Endpoint**: http://34.227.195.19/api/
- **Status**: ✅ Running

**What it does:**
- Handles user authentication (JWT tokens)
- Manages assignments, submissions, evaluations
- AI-powered grading using scikit-learn
- Plagiarism detection
- RESTful API endpoints

### 2. Amazon S3 (Frontend)
- **Service**: Simple Storage Service
- **Purpose**: Static website hosting for React app
- **Bucket Name**: aies-app-2025
- **Website URL**: http://aies-app-2025.s3-website-us-east-1.amazonaws.com
- **Status**: ✅ Live

**What it does:**
- Hosts React TypeScript frontend
- Provides user interface for teachers and students
- Makes API calls to EC2 backend
- Static file serving with high availability

---

## Architecture

```
User Browser
    ↓
S3 Static Website (Frontend - React)
    ↓ (API Calls)
EC2 Instance (Backend - Django REST API)
    ↓
SQLite Database (on EC2)
```

---

## Features Deployed

### For Teachers:
- ✅ Create assignments with model answers
- ✅ View all student submissions
- ✅ See AI-generated scores and plagiarism detection
- ✅ Modify final scores
- ✅ Provide feedback to students
- ✅ Analytics dashboard (submissions per assignment, student performance)

### For Students:
- ✅ View available assignments with questions
- ✅ Submit answers
- ✅ View grades and feedback
- ✅ See submission history

### Technology Stack:
- **Backend**: Django 5.2.7, Django REST Framework, JWT Auth
- **Frontend**: React 18, TypeScript, Vite, Recharts
- **AI/ML**: scikit-learn for answer evaluation
- **Deployment**: AWS EC2 + S3

---

## How to Access

1. **Visit Frontend**: http://aies-app-2025.s3-website-us-east-1.amazonaws.com
2. **Register** a new account (teacher or student)
3. **Login** with your credentials
4. **Demo the features** based on role

---

## Cost Analysis

| Service | Instance Type | Cost |
|---------|--------------|------|
| EC2 | t2.micro | Free tier (12 months) |
| S3 | Standard storage | ~$0.50/month |
| **Total** | | **~$0-0.50/month** |

**With AWS Student Credit**: Fully covered by $50 credit

---

## Technical Highlights

### Security:
- JWT token-based authentication
- Role-based access control (Teacher/Student permissions)
- CORS configured for cross-origin requests
- Secure API endpoints

### Scalability:
- RESTful API design
- Stateless backend
- Static frontend on CDN-ready S3
- Can easily scale to RDS database

### Performance:
- React SPA for fast user experience
- Django ORM for efficient database queries
- Gunicorn WSGI server for production
- Chart rendering with Recharts library

---

## If Server Stops (Troubleshooting)

### Restart EC2 Backend:
```bash
ssh to EC2 → cd django-api → source venv/bin/activate
sudo python manage.py runserver 0.0.0.0:80
```

### S3 Frontend:
Always available - no restart needed

---

## Files Deployed

### Backend (EC2):
- aies/ (Django settings)
- assignments/ (Assignment models & API)
- users/ (User authentication)
- manage.py
- db.sqlite3 (Database)

### Frontend (S3):
- index.html
- assets/ (JavaScript, CSS bundles)

---

## Demo Script

1. **Open S3 URL** - Show landing page
2. **Register as Teacher** - Create account
3. **Login** - Show authentication working
4. **Create Assignment** - Add title, description, model answer
5. **Open in new tab** - Register as Student
6. **Student submits answer** - Show submission flow
7. **Back to Teacher tab** - Show AI score, plagiarism detection
8. **Modify score** - Add feedback
9. **Show Analytics** - Graphs and charts
10. **Back to Student** - Show feedback received

---

## Conclusion

Successfully deployed a full-stack AI-powered educational platform using:
- ✅ AWS EC2 for scalable backend API
- ✅ AWS S3 for high-availability frontend hosting
- ✅ Cost-effective architecture
- ✅ Production-ready deployment

**Two AWS services integrated seamlessly for a complete cloud solution!**
