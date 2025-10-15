# AGENTS.md - Development Guide

## Commands

### Backend (Django)
- Run server: `python manage.py runserver`
- Run all tests: `python manage.py test`
- Run single test: `python manage.py test <app_name>.<test_file>.<TestClass>.<test_method>`
- Make migrations: `python manage.py makemigrations`
- Apply migrations: `python manage.py migrate`

### Deployment (AWS Lambda with Zappa)
- Deploy: `zappa deploy production`
- Update: `zappa update production`
- View logs: `zappa tail production`
- Run migrations: `zappa manage production migrate`
- See DEPLOYMENT.md for full guide

### Frontend (React + TypeScript + Vite)
- Dev server: `cd frontend && npm run dev`
- Build: `cd frontend && npm run build` (runs TypeScript check + Vite build)
- Preview: `cd frontend && npm run preview`

## Architecture

Django REST API backend with React TypeScript frontend. Three main Django apps:
- **aies**: Main project settings, URL routing
- **assignments**: Assignment, Submission, Evaluation models; REST API viewsets with teacher/student permissions
- **users**: Custom user authentication and auth endpoints (`/api/auth/`)
- **frontend**: React SPA with Vite, TypeScript strict mode, Recharts for analytics

Database: SQLite (db.sqlite3)
API: Django REST Framework with JWT token auth, mounted at `/api/`

## Code Style

- **Python**: Follow Django conventions; use type hints where possible (e.g., `def __str__(self) -> str`)
- **TypeScript**: Strict mode enabled, use React functional components, prefer .tsx for React files
- **Permissions**: Use custom `IsTeacher`/`IsStudent` permission classes in viewsets
- **Serializers**: DRF serializers in `serializers.py` for each app
- **Error handling**: Use DRF exceptions; no silent failures
