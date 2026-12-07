# Laundry Business API

A Python backend for a laundry service. It provides customer registration and login, JWT-protected order management, public service-booking submission, and administrator-only booking review.

## Stack

- Python 3.12+
- FastAPI and Pydantic
- SQLAlchemy
- PostgreSQL (recommended for deployment; SQLite can be used for local development when configured)
- JWT access tokens
- bcrypt password hashing
- unittest

## Features

| Area | Functionality | Access |
|---|---|---|
| Accounts | Register and log in | Public |
| Profile | View the authenticated user's profile | Customer |
| Orders | Create, list and retrieve the signed-in user's orders | Customer |
| Bookings | Submit a service booking | Public |
| Booking administration | List bookings and view customer details | Admin only |
| Health | Basic service health response | Public |

Customers can only retrieve their own orders. Public booking submission returns a booking ID and status, not the submitted customer's personal details.

## Project structure

```text
python-api/
├── auth.py
├── auth_schemas.py
├── database.py
├── main.py
├── models.py
├── order_models.py
├── order_schemas.py
├── order_item_models.py
├── user_models.py
├── requirements.txt
└── tests/
    └── test_auth.py
```

## Run locally

From this directory:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Generate a strong signing key:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Set the environment variables. Use a local PostgreSQL database or a SQLite URL for development:

```bash
export SECRET_KEY="paste-a-new-generated-secret-here"
export DATABASE_URL="postgresql+psycopg2://USER:PASSWORD@HOST:5432/DATABASE"
```

For SQLite development, install the SQLite-compatible driver (included with Python) and set:

```bash
export DATABASE_URL="sqlite:///./laundry.db"
```

Then start the API:

```bash
uvicorn main:app --reload
```

- API docs: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

The application intentionally refuses to start without a SECRET_KEY of at least 32 characters. Never use the example test key outside automated tests. Keep secrets in environment variables or your deployment provider's secret manager; never commit them.

## Authentication

1. Register with `POST /signup`.
2. Log in with `POST /login`.
3. Send the returned token on protected routes:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

New registrations always receive the `customer` role. There is no public endpoint for granting administrator privileges.

### Create the first administrator

After registering the intended administrator account, promote it directly in the trusted database console. Replace the email with the verified account email:

```sql
UPDATE users
SET role = 'admin'
WHERE email = 'admin@example.com';
```

Do not expose this database operation through a public API. Protect the administrator account with a unique, strong password and rotate its credentials if access is suspected to be compromised.

The administrator role is required for `GET /bookings`. A normal customer receives HTTP 403. Booking creation remains public so prospective customers can submit a request.

## API endpoints

| Method | Endpoint | Purpose | Authentication |
|---|---|---|---|
| GET | `/` | API welcome message | None |
| GET | `/health` | Health check | None |
| POST | `/signup` | Create customer account | None |
| POST | `/login` | Obtain JWT | None |
| GET | `/me` | Current user's profile | Customer token |
| POST | `/orders` | Create an order | Customer token |
| GET | `/orders` | List own orders | Customer token |
| GET | `/orders/{order_id}` | Retrieve own order | Customer token |
| POST | `/bookings` | Submit a booking | None |
| GET | `/bookings` | Review submitted bookings | Admin token |

## Tests

From `python-api/`:

```bash
python -m unittest discover -s tests -v
```

The authentication tests cover password hashing, wrong-password rejection, bcrypt's UTF-8 byte limit, JWT round-tripping and malformed-token rejection.

## Deployment

Configure these environment variables in the hosting provider:

- `DATABASE_URL`: production PostgreSQL connection string.
- `SECRET_KEY`: independently generated random value of at least 32 characters.

Use HTTPS, restrict database network access, configure backups, and keep production credentials out of source control. Set a production database migration process before making schema changes.

## Current limitations and next engineering steps

- Database tables are currently created at application import time; introduce Alembic migrations before production schema evolution.
- Add integration tests for registration, login, customer order ownership, booking submission and admin-only booking access.
- Add rate limiting and abuse protection to public registration, login and booking endpoints.
- Add structured logging, monitoring, database connection-pool settings and automated backups.
- Validate pickup dates and times as actual date/time values and define service-specific business rules.
- Add pagination and filtering to administrator booking review.
- Add role-management procedures outside the public API and an audit trail for privileged actions.
- Review existing production data and rotate any credentials that may have been used with the former fallback JWT secret. Existing JWTs signed with the old key will become invalid after deploying the new key.

This is a learning and portfolio project. The security improvements above reduce specific risks but do not constitute a complete production security review.
