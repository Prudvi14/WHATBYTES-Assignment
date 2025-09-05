# Healthcare Backend (Django + DRF + PostgreSQL + JWT)

A secure backend for managing users, patients, doctors, and patient–doctor mappings.

## Quickstart (Docker)

```bash
cp .env.example .env
# Optionally edit .env for DB credentials/hosts
docker compose up --build
```

API root: `http://localhost:8000/api/`

## Local (without Docker)

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

## Auth
- Register: `POST /api/auth/register/` { name, email, password }
- Login (JWT): `POST /api/auth/login/` { email, password }
- Token refresh: `POST /api/auth/token/refresh/` { refresh }

Use `Authorization: Bearer <access_token>` for protected endpoints.

## Patients
- `POST /api/patients/`
- `GET /api/patients/` (only your patients)
- `GET /api/patients/<id>/`
- `PUT /api/patients/<id>/`
- `DELETE /api/patients/<id>/`

## Doctors
- `POST /api/doctors/` (auth required)
- `GET /api/doctors/`
- `GET /api/doctors/<id>/`
- `PUT /api/doctors/<id>/`
- `DELETE /api/doctors/<id>/`

## Mappings
- `POST /api/mappings/` (assign a doctor to a patient you own)
- `GET /api/mappings/`
- `GET /api/mappings/<patient_id>/` (all doctors for this patient)
- `DELETE /api/mappings/<id>/`

## Testing
```bash
python manage.py test
```
