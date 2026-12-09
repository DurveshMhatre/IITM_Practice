import os

from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import declarative_base, sessionmaker

from config import DB_PATH

os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

engine = create_engine(f"sqlite:///{DB_PATH}", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def run_migrations() -> None:
    """Idempotent additive migrations for SQLite (create_all only adds tables)."""
    inspector = inspect(engine)
    tables = set(inspector.get_table_names())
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
                    text("ALTER TABLE questions ADD COLUMN is_archived BOOLEAN NOT NULL DEFAULT 0")
                )
            if "reattempt_queued" not in q_cols:
                conn.execute(
                    text("ALTER TABLE questions ADD COLUMN reattempt_queued BOOLEAN NOT NULL DEFAULT 0")
                )


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
