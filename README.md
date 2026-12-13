# Secondhand Comic Bookstore API – Development Setup

This guide explains how to set up and run the Secondhand Comic Bookstore REST API on a local development machine.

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
git clone &lt;repository-url&gt;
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

The database should be accessible on port `543