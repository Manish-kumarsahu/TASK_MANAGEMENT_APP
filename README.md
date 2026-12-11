# Task Management API

FastAPI + SQLAlchemy + Alembic REST API with JWT authentication, background registration emails, and per-user task ownership.

## Setup

1. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Configure environment variables:
   ```powershell
   Copy-Item .env.example .env
   # Edit .env with your PostgreSQL URL, SECRET_KEY, and SMTP credentials
   ```

3. Run database migrations:
   ```powershell
   alembic upgrade head
   ```

4. Start the development server:
   ```powershell
   uvicorn main:app --reload
   ```
   Open Swagger UI at `http://127.0.0.1:8000/docs`.

## Testing & Linting

```powershell
pytest
ruff check .
```