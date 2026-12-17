# Secondhand Comic Bookstore API

A REST API for a secondhand comic bookstore. Customers can browse and search the
catalogue, order comics without an account, and cancel an order.

Built by a student team in autumn 2026 for a course at Turku University of
Applied Sciences. The goal was to apply Clean Architecture in a small but
complete backend.

## Features

- Browse comics and filter them by genre, condition, availability or title
- Order one or more comics; each order gets a UUID that works as its reference
- Cancel an order, which makes its comics available again
- Interactive API documentation with Swagger UI

Each comic is a single copy, so it must never be sold twice. Placing an order
locks the requested comics in the database and reserves either all of them or
none.

## Architecture

The application is a modular monolith with two modules, Comic Catalogue and
Ordering. Each has four layers, and the business rules do not depend on FastAPI
or SQLAlchemy.

```mermaid
flowchart LR
    api["API<br/>routes, schemas"] --> app["Application<br/>use cases"]
    app --> domain["Domain<br/>entities, rules"]
    infra["Infrastructure<br/>SQLAlchemy, PostgreSQL"] -. "implements interfaces" .-> app
    infra --> domain
```

Ordering does not access the catalogue directly. It defines the interface it
needs, `ComicAvailability`, and the catalogue implements it. `src/main.py`
connects the parts.

Read more:

- [Trade-off analysis](docs/tradeoff-analysis.md): why we chose this architecture and what it costs
- [Comic Catalogue module](docs/comic-catalogue.md)
- [Testing](docs/testing.md)
- [How we used AI](docs/AI-USE.md)

## Endpoints

| Method   | Path                        | Purpose                      |
| -------- | --------------------------- | ---------------------------- |
| `GET`    | `/api/v1/comics`            | List, filter and search      |
| `GET`    | `/api/v1/comics/{comic_id}` | Get one comic                |
| `GET`    | `/api/v1/genres`            | List genres                  |
| `GET`    | `/api/v1/conditions`        | List conditions              |
| `POST`   | `/api/v1/orders`            | Place an order               |
| `GET`    | `/api/v1/orders/{order_id}` | Get an order                 |
| `DELETE` | `/api/v1/orders/{order_id}` | Cancel an order              |
| `GET`    | `/api/v1/health`            | Check the API and database   |

## Technology

Python 3.13, FastAPI, SQLAlchemy, Alembic, PostgreSQL, Docker Compose and
unittest.

# Development Setup

This guide explains how to set up and run the API on a local development machine.

## 1. Prerequisites

Install the following software before starting:

- **Git** – for cloning the repository.
- **Python 3.13** – for running the backend.
- **Docker Desktop** – for running the PostgreSQL database.
- **Visual Studio Code** (recommended) – for development.

Make sure Docker Desktop is running before starting the database.

## 2. Clone the repository

Clone the project and navigate to its root directory:

```bash
git clone https://github.com/elmeri-kurkela/PSA_Groupwork.git
cd PSA_Groupwork
```

## 3. Set up the Python virtual environment

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it using Git Bash:

```bash
source .venv/Scripts/activate
```

On Windows PowerShell, use:

```powershell
.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

## 4. Configure environment variables

Create your local `.env` file by copying the example:

```bash
cp .env.example .env
```

Configure the following environment variables in `.env`:

```env
POSTGRES_DB=comicbookstore
POSTGRES_USER=comicbookstore_user
POSTGRES_PASSWORD=your_local_password
POSTGRES_PORT=5436

DATABASE_URL=postgresql+psycopg://comicbookstore_user:your_local_password@localhost:5436/comicbookstore
```

Make sure the password in `DATABASE_URL` matches `POSTGRES_PASSWORD`.

**Important:** Never commit your `.env` file or share its database credentials. Each developer should use their own local configuration.

## 5. Start the PostgreSQL database

The project uses Docker Compose to run PostgreSQL.

Start the database:

```bash
docker compose up -d db
```

Check that the container is running:

```bash
docker compose ps
```

The database should be accessible on port `5436` on your local machine.

## 6. Run database migrations

The project uses Alembic to manage database schema migrations.

Apply all existing migrations:

```bash
alembic upgrade head
```

This creates the database tables required by the application.

To check the current migration version:

```bash
alembic current
```

**Note:** Run migrations whenever you pull changes that introduce new database migrations.

## 7. Start the backend

From the project root, run:

```bash
uvicorn main:app --reload --app-dir src
```

The backend should now be running locally.

## 8. Access the API documentation

FastAPI automatically generates interactive API documentation.

Open the following address in your browser:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc
- **Health check:** http://127.0.0.1:8000/api/v1/health

Swagger UI can be used to explore and test the available API endpoints.

## 9. Running tests

The project uses Python's built-in `unittest` framework.

Run the tests from the project root directory.

For Windows PowerShell, first configure the environment variables:

```powershell
$env:PYTHONPATH="src"
$env:DATABASE_URL="sqlite://"
```

Run the complete test suite:

```powershell
python -m unittest discover -s tests -v
```

This command discovers and executes all test files in the `tests` directory.

For individual test commands, testing details, test coverage and results, see the [Testing Documentation](docs/testing.md).

## 10. Useful development commands

| Task | Command |
|---|---|
| Activate virtual environment | `source .venv/Scripts/activate` |
| Install dependencies | `pip install -r requirements.txt` |
| Start database | `docker compose up -d db` |
| Stop database | `docker compose down` |
| Apply migrations | `alembic upgrade head` |
| Check migration version | `alembic current` |
| Create a migration | `alembic revision --autogenerate -m "description"` |
| Start backend | `uvicorn main:app --reload --app-dir src` |
| Run complete test suite (PowerShell) | `$env:PYTHONPATH="src"; $env:DATABASE_URL="sqlite://"; python -m unittest discover -s tests -v` |

## 11. Troubleshooting

**Database connection error**

- Make sure Docker Desktop is running.
- Check that the database container is running with `docker compose ps`.
- Verify that the credentials and port in `.env` are correct.
- Make sure `DATABASE_URL` uses the same port as `POSTGRES_PORT`.

**Database tables are missing**

Run:

```bash
alembic upgrade head
```

**Python packages cannot be imported**

- Make sure the virtual environment is activated.
- Install dependencies again with `pip install -r requirements.txt`.
- In VS Code, select the project's `.venv` Python interpreter.

**Port 5436 is already in use**

Change `POSTGRES_PORT` in `.env` and update the port in `DATABASE_URL` to match. Then restart the database container.

---

## Development workflow

For a normal development session:

1. Pull the latest changes from the repository.
2. Activate the Python virtual environment.
3. Install any new dependencies if `requirements.txt` has changed.
4. Start the PostgreSQL container.
5. Apply any new database migrations.
6. Start the FastAPI backend.
7. Use Swagger UI to test the API.

## Git Workflow

The team uses a shared GitHub repository.

The `main` branch is used for the integrated project. For individual development tasks, create a separate branch.

First, make sure your local main branch is up to date:

```bash
git switch main
git pull origin main
```

Create a branch for your task:

```bash
git switch -c feature/your-feature-name
```

Examples:

```bash
git switch -c feature/customer-management
git switch -c feature/inventory-management
git switch -c feature/order-management
```

After completing and testing a small piece of work:

```bash
git add .
git commit -m "feat: describe your change"
git push -u origin feature/your-feature-name
```

Then create a Pull Request on GitHub to merge your changes into `main`.

**Important Git rules:**

- Do not commit your `.venv` directory.
- Do not commit your `.env` file or passwords.
- Do not work directly on `main` for individual features.
- Commit small, completed changes regularly.
- Pull the latest changes before starting new work.