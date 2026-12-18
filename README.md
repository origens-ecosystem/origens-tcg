# ORIGENS TCG - Pokémon Collection Management System

A comprehensive platform for managing Pokémon TCG collections with smart scanning, inventory management, virtual albums, analytics, and more.

## 🎯 Features

- **M01 - Catalog**: Browse Pokémon TCG sets and cards via TCGdex integration
- **M02 - Inventory**: Manage your collection with quantities, conditions, locations
- **M03 - Smart Scanner**: AI-powered card recognition using pokeum (ONNX)
- **M04 - Photo Studio**: Capture, edit, and manage card photos
- **M05 - Physical Management**: Binders, boxes, safes, movements, conditions
- **M06 - Duplicates**: Detection, grouping, and resolution of duplicates
- **M07 - Dashboard**: Central view with metrics and quick access
- **M08 - Virtual Albums**: Custom albums with pages and slots
- **M09 - Analytics**: Value tracking, trends, set completion
- **M10 - Export/Import**: CSV, JSON, TCGPlayer, Cardmarket, backups
- **M11 - Multiplatform**: Web/Android sync, push notifications, offline queue
- **M12 - Security**: JWT auth, RBAC, 2FA, audit logs

## 🏗 Architecture

```
origens-tcg/
├── frontend/          # Static HTML/JS frontend (vanilla JS + Vite)
├── backend/           # FastAPI backend (Python 3.11)
│   ├── app/           # Main application
│   ├── alembic/       # Database migrations
│   └── tests/         # Unit & integration tests
├── pokeum/            # Python card recognition service
├── shared/            # Shared types, constants, utilities
├── docker-compose.yml # Local development stack
└── .github/workflows/ # CI/CD pipelines
```

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.11+
- Node.js 20+
- PostgreSQL 16+ (or Neon)
- Redis 7+

### Development Setup

```bash
# Clone repository
git clone https://github.com/your-org/origens-tcg.git
cd origens-tcg

# Copy environment files
cp .env.example .env
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

# Start development stack
docker-compose up -d

# Run backend migrations
docker-compose exec backend alembic upgrade head

# Access applications
# Frontend: http://localhost:5500
# Backend API: http://localhost:8001
# API Docs: http://localhost:8001/docs
# Pokeum Scanner: http://localhost:8000
```

### Local Development (without Docker)

**Backend:**
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8001
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

**Pokeum Scanner:**
```bash
cd pokeum
pip install -r requirements.txt
python main.py sync
python main.py index
python main.py serve --host 0.0.0.0 --port 8000
```

## 🏗 Project Structure

```
origens-tcg/
├── .github/workflows/     # CI/CD pipelines
├── backend/               # FastAPI backend
│   ├── app/
│   │   ├── api/v1/        # API routes (M01-M12)
│   │   ├── core/          # Security, config, dependencies
│   │   ├── models/        # SQLAlchemy models
│   │   ├── schemas/       # Pydantic schemas
│   │   ├── services/      # Business logic
│   │   └── utils/         # Utilities
│   ├── alembic/           # DB migrations
│   └── tests/
├── frontend/              # Vanilla JS + Vite frontend
│   ├── public/            # Static assets
│   └── src/
├── pokeum/                # Card recognition service
├── shared/                # Shared code
├── docker-compose.yml
└── Makefile
```

## 🔧 Development Commands

```bash
# Using Makefile
make dev          # Start development stack
make test         # Run all tests
make lint         # Lint all code
make format       # Format code
make migrate      # Run migrations
make seed         # Seed database
make backup       # Backup database

# Individual commands
docker-compose up -d
docker-compose logs -f backend
docker-compose exec backend alembic upgrade head
docker-compose exec backend pytest
```

## 🔐 Environment Variables

See `.env.example` files in root, `backend/`, and `frontend/` for all configuration options.

Key variables:
- `DATABASE_URL` - PostgreSQL connection string
- `REDIS_URL` - Redis connection string
- `SECRET_KEY` - JWT signing key (min 32 chars)
- `POKEUM_BASE_URL` - Pokeum service URL
- `CORS_ORIGINS` - Allowed frontend origins

## 🚀 Deployment

### Render (Recommended)

1. **Neon PostgreSQL**: Create database at [neon.tech](https://neon.tech)
2. **Redis Cloud**: Create Redis instance at [redis.com](https://redis.com)
3. **Render Backend**: Connect GitHub repo, set Root Dir to `backend`
4. **Render Frontend**: Static Site, Root Dir `frontend/public`
5. **Environment Variables**: Set in Render dashboard

### Environment Variables for Production

```bash
# Backend
DATABASE_URL=postgresql+asyncpg://user:pass@host:5432/db?sslmode=require
REDIS_URL=redis://user:pass@host:6379/0
SECRET_KEY=your-32-char-secret-key
CORS_ORIGINS=https://your-domain.com
POKEUM_BASE_URL=https://pokeum.your-domain.com/api

# Frontend
VITE_API_URL=https://api.your-domain.com/api
VITE_POKEUM_URL=https://pokeum.your-domain.com/api
```

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest --cov=app --cov-report=html

# Frontend tests
cd frontend
npm run test -- --coverage

# Integration tests
docker-compose -f docker-compose.test.yml up --abort-on-container-exit
```

## 📚 API Documentation

- **Swagger UI**: http://localhost:8001/docs
- **ReDoc**: http://localhost:8001/redoc
- **OpenAPI Spec**: http://localhost:8001/openapi.json

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [TCGdex](https://tcgdex.dev/) for Pokémon TCG data
- [pokeum](https://github.com/pokeum/pokeum) for card recognition
- [TCGPlayer](https://www.tcgplayer.com/) for market data
- [Cardmarket](https://www.cardmarket.com/) for European market data