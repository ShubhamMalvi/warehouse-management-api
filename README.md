# Warehouse Management System – Backend

A RESTful backend for a Warehouse Management System built using Django and Django REST Framework. It provides authentication, role-based authorization, warehouse location management, pallet operations, shuttle monitoring, and dashboard analytics.

## Features

- JWT authentication using Simple JWT.
- Custom user model with Admin, Auditor, and Technician roles.
- Warehouse management with a 5×5 grid.
- A1 designated as the transfer point.
- Pallet loading and unloading operations.
- Pallet history retained after unloading.
- Shuttle status and battery monitoring.
- Dashboard occupancy statistics.
- Seven-day occupancy history.
- Daily occupancy snapshot management.
- Role-based API permissions.

## Technology Stack

- Python 3.13
- Django
- Django REST Framework
- Django REST Framework Simple JWT
- SQLite for local development
- PostgreSQL for production
- django-cors-headers
- python-dotenv

## Prerequisites

- Python 3.13 or compatible version
- pip
- Git

## Installation

Clone the repository:

```bash
git clone https://github.com/ShubhamMalvi/warehouse-management-api.git
cd warehouse-management-api
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```cmd
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the backend project directory.

Example:

```env
DJANGO_SECRET_KEY=replace-with-a-secure-secret
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
SQLITE_PATH=db.sqlite3
CORS_ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
DJANGO_CSRF_TRUSTED_ORIGINS=
```

Use a unique secret key for deployment. Never commit `.env` files or production credentials.

Production environment variables should be configured separately on the hosting platform.

## Database Setup

Apply migrations:

```bash
python manage.py migrate
```

Initialize warehouse locations:

```bash
python manage.py seed_warehouse
```

Create an administrator:

```bash
python manage.py createsuperuser
```

Optional: populate sample occupancy history:

```bash
python manage.py seed_demo_occupancy
```

**Note:** Sample occupancy history is synthetic and should not be treated as real operational data.

## Run the Backend

```bash
python manage.py runserver
```

The API is available at:

```text
http://127.0.0.1:8000/api/
```

Django Admin:

```text
http://127.0.0.1:8000/admin/
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/login/` | Obtain JWT tokens |
| POST | `/api/auth/refresh/` | Refresh access token |
| GET | `/api/auth/me/` | Current authenticated user |
| GET/POST | `/api/accounts/users/` | List/create users |
| GET | `/api/warehouse/` | Warehouse locations |
| GET | `/api/warehouse/shuttles/` | Shuttle information |
| GET/POST | `/api/pallets/` | List/load pallets |
| POST | `/api/pallets/{id}/unload/` | Unload a pallet |
| GET | `/api/dashboard/stats/` | Dashboard statistics |
| GET | `/api/dashboard/occupancy-history/` | Occupancy history |

Protected endpoints require a valid JWT access token.

## User Roles and Permissions

| Role | Permissions |
|---|---|
| Admin | Full access, including user administration and warehouse management |
| Auditor | Read-only access to permitted system information |
| Technician | Operational access, including pallet loading and unloading |

Authorization is enforced on the backend, not only in the frontend.

## Warehouse Layout

The warehouse consists of 25 locations arranged in a 5×5 grid.

- A1 is the transfer point.
- The remaining 24 locations are storage locations.
- Each storage location can contain at most one pallet.

## Occupancy History

The occupancy history endpoint provides daily snapshots of occupied and free storage locations.

The `record_occupancy` management command records a daily snapshot. Sample history generated using `seed_demo_occupancy` is synthetic and should not be treated as real operational data.

## Testing

Run backend tests:

```bash
python manage.py test
```

Run Django system checks:

```bash
python manage.py check
```

## Configuration Notes

- SQLite database location can be configured using `SQLITE_PATH`.
- CORS origins can be configured using `CORS_ALLOWED_ORIGINS`.
- Allowed hosts can be configured using `DJANGO_ALLOWED_HOSTS`.
- Production deployments use PostgreSQL.
- Production deployments must use `DJANGO_DEBUG=False` and a secure secret key.

## Frontend Repository

https://github.com/ShubhamMalvi/warehouse-management-ui
