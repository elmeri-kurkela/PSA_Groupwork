"""Configure the SQLAlchemy engine, session factory, and session dependency."""

import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Load local environment values before reading the database connection URL.
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL not configured")

engine = create_engine(
    DATABASE_URL,
    # Check pooled connections before reuse to avoid stale connections.
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

def get_db():
    """Yield a database session and close it after the caller is done."""
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
