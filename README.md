# M6r Portfolio - Professional Software Architecture

## Domain Infrastructure
- **Primary Domain:** [www.m6r.dev](https://www.m6r.dev) (Root redirect: m6r.dev → www.m6r.dev)
- **Legacy Domain:** [www.m6r.site](https://www.m6r.site)
- **Deployment Platform:** Firebase Hosting (Google Cloud)
- **Backend Architecture:** Flask (Python 3.11)

## System Overview
High-performance, cross-platform portfolio application integrated with:
- **Authentication:** Flask-Login with Secure RBAC.
- **Admin Engine:** Flask-Admin for real-time entity management.
- **Financial Layer:** Stripe API integration for secure transactions.
- **Data Query:** GraphQL (Graphene) and RESTful API (Flask-RESTX).
- **Background Processing:** Celery + Redis for asynchronous task execution.
- **Reliability:** Sentry SDK for error tracking and system monitoring.
- **PWA:** Service Worker integration for offline capability and native installability.

## Technical Specifications
- **Core:** Flask 2.3.3 / Werkzeug 2.3.7
- **Database:** SQLAlchemy ORM / PostgreSQL (Prod) / SQLite (Dev)
- **Caching:** Flask-Caching (Redis/Simple)
- **Security:** CSRF Protection, JWT Authentication, Rate Limiting (Flask-Limiter)

## Deployment Protocol
1. `pip install -r requirements.txt`
2. Configure `.env` (refer to `.env.example`)
3. `flask create-admin` (Initialize administrative account)
4. `firebase deploy` (Global distribution)
