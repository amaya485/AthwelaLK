"""Database engine, session factory and FastAPI dependency."""
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import settings

engine = create_engine(
    settings.SQLALCHEMY_DATABASE_URL,
    pool_size=50,
    max_overflow=10,
    pool_recycle=1800,      # seconds
    pool_pre_ping=True,
    connect_args={
        "keepalives": 1,
        "keepalives_idle": 60,
        "keepalives_interval": 10,
        "keepalives_count": 5,
    },
)

# One session per request
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

# Base class for all models
Base = declarative_base()


def db_connection():

    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
