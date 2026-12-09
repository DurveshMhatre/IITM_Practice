import os

from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import declarative_base, sessionmaker

from config import DATABASE_URL, DB_PATH


def _normalise_url(url: str) -> str:
    """Turn a managed-Postgres URL (Neon, Render, Supabase...) into a
    SQLAlchemy + psycopg URL and make sure TLS is enabled."""
    url = url.strip()
    if url.startswith("postgres://"):
        url = "postgresql://" + url[len("postgres://") :]
    if url.startswith("postgresql://"):
        url = "postgresql+psycopg://" + url[len("postgresql://") :]
    if url.startswith("postgresql+psycopg://") and "sslmode=" not in url:
        url += ("&" if "?" in url else "?") + "sslmode=require"
    return url


if DATABASE_URL:
    # Neon / managed Postgres. DB_PATH is ignored in this mode.
    SQLALCHEMY_URL = _normalise_url(DATABASE_URL)
    _IS_SQLITE = False
else:
    # Local development (and the pre-seeded demo database shipped with the repo).
    os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)
    SQLALCHEMY_URL = f"sqlite:///{DB_PATH}"
    _IS_SQLITE = True

if _IS_SQLITE:
    engine = create_engine(
        SQLALCHEMY_URL,
        connect_args={"check_same_thread": False},
    )
else:
    engine = create_engine(
        SQLALCHEMY_URL,
        pool_pre_ping=True,   # Neon suspends idle DBs; drop dead connections.
        pool_recycle=300,
        pool_size=5,
        max_overflow=5,
    )

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def run_migrations() -> None:
    """Idempotent additive migrations (create_all only adds tables)."""
    inspector = inspect(engine)
    tables = set(inspector.get_table_names())
    bool_default = "0" if _IS_SQLITE else "FALSE"
    if "daily_questions" in tables:
        columns = {col["name"] for col in inspector.get_columns("daily_questions")}
        if "kind" not in columns:
            with engine.begin() as conn:
                conn.execute(
                    text(
                        "ALTER TABLE daily_questions "
                        "ADD COLUMN kind VARCHAR NOT NULL DEFAULT 'daily'"
                    )
                )
    if "questions" in tables:
        q_cols = {col["name"] for col in inspector.get_columns("questions")}
        with engine.begin() as conn:
            if "batch_number" not in q_cols:
                conn.execute(
                    text("ALTER TABLE questions ADD COLUMN batch_number INTEGER NOT NULL DEFAULT 1")
                )
            if "is_archived" not in q_cols:
                conn.execute(
                    text(
                        "ALTER TABLE questions ADD COLUMN is_archived "
                        f"BOOLEAN NOT NULL DEFAULT {bool_default}"
                    )
                )
            if "reattempt_queued" not in q_cols:
                conn.execute(
                    text(
                        "ALTER TABLE questions ADD COLUMN reattempt_queued "
                        f"BOOLEAN NOT NULL DEFAULT {bool_default}"
                    )
                )


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
