# Task Management API

A RESTful Task Management backend built with **FastAPI**, **SQLAlchemy**, **Alembic**, and **PostgreSQL**, featuring JWT authentication, Argon2 password hashing, per-user task isolation, and asynchronous registration emails.

---

## Features

- **User Authentication**: Registration, login, and JWT Bearer token authentication (`PyJWT` + `pwdlib` with Argon2).
- **Task CRUD**: Create, list, retrieve, update (`PUT`/`PATCH`), and delete tasks with strict per-user ownership checks.
- **Filtering & Pagination**: Filter tasks by completion status and paginate results (`skip`, `limit`).
- **Background Emails**: Non-blocking welcome emails on user registration via `fastapi-mail`.
- **Database Migrations**: Schema versioning powered by `Alembic`.
- **Interactive API Docs**: Built-in Swagger UI (`/docs`) and ReDoc (`/redoc`).

---

## Tech Stack

- **Framework**: FastAPI, Uvicorn
- **Database & ORM**: PostgreSQL (`psycopg`), SQLAlchemy
- **Migrations**: Alembic
- **Validation & Config**: Pydantic v2, `pydantic-settings`
- **Security**: `PyJWT`, `pwdlib[argon2]`
- **Email**: `fastapi-mail`

---

## Project Structure

```text
TASK_MANAGEMENT_APP/
├── main.py                  # FastAPI app entrypoint & router registration
├── alembic.ini              # Alembic configuration
├── requirements.txt         # Python dependencies
├── .env.example             # Environment variable template
├── migration/               # Alembic migration scripts
│   ├── env.py
│   └── versions/
├── src/
│   ├── tasks/
│   │   ├── router.py        # Task endpoints
│   │   ├── controller.py    # Task business logic
│   │   ├── dtos.py          # Pydantic request/response schemas
│   │   └── models.py        # SQLAlchemy TaskModel
│   ├── users/
│   │   ├── router.py        # User & auth endpoints
│   │   ├── controller.py    # Auth & registration logic
│   │   ├── dtos.py          # Pydantic user/login schemas
│   │   └── models.py        # SQLAlchemy UserModel
│   └── utils/
│       ├── db.py            # SQLAlchemy engine, Base, and get_db dependency
│       ├── helpers.py       # JWT Bearer authentication dependency
│       ├── mail.py          # Email configuration & background sender
│       └── settings.py      # Environment settings loader
└── tests/                   # Automated pytest suite
```

---

## Getting Started

### 1. Prerequisites

- Python 3.11+ (tested with Python 3.13)
- PostgreSQL instance

### 2. Clone & Set Up Virtual Environment

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>

python -m venv .venv
```

Activate the virtual environment:

- **Windows (PowerShell)**:
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
- **macOS / Linux**:
  ```bash
  source .venv/bin/activate
  ```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

```ini
DB_CONNECTION="postgresql+psycopg://postgres:your_password@localhost:5432/your_db"
SECRET_KEY="your-64-char-hex-secret"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30

MAIL_USERNAME="your-email@gmail.com"
MAIL_PASSWORD="your-app-password"
MAIL_FROM="your-email@gmail.com"
MAIL_FROM_NAME="Team_TMS"
MAIL_PORT=587
MAIL_SERVER="smtp.gmail.com"
MAIL_STARTTLS=true
MAIL_SSL_TLS=false
```

> Generate a secure `SECRET_KEY` with:
> ```bash
> python -c "import secrets; print(secrets.token_hex(32))"
> ```

### 4. Run Database Migrations

```bash
alembic upgrade head
```

### 5. Run the Server

```bash
uvicorn main:app --reload
```

- API Base URL: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

---

## API Endpoints

### Health
| Method | Endpoint  | Description       | Auth |
| ------ | --------- | ----------------- | ---- |
| `GET`  | `/health` | Health check      | No   |

### Users & Authentication
| Method | Endpoint          | Description             | Auth |
| ------ | ----------------- | ----------------------- | ---- |
| `POST` | `/users/register` | Register a new user     | No   |
| `POST` | `/users/login`    | Authenticate & get JWT  | No   |
| `GET`  | `/users/me`       | Get current user profile| Yes  |

### Tasks
All `/tasks` endpoints require an `Authorization: Bearer <token>` header.

| Method   | Endpoint            | Description                              |
| -------- | ------------------- | ---------------------------------------- |
| `POST`   | `/tasks/`           | Create a new task                        |
| `GET`    | `/tasks/`           | List tasks (`skip`, `limit`, `is_completed`) |
| `GET`    | `/tasks/{task_id}`  | Get a single task by ID                  |
| `PUT`    | `/tasks/{task_id}`  | Replace a task                           |
| `PATCH`  | `/tasks/{task_id}`  | Partially update a task                  |
| `DELETE` | `/tasks/{task_id}`  | Delete a task                            |

---

## Running Tests & Linting

```bash
pytest
ruff check .
```

---

## License

This project is open source and available under the [MIT License](LICENSE).
