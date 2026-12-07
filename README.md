# Laundry Business API

Python backend for a laundry service, built with FastAPI and SQLAlchemy. The API supports customer accounts, authenticated laundry orders and service-booking workflows.

> **Portfolio status:** This is an independent software project and a work in progress. The backend hardening changes in [PR #1](https://github.com/Inansco/web/pull/1) add stricter JWT configuration, administrator-only booking review, input validation, tests and deployment documentation. Review the PR and its CI results before deploying those changes.

## Backend capabilities

- Customer registration and login with bcrypt password hashing.
- JWT bearer authentication for protected customer endpoints.
- Customer-owned order creation, listing and retrieval.
- Public service-booking submission.
- Administrator-only access to submitted booking records.
- SQLAlchemy data models and configurable database connection.

## Technology stack

Python · FastAPI · Pydantic · SQLAlchemy · PostgreSQL/SQLite · JWT · bcrypt

## Repository layout

- `python-api/`: FastAPI application and backend modules.
- `python-api/tests/`: automated authentication tests (in the hardening branch).

## Getting started

See the [backend setup and API documentation](python-api/README.md) for environment configuration, local development, endpoints, tests, administrator setup and deployment guidance.

## Engineering roadmap

- Complete and verify automated API integration tests.
- Add Alembic database migrations.
- Add rate limiting and audit logging.
- Add booking pagination and date/time validation.
- Improve monitoring, deployment checks and operational documentation.

This project is intended to demonstrate practical backend engineering and continuous improvement. It should not be treated as a fully production-audited service.
