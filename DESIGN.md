# Warehouse Management System – Design Document

## 1. Project Overview

The Warehouse Management System (WMS) is a web-based application designed to manage warehouse locations, pallet inventory, shuttle information, and occupancy analytics.

The system uses a React and TypeScript frontend with a Django REST Framework backend.

The application supports three roles:

- Admin
- Auditor
- Technician

## 2. System Architecture

The application follows a client-server architecture.

### Frontend

- React with TypeScript
- Vite for frontend development and building
- Axios for API communication
- React Router for navigation
- Recharts for occupancy visualization

### Backend

- Django
- Django REST Framework
- Simple JWT for authentication
- Django ORM for database operations
- SQLite for local development
- PostgreSQL for production

### Architecture Flow

```text
User
  |
  v
React + TypeScript Frontend
  |
  | HTTP Requests (JWT)
  v
Django REST API
  |
  v
Django ORM
  |
  v
Database
  |
  +-- SQLite (Local Development)
  |
  +-- PostgreSQL (Production)
```

### Deployment Architecture

- Frontend: Vercel
- Backend: Render
- Production database: Render PostgreSQL

## 3. Application Modules

### Authentication and User Management

- Users authenticate using username and password.
- JWT access and refresh tokens are used.
- User roles determine access permissions.
- Only administrators can manage user accounts.

### Warehouse Management

- Warehouse layout consists of 5 rows and 5 columns.
- A1 is reserved as the transfer point.
- The remaining 24 locations are storage locations.
- Each storage location can contain at most one pallet.

### Pallet Management

Pallet records include:

- Pallet number
- Barcode
- Product name
- Quantity
- Warehouse location
- Status
- Creation and update timestamps

Pallets can be loaded into available storage locations and unloaded.

Unloaded pallet records are retained for historical reference.

### Shuttle Management

Shuttle records maintain:

- Shuttle identifier
- Current status
- Battery level

### Dashboard and Occupancy Analytics

The dashboard provides:

- Total storage locations
- Occupied locations
- Free locations
- Pallet statistics
- Shuttle statistics
- Historical occupancy chart

The frontend periodically refreshes operational data to reflect backend changes.

## 4. Database Design

The primary application entities are:

### User

Stores authentication details and role information.

### WarehouseLocation

Stores warehouse grid coordinates and transfer-point information.

### Shuttle

Stores shuttle identifiers, status, and battery level.

### Pallet

Stores pallet information and its associated storage location.

### OccupancyHistory

Stores daily occupied and free location counts.

The Django ORM manages database operations.

SQLite is used for local development, while PostgreSQL is used in production.

## 5. Role-Based Access Control

| Feature | Admin | Auditor | Technician |
|---|---|---|---|
| View dashboard | Yes | Yes | Yes |
| View warehouse | Yes | Yes | Yes |
| View pallets | Yes | Yes | Yes |
| Load pallets | Yes | No | Yes |
| Unload pallets | Yes | No | Yes |
| View shuttles | Yes | Yes | Yes |
| Manage users | Yes | No | No |

Authorization is enforced by backend permissions. Frontend route protection provides an additional user-interface safeguard.

## 6. Warehouse Occupancy Rules

- The warehouse contains 25 total grid positions.
- A1 is a transfer point and is excluded from storage capacity.
- Storage capacity is therefore 24 locations.
- A storage location cannot contain more than one pallet.
- Occupancy is calculated using pallets currently in stock and assigned to storage locations.

## 7. Occupancy History

Daily occupancy snapshots are stored in the OccupancyHistory table.

The `record_occupancy` management command records a snapshot.

The `seed_demo_occupancy` command can generate synthetic sample history for demonstration.

Synthetic history must be distinguished from actual operational records.

## 8. Authentication and Security

- JWT authentication protects API endpoints.
- Backend permissions enforce role-based access.
- Environment variables are used for sensitive configuration.
- Production deployments should disable Django debug mode.
- Production deployments must use a secure secret key and appropriate allowed-host and CORS settings.
- Database credentials and other sensitive configuration must not be committed to source control.

## 9. Testing Strategy

### Backend

- Django automated tests
- API permission tests
- Warehouse and pallet operation tests

### Frontend

- Playwright browser tests
- Login page verification
- Unauthenticated route protection
- Production build verification

## 10. Design Decisions

- React and Django are maintained as separate applications.
- REST APIs provide communication between frontend and backend.
- SQLite supports straightforward local development and evaluation.
- PostgreSQL provides the production database.
- JWT provides authentication for API requests.
- Daily snapshots support historical occupancy reporting.
- Backend authorization remains the source of truth for access control.

## 11. Future Improvements

- Real-time updates using WebSockets.
- Advanced inventory reports.
- Audit logs for administrative operations.
- Automated scheduled occupancy snapshots.
- Additional warehouse and shuttle analytics.
