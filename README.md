# Booking API

A RESTful API for managing appointment bookings across multiple businesses, built with Python, FastAPI and PostgreSQL.

The project aims to provide a platform where business owners can manage their services and availability, while customers can schedule and manage appointments.

## Features

### Planned Features

- [ ] JWT authentication and role-based authorization
- [ ] Business management
- [ ] Service management
- [ ] Availability and scheduling management
- [ ] Appointment creation and cancellation
- [ ] Booking conflict prevention
- [ ] Input validation and error handling
- [ ] Automated testing with Pytest
- [ ] Database migrations with Alembic
- [ ] Docker containerization
- [ ] Continuous Integration with GitHub Actions

## Tech Stack

- **Language:** Python
- **Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy 2.0
- **Validation:** Pydantic
- **Migrations:** Alembic
- **Testing:** Pytest, HTTPX
- **Containerization:** Docker, Docker Compose
- **CI:** GitHub Actions

## Project Structure

```text
booking-api/
├── app/
│   ├── auth/
│   ├── config/
│   ├── database/
│   ├── exceptions/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── migrations/
├── tests/
├── .github/
├── .env.example
├── Dockerfile
├── compose.yaml
└── requirements.txt
```

## Project Status

Currently in development. The database design and initial project architecture are being defined.

## Author

**Joaquín Marquez**

- GitHub: [@JoaKomar](https://github.com/JoaKomar)
