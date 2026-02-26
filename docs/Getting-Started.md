# Getting Started

Quick reference for daily development workflows.

---

## Starting the Development Server

### Every Time You Start Working

```bash
# 1. Navigate to project directory
cd /mnt/c/Users/Pam/DEV/meal-planner-api  # Windows WSL
# or
cd ~/projects/meal-planner-api  # macOS/Linux

# 2. Activate virtual environment
source venv/bin/activate

# 3. Make sure Docker containers are running
docker compose up -d

# 4. Start Django development server
python3 manage.py runserver
```

The API will be available at **http://localhost:8000**

---

## Available Endpoints

Once the server is running:

| Endpoint | Description |
|----------|-------------|
| http://localhost:8000/admin/ | Django Admin Panel |
| http://localhost:8000/api/docs/ | Interactive API Documentation (Swagger) |
| http://localhost:8000/api/redoc/ | Alternative API Documentation (ReDoc) |
| http://localhost:8000/api/schema/ | OpenAPI Schema (JSON) |

---

## Common Commands

### Django Management

```bash
# Create database migrations after model changes
python3 manage.py makemigrations

# Apply migrations
python3 manage.py migrate

# Create a new Django app
python3 manage.py startapp app_name

# Create superuser
python3 manage.py createsuperuser

# Open Django shell
python3 manage.py shell

# Run tests
python3 manage.py test

# Collect static files (for production)
python3 manage.py collectstatic
```

### Docker Management

```bash
# Start containers
docker compose up -d

# Stop containers
docker compose down

# View container logs
docker compose logs

# View logs for specific service
docker compose logs db
docker compose logs redis

# Restart containers
docker compose restart

# Remove containers and volumes (⚠️ deletes database)
docker compose down -v
```

### Virtual Environment

```bash
# Activate venv
source venv/bin/activate

# Deactivate venv
deactivate

# Install new package and update requirements
pip install package-name
pip freeze > requirements.txt
```

---

## Project Structure

```
meal-planner-api/
├── config/              # Project settings
│   ├── settings.py      # Main settings file
│   ├── urls.py          # URL routing
│   └── wsgi.py          # WSGI configuration
├── docs/                # Documentation
├── venv/                # Virtual environment (not in git)
├── .env                 # Environment variables (not in git)
├── .env.example         # Example environment file
├── docker-compose.yml   # Docker services configuration
├── manage.py            # Django management script
└── requirements.txt     # Python dependencies
```

---

## Connecting React Frontend

Your React app should make API calls to `http://localhost:8000/api/`

CORS is already configured for:
- `http://localhost:4200`
- `http://127.0.0.1:4200`

### Example API Call (React)

```typescript
// In your React app
const response = await fetch('http://localhost:8000/api/recipes/', {
  credentials: 'include',  // Important for CORS
  headers: {
    'Content-Type': 'application/json',
  },
});
const data = await response.json();
```

---

## Development Workflow

### Adding a New Feature

1. **Create a new branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Create models** (if needed)
   - Edit models in your Django app
   - Run `python3 manage.py makemigrations`
   - Run `python3 manage.py migrate`

3. **Create serializers and views**
   - Add DRF serializers
   - Create viewsets or API views
   - Register URLs

4. **Test in API docs**
   - Visit http://localhost:8000/api/docs/
   - Test your new endpoints

5. **Commit changes**
   ```bash
   git add .
   git commit -m "Add your feature"
   git push origin feature/your-feature-name
   ```

---

## Stopping Development

```bash
# 1. Stop Django server (Ctrl+C in terminal)

# 2. Optional: Stop Docker containers
docker compose down

# 3. Deactivate virtual environment
deactivate
```

> **Note:** You can leave Docker containers running between sessions.

---

## Environment-Specific Commands

### Windows (WSL)

```bash
# Access your project from Windows file system
cd /mnt/c/Users/Pam/DEV/meal-planner-api

# Open VS Code from WSL
code .
```

### macOS/Linux

```bash
# Standard navigation
cd ~/projects/meal-planner-api
```

---

## Next Steps

- [ ] Create your first Django app (e.g., `recipes`)
- [ ] Define your data models
- [ ] Create API endpoints
- [ ] Connect to your React frontend
- [ ] Add authentication
- [ ] Implement meal planning algorithm

See the [Architecture Documentation](Architecture.md) for system design details.
