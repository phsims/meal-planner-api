# Plan My Plate API

AI-powered meal planning and recipe management API built with Django and Django REST Framework.

[![Django](https://img.shields.io/badge/Django-4.2.11-green.svg)](https://www.djangoproject.com/)
[![DRF](https://img.shields.io/badge/DRF-3.14-red.svg)](https://www.django-rest-framework.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue.svg)](https://www.postgresql.org/)
[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)

---

## 🎯 Overview

Plan My Plate is a full-stack meal planning application that helps users:
- **Discover and manage recipes** from multiple sources
- **Plan meals** based on dietary goals and restrictions
- **Optimize nutrition** with AI-powered meal suggestions
- **Track macros** and calorie intake

This repository contains the **backend API** built with Django. The frontend is a React application in a separate Nx monorepo.

---

## ✨ Features

- 🔐 **User Authentication** - Secure JWT-based auth
- 📖 **Recipe Management** - Create, edit, and share recipes
- 🥗 **Ingredient Database** - Normalized nutrition data
- 🎯 **Meal Planning** - Constraint-based optimization algorithm
- 🤖 **AI Integration** - LLM-enhanced meal suggestions (planned)
- 📊 **Macro Tracking** - Monitor calories, protein, carbs, and fat
- 🏷️ **Smart Tagging** - Filter by diet type (vegan, keto, etc.)
- 📱 **RESTful API** - Clean, well-documented endpoints
- 📚 **Auto Docs** - Interactive Swagger/ReDoc documentation

---

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- Docker & Docker Compose
- Git
- WSL2 (if on Windows)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/meal-planner-api.git
cd meal-planner-api

# 2. Create virtual environment (in WSL if on Windows)
python3.12 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env

# 5. Start Docker services (PostgreSQL & Redis)
docker compose up -d

# 6. Run migrations
python3 manage.py migrate

# 7. Create superuser
python3 manage.py createsuperuser

# 8. Start development server
python3 manage.py runserver
```

**Visit:** http://localhost:8000/api/docs/

---

## 📖 Documentation

Comprehensive documentation is available in the [`docs/`](docs/) folder:

| Document | Description |
|----------|-------------|
| [Installation Guide](docs/Installation.md) | Installing prerequisites (Python, Docker, etc.) |
| [Setup Guide](docs/Setup.md) | Setting up the project locally |
| [Getting Started](docs/Getting-Started.md) | Daily development workflows |
| [Architecture](docs/Architecture.md) | System design and data models |

---

## 🏗️ Tech Stack

**Backend:**
- Django 4.2.11
- Django REST Framework 3.14
- PostgreSQL 16
- Redis 7
- Celery 5.3 (planned)

**API Documentation:**
- drf-spectacular (OpenAPI 3.0)
- Swagger UI
- ReDoc

**Infrastructure:**
- Docker & Docker Compose
- GitHub Actions (planned)

---

## 📁 Project Structure

```
meal-planner-api/
├── config/              # Django project settings
│   ├── settings.py      # Main configuration
│   ├── urls.py          # URL routing
│   └── wsgi.py          # WSGI entry point
├── docs/                # Documentation
│   ├── Installation.md
│   ├── Setup.md
│   ├── Getting-Started.md
│   └── Architecture.md
├── media/               # User uploads (not in git)
├── venv/                # Virtual environment (not in git)
├── .env                 # Environment variables (not in git)
├── .env.example         # Example environment file
├── docker-compose.yml   # Docker services
├── manage.py            # Django CLI
├── requirements.txt     # Python dependencies
└── README.md
```

---

## 🔌 API Endpoints

Once running, visit http://localhost:8000/api/docs/ for interactive documentation.

### Core Endpoints (Planned)

```
/api/
├── auth/
│   ├── POST /login/
│   ├── POST /logout/
│   └── POST /register/
├── recipes/
│   ├── GET /recipes/
│   ├── POST /recipes/
│   ├── GET /recipes/{id}/
│   ├── PUT /recipes/{id}/
│   └── DELETE /recipes/{id}/
├── meal-plans/
│   ├── GET /meal-plans/
│   ├── POST /meal-plans/
│   └── POST /meal-plans/generate/  # AI-powered
└── users/
    ├── GET /users/me/
    └── PUT /users/profile/
```

---

## 🧪 Development

### Running Tests

```bash
python3 manage.py test
```

### Database Migrations

```bash
# Create migrations after model changes
python3 manage.py makemigrations

# Apply migrations
python3 manage.py migrate
```

### Creating a New App

```bash
python3 manage.py startapp app_name
```

---

## 🌐 CORS Configuration

The API is configured to accept requests from:
- `http://localhost:4200` (React dev server)
- `http://127.0.0.1:4200`

Edit `config/settings.py` to add more allowed origins.

---

## 🐳 Docker Services

```bash
# Start services
docker compose up -d

# View logs
docker compose logs

# Stop services
docker compose down

# Reset database (⚠️ deletes all data)
docker compose down -v
```

**Services:**
- PostgreSQL: `localhost:5432`
- Redis: `localhost:6379`

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 Roadmap

- [x] Django and DRF setup
- [x] PostgreSQL integration
- [x] API documentation
- [ ] Recipe and Ingredient models
- [ ] User profile and preferences
- [ ] Meal plan models
- [ ] Constraint-based meal planning algorithm
- [ ] AI-powered meal suggestions
- [ ] Recipe image upload
- [ ] Full-text search
- [ ] Background tasks (Celery)
- [ ] Production deployment

---

## 🔒 Security

- Environment variables are never committed (`.env` in `.gitignore`)
- CSRF protection enabled
- CORS configured for known origins only
- Rate limiting (planned)
- Input validation via DRF serializers

**Production Checklist:**
- [ ] Change `SECRET_KEY`
- [ ] Set `DEBUG=False`
- [ ] Use environment-specific database credentials
- [ ] Enable HTTPS
- [ ] Add rate limiting
- [ ] Set up monitoring

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Pam**
- Frontend: React Lead
- Learning: Full-Stack Python/Django

---

## 🙏 Acknowledgments

- [Django](https://www.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [drf-spectacular](https://drf-spectacular.readthedocs.io/)
- Inspired by learning full-stack development from the ChatGPT conversation

---

## 📞 Support

- **Documentation**: See [`docs/`](docs/) folder
- **Issues**: [GitHub Issues](https://github.com/YOUR_USERNAME/meal-planner-api/issues)
- **Discussions**: [GitHub Discussions](https://github.com/YOUR_USERNAME/meal-planner-api/discussions)

---

**Happy Coding! 🚀**
