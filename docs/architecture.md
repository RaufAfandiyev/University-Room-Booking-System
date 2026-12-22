# C4 arxitektura təsviri

## Context diagram

```mermaid
flowchart LR
  Student[Student / Administrator] --> API[University Room Booking API]
  API --> DB[(PostgreSQL Database)]
```

## Container diagram

```mermaid
flowchart TB
  Client[HTTP Client / Browser] --> FastAPI[FastAPI Application]
  FastAPI --> Rooms[Rooms module]
  FastAPI --> Bookings[Bookings module]
  Rooms --> SQLAlchemy[SQLAlchemy data access]
  Bookings --> SQLAlchemy
  SQLAlchemy --> DB[(PostgreSQL)]
```

## Modullar
- API: HTTP endpoint-ləri və status kodları.
- Schemas: sorğu/cavab validasiyası.
- Services: biznes qaydaları, xüsusilə vaxt toqquşması.
- Models/Database: relational model və bağlantı.
