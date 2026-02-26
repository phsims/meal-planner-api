# Setup Guide

This guide walks you through setting up the Plan My Plate API on your local machine.

## Prerequisites

Make sure you've completed the [Installation Guide](Installation.md) first.

---

## 1. Clone the Repository

```bash
# Navigate to your projects directory
cd ~/projects  # or your preferred location

# Clone the repository
git clone https://github.com/YOUR_USERNAME/meal-planner-api.git
cd meal-planner-api
```

---

## 2. Create Virtual Environment

**Important:** If you're using WSL on Windows, make sure you're in your WSL terminal, not PowerShell.

```bash
# Create virtual environment
python3.12 -m venv venv

# Activate virtual environment
source venv/bin/activate

# You should see (venv) in your prompt
```

> **Note:** On Windows WSL, do NOT create the venv in PowerShell. Always use WSL terminal.

---

## 3. Install Python Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install requirements
pip install -r requirements.txt
```

This will install:
- Django 4.2.11
- Django REST Framework
- PostgreSQL driver (psycopg)
- CORS headers
- API documentation tools
- And more...

---

## 4. Set Up Environment Variables

```bash
# Copy the example environment file
cp .env.example .env
```

Edit `.env` if needed (default values work for local development):

```bash
# Django Settings
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_NAME=planmyplate
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379
```

> **Security Note:** The `.env` file is already in `.gitignore` and will not be committed to version control.

---

## 5. Start Docker Containers

Start PostgreSQL and Redis using Docker Compose:

```bash
# Start containers in detached mode
docker compose up -d

# Verify containers are running
docker ps
```

You should see two containers:
- `plan_my_plate_db` (PostgreSQL)
- `plan_my_plate_redis` (Redis)

---

## 6. Run Database Migrations

```bash
# Apply database migrations
python3 manage.py migrate
```

This creates all necessary database tables.

---

## 7. Create Superuser

Create an admin account to access the Django admin panel:

```bash
python3 manage.py createsuperuser
```

You'll be prompted for:
- Username
- Email address (optional)
- Password (enter twice)

---

## 8. Verify Setup

Test that everything works:

```bash
# Run the development server
python3 manage.py runserver
```

Visit these URLs in your browser:
- **API Docs (Swagger)**: http://localhost:8000/api/docs/
- **Django Admin**: http://localhost:8000/admin/
- **API Schema**: http://localhost:8000/api/schema/

If you see these pages, your setup is complete! ✅

---

## Troubleshooting

### Virtual Environment Issues (Windows WSL)

If you get "externally-managed-environment" error:
- Make sure you created the venv in WSL, not PowerShell
- Use `source venv/bin/activate` in WSL
- Use `pip` (not `pip3`) inside the activated venv

### Docker Connection Issues

If Django can't connect to PostgreSQL:
```bash
# Check if containers are running
docker ps

# Restart containers if needed
docker compose down
docker compose up -d
```

### Port Already in Use

If port 8000 is already in use:
```bash
# Run on a different port
python3 manage.py runserver 8001
```

---

## Next Steps

Proceed to the [Getting Started Guide](Getting-Started.md) to learn how to use the API.
