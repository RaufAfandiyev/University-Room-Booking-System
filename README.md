# University Room Booking API

Universitet otaqları və laboratoriyaları üçün rezervasiya API-si. Sistem otaq yaratmağa, otaqları görməyə, rezervasiya yaratmağa, rezervasiyaları siyahılamağa və ləğv etməyə imkan verir. Eyni otaqda üst-üstə düşən təsdiqlənmiş rezervasiyalar rədd edilir.

## Tələblər
- Docker Desktop və Docker Compose
- Alternativ lokal işə salma üçün Python 3.12+

## Bir komanda ilə işə salma
```bash
docker compose up --build
```
API: http://localhost:8000
Swagger: http://localhost:8000/docs
Health: http://localhost:8000/health

## Lokal işə salma (Docker olmadan)
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Lokal rejimdə SQLite istifadə olunur.

## Database miqrasiyası
Docker başladıqda Alembic avtomatik `upgrade head` icra edir. Lokal bazada miqrasiya üçün:
```bash
alembic upgrade head
```
Yeni miqrasiya yaratmaq üçün `alembic revision --autogenerate -m "describe change"` istifadə edin və yaranan faylı yoxlayın.

## Testlər
```bash
pip install -r requirements.txt
pytest -q
```

## Lint və format
```bash
ruff check .
ruff format --check .
```

## API nümunələri

Otaq yarat:
```bash
curl -X POST http://localhost:8000/rooms -H "Content-Type: application/json" -d "{\"name\":\"Lab 101\",\"capacity\":30,\"location\":\"Main building\"}"
```

Rezervasiya yarat:
```bash
curl -X POST http://localhost:8000/bookings -H "Content-Type: application/json" -d "{\"room_id\":1,\"booked_by\":\"Aysel\",\"purpose\":\"AI lab\",\"start_at\":\"2027-01-10T10:00:00\",\"end_at\":\"2027-01-10T11:00:00\"}"
```

## Komanda bölgüsü (4 nəfər)
1. Backend/API: `app/main.py`, endpoint-lər, HTTP status kodları.
2. Database: `app/models.py`, `app/database.py`, sxem və miqrasiya strategiyası.
3. Biznes məntiqi və test: `app/services.py`, `tests/`, vaxt toqquşması qaydaları.
4. DevOps və sənədləşmə: Docker, GitHub Actions, Semgrep/Trivy, README və C4/ADR.

Hər üzv digər üzvlərin kodunu da oxumalı və izah edə bilməlidir.

## Git workflow
- `main` qorunan budaq olsun.
- Hər tapşırıq üçün ayrıca branch.
- Pull Request açın; ən azı bir komanda yoldaşı review etsin.
- CI yaşıl olmadan merge etməyin.
- PR şablonunda AI istifadəsini qeyd edin.

## Məhdudiyyətlər və növbəti təkmilləşdirmələr
Bu versiya tədris məqsədli MVP-dir. Eyni anda gələn iki rezervasiya sorğusunun yarış vəziyyətində (race condition) hər mühitdə tam bloklanması üçün PostgreSQL transaction/locking və ya exclusion constraint əlavə edilməlidir. İstifadəçi autentifikasiyası/rol sistemi və Alembic migration faylları növbəti mərhələdə əlavə oluna bilər.
