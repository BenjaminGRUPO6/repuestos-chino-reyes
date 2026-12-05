# Backend v0.3.0-alpha.1
Incremento independiente: no modifica el frontend Beta 2. Python 3.12, PostgreSQL 17, FastAPI, SQLAlchemy, Alembic. Docker Desktop opcional para PostgreSQL.

## PowerShell (desde backend)
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$pw = [guid]::NewGuid().ToString('N')
if (-not (Test-Path .env)) { "POSTGRES_PASSWORD=$pw" | Set-Content .env -Encoding ascii }
$pw = (Get-Content .env | Where-Object { $_ -like 'POSTGRES_PASSWORD=*' }).Substring(18)
$env:DATABASE_URL = "postgresql+psycopg://chino_reyes:${pw}@localhost:5433/chino_reyes"
docker compose up -d --wait
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe -m app.create_admin
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```
Existing PostgreSQL: set DATABASE_URL to its connection string instead of Docker steps. Do not use production DB for tests. TEST_DATABASE_URL, if set, must point to a disposable test database: tests drop tables. Default tests use temporary SQLite files. Run `.\.venv\Scripts\python.exe -m pytest -q`.
Swagger: http://127.0.0.1:8000/docs. Login with username/password, paste access_token into Authorize. Register always creates customer. Admin created via CLI. Products: admin creates/updates; published items require HTTPS photo URL, compatibility and location. Public list strips cost, supplier and location. Archive by updating state. No image upload yet. No order/transaction endpoints yet. No 2FA, rate limiting, password reset, session cleanup, storage, real frontend connection or production hardening yet. Never deploy with demo frontend auth. Do not commit .env. PostgreSQL CI is pending first run. Local tests performed on SQLite only.
