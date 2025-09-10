# shim model file for user - just re-export existing model
try:
    from app.domain.models.models import User, Role, UserRole
except Exception:
    pass
