#  HealthCare Clinic Management System API

A production-ready backend system for managing clinic operations, built with **FastAPI**, **SQLModel**, and **Async SQLAlchemy**.
Designed with scalability, data integrity, and real-world healthcare workflows in mind.

---

##  Overview

This API powers a role-based clinic system supporting:

* Doctors managing appointments and visit notes
* Receptionists handling bookings and patient registration
* Admins controlling users, settings, and system-wide insights


---

## 📡 API Endpoints

A unified, standard RESTful architecture grouped by system resources. Uses role-based permissions internally and accepts query parameters for advanced filtering.

### 🔐 Authentication
| Method | Endpoint             | Description           |
| :----- | :------------------- | :-------------------- |
| `POST` | `/api/v1/auth/token` | Login and receive JWT |
| `GET`  | `/api/v1/auth/me`    | Get current user      |

### 👥 Users
| Method   | Endpoint                   | Description         |
| :------- | :------------------------- | :------------------ |
| `GET`    | `/api/v1/users`            | List all users      |
| `POST`   | `/api/v1/users`            | Create a new user   |
| `GET`    | `/api/v1/users/doctors`    | List doctors        |
| `GET`    | `/api/v1/users/{id}`       | Get user details    |
| `PATCH`  | `/api/v1/users/{id}`       | Update user details |
| `DELETE` | `/api/v1/users/{id}`       | Deactivate user     |

### 🤒 Patients
| Method  | Endpoint                  | Description            |
| :------ | :------------------------ | :--------------------- |
| `GET`   | `/api/v1/patients`        | List all patients      |
| `POST`  | `/api/v1/patients`        | Register a new patient |
| `GET`   | `/api/v1/patients/{id}`   | Get patient details    |
| `PATCH` | `/api/v1/patients/{id}`   | Update patient details |

### 📅 Appointments
| Method  | Endpoint                      | Description                                    |
| :------ | :---------------------------- | :--------------------------------------------- |
| `GET`   | `/api/v1/appointments`        | List appointments (supports role-based filters)|
| `POST`  | `/api/v1/appointments`        | Book a new appointment                         |
| `GET`   | `/api/v1/appointments/{id}`   | Get appointment details                        |
| `PATCH` | `/api/v1/appointments/{id}`   | Update appointment (status, visit notes, etc.) |

### ⚙️ Settings
| Method   | Endpoint                      | Description                 |
| :------- | :---------------------------- | :-------------------------- |
| `GET`    | `/api/v1/settings`            | Get all system settings     |
| `POST`   | `/api/v1/settings`            | Create a new setting        |
| `PATCH`  | `/api/v1/settings/{id}`       | Update a setting            |
| `DELETE` | `/api/v1/settings/{id}`       | Delete a setting            |

### 📊 Dashboard Stats
| Method | Endpoint        | Description                         |
| :----- | :-------------- | :---------------------------------- |
| `GET`  | `/api/v1/stats` | Get statistics (filtered by role)   |

---

##  Example Request

```bash
curl -X POST http://localhost:8000/api/v1/appointments \
-H "Authorization: Bearer <token>" \
-H "Content-Type: application/json" \
-d '{
  "doctor_id": "uuid",
  "patient_id": "uuid",
  "appointment_date": "2026-04-21",
  "appointment_time": "10:00:00"
}'
```

---

## 🛠️ Setup & Installation

Create a local `.env` file from the example and replace `SECRET_KEY` with a
random value. For example, generate one with
`uv run python -c "import secrets; print(secrets.token_urlsafe(32))"`.
The example database URL uses a local SQLite database.

```bash
git clone <your-repo>
cd project
```

```powershell
Copy-Item .env.example .env
```

```bash
# Install dependencies (using uv)
uv sync
# or pip install -r requirements.txt

# Set up the database tables using Alembic
uv run alembic upgrade head

# Seed the database with initial settings and admin user
uv run python -m app.scripts.seed_settings
uv run python -m app.scripts.seed_admin

# Run the server
uv run fastapi dev main.py
```

---

## 🗄️ Database Migrations (Alembic)

This project uses Alembic to manage database schema changes.

**To create a new migration** (after changing a SQLModel class):
```bash
uv run alembic revision --autogenerate -m "description of changes"
```

**To apply migrations to the database**:
```bash
uv run alembic upgrade head
```

---

## SQLite Command-Line Tools

The SQLite command-line tools are optional. They let you inspect the local database directly.

### Install the `sqlite3` command

- **Windows:** Download the SQLite tools bundle for your architecture from
  [sqlite.org/download.html](https://www.sqlite.org/download.html) (under
  **Precompiled Binaries for Windows**). Extract `sqlite3.exe` to a folder such
  as `C:\sqlite`. Add that folder to your user `Path` from Windows Environment
  Variables, then open a new PowerShell window. Alternatively, run
  `C:\sqlite\sqlite3.exe` using its full path.
- **macOS:** If `sqlite3` is not already available, install it with Homebrew:
  `brew install sqlite`.
- **Ubuntu/Debian:** `sudo apt update && sudo apt install sqlite3`
- **Fedora:** `sudo dnf install sqlite`
- **Arch Linux:** `sudo pacman -S sqlite`

Verify the installation:

```text
sqlite3 --version
```

### Open and inspect the project database

In a terminal, change to the repository root (the folder containing `clinic.db`),
then open the database file:

```text
sqlite3 clinic.db
```

Pass the database filename when starting SQLite. If you run `sqlite3` without a
filename, it opens a temporary in-memory database. If the expected database is
not present in the current directory, check the `database_url` in your local
`.env` for the configured database path.

At the SQLite prompt, list tables and inspect the user table schema:

```sql
.tables
.schema "user"
.headers on
.mode column
```

SQLite dot commands (such as `.tables` and `.schema`) are CLI commands; SQL
statements need a semicolon. For example, list user details without selecting
password hashes:

```sql
SELECT display_id, full_name, email, role, is_active FROM "user";
```

You can also inspect other tables, for example:

```sql
SELECT display_id, full_name, email FROM patient;
```

Exit the SQLite prompt with:

```text
.quit
```

Database output may contain private clinic or patient information. Do not share
it publicly, and never query or share password hashes.

---

## Server logs file
The commands below write server output to `server.log`, making it easier to
review logs and tracebacks.

For `Windows` execute:

```text
uv run fastapi dev main.py 2>&1 | Tee-Object -FilePath server.log -Append
```

For `Linux` and `macOS`, execute in a Bash or Zsh terminal:

```bash
uv run fastapi dev main.py 2>&1 | tee -a server.log
```

For UTF-8-safe startup on windows, use:

```text
$env:PYTHONUTF8="1"
$env:PYTHONIOENCODING="utf-8"
uv run fastapi dev main.py 2>&1 | Tee-Object -FilePath server.log -Append
```
