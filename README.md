# URL Shortener API

A production-oriented URL Shortener API built with **FastAPI**, **PostgreSQL**, **SQLAlchemy**, **JWT authentication**, **Alembic**, **Docker**, and **pytest**.

The application allows authenticated users to create short URLs, optionally define custom short codes, retrieve their own URLs, track redirect clicks, and safely redirect users to the original destination.

---

## Features

* User registration and authentication
* JWT-based authentication
* Secure password hashing
* Create shortened URLs
* Base62 short-code generation
* Optional custom short codes
* Custom short-code validation
* Duplicate short-code detection
* User-specific URL ownership
* Protected URL management
* Click-count tracking
* HTTP redirects
* PostgreSQL persistence
* SQLAlchemy ORM
* Alembic database migrations
* Automated pytest test suite
* Dockerized application and PostgreSQL database
* Consistent API error responses
* GitHub Actions CI for automated testing

---

## Tech Stack

| Technology                | Purpose                       |
| ------------------------- | ----------------------------- |
| Python 3.13               | Application language          |
| FastAPI                   | REST API framework            |
| Uvicorn                   | ASGI development server       |
| Gunicorn                  | Production application server |
| SQLAlchemy                | ORM and database access       |
| PostgreSQL                | Production database           |
| Psycopg                   | PostgreSQL driver             |
| Pydantic                  | Request validation            |
| JWT                       | Authentication                |
| Argon2 / password hashing | Password security             |
| Alembic                   | Database migrations           |
| pytest                    | Automated testing             |
| Docker                    | Containerization              |
| Docker Compose            | Multi-container development   |
| GitHub Actions            | Continuous Integration        |

---

## Architecture

```text
                         ┌──────────────────────┐
                         │      API Client      │
                         │ Swagger / curl / UI  │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │       FastAPI        │
                         │      REST API        │
                         └──────────┬───────────┘
                                    │
                  ┌─────────────────┼─────────────────┐
                  │                 │                 │
                  ▼                 ▼                 ▼
             Authentication     URL Routes       Validation
                  │                 │                 │
                  └─────────────────┼─────────────────┘
                                    ▼
                         ┌──────────────────────┐
                         │      SQLAlchemy      │
                         │         ORM          │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │      PostgreSQL      │
                         └──────────────────────┘

                         Alembic
                            │
                            ▼
                    Database Migrations
```

---

## Project Structure

```text
url_shortner/
│
├── migrations/
│   ├── versions/
│   │   └── 349a71d27b6b_create_users_and_urls_tables.py
│   ├── env.py
│   ├── script.py.mako
│   └── README
│
├── src/
│   └── url_shortner/
│       ├── models/
│       │   ├── user.py
│       │   ├── url.py
│       │   └── __init__.py
│       │
│       ├── routes/
│       │   ├── auth.py
│       │   ├── users.py
│       │   ├── urls.py
│       │   └── __init__.py
│       │
│       ├── services/
│       │   ├── shortener.py
│       │   └── __init__.py
│       │
│       ├── utils/
│       │   ├── dependencies.py
│       │   └── __init__.py
│       │
│       ├── config.py
│       ├── database.py
│       ├── extensions.py
│       ├── security.py
│       └── __init__.py
│
├── tests/
│   ├── conftest.py
│   ├── test_click_count.py
│   ├── test_custom_codes.py
│   ├── test_redirect.py
│   ├── test_shortner.py
│   ├── test_urls.py
│   ├── test_users.py
│   ├── test_user_isolation.py
│   └── __init__.py
│
├── .dockerignore
├── .gitignore
├── .env
├── alembic.ini
├── docker-compose.yml
├── Dockerfile
├── pyproject.toml
├── run.py
└── README.md
```

---

# Getting Started

## Prerequisites

Install the following:

* Python 3.13+
* Docker Desktop
* Git
* uv

Verify the installations:

```powershell
python --version
docker --version
docker compose version
uv --version
```

---

## Clone the Repository

```powershell
git clone <your-repository-url>
cd url_shortner
```

---

## Configure Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_CONNECTION=postgresql+psycopg://postgres:<password>@localhost:5432/url_db

SECRET_KEY=<your-secret-key>

POSTGRES_USER=postgres
POSTGRES_PASSWORD=<your-password>
POSTGRES_DB=url_db
```

Do not commit `.env` to Git.

---

# Run with Docker

Start the application and PostgreSQL:

```powershell
docker compose up -d --build
```

Check the containers:

```powershell
docker compose ps
```

PostgreSQL should report:

```text
healthy
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

# Database Migrations

The project uses Alembic to manage database schema changes.

Apply migrations:

```powershell
uv run --active alembic upgrade head
```

Check the current migration:

```powershell
uv run --active alembic current
```

Create a new migration after modifying SQLAlchemy models:

```powershell
uv run --active alembic revision --autogenerate -m "describe change"
```

Alembic is responsible for schema creation and evolution rather than calling:

```python
Base.metadata.create_all()
```

inside the application.

---

# Run Locally

Install dependencies:

```powershell
uv sync
```

Run the development server:

```powershell
uv run --active python run.py
```

The API will start on:

```text
http://127.0.0.1:8000
```

---

# API Documentation

FastAPI automatically provides interactive Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

ReDoc is also available:

```text
http://127.0.0.1:8000/redoc
```

---

# API Endpoints

