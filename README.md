# CipherContacts

CN Lab Project 01 - Secure contact manager. Phone numbers are stored encrypted in the database.

Team: Qasim Imran Khan (BSAI25054), BSAI25060

Stack: Python 3.12, FastAPI, PostgreSQL 16, SQLAlchemy, Vue 3 (phase 2)

## Project structure

```
sockets/
  server.py         TCP server, says LOCAL or REMOTE
  client.py         TCP client
backend/
  app/
    main.py         app setup and error handlers
    database.py     postgres connection
    models.py       users and contacts tables
    schemas.py      input validation
    security.py     jwt, bcrypt, fernet
    routes/
      system.py     health and whoami
      auth.py       register, login, logout
      contacts.py   contacts crud
      admin.py      admin only routes
  make_admin.py     make a user admin
```

## Setup

### 1. Database

Open SQL Shell (psql) and login as postgres, then:

```
CREATE USER cc_user WITH PASSWORD 'yourpassword';
CREATE DATABASE ciphercontacts OWNER cc_user;
\q
```

### 2. Backend

```
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

On Ubuntu use `source venv/bin/activate` and `cp` instead.

Generate keys:

```
python -c "import secrets; print(secrets.token_hex(32))"
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

Fill `.env`:

| Variable | What to put |
|---|---|
| DATABASE_URL | change `yourpassword` to the cc_user password |
| JWT_SECRET | first key from above |
| JWT_MINUTES | token expiry in minutes (30) |
| FERNET_KEY | second key from above |
| COOKIE_SECURE | false for http, true for https |
| SERVER_IP | your LAN IP (from ipconfig) |

`.env` is in `.gitignore` so it never goes to github.

### 3. Run

```
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

API docs: http://127.0.0.1:8000/docs

Make a user admin (register first):

```
python make_admin.py someone@example.com
```

## Socket tests

```
cd sockets
python server.py 127.0.0.1
python server.py 0.0.0.0
python client.py <server_ip>
```

| Test | Server bound to | Client connects to | Client on | Result |
|---|---|---|---|---|
| 1 | 127.0.0.1 | 127.0.0.1 | same PC | LOCAL |
| 2 | 127.0.0.1 | LAN IP | partner PC | cannot connect |
| 3 | 0.0.0.0 | LAN IP | same PC | LOCAL |
| 4 | 0.0.0.0 | LAN IP | partner PC | REMOTE |

## API

All responses look like `{"success": true/false, "message": "...", "data": ...}`

| Method | Route | Auth |
|---|---|---|
| GET | /api/v1/health | - |
| GET | /api/v1/whoami | - |
| POST | /api/v1/auth/register | - |
| POST | /api/v1/auth/login | - |
| POST | /api/v1/auth/logout | - |
| GET | /api/v1/auth/me | user |
| PUT | /api/v1/auth/change-password | user |
| GET | /api/v1/contacts | user |
| POST | /api/v1/contacts | user |
| GET | /api/v1/contacts/{id} | user |
| PUT | /api/v1/contacts/{id} | user |
| DELETE | /api/v1/contacts/{id} | user |
| GET | /api/v1/admin/users | admin |
| DELETE | /api/v1/admin/users/{id} | admin |

Status codes: 200 ok, 201 created, 400 bad input, 401 not logged in, 403 not admin, 404 not found, 500 server error
