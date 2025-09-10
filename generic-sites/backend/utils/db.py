# Wrapper for DB engine/session. Idempotent: will reuse existing engine if present.
try:
    from app.core.db import engine as _engine
    from app.core.db import SessionLocal as _SessionLocal
except Exception:
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    from backend.config.settings import SQLALCHEMY_DATABASE_URI
    _engine = create_engine(SQLALCHEMY_DATABASE_URI, pool_pre_ping=True, pool_recycle=3600)
    _SessionLocal = sessionmaker(bind=_engine, autoflush=False, autocommit=False)

engine = _engine
SessionLocal = _SessionLocal

# helper for scripts
def session():
    return SessionLocal()
