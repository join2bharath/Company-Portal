# Company Portal - Resume Analyzer

A Flask-based web application for resume analysis and job matching between companies and job seekers.

## Features

- **Admin Panel** – Approve companies, manage users and job listings
- **Company Portal** – Register, post jobs, review applicants & resumes
- **User Portal** – Register, upload resume, find matching jobs, track application status
- **Resume Analyzer** – NLP-based resume parsing using NLTK to match resumes with job descriptions

## Tech Stack

- **Backend**: Python 3, Flask
- **Database**: MySQL 8.0
- **NLP**: NLTK (tokenization, stopwords, term frequency)
- **Resume Parsing**: PyMuPDF (PDF), python-docx (DOCX)
- **Frontend**: HTML, CSS, Bootstrap, jQuery

## Setup Instructions

### Prerequisites
- Python 3.8+
- MySQL Server 8.0 (running on `localhost:3306`)

### 1. Clone the repository
```bash
git clone https://github.com/join2bharath/Company-Portal.git
cd Company-Portal
```

### 2. Install dependencies
```bash
pip install flask mysql-connector-python nltk pymupdf python-docx fpdf
```

### 3. Configure MySQL
- Username: `root`
- Password: `root`
- Host: `localhost:3306`

Run the database setup script:
```bash
python setup_db.py
```

### 4. Run the application
```bash
python App.py
```

Open your browser and go to: **http://127.0.0.1:5000**

## Login Credentials

| Role    | Username | Password |
|---------|----------|----------|
| Admin   | admin    | admin    |
| Company | Register via /NewCompany | — |
| User    | Register via /NewUser    | — |

## Project Structure

```
Company-Portal/
├── App.py              # Main Flask application
├── setup_db.py         # Database initialization script
├── Templates/          # HTML templates
├── static/
│   ├── css/            # Stylesheets
│   ├── js/             # JavaScript files
│   ├── images/         # Image assets
│   ├── fonts/          # Font files
│   └── upload/         # Uploaded resumes
└── 1resumeanadb.sql    # Database schema
```
