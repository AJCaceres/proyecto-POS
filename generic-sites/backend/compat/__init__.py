# Compatibility shims to avoid breaking legacy imports.
from backend.utils.db import engine, SessionLocal as session_factory

def session():
    # session for scripts (not request-scoped)
    return session_factory()

# Re-export legacy locations
try:
    from app.core.db import engine as legacy_engine
    from app.core.db import SessionLocal as legacy_SessionLocal
    engine = legacy_engine
    session_factory = legacy_SessionLocal
except Exception:
    pass