| Method | Endpoint        | Authentication | Description                                 |
| ------ | --------------- | -------------: | ------------------------------------------- |
| POST   | `/register`     |             No | Register a new user                         |
| POST   | `/login`        |             No | Authenticate and obtain JWT                 |
| POST   | `/shorten`      |            Yes | Create a shortened URL                      |
| GET    | `/my-urls`      |            Yes | Retrieve URLs belonging to the current user |
| GET    | `/{short_code}` |            Yes | Redirect to the original URL                |

---

## Register

### Request

```http
POST /register
```

```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!"
}
```

### Response

```json
{
  "message": "User registered successfully"
}
```

---

## Login

### Request

```http
POST /login
```

The login endpoint uses OAuth2 password-form authentication.

```text
username=user@example.com
password=SecurePassword123!
```

### Response

```json
{
  "access_token": "<jwt-token>",
  "token_type": "bearer"
}
```

The returned token is used to authenticate protected endpoints.

---

## Create Short URL

### Request

```http
POST /shorten
Authorization: Bearer <jwt-token>
```

```json
{
  "original_url": "https://www.example.com"
}
```

The service generates a Base62 short code.

---

## Create a Custom Short URL

A custom code can optionally be supplied:

```json
{
  "original_url": "https://www.example.com",
  "custom_code": "my-link"
}
```

Custom codes support:

```text
A-Z
a-z
0-9
_
-
```

If the requested code already exists, the API returns:

```text
409 Conflict
```

---

## Retrieve User URLs

```http
GET /my-urls
Authorization: Bearer <jwt-token>
```

Only URLs belonging to the authenticated user are returned.

---

## Redirect

```http
GET /{short_code}
Authorization: Bearer <jwt-token>
```

The service:

1. Finds the short code.
2. Verifies ownership.
3. Increments the click count.
4. Redirects the client to the original URL.

---

# Authentication

Authentication is implemented using JSON Web Tokens (JWT).

The authentication flow is:

```text
Register
   ↓
Password hashing
   ↓
User stored in PostgreSQL
   ↓
Login
   ↓
Password verification
   ↓
JWT generated
   ↓
Bearer token
   ↓
Protected endpoints
```

Protected operations require:

```http
Authorization: Bearer <token>
```

---

# URL Ownership

Every shortened URL belongs to the authenticated user.

The database relationship is:

```text
User
 │
 └── owns many URLs
```

The `urls.owner_id` column references the user's ID.

This prevents one authenticated user from accessing another user's URL records.

---

# Design Notes

## Why Base62 Instead of Random Generation?

The short-code generator uses **Base62 encoding of the database record ID rather than generating random strings**. Base62 uses the characters `0-9`, `a-z`, and `A-Z`, providing compact, URL-friendly identifiers while avoiding characters that require escaping. Encoding a sequential numeric ID also makes generation deterministic, fast, and collision-free as long as the underlying ID is unique; there is no need to repeatedly generate random values and query the database to check for collisions. This also keeps the implementation simple and makes the code length grow gradually as the number of records increases. Random generation could provide less predictable URLs, but it introduces collision handling and additional database checks. For this project, the priority is a simple, efficient, deterministic identifier strategy, so Base62 is a better engineering trade-off.

> Note: Base62 IDs are not intended to provide security or secrecy. If preventing users from guessing sequential resources were a requirement, a different identifier strategy would be appropriate.

---

# Database Design

## Users

The `users` table stores authenticated users.

Important fields include:

```text
id
email
password_hash
```

---

## URLs

The `urls` table stores shortened URLs.

Important fields include:

```text
id
original_url
short_code
click_count
created_at
owner_id
```

The `owner_id` field establishes the relationship between a URL and its owner.

---

# Error Handling

The API uses appropriate HTTP status codes for failures.

Examples include:

| Status | Meaning                                          |
| -----: | ------------------------------------------------ |
|    400 | Invalid request                                  |
|    401 | Authentication required or invalid credentials   |
|    403 | Access denied                                    |
|    404 | Resource not found                               |
|    409 | Resource conflict, such as duplicate custom code |
|    422 | Request validation failure                       |
|    500 | Unexpected server error                          |

Error responses follow a consistent structure:

```json
{
  "error": "Short URL not found"
}
```

---

# Testing

The project uses pytest for automated testing.

Run the test suite:

```powershell
uv run --active pytest
```

The tests cover:

* User registration
* User authentication
* Invalid passwords
* Protected endpoints
* URL creation
* User URL isolation
* Custom short codes
* Duplicate custom codes
* Redirect behavior
* Click counting
* Base62 encoding

Example:

```text
tests/
├── test_click_count.py
├── test_custom_codes.py
├── test_redirect.py
├── test_shortner.py
├── test_urls.py
├── test_users.py
└── test_user_isolation.py
```

---

# Docker

The application is containerized using Docker.

Docker Compose manages:

```text
┌───────────────────────┐
│     FastAPI App       │
│       :8000           │
└───────────┬───────────┘
            │
            │ PostgreSQL
            ▼
┌───────────────────────┐
│      PostgreSQL       │
│       :5432           │
└───────────────────────┘
```

Start:

```powershell
docker compose up -d --build
```

Stop:

```powershell
docker compose down
```

View logs:

```powershell
docker compose logs -f
```

---

# Continuous Integration

GitHub Actions runs the automated test suite on every push and pull request.

The CI pipeline verifies that the project remains buildable and that the automated tests continue to pass.

---

# Future Improvements

Potential future enhancements include:

* URL expiration
* Rate limiting
* Redis caching
* Request logging
* Analytics dashboard
* QR code generation
* API versioning
* Refresh tokens
* Improved observability
* Production deployment

---

# License

This project is licensed under the MIT License.

See the `LICENSE` file for details.
