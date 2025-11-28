# 🛠️ Setup Guide - Job Application Tracker

This guide provides detailed instructions for setting up the Job Application Tracker on your local machine.

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.10+** - [Download Python](https://www.python.org/downloads/)
- **pip** - Python package manager (comes with Python)
- **Git** - [Download Git](https://git-scm.com/downloads)

### Verify Installation

```bash
python --version   # Should be 3.10 or higher
pip --version
git --version
```

## 📥 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/shoaibahmedjbs/job-tracker.git
cd job-tracker
```

Or download the ZIP file and extract it.

### Step 2: Create Virtual Environment

**Linux/macOS:**
```bash
python -m venv venv
source venv/bin/activate
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate
```

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

You should see `(venv)` at the beginning of your terminal prompt.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Flask 3.1.2
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF
- python-dotenv
- email-validator

### Step 4: Environment Configuration

The application comes with a pre-configured `.env` file. If you need to modify it:

```bash
# .env file contents
SECRET_KEY=your-secret-key-change-in-production
DATABASE_URL=sqlite:///job_tracker.db
FLASK_ENV=development
FLASK_DEBUG=1
```

**For Production:** Generate a secure secret key:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### Step 5: Initialize Database

The database is automatically created when you first run the application. If you need to reset it:

```bash
# Delete existing database (optional)
rm -f job_tracker.db

# The database will be recreated on next run
```

### Step 6: Run the Application

```bash
python run.py
```

You should see:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### Step 7: Access the Application

Open your browser and navigate to:
```
http://localhost:5000
```

## 🎯 First Steps

1. **Register** - Create your account at `/register`
2. **Login** - Sign in with your credentials
3. **Dashboard** - View your application overview
4. **Add Application** - Start tracking your first job application

## 🔧 Configuration Options

### Database Configuration

By default, SQLite is used. For production, you can use PostgreSQL:

```bash
# .env for PostgreSQL
DATABASE_URL=postgresql://username:password@localhost:5432/job_tracker
```

Install the PostgreSQL driver:
```bash
pip install psycopg2-binary
```

### Debug Mode

To disable debug mode for production:

```bash
# .env
FLASK_DEBUG=0
FLASK_ENV=production
```

## 🐳 Docker Setup (Optional)

Create a `Dockerfile`:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "run.py"]
```

Build and run:
```bash
docker build -t job-tracker .
docker run -p 5000:5000 job-tracker
```

## 🧪 Running Tests

```bash
# Run all tests (if tests are added)
python -m pytest

# Run with coverage
python -m pytest --cov=app
```

## 📁 Project Files

| File | Description |
|------|-------------|
| `run.py` | Application entry point |
| `requirements.txt` | Python dependencies |
| `.env` | Environment variables |
| `app/__init__.py` | App factory and configuration |
| `app/models.py` | Database models |
| `app/routes/` | Route blueprints |
| `app/forms/` | WTForms definitions |
| `app/templates/` | Jinja2 HTML templates |
| `app/static/` | CSS, JS, and images |

## ❗ Troubleshooting

### Port Already in Use

```bash
# Find process using port 5000
lsof -i :5000  # Linux/Mac
netstat -ano | findstr :5000  # Windows

# Kill the process or use a different port
python run.py  # Modify run.py to use different port
```

### Module Not Found Error

```bash
# Ensure virtual environment is activated
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate  # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Database Errors

```bash
# Delete and recreate database
rm job_tracker.db
python run.py
```

### Permission Denied (Linux/Mac)

```bash
chmod +x run.py
```

## 🔒 Security Notes

For production deployment:

1. **Change SECRET_KEY** - Use a strong, random key
2. **Disable Debug Mode** - Set `FLASK_DEBUG=0`
3. **Use HTTPS** - Deploy behind a reverse proxy with SSL
4. **Use Production Database** - PostgreSQL recommended
5. **Set Secure Cookies** - Configure session cookie settings

## 📞 Support

If you encounter any issues:

1. Check the [Troubleshooting](#troubleshooting) section
2. Search existing [GitHub Issues](https://github.com/shoaibahmedjbs/job-tracker/issues)
3. Create a new issue with:
   - Error message
   - Steps to reproduce
   - Python version
   - Operating system

---

**Happy Job Hunting! 🎯**
