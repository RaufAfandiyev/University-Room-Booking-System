# ADR-002: Python, FastAPI və PostgreSQL seçimi

- Status: Accepted
- Kontekst: Komanda HTTP API və relational database hazırlamalıdır.
- Qərar: Python 3.12, FastAPI, SQLAlchemy 2 və PostgreSQL 16 istifadə olunur.
- Səbəb: Python oxunaqlıdır; FastAPI OpenAPI sənədləşməsini avtomatik yaradır; PostgreSQL güclü relational bazadır.
- Nəticə: Lokal testlər SQLite ilə sürətləndirilir, Docker Compose isə PostgreSQL başladır.
