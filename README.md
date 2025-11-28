# 📋 Job Application Tracker

A modern, full-stack web application to track and manage your job applications efficiently. Built with Flask and Bootstrap 5, featuring a beautiful dark/light theme toggle and mobile-responsive design.

![Dashboard](screenshots/02-dashboard.png)

## ✨ Features

### 🎯 Core Features
- **Dashboard Overview** - Visual summary with interactive pie chart showing application status distribution
- **Full CRUD Operations** - Create, Read, Update, and Delete job applications
- **Smart Filtering** - Filter applications by status (Saved, Applied, Interview, Offer, Rejected)
- **Search Functionality** - Quick search across company names and positions
- **Sorting Options** - Sort by date, company, position, or status
- **CSV Export** - Export all your applications to CSV for backup or analysis

### 🔐 Authentication & Security
- Secure user registration and login
- Password hashing with Werkzeug
- CSRF protection on all forms
- Session-based authentication with Flask-Login

### 🎨 User Interface
- **Dark/Light Theme Toggle** - Switch between themes with persistent preference
- **Mobile-First Responsive Design** - Works beautifully on all devices
- **Bootstrap 5** - Modern, clean UI components
- **Bootstrap Icons** - Beautiful iconography throughout

### 📊 Application Tracking
Track all essential details for each job application:
- Company name
- Position/Job title
- Application status
- Applied date
- Expected salary (₹)
- Location
- Job posting URL
- Notes and reminders

## 📸 Screenshots

### Login
![Login](screenshots/01-login.png)
*Secure login page with clean, modern design*

### Dashboard
![Dashboard](screenshots/02-dashboard.png)
*Visual overview with status distribution chart and recent applications*

### Applications List
![Applications List](screenshots/03-applications.png)
*Comprehensive list view with search, filter, and sort capabilities*

### Add Application
![Add Application](screenshots/04-add-application.png)
*Easy-to-use form for adding new job applications*

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Flask 3.1** | Backend web framework |
| **SQLAlchemy** | ORM for database operations |
| **Flask-Login** | User session management |
| **Flask-WTF** | Form handling with CSRF protection |
| **SQLite** | Lightweight database |
| **Bootstrap 5.3** | Frontend UI framework |
| **Chart.js** | Interactive charts |
| **Bootstrap Icons** | Icon library |

## 📁 Project Structure

```
job-tracker-p1/
├── app/
│   ├── __init__.py          # App factory & extensions
│   ├── models.py             # Database models
│   ├── routes/
│   │   ├── auth.py           # Authentication routes
│   │   ├── main.py           # Dashboard & main routes
│   │   └── applications.py   # CRUD operations
│   ├── forms/
│   │   ├── auth_forms.py     # Login/Register forms
│   │   └── application_forms.py
│   ├── templates/
│   │   ├── base.html         # Base template
│   │   ├── dashboard.html
│   │   ├── auth/
│   │   └── applications/
│   └── static/
│       └── css/
│           └── style.css
├── screenshots/              # Application screenshots
├── requirements.txt
├── run.py
├── .env
└── README.md
```

## 🚀 Quick Start

See [SETUP.md](SETUP.md) for detailed installation instructions.

```bash
# Clone the repository
git clone https://github.com/shoaibahmedjbs/job-tracker.git
cd job-tracker

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run the application
python run.py
```

Visit `http://localhost:5000` in your browser.

## 📝 Usage

1. **Register** - Create a new account
2. **Login** - Access your dashboard
3. **Add Applications** - Track new job applications
4. **Update Status** - Keep application statuses current
5. **Filter & Search** - Find specific applications quickly
6. **Export** - Download your data as CSV

## 🎨 Theme Toggle

Click the sun/moon icon in the navbar to switch between dark and light themes. Your preference is saved locally.

## 📱 Mobile Support

The application is fully responsive with:
- Collapsible navigation menu
- Card-based list view on mobile
- Touch-friendly buttons and inputs
- Optimized layouts for all screen sizes

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 👨‍💻 Developer

Developed with ❤️ by [Shoaib Ahmed](https://github.com/shoaibahmedjbs)

---

⭐ If you found this project helpful, please give it a star!
