# Smart Resume Generator with ATS Optimization Checker

## Project Overview
Smart Resume Generator with ATS Optimization Checker is a web application developed using Python, Django, and Django REST Framework. It helps users create professional resumes, calculate ATS (Applicant Tracking System) scores, identify matching skills, generate PDF resumes, and store resume data in SQLite and MongoDB.

## Features
- Create professional resumes
- ATS Score Calculation
- Keyword Matching
- Resume PDF Generation
- SQLite Database Storage
- MongoDB Integration
- REST API using Django REST Framework
- User-friendly Interface

## Technologies Used
- Python
- Django
- Django REST Framework (DRF)
- SQLite
- MongoDB
- PyMongo
- HTML
- CSS
- ReportLab

## Project Structure
```
SmartResumeATS/
│── manage.py
│── requirements.txt
│── README.md
│── db.sqlite3
│── smartresume/
└── resume/
```

## Installation

1. Clone the repository
```bash
git clone <repository-url>
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Apply migrations
```bash
python manage.py migrate
```

4. Run the project
```bash
python manage.py runserver
```

## URLs

Home Page:
```
http://127.0.0.1:8000/
```

REST API:
```
http://127.0.0.1:8000/api/
```

## Future Enhancements
- User Login & Registration
- Resume Templates
- AI-based ATS Analysis
- Email Resume Feature
- Resume Download in Multiple Formats

## Author
**Jay Rayate**

**MCA Project – Smart Resume Generator with ATS Optimization Checker**
